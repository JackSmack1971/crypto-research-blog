#!/usr/bin/env python3
"""Static design lint for the built site: IMN-001, IMN-002 and IMN-009.

Standard library only. Run after `python3 build.py`:

    python3 tools/imn_design_lint.py [dist-dir]

Prints one `RULE  LEVEL  page  detail` line per finding and exits 1 on any ERROR.
IMN-001 style-block overrides are printed as CANDIDATE: only a browser can tell
whether a declaration wins the cascade, so they do not affect the exit code.
"""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from image_validation import inspect_image  # noqa: E402

PHOTO_ALLOWLIST = ROOT / "docs" / "redesign" / "photo-allowlist.json"
MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
RATIO_MIN, RATIO_MAX = 1.86, 1.94
PHOTO_COLOURS = 4000
SAMPLE_WIDTH, SAMPLE_HEIGHT = 120, 63

STYLE_ATTR_TAGS = {"body", "p", "a", "h1", "h2", "h3", "table"}
OVERRIDE_TAGS = {"body", "a", "h1", "h2", "h3"}
# Shorthands and longhands that declare color, background, font-family or font-weight.
OVERRIDE_PROPERTIES = {"color", "background", "background-color", "font", "font-family", "font-weight"}


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.is_article = False
        self.has_design_system = False
        self.styles: list[str] = []
        self.inline: list[tuple[int, str, str, set[str]]] = []
        self.images: list[tuple[int, dict]] = []
        self._in_style = False

    def handle_starttag(self, tag, attrs):
        values = {name: value or "" for name, value in attrs}
        classes = set(values.get("class", "").split())
        line = self.getpos()[0]
        if tag == "body" and "cr-article" in classes:
            self.is_article = True
        if tag == "link" and "stylesheet" in values.get("rel", "").lower().split():
            path = values.get("href", "").split("?")[0].split("#")[0]
            if path.rsplit("/", 1)[-1] == "design-system.css":
                self.has_design_system = True
        if tag == "style":
            self._in_style = True
            self.styles.append("")
        if "style" in values and tag in STYLE_ATTR_TAGS:
            self.inline.append((line, tag, values["style"], classes))
        if tag == "img":
            self.images.append((line, values))

    def handle_endtag(self, tag):
        if tag == "style":
            self._in_style = False

    def handle_data(self, data):
        if self._in_style:
            self.styles[-1] += data


# --- CSS ---------------------------------------------------------------------

CSS_TOKEN = re.compile(r"""/\*.*?\*/|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|[{};]""", re.S)


def css_rules(css: str):
    """Yield (selector, declarations) for every style rule, including nested at-rules."""
    stack: list[list] = []  # [prelude, declarations]
    buffer, position = "", 0
    for match in CSS_TOKEN.finditer(css):
        buffer += css[position:match.start()]
        position = match.end()
        token = match.group()
        if token.startswith("/*"):
            buffer += " "
        elif token[0] in "\"'":
            buffer += token
        elif token == "{":
            stack.append([buffer.strip(), []])
            buffer = ""
        else:
            if stack and buffer.strip():
                stack[-1][1].append(buffer.strip())
            buffer = ""
            if token == "}" and stack:
                prelude, declarations = stack.pop()
                inside_keyframes = any("keyframes" in frame[0].lower() for frame in stack)
                if not prelude.startswith("@") and not inside_keyframes:
                    yield prelude, declarations


def split_top_level(text: str, separators: str) -> list[str]:
    """Split on any separator character that is outside (), [] and quotes."""
    parts, depth, quote, current = [], 0, "", ""
    for char in text:
        if quote:
            quote = "" if char == quote else quote
        elif char in "\"'":
            quote = char
        elif char in "([":
            depth += 1
        elif char in ")]":
            depth -= 1
        elif depth == 0 and char in separators:
            parts.append(current)
            current = ""
            continue
        current += char
    parts.append(current)
    return [part.strip() for part in parts if part.strip()]


def subject_tags(selector: str) -> set[str]:
    """Element types the selector can style (the rightmost compound, :is/:where expanded)."""
    compounds = split_top_level(selector, " \t\r\n\f>+~")
    if not compounds:
        return set()
    compound = compounds[-1]
    if "::" in compound:  # a pseudo-element is not the element itself
        return set()
    named = re.match(r"[a-zA-Z][a-zA-Z0-9-]*", compound)
    if named:
        return {named.group().lower()}
    group = re.match(r"\*?:(?:is|where)\((.*)\)", compound, re.S)
    if not group:
        return set()
    return set().union(*(subject_tags(item) for item in split_top_level(group.group(1), ",")))


def style_candidates(css: str):
    """Yield (selector, properties) for rules that restyle body, a, h1, h2 or h3."""
    for prelude, declarations in css_rules(css):
        properties = sorted(
            {d.split(":", 1)[0].strip().lower() for d in declarations if ":" in d} & OVERRIDE_PROPERTIES
        )
        if not properties:
            continue
        for selector in split_top_level(prelude, ","):
            if subject_tags(selector) & OVERRIDE_TAGS:
                yield " ".join(selector.split()), properties


def allowed_inline_style(style: str, classes: set[str]) -> bool:
    names = [part.split(":", 1)[0].strip() for part in split_top_level(style, ";")]
    return "cr-bar-fill" in classes and bool(names) and all(name == "--bar-pct" for name in names)


# --- JPEG --------------------------------------------------------------------

class BitReader:
    def __init__(self, data: bytes) -> None:
        self.data, self.position, self.bits, self.count = data, 0, 0, 0

    def read(self, size: int) -> int:
        while self.count < size:
            if self.position >= len(self.data):
                raise ValueError("truncated JPEG scan")
            self.bits = (self.bits << 8) | self.data[self.position]
            self.position += 1
            self.count += 8
        self.count -= size
        value = self.bits >> self.count
        self.bits &= (1 << self.count) - 1
        return value

    def symbol(self, table: dict) -> int:
        code = 0
        for length in range(1, 17):
            code = (code << 1) | self.read(1)
            if (length, code) in table:
                return table[length, code]
        raise ValueError("bad JPEG Huffman code")


def huffman_table(counts: bytes, symbols: bytes) -> dict:
    table, code, index = {}, 0, 0
    for length, count in enumerate(counts, 1):
        for _ in range(count):
            table[length, code] = symbols[index]
            code += 1
            index += 1
        code <<= 1
    return table


def jpeg_dc_planes(raw: bytes):
    """Decode only the DC coefficients: one mean value per 8x8 block of each component."""
    quant, tables, components = {}, {}, {}
    restart, position, size, progressive = 0, 2, None, False
    while position + 4 <= len(raw):
        if raw[position] != 0xFF:
            raise ValueError("bad JPEG marker")
        marker = raw[position + 1]
        if marker == 0xFF:
            position += 1
            continue
        if marker == 0xD9:
            break
        length = int.from_bytes(raw[position + 2:position + 4], "big")
        segment = raw[position + 4:position + 2 + length]
        position += 2 + length
        if marker == 0xDB:
            while segment:
                width = 2 if segment[0] >> 4 else 1
                quant[segment[0] & 15] = int.from_bytes(segment[1:1 + width], "big")
                segment = segment[1 + 64 * width:]
        elif marker == 0xC4:
            while segment:
                total = sum(segment[1:17])
                tables[segment[0] >> 4, segment[0] & 15] = huffman_table(segment[1:17], segment[17:17 + total])
                segment = segment[17 + total:]
        elif marker == 0xDD:
            restart = int.from_bytes(segment[:2], "big")
        elif marker in (0xC0, 0xC1, 0xC2):
            progressive = marker == 0xC2
            size = int.from_bytes(segment[3:5], "big"), int.from_bytes(segment[1:3], "big")
            for index in range(segment[5]):
                ident, sampling, table = segment[6 + 3 * index:9 + 3 * index]
                components[ident] = {"h": sampling >> 4, "v": sampling & 15, "q": table}
            max_h = max(c["h"] for c in components.values())
            max_v = max(c["v"] for c in components.values())
            mcus = -(-size[0] // (8 * max_h)), -(-size[1] // (8 * max_v))
            for c in components.values():
                # Blocks in a non-interleaved scan, then blocks including MCU padding.
                c["own"] = (-(-size[0] * c["h"] // (8 * max_h)), -(-size[1] * c["v"] // (8 * max_v)))
                c["stride"] = mcus[0] * c["h"]
                c["dc"] = [0] * (c["stride"] * mcus[1] * c["v"])
        elif marker == 0xDA:
            end = position
            while True:
                end = raw.find(b"\xff", end)
                if end < 0 or end + 1 >= len(raw):
                    end = len(raw)
                    break
                if raw[end + 1] != 0 and not 0xD0 <= raw[end + 1] <= 0xD7:
                    break
                end += 2
            data, position = raw[position:end], end
            count = segment[0]
            scan = [(components[segment[1 + 2 * i]], segment[2 + 2 * i]) for i in range(count)]
            spectral_start, approximation = segment[1 + 2 * count], segment[3 + 2 * count]
            if spectral_start:
                continue  # progressive AC scan: no DC information
            decode_scan(data, scan, tables, restart, mcus, progressive, approximation >> 4, approximation & 15)
    if not size:
        raise ValueError("unsupported JPEG encoding")
    for c in components.values():
        step = quant[c["q"]]
        c["mean"] = [min(255, max(0, value * step / 8 + 128)) for value in c["dc"]]
    return size, list(components.values())


def decode_scan(data, scan, tables, restart, mcus, progressive, high, low):
    intervals = re.split(rb"\xff[\xd0-\xd7]", data) if restart else [data]
    interleaved = len(scan) > 1
    if interleaved:
        columns, rows = mcus
    else:
        columns, rows = scan[0][0]["own"]
    reader, previous = None, []
    for unit in range(columns * rows):
        if unit == 0 or (restart and unit % restart == 0):
            reader = BitReader(intervals[unit // restart if restart else 0].replace(b"\xff\x00", b"\xff"))
            previous = [0] * len(scan)
        x, y = unit % columns, unit // columns
        for index, (component, selector) in enumerate(scan):
            h, v = (component["h"], component["v"]) if interleaved else (1, 1)
            for block in range(h * v):
                offset = (y * v + block // h) * component["stride"] + x * h + block % h
                if high:  # DC refinement: one more bit per block
                    component["dc"][offset] |= reader.read(1) << low
                    continue
                category = reader.symbol(tables[0, selector >> 4])
                difference = reader.read(category)
                if category and difference < 1 << (category - 1):
                    difference -= (1 << category) - 1
                previous[index] += difference
                component["dc"][offset] = previous[index] << low
                if progressive:
                    continue
                coefficient = 1
                while coefficient < 64:  # skip the AC coefficients of a sequential scan
                    run_size = reader.symbol(tables[1, selector & 15])
                    if run_size == 0:
                        break
                    reader.read(run_size & 15)
                    coefficient += (run_size >> 4) + 1


def unique_colours(raw: bytes) -> int:
    """Count unique RGB colours in a 120x63 box downsample of a JPEG."""
    (width, height), components = jpeg_dc_planes(raw)
    wide, tall = -(-width // 8), -(-height // 8)
    max_h = max(c["h"] for c in components)
    max_v = max(c["v"] for c in components)

    def pixel(x, y):
        values = [c["mean"][(y * c["v"] // max_v) * c["stride"] + x * c["h"] // max_h] for c in components]
        if len(values) == 1:
            return values[0], values[0], values[0]
        luma, cb, cr = values[0], values[1] - 128, values[2] - 128
        return luma + 1.402 * cr, luma - 0.344136 * cb - 0.714136 * cr, luma + 1.772 * cb

    def span(index, source, target):
        start = index * source // target
        return range(start, max(start + 1, (index + 1) * source // target))

    colours = set()
    for row in range(SAMPLE_HEIGHT):
        for column in range(SAMPLE_WIDTH):
            samples = [pixel(x, y) for y in span(row, tall, SAMPLE_HEIGHT) for x in span(column, wide, SAMPLE_WIDTH)]
            colours.add(tuple(min(255, max(0, round(sum(channel) / len(samples)))) for channel in zip(*samples)))
    return len(colours)


# --- Rules -------------------------------------------------------------------

def lint_page(name: str, html: str) -> list[tuple[str, str, str, str]]:
    page = Page()
    page.feed(html)
    page.close()
    findings = []
    if page.is_article:
        if not page.has_design_system:
            findings.append(("IMN-001", "ERROR", name, "article page lacks design-system.css"))
        for css in page.styles:
            for selector, properties in style_candidates(css):
                detail = f"<style> {selector} declares {', '.join(properties)}"
                findings.append(("IMN-001", "CANDIDATE", name, detail))
    for line, tag, style, classes in page.inline:
        if not allowed_inline_style(style, classes):
            detail = f'line {line}: <{tag} style="{" ".join(style.split())}">'
            findings.append(("IMN-002", "ERROR", name, detail))
    for line, values in page.images:
        missing = [attr for attr in ("width", "height", "alt") if attr not in values]
        if missing:
            src = values.get("src", "")
            src = src[:60] + "..." if len(src) > 60 else src
            detail = f"line {line}: <img src=\"{src}\"> missing {', '.join(missing)}"
            findings.append(("IMN-009", "ERROR", name, detail))
    return findings


def lint_featured(name: str, path: Path, listed: set[str]) -> list[tuple[str, str, str, str]]:
    findings = []
    raw = path.read_bytes()
    mime = MIME.get(path.suffix.lower())
    if not mime:
        return [("IMN-009", "ERROR", name, "unsupported featured image type")]
    try:
        width, height = inspect_image(raw, mime)
    except ValueError as error:
        return [("IMN-009", "ERROR", name, f"cannot read image size: {error}")]
    if not RATIO_MIN <= width / height <= RATIO_MAX:
        detail = f"{width}x{height} ratio {width / height:.3f} outside {RATIO_MIN}-{RATIO_MAX}"
        findings.append(("IMN-009", "ERROR", name, detail))
    if path.name in listed or name in listed:
        findings.append(("IMN-009", "WARN", name, "listed in photo-allowlist.json"))
    elif mime == "image/jpeg":
        try:
            colours = unique_colours(raw)
        except (ValueError, KeyError, IndexError) as error:
            findings.append(("IMN-009", "WARN", name, f"photo check could not decode JPEG: {error}"))
        else:
            if colours > PHOTO_COLOURS:
                detail = f"looks photographic: {colours} unique colours in {SAMPLE_WIDTH}x{SAMPLE_HEIGHT}"
                findings.append(("IMN-009", "WARN", name, detail))
    return findings


def lint(dist: Path, allowlist: Path = PHOTO_ALLOWLIST) -> list[tuple[str, str, str, str]]:
    pages = sorted(dist.rglob("*.html"))
    if not pages:
        raise SystemExit(f"imn_design_lint: no HTML in {dist}; run python3 build.py first")
    listed = set(json.loads(allowlist.read_text(encoding="utf-8"))) if allowlist.is_file() else set()
    findings = []
    for path in pages:
        findings += lint_page(path.relative_to(dist).as_posix(), path.read_text(encoding="utf-8"))
    for path in sorted((dist / "assets" / "featured").glob("*")):
        findings += lint_featured(path.relative_to(dist).as_posix(), path, listed)
    return findings


def main(argv: list[str]) -> int:
    findings = lint(Path(argv[0]) if argv else ROOT / "dist")
    for finding in findings:
        line = "  ".join(finding)
        print(line.encode("ascii", "backslashreplace").decode("ascii"))
    levels = [finding[1] for finding in findings]
    summary = ", ".join(f"{levels.count(level)} {level}" for level in ("ERROR", "WARN", "CANDIDATE"))
    print(f"imn_design_lint: {summary}", file=sys.stderr)
    return 1 if "ERROR" in levels else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
