#!/usr/bin/env python3
"""Show that every gate check fails on a broken copy (WP6-17). Standard library only.

    python3 tools/imn_gate_negative.py [--out FILE] [--previous-gate OLD_SCRIPT]
                                       [--cases FIRST-LAST]

Clones this repository into a temporary directory, confirms the clean clone passes
all checks, then breaks it one way at a time and runs the one check that must fail.
Nothing in this repository is changed. With --previous-gate the same broken copy is
also run through an earlier gate script, to show what that version did.

A full run takes over half an hour. --cases runs it in slices: the slice starting at 1
also runs the clean-copy checks, and each later slice continues the same --out file, so
the finished file and its problem count cover every slice.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROADMAP = "docs/designs/imn-roadmap"
COPIED = ("tools/imn_quality_gate.py", ROADMAP + "/gate-thresholds.json")


class Copy:
    """The temporary clone, with an undo list for one mutation at a time."""

    def __init__(self, path: Path):
        self.path = path
        self.saved: dict[str, bytes | None] = {}
        self.committed = False

    def git(self, *args: str) -> None:
        subprocess.run(("git", "-c", "user.name=gate", "-c", "user.email=gate@invalid", *args),
                       cwd=self.path, check=True, capture_output=True)

    def read(self, name: str) -> str:
        return (self.path / name).read_bytes().decode("utf-8")

    def write(self, name: str, text: str | None) -> None:
        target = self.path / name
        self.saved.setdefault(name, target.read_bytes() if target.is_file() else None)
        if text is None:
            target.unlink()
        else:
            target.write_bytes(text.encode("utf-8"))

    def edit(self, name: str, pattern: str, replacement: str, count: int = 1) -> None:
        text, found = re.subn(pattern, replacement, self.read(name), count=count)
        if not found:
            raise SystemExit(f"mutation did not apply: {pattern!r} in {name}")
        self.write(name, text)

    def append(self, name: str, markup: str) -> None:
        """Add markup at the end of a page, inside </body> when the file has one."""
        text = self.read(name)
        at = text.rfind("</body>")
        self.write(name, text + markup if at < 0 else text[:at] + markup + text[at:])

    def after_build(self, code: str) -> None:
        """Damage dist/ after a normal build, for defects the build itself refuses."""
        lines = "".join(f"    {line}\n" for line in code.splitlines())
        self.write("build.py", self.read("build.py").rstrip() + "\n" + lines)

    def commit(self, message: str) -> None:
        self.git("add", "-A", "--", *self.saved)
        self.git("commit", "--no-verify", "-q", "-m", message)
        self.committed = True

    def restore(self) -> None:
        for name, data in self.saved.items():
            target = self.path / name
            if data is None:
                target.unlink(missing_ok=True)
            else:
                target.write_bytes(data)
        if self.committed:
            self.commit("restore")
        self.saved, self.committed = {}, False


def tamper(page: str, pattern: str, replacement: str, count: int = 1) -> str:
    return ("import re\n"
            f"page = DIST / {page!r}\n"
            f"page.write_text(re.sub({pattern!r}, {replacement!r}, page.read_text('utf-8'), "
            f"count={count}), 'utf-8')")


def cases(copy: Copy) -> list[tuple[str, str, str, object]]:
    """(check, what is broken, text the failure must contain, mutation)."""
    catalog = {e["slug"]: "content/" + e["source"]
               for e in json.loads(copy.read("content/articles.json"))}
    migrated = json.loads(copy.read(ROADMAP + "/migrated.json"))
    slug = migrated["charts"][0]
    source = catalog[slug]
    boxed = migrated["takeaways"][0]
    long_paragraph = "<p>" + "word " * 100 + "</p>"

    def add_json(name: str, change):
        def apply():
            data = json.loads(copy.read(name))
            change(data)
            copy.write(name, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        return apply

    def committed_whitespace():
        copy.append(source, "<!-- x -->   \n")
        copy.commit("trailing whitespace")

    no_glossary = (
        "import re, shutil\n"
        "shutil.rmtree(DIST / 'glossary')\n"
        "for page in DIST.rglob('*.html'):\n"
        "    text = page.read_text('utf-8')\n"
        "    page.write_text(re.sub(r'href=\"[^\"]*glossary/[^\"]*\"', 'href=\"#\"', text), 'utf-8')")

    return [
        ("G1", "a failing unit test", "unittest exit", lambda: copy.write(
            "tests/test_zz_broken.py", "import unittest\n\n\nclass Broken(unittest.TestCase):\n"
            "    def test_broken(self):\n        self.fail('deliberate')\n")),
        ("G1", "a test file removed, so fewer tests run", "fewer than",
         lambda: copy.write("tests/test_navigation.py", None)),
        ("G2", "a link to a page that does not exist", "no-such-page", lambda: copy.after_build(
            tamper("about/index.html", "</body>", '<a href="../no-such-page/">x</a></body>'))),
        ("G3", "placeholder text in a source page", "lorem",
         lambda: copy.append("content/pages/about.html", "<p>lorem ipsum</p>")),
        ("G4", "a published article no longer built", "no built page", lambda: copy.after_build(
            f"import shutil\nshutil.rmtree(DIST / {slug!r})")),
        ("G5", "an entry added to known-defects.json", "known-defects.json changed", add_json(
            "tests/fixtures/known-defects.json",
            lambda d: d["horizontalOverflow"].append({"route": "/", "width": 320, "overflow": 9}))),
        ("G5", "a skip added to a test", "skip/expectedFailure added", lambda: copy.edit(
            "tests/test_dates.py", r"(\n)(\s+)(def test_)", r"\1\2@unittest.skip('x')\1\2\3")),
        ("G5", "a test file added after WP-0 deleted", "test file deleted",
         lambda: copy.write("tests/test_navigation.py", None)),
        ("G5", "a threshold loosened", "threshold loosened", add_json(
            ROADMAP + "/gate-thresholds.json", lambda d: d.update(max_long_paragraphs=5))),
        ("G5", "an article dropped from migrated.json", "migrated.json charts: removed", add_json(
            ROADMAP + "/migrated.json", lambda d: d["charts"].pop(0))),
        ("G5", "a colour added to the chart palette", "colours added", add_json(
            "assets/chart-palette.json", lambda d: d.update(extra="#ff0000"))),
        ("G5", "the SVG fingerprint baseline rewritten", "locked baseline changed", add_json(
            ROADMAP + "/evidence/svg-data-fingerprint.json", lambda d: d.pop(slug))),
        ("G6", "a takeaway box removed", "approved tier lacks takeaways",
         lambda: copy.edit(
            catalog[boxed], r'(?s)<aside class="cr-takeaways".*?</aside>', "")),
        ("G7", "a byline printed twice", "byline shown 2 times", lambda: copy.after_build(tamper(
            f"{slug}/index.html", "</body>",
            "<p>By Bret Tousignant, Lead Quant Researcher</p></body>"))),
        ("G7", "an article missing from the build", "page not built", lambda: copy.after_build(
            f"import shutil\nshutil.rmtree(DIST / {slug!r})")),
        ("G8", "a second h1 on a page", "h1 elements", lambda: copy.after_build(
            tamper("about/index.html", "</body>", "<h1>x</h1></body>"))),
        ("G9", "an off-palette chart colour", "off-palette", lambda: copy.edit(
            source, r"(<svg\b[^>]*>)", r'\1<rect width="0" height="0" fill="#ff0000"/>')),
        ("G10", "a page-local font", "Arial", lambda: copy.append(
            source, '<span style="font-family:Arial"></span>')),
        ("G10", "a foreign fallback after a shared font", "Arial", lambda: copy.append(
            source, '<span style="font-family:var(--cr-serif), Arial"></span>')),
        ("G11", "a 100-word paragraph", "paragraphs >=90 words",
         lambda: copy.append(source, long_paragraph)),
        ("G12", "one bar resized in a chart", "fingerprint(s) changed", lambda: copy.edit(
            source, r'(<rect\b[^>]*?\swidth=")(\d)', r"\g<1>9\2")),
        ("G13", "a chart source footer removed", "no source footer",
         lambda: copy.edit(source, "cr-figure__source", "cr-removed", count=0)),
        ("G14", "a word added to article prose", "differs at word",
         lambda: copy.edit(source, r"(<p\b[^>]*>)", r"\1Not ")),
        ("G15", "a page with its glossary links removed", "no link to", lambda: copy.after_build(
            tamper("about/index.html", r'href="[^"]*glossary/[^"]*"', 'href="#"', count=0))),
        ("G15", "the glossary page and every link to it removed", "no link to",
         lambda: copy.after_build(no_glossary)),
        ("G16", "a build that differs each run", "differs between builds", lambda: copy.after_build(
            "import time\n(DIST / 'stamp.txt').write_text(str(time.time_ns()), 'utf-8')")),
        ("G16", "trailing whitespace already committed", "git diff --check", committed_whitespace),
    ]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def run_gate(script: Path, copy: Copy, checks: str, url: str | None) -> tuple[int, str]:
    command = [sys.executable, str(script), "--root", str(copy.path), "--mode", "enforce",
               "--checks", checks] + (["--base-url", url] if url else [])
    proc = subprocess.run(command, capture_output=True, text=True, encoding="utf-8",
                          errors="replace")
    return proc.returncode, proc.stdout


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out")
    parser.add_argument("--previous-gate", type=Path)
    parser.add_argument("--cases", help="FIRST-LAST, counted from 1")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    lines: list[str] = []
    first, last = map(int, args.cases.split("-")) if args.cases else (1, None)
    bad = 0
    if first > 1:
        if not args.out:
            raise SystemExit("--cases starting after 1 needs the --out file of the earlier slices")
        lines = Path(args.out).read_text("utf-8").splitlines()
        done = sum(bool(re.match(r"== G\d+: ", line)) for line in lines)
        if done != first - 1:
            raise SystemExit(f"{args.out} holds {done} cases, so the next slice starts at {done + 1}")
        bad = int(lines.pop().removeprefix("DEMONSTRATIONS WITH A PROBLEM: "))

    def say(line: str) -> None:
        line = "\n".join(part[:240].rstrip() for part in line.split("\n"))
        print(line, flush=True)
        lines.append(line)

    with tempfile.TemporaryDirectory(prefix="imn-broken-", ignore_cleanup_errors=True) as temp:
        clone = Path(temp) / "copy"
        subprocess.run(("git", "clone", "-q", str(ROOT), str(clone)), check=True,
                       capture_output=True)
        copy = Copy(clone)
        for name in COPIED:
            shutil.copyfile(ROOT / name, clone / name)
        copy.git("add", "--", *COPIED)
        copy.git("commit", "--no-verify", "--allow-empty", "-q", "-m", "gate under test")
        gate = clone / COPIED[0]
        handler = functools.partial(Quiet, directory=str(clone / "dist"))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_address[1]}/"
        try:
            if first == 1:
                code, output = run_gate(gate, copy, "all", url)
                say("== clean copy (must pass) ==")
                say(output.rstrip())
                bad += code != 0
            for check in ("G2", "G4") if first == 1 else ():
                code, output = run_gate(gate, copy, check, None)
                ok = code == 1 and f"{check:<4}SKIP" in output
                bad += not ok
                say(f"== {check} without --base-url (must not pass): {'OK' if ok else 'PROBLEM'} ==")
                say(output.rstrip())
            for check, what, expected, mutate in cases(copy)[first - 1:last]:
                mutate()
                code, output = run_gate(gate, copy, check, url)
                ok = code == 1 and f"{check:<4}FAIL" in output and expected in output
                bad += not ok
                say(f"== {check}: {what}: {'FAILS AS IT SHOULD' if ok else 'PROBLEM'} ==")
                say("\n".join(output.rstrip().splitlines()[1:7]))
                if args.previous_gate:
                    old = clone / "tools" / "previous_gate.py"
                    shutil.copyfile(args.previous_gate, old)
                    old_output = run_gate(old, copy, check, url)[1]
                    old.unlink()
                    verdict = next((l for l in old_output.splitlines() if l.startswith(f"{check:<4}")), "?")
                    say(f"   previous gate on the same copy: {verdict}")
                copy.restore()
        finally:
            server.shutdown()
            server.server_close()
    say(f"DEMONSTRATIONS WITH A PROBLEM: {bad}")
    if args.out:
        Path(args.out).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
