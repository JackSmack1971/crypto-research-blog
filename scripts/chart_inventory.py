#!/usr/bin/env python3
"""Classify every inline SVG in the built essays. Run `python3 build.py` first.

Writes docs/redesign/chart-inventory.json. A chart is "horizontal-bar" when it
has rows of <rect> bars of differing length, no <path>/<polyline> series, and
each row has text including a value. Everything else is "non-bar". Bar charts
that build.py cannot read without guessing are listed as "unconverted".
"""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OUTPUT = ROOT / "docs" / "redesign" / "chart-inventory.json"

VOID_TAGS = frozenset("area base br col embed hr img input link meta source track wbr".split())
SHAPES = ("rect", "path", "polyline", "circle", "line")
# Mirrors SCROLL_WRAPPER_CLASSES in build.py; article CSS can add more.
SCROLL_CLASSES = frozenset(
    "table-wrap table-scroll tablewrap scroll cr-table data-table-scroll data-scroll "
    "imn-table-scroll imn-table-wrap stage-table chart-scroll".split()
)
# A path made only of horizontal and vertical strokes is an axis or gridline, not a series.
AXIS_PATH = re.compile(r"^(?:\s*M\s*-?[\d.]+[ ,]+-?[\d.]+(?:\s*[HVhv]\s*-?[\d.]+)+)+\s*$")
COMPOUND = re.compile(r"^(\*|[a-zA-Z][\w-]*)?((?:[.#][\w-]+)*)$")


class Node:
    def __init__(self, tag: str, attrs: dict, parent: "Node | None"):
        self.tag, self.attrs, self.parent = tag, attrs, parent
        self.children: list[Node] = []
        self.text = ""
        self.classes = frozenset((attrs.get("class") or "").split())

    def walk(self):
        yield self
        for child in self.children:
            yield from child.walk()

    def ancestors(self):
        node = self.parent
        while node:
            yield node
            node = node.parent


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = self.current = Node("#root", {}, None)
        self.css: list[str] = []

    def handle_starttag(self, tag, attrs):
        node = Node(tag, dict(attrs), self.current)
        self.current.children.append(node)
        if tag not in VOID_TAGS:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.current.children.append(Node(tag, dict(attrs), self.current))

    def handle_endtag(self, tag):
        node = self.current
        while node.parent and node.tag != tag:
            node = node.parent
        if node.parent:
            self.current = node.parent

    def handle_data(self, data):
        if self.current.tag == "style":
            self.css.append(data)
        else:
            self.current.text += data


def screen_rules(css: str):
    """Yield (selectors, declarations) outside at-rules, in source order."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    depth, start, selector, at_depth = 0, 0, "", None
    for match in re.finditer(r"[{}]", css):
        chunk = css[start : match.start()]
        start = match.end()
        if match.group() == "{":
            depth += 1
            selector = chunk.split(";")[-1].strip()
            if at_depth is None and selector.startswith("@"):
                at_depth = depth
        else:
            if at_depth is None:
                # Commas inside :is()/:not() do not separate selectors.
                yield re.split(r",(?![^()]*\))", selector), chunk
            elif depth == at_depth:
                at_depth = None
            depth -= 1


def parse_selector(selector: str):
    """Return ([(combinator, tag, classes, ids)], specificity), or None if unsupported."""
    parts, combinator = [], " "
    for token in selector.replace(">", " > ").split():
        if token == ">":
            combinator = ">"
            continue
        match = COMPOUND.match(token)
        if not match:
            return None
        tag = match.group(1)
        names = match.group(2)
        parts.append((
            combinator,
            None if tag == "*" else tag,
            frozenset(re.findall(r"\.([\w-]+)", names)),
            frozenset(re.findall(r"#([\w-]+)", names)),
        ))
        combinator = " "
    if not parts:
        return None
    specificity = (
        sum(len(p[3]) for p in parts),
        sum(len(p[2]) for p in parts),
        sum(1 for p in parts if p[1]),
    )
    return parts, specificity


def matches(node: Node, parts) -> bool:
    combinator, tag, classes, ids = parts[-1]
    if (tag and node.tag != tag.lower()) or not classes <= node.classes:
        return False
    if ids and ids != {node.attrs.get("id")}:
        return False
    if len(parts) == 1:
        return True
    candidates = [node.parent] if combinator == ">" else node.ancestors()
    return any(c is not None and matches(c, parts[:-1]) for c in candidates)


def _root_blocks(css: str) -> str:
    return ";".join(
        body for selectors, body in screen_rules(css)
        if {selector.strip() for selector in selectors} & {":root", "html", "body", ".cr-article", "body.cr-article"}
    )


class Styles:
    def __init__(self, css: str):
        self.rules = []
        for order, (selectors, body) in enumerate(screen_rules(css)):
            declarations = {}
            for declaration in body.split(";"):
                name, colon, value = declaration.partition(":")
                if colon:
                    declarations[name.strip().lower()] = value.strip()
            for selector in selectors:
                parsed = parse_selector(selector.strip())
                if parsed:
                    self.rules.append((parsed[1], order, parsed[0], declarations))
        self.rules.sort(key=lambda rule: rule[:2])
        self.variables = dict(re.findall(r"(--[\w-]+)\s*:\s*([^;}]+)", ":root{" + _root_blocks(css) + "}"))

    def resolve(self, value: str) -> str:
        return re.sub(
            r"var\(\s*(--[\w-]+)\s*(?:,\s*([^()]*))?\)",
            lambda m: self.variables.get(m.group(1), m.group(2) or ""),
            value,
        )

    def declared(self, node: Node) -> dict:
        found: dict = {}
        for _, _, parts, declarations in self.rules:
            if matches(node, parts):
                found.update(declarations)
        inline = node.attrs.get("style") or ""
        for declaration in inline.split(";"):
            name, colon, value = declaration.partition(":")
            if colon:
                found[name.strip().lower()] = value.strip()
        return found


def to_size(value: str, inherited: float) -> float:
    match = re.match(r"^\s*([\d.]+)(px|em|rem|%)?", value or "")
    if not match:
        return inherited
    number, unit = float(match.group(1)), match.group(2)
    if unit == "em":
        return number * inherited
    if unit == "%":
        return number * inherited / 100
    if unit == "rem":
        return number * 16
    return number


def font_size(node: Node, styles: Styles) -> float:
    chain = [node, *node.ancestors()][::-1][1:]
    size = 16.0
    for item in chain:
        declared = styles.declared(item)
        value = declared.get("font-size")
        if value is None and "font" in declared:
            shorthand = re.search(r"(?:^|\s)([\d.]+(?:px|em|rem|%))", styles.resolve(declared["font"]))
            value = shorthand.group(1) if shorthand else None
        if value is None:
            value = item.attrs.get("font-size")
        if value is not None:
            size = to_size(styles.resolve(value).replace("!important", ""), size)
    return size


def number(value, full: float = 0.0) -> float:
    match = re.match(r"^\s*(-?[\d.]+)\s*(%?)", value or "")
    if not match:
        return 0.0
    result = float(match.group(1))
    return result * full / 100 if match.group(2) else result


def is_horizontal_bar(svg: Node, view_width: float) -> bool:
    nodes = list(svg.walk())
    if any(n.tag == "polyline" for n in nodes):
        return False
    if any(n.tag == "path" and not AXIS_PATH.match(n.attrs.get("d") or "") for n in nodes):
        return False

    rows: dict[tuple[float, float], list[tuple[float, float]]] = {}
    for rect in (n for n in nodes if n.tag == "rect"):
        x, y = number(rect.attrs.get("x"), view_width), number(rect.attrs.get("y"))
        width = number(rect.attrs.get("width"), view_width)
        height = number(rect.attrs.get("height"))
        if width <= 0 or not 0 < height <= 60:  # taller rects are boxes, columns or backgrounds
            continue
        if width == height and height <= 20:  # legend swatch
            continue
        rows.setdefault((y, height), []).append((x, width))
    if len(rows) < 2:
        return False
    if len({round(width, 2) for bars in rows.values() for _, width in bars}) < 2:
        return False
    # Horizontal bars share a left edge or a zero line; columns and floating ranges do not.
    edges = []
    for bars in rows.values():
        left, right = min(x for x, _ in bars), max(x + w for x, w in bars)
        fills = [(x, w) for x, w in bars if (x, x + w) != (left, right)] or bars  # drop the track
        edges.append({round(edge) for x, w in fills for edge in (x, x + w)})
    shared = max(sum(edge in row for row in edges) for edge in set().union(*edges))
    if shared < 0.75 * len(rows):
        return False

    texts: dict[tuple[float, float], list[str]] = {key: [] for key in rows}
    for text in (n for n in nodes if n.tag == "text"):
        content = "".join(part.text for part in text.walk()).strip()
        baseline = number(text.attrs.get("y"))
        key = min(rows, key=lambda row: max(row[0] - baseline, baseline - row[0] - row[1], 0))
        if content and max(key[0] - baseline, baseline - key[0] - key[1], 0) <= 24:
            texts[key].append(content)
    valued = sum(any(re.search(r"\d", item) for item in found) for found in texts.values())
    if valued < 0.75 * len(rows):
        return False

    # Grouped series sit close together and share one category label.
    groups: list[list[tuple[float, float]]] = []
    for key in sorted(rows):
        previous = groups[-1][-1] if groups else None
        if previous and key[0] - previous[0] - previous[1] <= 0.75 * key[1]:
            groups[-1].append(key)
        else:
            groups.append([key])
    labelled = 0
    for group in groups:
        found = [item for key in group for item in texts[key]]
        combined = any(re.search(r"[A-Za-z]{3}.*\s.*\d", item) for item in found)
        labelled += len(found) > len(group) or combined
    return labelled >= 0.75 * len(groups)


def scroll_wrapper(svg: Node, styles: Styles) -> bool:
    for node in svg.ancestors():
        if node.tag != "div":
            continue
        if node.classes & SCROLL_CLASSES:
            return True
        declared = styles.declared(node)
        overflow = declared.get("overflow-x") or declared.get("overflow") or ""
        if overflow.split(" ")[0] in ("auto", "scroll"):
            return True
    return False


# Spec 7.1 figure anatomy. Drawn charts only: flows, timelines, tables and
# illustrations are not charts.
CHART_CLASSES = frozenset(
    "bar bars barrow bar-row barline barplot bar-track hbar track rail stack "
    "range chart result-plot viz-row rv-grid imn-bars imn-track".split()
)
TITLE_CLASSES = frozenset("figtitle figure-title imn-fig-title chart-title".split())
SOURCE_RE = re.compile(r"^\s*Sources?\b|\bSources?:")


class LocatedTree(Tree):
    """A Tree whose nodes remember where their start tag sits in the document."""

    def __init__(self, html: str):
        super().__init__()
        self.line_starts = [0] + [m.end() for m in re.finditer("\n", html)]
        self.feed(html)

    def _locate(self, node: Node) -> None:
        line, column = self.getpos()
        node.start = self.line_starts[line - 1] + column
        node.opening = self.get_starttag_text()

    def handle_starttag(self, tag, attrs):
        parent = self.current
        super().handle_starttag(tag, attrs)
        self._locate(parent.children[-1])

    def handle_startendtag(self, tag, attrs):
        super().handle_startendtag(tag, attrs)
        self._locate(self.current.children[-1])

    def handle_data(self, data):
        super().handle_data(data)
        if self.current.tag != "style":
            # Keep reading order: text is also a child, so content() can interleave it.
            text = Node("#text", {}, self.current)
            text.data = data
            self.current.children.append(text)


def content(node: Node) -> str:
    return " ".join("".join(n.data for n in node.walk() if n.tag == "#text").split())


def _is_drawing(node: Node) -> bool:
    if node.tag == "svg":
        return any(n.tag == "text" for n in node.walk())
    return bool(node.classes & CHART_CLASSES)


def _within(node: Node, figure: Node, tags: tuple[str, ...]) -> bool:
    for ancestor in node.ancestors():
        if ancestor is figure:
            return False
        if ancestor.tag in tags:
            return True
    return False


def chart_figures(tree: Tree) -> list[dict]:
    """Every <figure> (or .cr-figure block) that holds a drawn chart, and its parts."""
    found = [
        node for node in tree.root.walk()
        if (node.tag == "figure" or "cr-figure" in node.classes)
        and any(_is_drawing(n) for n in node.walk() if n is not node)
    ]
    outer = {a for node in found for a in node.ancestors()}
    figures = []
    for figure in (node for node in found if node not in outer):
        nodes = [n for n in figure.walk() if n is not figure and n.tag != "#text"]
        titles = [n for n in nodes if "cr-figure__title" in n.classes]
        if not titles:
            # Promote an existing heading only when it is the one candidate above the chart.
            candidates = [
                n for n in nodes
                if (n.tag in ("h3", "h4") or n.classes & TITLE_CLASSES)
                and not _within(n, figure, ("details", "table", "svg"))
            ]
            drawing = next(n for n in nodes if _is_drawing(n))
            if len(candidates) == 1 and candidates[0].start < drawing.start:
                titles = candidates
        source = next((n for n in nodes if "cr-figure__source" in n.classes), None) or next((
            n for n in nodes
            if (n.tag == "figcaption" or n.tag == "p")
            and not _within(n, figure, ("details", "table", "svg"))
            and SOURCE_RE.search(content(n))
        ), None)
        tables = [
            n for n in nodes
            if n.tag == "table" and _within(n, figure, ("details",))
        ]
        figures.append({
            "node": figure,
            "title": titles[0] if titles else None,
            "source": source,
            "tables": tables,
            "visibleTable": any(n.tag == "table" and n not in tables for n in nodes),
        })
    return figures


def figure_report() -> list[dict]:
    catalog = json.loads((ROOT / "content" / "articles.json").read_text(encoding="utf-8"))
    report = []
    for slug in sorted(article["slug"] for article in catalog):
        tree = LocatedTree((DIST / slug / "index.html").read_text(encoding="utf-8"))
        for index, figure in enumerate(chart_figures(tree)):
            tables = figure["tables"]
            report.append({
                "id": f"{slug}#figure-{index}",
                "crFigure": "cr-figure" in figure["node"].classes,
                "title": figure["title"] is not None,
                "source": figure["source"] is not None,
                "dataTable": "present" if tables else "missing-data-table",
                "visibleTable": figure["visibleTable"],
                "caption": all(any(n.tag == "caption" for n in t.walk()) for t in tables) if tables else None,
                "thWithoutScope": sum(
                    n.tag == "th" and n.attrs.get("scope") not in ("col", "row", "colgroup", "rowgroup")
                    for table in tables for n in table.walk()
                ),
            })
    return report


def inventory() -> list[dict]:
    sys.path.insert(0, str(ROOT))
    import build  # build.py imports this module, so import it late

    catalog = json.loads((ROOT / "content" / "articles.json").read_text(encoding="utf-8"))
    shared_css = (ROOT / "assets" / "design-system.css").read_text(encoding="utf-8")
    charts = []
    for slug in sorted(article["slug"] for article in catalog):
        tree = Tree()
        tree.feed((DIST / slug / "index.html").read_text(encoding="utf-8"))
        styles = Styles("\n".join([shared_css, *tree.css]))
        for index, svg in enumerate(n for n in tree.root.walk() if n.tag == "svg"):
            view_box = (svg.attrs.get("viewbox") or "").replace(",", " ").split()
            view_width = float(view_box[2]) if len(view_box) == 4 else None
            tags = {n.tag for n in svg.walk()}
            sizes = [font_size(n, styles) for n in svg.walk() if n.tag in ("text", "tspan")]
            is_bar = is_horizontal_bar(svg, view_width or 0)
            chart = build.read_bar_chart(svg) if is_bar else None
            conversion = {}
            if is_bar:
                conversion["conversion"] = "unconverted" if isinstance(chart, str) else "stacked"
                if isinstance(chart, str):
                    conversion["unconvertedReason"] = chart
            charts.append({
                "slug": slug,
                "index": index,
                "viewBoxWidth": view_width,
                **{shape: shape in tags for shape in SHAPES},
                "minTextSize": round(min(sizes), 2) if sizes else None,
                "scrollWrapper": scroll_wrapper(svg, styles),
                "type": "horizontal-bar" if is_bar else "non-bar",
                **conversion,
            })
    return charts


def main() -> None:
    charts = inventory()
    bars = sum(chart["type"] == "horizontal-bar" for chart in charts)
    figures = figure_report()
    report = {
        "figureCounts": {
            "chartFigures": len(figures),
            "withDataTable": sum(f["dataTable"] == "present" for f in figures),
            "missingDataTable": sum(f["dataTable"] == "missing-data-table" for f in figures),
            "missingTitle": sum(not f["title"] for f in figures),
            "missingSource": sum(not f["source"] for f in figures),
            "missingCaption": sum(f["caption"] is False for f in figures),
            "thWithoutScope": sum(f["thWithoutScope"] for f in figures),
        },
        "missingDataTable": [f["id"] for f in figures if f["dataTable"] == "missing-data-table"],
        "figures": figures,
        "svgCount": len(charts),
        "horizontalBarCount": bars,
        "nonBarCount": len(charts) - bars,
        "unconverted": [
            f'{chart["slug"]}#{chart["index"]}' for chart in charts
            if chart.get("conversion") == "unconverted"
        ],
        "charts": charts,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(charts)} SVGs: {bars} horizontal-bar, {len(charts) - bars} non-bar -> {OUTPUT}")
    print(report["figureCounts"])


if __name__ == "__main__":
    main()
