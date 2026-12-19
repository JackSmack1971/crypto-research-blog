#!/usr/bin/env python3
"""IMN roadmap quality gate (G1-G16). Standard library only.

    python3 tools/imn_quality_gate.py --mode report --out FILE
    python3 tools/imn_quality_gate.py --mode enforce --checks G1-G5,G10 --out FILE
    python3 tools/imn_quality_gate.py --write-baseline

report mode always exits 0. enforce mode exits 1 unless every selected check is PASS;
a check with nothing to inspect yet reports SKIP, which is not a pass.
G2 and G4 need --base-url (a server over dist/) and report SKIP without it.
"""

from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROADMAP = "docs/designs/imn-roadmap"
EVIDENCE = ROADMAP + "/evidence"

# Fixed by the gate; gate-thresholds.json holds only the ratcheting numbers.
BANNED = [  # (pattern, flags)
    ("ARTOfficial", re.I), ("VALUE LEDGER", re.I), ("Crypto Research ·", 0),
    ("to be resolved by the site publisher", re.I), ("Illustration unavailable", re.I),
    ("PROMPT ZERO", re.I), ("READY figure", 0), ("A–G dossier", re.I),
    ("analytic handoff", re.I), ("and handoff", re.I), ("research dossier", re.I),
    ("market dossier", re.I), (r"\blorem\b", re.I), (r"\bTODO\b", 0), (r"\[INSERT", 0),
    ("Jack Smack", 0),
]
DRAFT_MARKER = "DRAFT: owner review"
TEXT_SUFFIXES = {".html", ".xml", ".json", ".txt", ".css", ".js", ".svg"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "source", "track", "wbr"}
BLOCK = {"address", "article", "aside", "blockquote", "br", "caption", "dd", "details",
         "div", "dl", "dt", "figcaption", "figure", "footer", "h1", "h2", "h3", "h4",
         "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p", "pre", "section",
         "summary", "table", "tbody", "td", "tfoot", "th", "thead", "tr", "ul"}
GEOMETRY = ("d", "x", "y", "x1", "y1", "x2", "y2", "width", "height", "cx", "cy",
            "r", "rx", "ry", "points", "transform")
NUMBER = re.compile(r"[+\-−]?\$?\d[\d,]*(?:\.\d+)?\s?(?:%|bn\b|[KMBTx]\b)?")
HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})(?![0-9a-zA-Z_-])")
FUNC_COLOUR = re.compile(r"(?:rgba?|hsla?)\([^)]*\)", re.I)
TAKEAWAY_H2 = re.compile(r"^(key findings|key takeaways|bottom line)$", re.I)
VERBS = set("""is are was were be been has have had does do did rose fell rises falls grew grows
dropped drops climbed climbs held holds beat beats broke breaks lost lose loses gained gains left
leaves made makes took takes came comes went goes met meets led leads sat sits outran lagged lags
shrank shrinks hit hits kept keeps need needs show shows cannot can could would will may might
remain remains stay stays became become becomes exceed exceeds absorb absorbs""".split())


# ---------------------------------------------------------------- HTML tree
class Node:
    def __init__(self, tag: str, attrs: dict, parent=None):
        self.tag, self.attrs, self.parent = tag, attrs, parent
        self.children: list = []

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def find(self, *tags):
        return [n for n in self.walk() if n.tag in tags]

    def classes(self):
        return (self.attrs.get("class") or "").split()

    def has_class(self, name):
        return name in self.classes()

    def text(self, skip=("script", "style", "svg"), skip_classes=()):
        out: list[str] = []

        def rec(node):
            for child in node.children:
                if isinstance(child, str):
                    out.append(child)
                elif child.tag not in skip and not set(child.classes()) & set(skip_classes):
                    if child.tag in BLOCK:
                        out.append(" ")
                    rec(child)
                    if child.tag in BLOCK:
                        out.append(" ")

        rec(self)
        return " ".join("".join(out).split())


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {})
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        if tag in BLOCK and self.stack[-1].tag == "p":
            self.stack.pop()
        node = Node(tag, {k: v or "" for k, v in attrs}, self.stack[-1])
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        node = Node(tag, {k: v or "" for k, v in attrs}, self.stack[-1])
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def parse(html: str) -> Node:
    tree = Tree()
    tree.feed(html)
    tree.close()
    return tree.root


# ---------------------------------------------------------------- metrics
def body_of(root: Node) -> Node:
    found = root.find("body")
    return found[0] if found else root


def style_text(root: Node) -> str:
    return "\n".join("".join(c for c in n.children if isinstance(c, str)) for n in root.find("style"))


def colours(root: Node) -> set[str]:
    """Distinct colour literals in style blocks, style attributes and paint attributes."""
    blobs = [style_text(root)]
    for node in root.walk():
        for key in ("style", "fill", "stroke", "stop-color", "flood-color", "color"):
            if key in node.attrs:
                blobs.append(node.attrs[key])
    found: set[str] = set()
    for blob in blobs:
        blob = re.sub(r"url\([^)]*\)", "", blob)
        # In CSS only look at declaration values, never at #id selectors.
        values = re.findall(r":([^;{}]+)(?=[;}]|$)", blob) if (":" in blob) else [blob]
        for value in values:
            found.update(m.lower() for m in HEX.findall(value))
            found.update(re.sub(r"\s+", "", m.lower()) for m in FUNC_COLOUR.findall(value))
    return found


PAINT_CSS = re.compile(r"(?<![-\w])(?:fill|stroke|stop-color|flood-color)\s*:\s*([^;}]+)")


def svg_colours(root: Node) -> set[str]:
    """Colours in SVG markup (the roadmap review's counting method)."""
    found: set[str] = set()
    for svg in root.find("svg"):
        found |= colours(svg)
    return found


def chart_colours(root: Node) -> set[str]:
    """SVG colours plus page-CSS paint rules, so a class cannot hide a colour."""
    found = svg_colours(root)
    css = re.sub(r"/\*.*?\*/", "", style_text(root), flags=re.S)
    for value in PAINT_CSS.findall(css):
        found.update(m.lower() for m in HEX.findall(value))
        found.update(re.sub(r"\s+", "", m.lower()) for m in FUNC_COLOUR.findall(value))
    return found


def expand_hex(value: str) -> str:
    if value.startswith("#") and len(value) in (4, 5):
        return "#" + "".join(c * 2 for c in value[1:])
    return value


def body_font(root: Node) -> str:
    css = re.sub(r"/\*.*?\*/", "", style_text(root), flags=re.S)
    for selectors, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        if not any(s.strip() in ("body", "html", "html,body") for s in selectors.split(",")):
            continue
        family = re.search(r"(?:^|;)\s*font-family\s*:\s*([^;]+)", body)
        if not family:
            shorthand = re.sub(r"(?:clamp|calc|min|max)\([^()]*\)", "1px", body)
            family = re.search(r"(?:^|;)\s*font\s*:\s*[^;]*?\d[\w.%]*(?:\s*/\s*[\w.%]+)?\s+([^;]+)", shorthand)
        if family:
            value = re.sub(r"var\((--[\w-]+)[^)]*\)", r"var(\1)", family.group(1))
            return value.split(",")[0].strip().strip("\"'")
    return "(none declared)"


def font_declarations(root: Node) -> list[str]:
    blobs = [style_text(root)] + [n.attrs["style"] for n in root.walk() if "style" in n.attrs]
    blobs += [f"font-family:{n.attrs['font-family']}" for n in root.walk() if "font-family" in n.attrs]
    out = []
    for blob in blobs:
        out += [v.strip() for v in re.findall(r"(?<![-\w])font(?:-family)?\s*:\s*([^;}]+)", blob)]
    return out


def svg_fingerprints(root: Node) -> list[dict]:
    result = []
    for svg in root.find("svg"):
        data = []
        for node in svg.walk():
            for attr in GEOMETRY:
                if attr in node.attrs:
                    data.append([node.tag, attr, " ".join(node.attrs[attr].split())])
            if node.tag == "text":
                data += [["text", "number", n.strip()] for n in NUMBER.findall(node.text(skip=()))]
        blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        result.append({
            "sha256": hashlib.sha256(blob.encode("utf-8")).hexdigest(),
            "geometry": sum(1 for d in data if d[1] != "number"),
            "numbers": [d[2] for d in data if d[1] == "number"],
        })
    return result


def takeaway_block(body: Node) -> str:
    if any(n.has_class("cr-takeaways") for n in body.walk()):
        return "cr-takeaways"
    for h2 in [n for n in body.find("h2")][:2]:
        if TAKEAWAY_H2.match(h2.text()):
            return h2.text()
    return ""


def json_ld(root: Node) -> list[dict]:
    out = []
    for node in root.find("script"):
        if "ld+json" in node.attrs.get("type", ""):
            data = json.loads("".join(c for c in node.children if isinstance(c, str)))
            items = data if isinstance(data, list) else data.get("@graph", [data])
            out += [i for i in items if isinstance(i, dict)]
    return out


def article_metrics(source: str, built: str) -> dict:
    root, out = parse(source), parse(built)
    body = body_of(root)
    outside_svg = [n for n in body.walk() if n.tag == "p"]
    lengths = [len(p.text().split()) for p in outside_svg]
    chart_svgs = [s for s in body.find("svg") if s.attrs.get("aria-hidden") != "true"]
    figures = body.find("figure")
    loose = [s for s in chart_svgs + body.find("img") if not _inside(s, "figure")]
    bylines = [n.text() for n in body.walk()
               if n.tag in ("p", "div", "span") and re.match(r"By (?:Bret Tousignant|Jack\b)", n.text())]
    authors = [i.get("author", {}).get("name") for i in json_ld(out) if i.get("@type") == "BlogPosting"]
    footers = [n.text() for n in body.find("footer")]
    return {
        "words": len(body.text().split()),
        "paragraph_lengths": lengths,
        "paragraphs_90_plus": sum(1 for n in lengths if n >= 90),
        "h2": [n.text() for n in body.find("h2")],
        "figures": len(figures) + len(loose),
        "figure_elements": len(figures),
        "svg_count": len(body.find("svg")),
        "colours": sorted(chart_colours(root)),
        "svg_colours": sorted(svg_colours(root)),
        "body_font": body_font(root),
        "visible_byline": bylines[0] if bylines else "",
        "meta_author": next((n.attrs.get("content", "") for n in root.find("meta")
                             if n.attrs.get("name") == "author"), ""),
        "json_ld_author": authors[0] if authors else None,
        "footer": footers[-1] if footers else "",
        "takeaway_block": takeaway_block(body),
        "reading_time": bool(re.search(r"\b\d+\s*min(?:ute)?s? read\b", out.text(), re.I)),
    }


def _inside(node: Node, tag: str) -> bool:
    while node.parent is not None:
        node = node.parent
        if node.tag == tag:
            return True
    return False


# ---------------------------------------------------------------- context
class Gate:
    def __init__(self, root: Path, base_url: str | None):
        self.root, self.base_url = root, base_url
        self.dist = root / "dist"
        self.env = dict(os.environ, PYTHONUTF8="1")
        self.build_log = ""
        self.build_ok = self.build()
        self.catalog = json.loads(self.read("content/articles.json"))
        self.sources = {e["slug"]: self.read("content/" + e["source"]) for e in self.catalog}
        self.built = {s: (self.dist / s / "index.html").read_text(encoding="utf-8")
                      for s in self.sources if (self.dist / s / "index.html").is_file()}
        self._metrics: dict | None = None
        self._baseline_slugs: set[str] | None = None
        self.thresholds = self.load_json(ROADMAP + "/gate-thresholds.json", {})
        self.migrated = self.load_json(ROADMAP + "/migrated.json", {})
        self.baseline = self.load_json(EVIDENCE + "/baseline.json", None)

    def read(self, relative: str) -> str:
        return (self.root / relative).read_text(encoding="utf-8")

    def load_json(self, relative, default):
        path = self.root / relative
        return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default

    def run(self, *args):
        return subprocess.run(args, cwd=self.root, env=self.env, capture_output=True,
                              text=True, encoding="utf-8", errors="replace")

    def build(self) -> bool:
        proc = self.run(sys.executable, "build.py")
        self.build_log = proc.stderr
        return proc.returncode == 0

    def anchors(self) -> list[str]:
        """Commits a branch may not loosen: where it left main, and its own HEAD."""
        for main in ("origin/main", "main"):
            proc = self.run("git", "merge-base", "HEAD", main)
            if proc.returncode == 0:
                return [proc.stdout.strip(), "HEAD"]
        raise RuntimeError("no main branch to compare against")

    @property
    def baseline_slugs(self) -> set[str]:
        """Articles in the WP-0 catalog. These are locked; anything else is a later publication."""
        if self._baseline_slugs is None:
            old = self.git_show(self.baseline["head"], "content/articles.json") if self.baseline else None
            self._baseline_slugs = {e["slug"] for e in json.loads(old)} if old else set()
        return self._baseline_slugs

    @property
    def post_baseline(self) -> set[str]:
        """Catalog articles published after the baseline, so not covered by the migration locks."""
        return {e["slug"] for e in self.catalog} - self.baseline_slugs

    def git_show(self, ref: str, relative: str) -> str | None:
        proc = self.run("git", "show", f"{ref}:{relative}")
        return proc.stdout if proc.returncode == 0 else None

    @property
    def metrics(self) -> dict:
        if self._metrics is None:
            self._metrics = {s: article_metrics(self.sources[s], self.built[s]) for s in self.built}
        return self._metrics

    def pages(self):
        return sorted(self.dist.rglob("*.html"))


def result(problems, summary, checked=True):
    if problems:
        return "FAIL", f"{summary}; {len(problems)} problem(s)", problems
    return ("PASS" if checked else "SKIP"), summary, []


# ---------------------------------------------------------------- checks
def g1(gate):
    proc = gate.run(sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py")
    match = re.search(r"^Ran (\d+) tests?", proc.stderr, re.M)
    count = int(match.group(1)) if match else 0
    minimum = max(1, gate.thresholds.get("min_tests", 1))
    problems = []
    if not gate.build_ok:
        problems.append("build.py failed: " + gate.build_log.strip().splitlines()[-1])
    if proc.returncode != 0:
        problems.append(f"unittest exit {proc.returncode}")
    if count < minimum:
        problems.append(f"ran {count} tests, fewer than {minimum}")
    return result(problems, f"build ok={gate.build_ok}, unittest exit={proc.returncode}, ran {count}")


def g2(gate):
    sys.path.insert(0, str(gate.root))
    import build  # noqa: PLC0415 - must come from the checked root

    problems = []
    for page in gate.pages():
        try:
            build.check_page_links(page)
        except SystemExit as exc:
            problems.append(str(exc))
    crawled = 0
    if gate.base_url:
        urls = set()
        for page in gate.pages():
            rel = page.relative_to(gate.dist).as_posix().removesuffix("index.html")
            here = urljoin(gate.base_url, rel)
            urls.add(here)
            for node in parse(page.read_text(encoding="utf-8")).walk():
                for key in ("href", "src"):
                    value = node.attrs.get(key, "")
                    if value and not urlsplit(value).scheme and not value.startswith(("//", "#")):
                        urls.add(urljoin(here, value).split("#")[0])
        for url in sorted(urls):
            crawled += 1
            try:
                with urllib.request.urlopen(url, timeout=10) as response:
                    if response.status != 200:
                        problems.append(f"{url} -> {response.status}")
            except OSError as exc:
                problems.append(f"{url} -> {exc}")
    return result(problems, f"{len(gate.pages())} pages checked, {crawled} URLs crawled",
                  checked=bool(gate.base_url))


def g3(gate):
    problems, scanned = [], 0
    for base in (gate.root / "content", gate.dist):
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
                continue
            scanned += 1
            text = re.sub(r"data:image/[^\"')\s]+", "", path.read_text(encoding="utf-8"))
            name = path.relative_to(gate.root).as_posix()
            for pattern, flags in BANNED:
                hits = len(re.findall(pattern, text, flags))
                if hits:
                    problems.append(f"{name}: {pattern} x{hits}")
            draft_ok = gate.thresholds.get("allow_draft_about") and name.endswith(
                ("content/pages/about.html", "dist/about/index.html"))
            if DRAFT_MARKER in text and not draft_ok:
                problems.append(f"{name}: {DRAFT_MARKER}")
    return result(problems, f"{scanned} files scanned")


def g4(gate):
    listing = gate.root / EVIDENCE / "sitemap-baseline.txt"
    if not listing.is_file():
        return "SKIP", "no sitemap baseline", []
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}loc"
    current = {e.text for e in ET.parse(gate.dist / "sitemap.xml").iter(ns)}
    baseline = listing.read_text(encoding="utf-8").split()
    problems = [f"missing from sitemap: {u}" for u in baseline if u not in current]
    for url in baseline:
        rel = urlsplit(url).path.strip("/")
        if not (gate.dist / rel / "index.html").is_file():
            problems.append(f"no built page for {url}")
    for page in ("about", "methodology"):
        if not (gate.dist / page / "index.html").is_file():
            problems.append(f"/{page}/ is not built")
        elif gate.base_url:
            try:
                urllib.request.urlopen(urljoin(gate.base_url, page + "/"), timeout=10).close()
            except OSError as exc:
                problems.append(f"/{page}/ -> {exc}")
    return result(problems, f"{len(baseline)} baseline URLs, {len(current)} current",
                  checked=bool(gate.base_url))


def fixture_entries(name: str, data: dict) -> dict:
    if name == "content-signatures.json":
        return data
    flat = {"home": data.get("home")}
    for section in ("articles", "rss"):
        value = data.get(section, {})
        if isinstance(value, dict):
            for key, item in value.items():
                flat[f"{section}:{key}" if section == "rss" else key] = item
        else:
            for index, item in enumerate(value):
                key = item.get("slug") or item.get("link") or str(index)
                slug = key.rstrip("/").split("/")[-1]
                flat[f"rss:{slug}" if section == "rss" else slug] = item
    return flat


def g5(gate):
    if not gate.baseline:
        return "SKIP", "no baseline", []
    base = gate.baseline["head"]
    problems = []
    allow_file = gate.root / EVIDENCE / "allowed-slugs.txt"
    allowed = set()
    if allow_file.is_file():
        allowed = {line.split("#")[0].strip() for line in allow_file.read_text("utf-8").splitlines()}

    def same(path):
        old = gate.git_show(base, path)
        return old is not None and (gate.root / path).is_file() and old == gate.read(path)

    if not same("tests/fixtures/known-defects.json"):
        problems.append("tests/fixtures/known-defects.json changed")
    changed_keys = set()
    for name in ("content-signatures.json", "metadata.json"):
        old = gate.git_show(base, "tests/fixtures/" + name)
        before = fixture_entries(name, json.loads(old))
        after = fixture_entries(name, json.loads(gate.read("tests/fixtures/" + name)))
        for key in sorted(set(before) | set(after)):
            if before.get(key) != after.get(key):
                changed_keys.add(key)
                slug = key.removeprefix("rss:")
                # Post-baseline articles are not locked: their own records may be added or
                # refreshed. A baseline article's record still needs an allowed-slugs entry.
                if slug in gate.post_baseline:
                    continue
                if key not in allowed and slug not in allowed:
                    problems.append(f"{name}: unlisted change in '{key}'")

    anchors = gate.anchors()
    changed_tests = set()
    weaken = re.compile(r"@(?:unittest\.)?(?:skip\w*|expectedFailure)|\.skip\(|\btest\.(?:skip|fixme)\b|SkipTest")
    ratio = re.compile(r"maxDiffPixelRatio\s*:\s*([\d.]+)")
    names = re.compile(r"(?:def (test_\w+)|test\(\s*[`'\"]([^`'\"]+))")
    for ref in (base, *anchors):
        for path in gate.run("git", "ls-tree", "-r", "--name-only", ref, "tests").stdout.split():
            if path.startswith("tests/fixtures/") or not path.endswith((".py", ".ts")):
                continue
            old = gate.git_show(ref, path)
            if not (gate.root / path).is_file():
                problems.append(f"test file deleted: {path}")
                continue
            new = gate.read(path)
            if old == new:
                continue
            changed_tests.add(path)
            lost = set(names.findall(old)) - set(names.findall(new))
            if lost:
                problems.append(f"{path}: tests removed or renamed {sorted(''.join(n) for n in lost)}")
            if len(weaken.findall(new)) > len(weaken.findall(old)):
                problems.append(f"{path}: skip/expectedFailure added")
            if max(map(float, ratio.findall(new)), default=0) > max(map(float, ratio.findall(old)), default=0):
                problems.append(f"{path}: maxDiffPixelRatio raised")

    thresholds = ROADMAP + "/gate-thresholds.json"
    for ref in (base, *anchors):
        old = gate.git_show(ref, thresholds)
        if old:
            for key, value in json.loads(old).items():
                now = gate.thresholds.get(key)
                looser = ((key.startswith("min_") and (now is None or now < value)) or
                          (key.startswith("max_") and (now is None or now > value)) or
                          (key.startswith("allow_") and now and not value))
                if looser:
                    problems.append(f"threshold loosened since {ref[:7]}: {key} {value} -> {now}")

    allowlisted = 0
    for ref in anchors:
        for name in ("baseline.json", "sitemap-baseline.txt", "svg-data-fingerprint.json"):
            old = gate.git_show(ref, f"{EVIDENCE}/{name}")
            if old is None:
                continue
            path = gate.root / EVIDENCE / name
            if not path.is_file() or gate.read(f"{EVIDENCE}/{name}") != old:
                problems.append(f"locked baseline changed: {name}")
        old = gate.git_show(ref, ROADMAP + "/migrated.json")
        for group, slugs in json.loads(old or "{}").items():
            dropped = sorted(set(slugs) - set(gate.migrated.get(group, [])))
            if dropped:
                problems.append(f"migrated.json {group}: removed {dropped[:3]}")
        old = gate.git_show(ref, "assets/chart-palette.json")
        if old:
            current = gate.read("assets/chart-palette.json")
            added = {c.lower() for c in HEX.findall(current)} - {c.lower() for c in HEX.findall(old)}
            if added:
                problems.append(f"chart palette: colours added {sorted(added)}")
        old = gate.git_show(ref, EVIDENCE + "/text-allowlist.json")
        if old and ref != "HEAD":
            before = sum(map(len, json.loads(old).values()))
            after = gate.load_json(EVIDENCE + "/text-allowlist.json", {})
            allowlisted = sum(map(len, after.values())) - before
    return result(sorted(set(problems)), f"changed fixture keys={len(changed_keys)}, changed test files="
                  f"{sorted(changed_tests) or 'none'}, new G14 allowlist entries={allowlisted}")


def g6(gate):
    have = [s for s, m in gate.metrics.items() if m["takeaway_block"]]
    minimum = gate.thresholds.get("min_takeaways", 0)
    problems = []
    if len(have) < minimum:
        problems.append(f"{len(have)} articles with takeaways, ratchet is {minimum}")
    wanted = gate.migrated.get("takeaways", [])
    problems += [f"approved tier lacks takeaways: {s}" for s in wanted if s not in have]
    return result(problems, f"takeaways on {len(have)}/{len(gate.catalog)}, approved={len(wanted)}",
                  checked=bool(wanted))


def g7(gate):
    line = gate.thresholds.get("byline", "")
    name = line.removeprefix("By ").split(",")[0]
    bylines, times = 0, 0
    problems = [f"{s}: page not built" for s in gate.sources if s not in gate.built]
    for slug, html in gate.built.items():
        root = parse(html)
        shown = body_of(root).text().count(line) if line else 0
        bylines += shown == 1
        if shown != 1:
            problems.append(f"{slug}: byline shown {shown} times")
        posting = [i for i in json_ld(root) if i.get("@type") == "BlogPosting"]
        author = posting[0].get("author", {}) if posting else {}
        if (author.get("@type"), author.get("name")) != ("Person", name):
            problems.append(f"{slug}: JSON-LD author {author.get('name')!r}")
        metas = [n.attrs.get("content") for n in root.find("meta") if n.attrs.get("name") == "author"]
        if metas != [name]:
            problems.append(f"{slug}: meta author {metas}")
        timed = [n.text() for n in root.walk() if n.has_class("cr-reading-time")]
        if len(timed) == 1 and re.search(r"\d+ min read", timed[0]):
            times += 1
        else:
            problems.append(f"{slug}: reading time missing")
    total = len(gate.catalog)
    return result(problems, f"byline {bylines}/{total}, reading time {times}/{total}")


def g8(gate):
    problems = []
    stored = gate.load_json(EVIDENCE + "/svg-data-fingerprint.json", {})
    migrated = set(gate.migrated.get("charts", []))
    for page in gate.pages():
        root = parse(page.read_text(encoding="utf-8"))
        rel = page.relative_to(gate.dist).as_posix()
        h1 = len(root.find("h1"))
        if h1 != 1:
            problems.append(f"{rel}: {h1} h1 elements")
        ids = collections.Counter(n.attrs["id"] for n in root.walk() if n.attrs.get("id"))
        dup = [i for i, c in ids.items() if c > 1]
        if dup:
            problems.append(f"{rel}: duplicate ids {dup[:3]}")
        if any("alt" not in n.attrs for n in root.find("img")):
            problems.append(f"{rel}: img without alt")
        slug = rel.removesuffix("/index.html")
        legacy = collections.Counter() if slug in migrated else collections.Counter(
            f["sha256"] for f in stored.get(slug, []))
        for svg in root.find("svg"):
            if svg.attrs.get("role") != "img":
                continue
            digest = svg_fingerprints(_wrap(svg))[0]["sha256"]
            old = legacy[digest] > 0
            legacy[digest] -= 1
            if svg.find("title") or (old and svg.attrs.get("aria-label", "").strip()):
                continue
            need = "<title> or aria-label" if old else "<title> (new or migrated chart)"
            problems.append(f"{rel}: svg role=img without {need}")
        for node in root.walk():
            for key in ("href", "src"):
                value = node.attrs.get(key, "")
                if value.startswith("/") and not value.startswith("//"):
                    problems.append(f"{rel}: root-absolute {key}={value}")
    return result(problems, f"{len(gate.pages())} pages")


def _wrap(node: Node) -> Node:
    holder = Node("#root", {})
    holder.children.append(node)
    return holder


def chart_colour_union(gate) -> set[str]:
    union: set[str] = set()
    for metrics in gate.metrics.values():
        union.update(expand_hex(c) for c in metrics["colours"])
    return union


def g9(gate):
    union = chart_colour_union(gate)
    maximum = gate.thresholds.get("max_distinct_chart_colours")
    problems = []
    if maximum is not None and len(union) > maximum:
        problems.append(f"{len(union)} distinct colours, ratchet is {maximum}")
    charts = gate.migrated.get("charts", [])
    palette_data = gate.load_json("assets/chart-palette.json", None)
    if charts and palette_data is None:
        problems.append("charts listed as migrated but assets/chart-palette.json is missing")
    elif palette_data is not None:
        palette = {expand_hex(c.lower()) for c in HEX.findall(json.dumps(palette_data))}
        for slug in charts:
            root = parse(gate.sources[slug])
            stray = {expand_hex(c) for c in chart_colours(root)} - palette
            if stray:
                problems.append(f"{slug}: off-palette {sorted(stray)[:6]}")
            paints = PAINT_CSS.findall(style_text(root)) + [
                n.attrs[k] for svg in root.find("svg") for n in svg.walk()
                for k in ("fill", "stroke", "stop-color", "style") if k in n.attrs]
            foreign = sorted({v for p in paints for v in re.findall(r"var\(\s*(--(?!cr-)[\w-]+)", p)})
            if foreign:
                problems.append(f"{slug}: paint uses non-shared variables {foreign[:6]}")
    return result(problems, f"{len(union)} distinct colours, {len(charts)} migrated articles",
                  checked=bool(charts))


def outside_shared_fonts(declaration: str) -> bool:
    value = re.sub(r"(?:clamp|calc|min|max)\([^()]*\)", "1px", declaration)
    token = re.compile(r"var\(--cr-(?:serif|sans)\)|\binherit\b")
    return not all(token.search(family) for family in value.split(","))


def g10(gate):
    wanted = gate.migrated.get("styles", [])
    problems = []
    for slug in wanted:
        bad = [d for d in font_declarations(parse(gate.sources[slug])) if outside_shared_fonts(d)]
        if bad:
            problems.append(f"{slug}: {bad[:3]}")
    families = collections.Counter(m["body_font"] for m in gate.metrics.values())
    return result(problems, f"{len(wanted)} migrated; body fonts {dict(families.most_common())}",
                  checked=bool(wanted))


def g11(gate):
    # The ratchet locks the baseline articles. Articles published later are reported, not
    # failed: their text is preserved as supplied, so the gate cannot ask for it to change.
    counts = {s: m["paragraphs_90_plus"] for s, m in gate.metrics.items()
              if s not in gate.post_baseline}
    later = {s: m["paragraphs_90_plus"] for s, m in gate.metrics.items()
             if s in gate.post_baseline and m["paragraphs_90_plus"]}
    total = sum(counts.values())
    maximum = gate.thresholds.get("max_long_paragraphs")
    problems = []
    if maximum is not None and total > maximum:
        problems.append(f"{total} long paragraphs, ratchet is {maximum}")
    wanted = gate.migrated.get("paragraphs", [])
    problems += [f"{s}: {counts[s]} paragraphs >=90 words" for s in wanted if counts[s]]
    note = f"; advisory, post-baseline: {dict(sorted(later.items()))}" if later else ""
    return result(problems, f"{total} paragraphs >=90 words in {sum(1 for c in counts.values() if c)} "
                  f"articles; {len(wanted)} migrated{note}", checked=bool(wanted))


def g12(gate):
    stored = gate.load_json(EVIDENCE + "/svg-data-fingerprint.json", None)
    if stored is None:
        return "SKIP", "no fingerprint baseline", []
    problems, compared = [], 0
    for slug, before in stored.items():
        if slug not in gate.sources:
            problems.append(f"{slug}: article missing")
            continue
        current = collections.Counter(f["sha256"] for f in svg_fingerprints(parse(gate.sources[slug])))
        compared += len(before)
        lost = collections.Counter(f["sha256"] for f in before) - current
        if lost:
            problems.append(f"{slug}: {sum(lost.values())} SVG data fingerprint(s) changed")
    return result(problems, f"{compared} baseline SVGs compared")


def g13(gate):
    wanted = gate.migrated.get("charts", [])
    logged = {}
    log = gate.root / EVIDENCE / "chart-titles.csv"
    if log.is_file():
        with log.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                logged[(row.get("slug"), row.get("title"))] = row
    problems, charts = [], 0
    for slug in wanted:
        body = body_of(parse(gate.sources[slug]))
        for svg in body.find("svg"):
            if svg.attrs.get("aria-hidden") == "true":
                continue
            charts += 1
            figure = svg
            while figure and not figure.has_class("cr-figure"):
                figure = figure.parent
            if not figure:
                problems.append(f"{slug}: chart outside .cr-figure")
                continue
            title = next((n.text() for n in figure.walk() if n.has_class("cr-figure__title")), "")
            words = [w.strip(".,:;").lower() for w in title.split()]
            if len(words) < 4 or not any(w in VERBS or w.endswith("ed") for w in words):
                problems.append(f"{slug}: title is not a finding sentence: {title!r}")
            row = logged.get((slug, title))
            if not row or row.get("classification") != "takeaway" or not row.get("supporting_sentence"):
                problems.append(f"{slug}: title not logged with supporting sentence: {title!r}")
            if not any(n.has_class("cr-figure__source") and n.text() for n in figure.walk()):
                problems.append(f"{slug}: no source footer: {title!r}")
            if not any(d.find("table") for d in figure.find("details")):
                problems.append(f"{slug}: no table fallback: {title!r}")
    return result(problems, f"{charts} migrated charts", checked=bool(wanted))


def g14(gate):
    if not gate.baseline:
        return "SKIP", "no baseline", []
    base = gate.baseline["head"]
    allow = gate.load_json(EVIDENCE + "/text-allowlist.json", {})
    inserted = ("cr-takeaways", "cr-jumpnav")
    problems, edited, later = [], 0, 0
    for entry in gate.catalog:
        slug = entry["slug"]
        if slug in gate.post_baseline:
            later += 1  # published after the baseline: nothing to compare against
            continue
        old = gate.git_show(base, "content/" + entry["source"])
        if old is None:
            problems.append(f"{slug}: not in baseline")
            continue
        before = body_of(parse(old)).text()
        after = body_of(parse(gate.sources[slug])).text(skip_classes=inserted)
        if before == after:
            continue
        edited += 1
        for change in allow.get(slug, []):
            if change["before"] not in before:
                problems.append(f"{slug}: stale allowlist entry {change['before'][:50]!r}")
            before = " ".join(before.replace(change["before"], change["after"], 1).split())
        if before != after:
            left, right = before.split(), after.split()
            at = next((i for i, (a, b) in enumerate(zip(left, right)) if a != b),
                      min(len(left), len(right)))
            problems.append(f"{slug}: differs at word {at}: {' '.join(left[at:at + 8])!r} != "
                            f"{' '.join(right[at:at + 8])!r}")
    return result(problems, f"{len(gate.catalog) - later} compared, {edited} edited, "
                  f"{later} post-baseline skipped")


def g15(gate):
    required = ["about", "methodology", "glossary", "start-here"]
    problems = []
    origin = json.loads(gate.read("site.json"))["url"].rstrip("/") + "/"
    for page in gate.pages():
        here = "http://x/" + page.relative_to(gate.dist).as_posix()
        targets = set()
        for node in parse(page.read_text(encoding="utf-8")).find("a"):
            href = node.attrs.get("href", "")
            if href.startswith(origin):
                href = "http://x/" + href[len(origin):]
                targets.add(urlsplit(href).path.removesuffix("index.html").strip("/"))
            elif not urlsplit(href).scheme:
                targets.add(urlsplit(urljoin(here, href)).path.removesuffix("index.html").strip("/"))
        missing = [r for r in required if r not in targets]
        if missing:
            problems.append(f"{page.relative_to(gate.dist).as_posix()}: no link to {missing}")
    return result(problems, f"{len(gate.pages())} pages, required {required}")


def g16(gate):
    def snapshot():
        return {p.relative_to(gate.dist).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in gate.dist.rglob("*") if p.is_file()}

    problems = []
    if not gate.build():
        problems.append("first build failed")
    first = snapshot()
    # A timestamp with one-second resolution must get the chance to differ.
    import time
    time.sleep(1.1)
    if not gate.build():
        problems.append("second build failed")
    second = snapshot()
    problems += [f"differs between builds: {k}" for k in sorted(set(first) | set(second))
                 if first.get(k) != second.get(k)]
    check = gate.run("git", "diff", "--check", gate.anchors()[0])
    if check.returncode != 0:
        problems += ["git diff --check: " + line for line in check.stdout.splitlines()]
    return result(problems, f"{len(first)} files compared")


CHECKS = {f"G{i}": fn for i, fn in enumerate(
    (g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, g12, g13, g14, g15, g16), start=1)}


def select(spec: str) -> list[str]:
    if spec == "all":
        return list(CHECKS)
    chosen = []
    for part in spec.split(","):
        low, _, high = part.strip().upper().partition("-")
        start, end = int(low.lstrip("G")), int((high or low).lstrip("G"))
        chosen += [f"G{i}" for i in range(start, end + 1)]
    unknown = [c for c in chosen if c not in CHECKS]
    if unknown or not chosen:
        raise SystemExit(f"unknown checks: {unknown or spec}")
    return chosen


def write_baseline(gate: Gate) -> None:
    target = gate.root / EVIDENCE
    names = ("baseline.json", "sitemap-baseline.txt", "svg-data-fingerprint.json")
    existing = [n for n in names if (target / n).exists()]
    if existing:
        raise SystemExit(f"refusing to overwrite baseline files: {existing}")
    if not gate.build_ok:
        raise SystemExit("build failed; no baseline written")
    target.mkdir(parents=True, exist_ok=True)
    metrics = gate.metrics
    used = [c for m in metrics.values() for c in m["svg_colours"]]
    totals = {
        "articles": len(metrics),
        "with_figures": sum(1 for m in metrics.values() if m["figures"]),
        "without_figures": sorted(s for s, m in metrics.items() if not m["figures"]),
        "visible_bylines": sum(1 for m in metrics.values() if m["visible_byline"]),
        "takeaway_blocks": sorted(s for s, m in metrics.items() if m["takeaway_block"]),
        "reading_times": sum(1 for m in metrics.values() if m["reading_time"]),
        "long_paragraphs": sum(m["paragraphs_90_plus"] for m in metrics.values()),
        "long_paragraph_articles": sum(1 for m in metrics.values() if m["paragraphs_90_plus"]),
        "colours_hex6_only": len({c for c in used if re.fullmatch(r"#[0-9a-f]{6}", c)}),
        "colours_hex3_and_6_unexpanded": len({c for c in used if re.fullmatch(r"#[0-9a-f]{3}|#[0-9a-f]{6}", c)}),
        "colours_all_literals_hex_expanded": len({expand_hex(c) for c in used}),
        "colours_svg_plus_css_paint_expanded": len(chart_colour_union(gate)),
        "max_svg_colours_in_one_article": max(len(m["svg_colours"]) for m in metrics.values()),
        "body_fonts": dict(collections.Counter(m["body_font"] for m in metrics.values()).most_common()),
        "json_ld_authors": dict(collections.Counter(str(m["json_ld_author"]) for m in metrics.values())),
    }
    head = gate.run("git", "rev-parse", "HEAD").stdout.strip()
    (target / names[0]).write_text(json.dumps(
        {"head": head, "totals": totals, "articles": metrics}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}loc"
    urls = [e.text for e in ET.parse(gate.dist / "sitemap.xml").iter(ns)]
    (target / names[1]).write_text("\n".join(urls) + "\n", encoding="utf-8", newline="\n")
    prints = {s: svg_fingerprints(parse(h)) for s, h in gate.sources.items()}
    (target / names[2]).write_text(json.dumps(prints, ensure_ascii=False, indent=1) + "\n",
                                   encoding="utf-8", newline="\n")
    print(json.dumps(totals, ensure_ascii=False, indent=1))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--mode", choices=("report", "enforce"), default="report")
    parser.add_argument("--checks", default="all")
    parser.add_argument("--out")
    parser.add_argument("--base-url")
    parser.add_argument("--root", default=Path(__file__).resolve().parents[1], type=Path)
    parser.add_argument("--write-baseline", action="store_true")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    chosen = select(args.checks)
    base_url = args.base_url.rstrip("/") + "/" if args.base_url else None
    gate = Gate(args.root.resolve(), base_url)
    if args.write_baseline:
        write_baseline(gate)
        return 0
    head = gate.run("git", "rev-parse", "--short", "HEAD").stdout.strip()
    lines = [f"IMN quality gate | mode={args.mode} | checks={args.checks} | HEAD={head}"]
    statuses: collections.Counter = collections.Counter()
    for name in chosen:
        if not gate.build_ok and name != "G1":
            status, summary, problems = "FAIL", "build.py failed", []
        else:
            try:
                status, summary, problems = CHECKS[name](gate)
            except Exception as exc:  # noqa: BLE001 - a crashing check must not pass
                status, summary, problems = "FAIL", f"check raised {type(exc).__name__}: {exc}", []
        statuses[status] += 1
        lines.append(f"{name:<4}{status:<5}{summary}")
        lines += [f"      - {p}" for p in problems[:40]]
        if len(problems) > 40:
            lines.append(f"      ... {len(problems) - 40} more")
    lines.append(f"TOTAL PASS={statuses['PASS']} FAIL={statuses['FAIL']} SKIP={statuses['SKIP']}")
    text = "\n".join(lines) + "\n"
    print(text, end="")
    if args.out:
        out = Path(args.out)
        out = out if out.is_absolute() else gate.root / out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="\n")
    return 1 if args.mode == "enforce" and statuses["PASS"] != len(chosen) else 0


if __name__ == "__main__":
    raise SystemExit(main())
