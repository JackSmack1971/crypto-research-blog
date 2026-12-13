"""Shared pieces: palette, escaping, number text and the figure frame."""

from __future__ import annotations

import json
from html import escape
from pathlib import Path

_PALETTE = json.loads((Path(__file__).resolve().parents[2] / "assets" / "chart-palette.json")
                      .read_text(encoding="utf-8"))
ROLE = _PALETTE["roles"]
RAMP = _PALETTE["ramp"]
WIDTH, HEIGHT = 720, 400
LEFT, RIGHT, TOP, BOTTOM = 64, 120, 40, 48
MAX_TICKS, MAX_EVENTS = 6, 3


def num(value: float) -> str:
    """Coordinate text that is identical on every run."""
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return "0" if text == "-0" else text


def label(value: float) -> str:
    return f"{value:,.10g}"


def text(x: float, y: float, content: str, colour: str = "muted", anchor: str = "start") -> str:
    return (f'<text x="{num(x)}" y="{num(y)}" fill="{ROLE[colour]}" text-anchor="{anchor}" '
            f'font-size="13">{escape(content)}</text>')


def line(x1: float, y1: float, x2: float, y2: float, colour: str = "grid", dash: str = "") -> str:
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{num(x1)}" y1="{num(y1)}" x2="{num(x2)}" y2="{num(y2)}" '
            f'stroke="{ROLE[colour]}"{extra}/>')


def rect(x: float, y: float, width: float, height: float, fill: str) -> str:
    return (f'<rect x="{num(x)}" y="{num(y)}" width="{num(width)}" height="{num(height)}" '
            f'fill="{fill}"/>')


def tick_indexes(count: int) -> list[int]:
    if count <= MAX_TICKS:
        return list(range(count))
    return sorted({round(i * (count - 1) / (MAX_TICKS - 1)) for i in range(MAX_TICKS)})


def table(headers: list[str], rows: list[list[str]]) -> str:
    head = "".join(f'<th scope="col">{escape(h)}</th>' for h in headers)
    body = "".join(
        "<tr>" + f'<th scope="row">{escape(r[0])}</th>'
        + "".join(f"<td>{escape(c)}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return (f'<div class="cr-table"><table><thead><tr>{head}</tr></thead>'
            f"<tbody>{body}</tbody></table></div>")


def source_line(data: dict) -> str:
    """'Source: … · IMN analysis · data as of …'; the date appears only if supplied."""
    parts = [f"Source: {data['source']}", "IMN analysis"]
    if data.get("as_of"):
        parts.append(f"data as of {data['as_of']}")
    return " · ".join(parts)


def figure(data: dict, svg_body: str, headers: list[str], rows: list[list[str]],
           height: int = HEIGHT) -> str:
    for key in ("id", "title", "subtitle", "description", "source"):
        if not str(data.get(key, "")).strip():
            raise ValueError(f"chart data needs {key!r}")
    ident = escape(data["id"])
    return (
        f'<figure class="cr-figure" id="{ident}">\n'
        f'<p class="cr-figure__title">{escape(data["title"])}</p>\n'
        f'<p class="cr-figure__subtitle">{escape(data["subtitle"])}</p>\n'
        f'<svg viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="{ident}-t {ident}-d">'
        f'<title id="{ident}-t">{escape(data["title"])}</title>'
        f'<desc id="{ident}-d">{escape(data["description"])}</desc>{svg_body}</svg>\n'
        f'<figcaption class="cr-figure__source">{escape(source_line(data))}</figcaption>\n'
        f"<details><summary>Data table</summary>{table(headers, rows)}</details>\n"
        "</figure>\n")
