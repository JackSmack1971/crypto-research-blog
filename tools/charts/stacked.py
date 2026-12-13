"""Supply waterfall / stacked bar with each part's share of the total."""

from __future__ import annotations

from . import svg

ORDER = ("ink", "accent", "secondary", "muted", "negative")


def render(data: dict) -> str:
    """data: parts [{label, value}], unit. Shares are computed from the supplied parts."""
    parts = data["parts"]
    if not parts or len(parts) > len(ORDER) or any(p["value"] < 0 for p in parts):
        raise ValueError(f"need 1-{len(ORDER)} non-negative parts")
    total = sum(p["value"] for p in parts)
    if not total:
        raise ValueError("parts sum to zero")
    left, bar_w, row = 200, svg.WIDTH - 200 - 130, 48
    out, running, rows = [], 0.0, []
    for i, part in enumerate(parts):
        share = f"{part['value'] / total * 100:.1f}%"
        x = left + bar_w * running / total
        width = bar_w * part["value"] / total
        y = svg.TOP + row * i
        out.append(svg.text(left - 10, y + 20, part["label"], "ink", "end"))
        out.append(svg.rect(x, y, width, 30, svg.ROLE[ORDER[i]]))
        out.append(svg.text(x + width + 8, y + 20, f"{svg.label(part['value'])} · {share}", "ink"))
        rows.append([part["label"], svg.label(part["value"]), share])
        running += part["value"]
    return svg.figure(data, "".join(out), ["Part", data.get("unit", "Value"), "Share of total"],
                      rows, height=svg.TOP + row * len(parts) + 16)
