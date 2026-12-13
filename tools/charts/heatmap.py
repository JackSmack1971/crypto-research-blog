"""Status heatmap on the 5-step ramp. Every cell carries its word, so colour is never alone."""

from __future__ import annotations

from . import svg

WORDS = ("weak", "soft", "mixed", "firm", "strong")


def render(data: dict) -> str:
    """data: columns [str], rows [{label, levels [1-5]}]."""
    columns, rows = data["columns"], data["rows"]
    if not rows or any(len(r["levels"]) != len(columns) for r in rows):
        raise ValueError("each row needs one level per column")
    left, row_h = 180, 44
    cell = (svg.WIDTH - left - 8) / len(columns)
    out = []
    for j, column in enumerate(columns):
        out.append(svg.text(left + cell * (j + 0.5), 24, column, "ink", "middle"))
    for i, row in enumerate(rows):
        y = 36 + row_h * i
        out.append(svg.text(left - 10, y + 26, row["label"], "ink", "end"))
        for j, level in enumerate(row["levels"]):
            if level not in (1, 2, 3, 4, 5):
                raise ValueError("levels are 1-5")
            x = left + cell * j
            out.append(f'<rect x="{svg.num(x + 2)}" y="{svg.num(y + 2)}" width="{svg.num(cell - 4)}" '
                       f'height="{row_h - 4}" fill="{svg.RAMP[level - 1]}" '
                       f'stroke="{svg.ROLE["muted"]}"/>')
            out.append(svg.text(x + cell / 2, y + 27, WORDS[level - 1],
                                "paper" if level > 3 else "ink", "middle"))
    body_rows = [[r["label"], *(WORDS[n - 1] for n in r["levels"])] for r in rows]
    return svg.figure(data, "".join(out), ["Indicator", *columns], body_rows,
                      height=44 + row_h * len(rows))
