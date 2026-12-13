"""Diverging net-flow bars around a zero line."""

from __future__ import annotations

from . import svg


def render(data: dict) -> str:
    """data: bars [{label, value, total?}], unit, optional axis (first table header)."""
    bars = data["bars"]
    if not bars:
        raise ValueError("no bars")
    peak = max(abs(b["value"]) for b in bars) or 1
    plot_w = svg.WIDTH - svg.LEFT - 24
    plot_h = svg.HEIGHT - svg.TOP - svg.BOTTOM
    zero = svg.TOP + plot_h / 2
    slot = plot_w / len(bars)
    out = [svg.line(svg.LEFT, zero, svg.LEFT + plot_w, zero, "ink"),
           svg.text(svg.LEFT - 8, zero + 4, "0", anchor="end")]
    for i, bar in enumerate(bars):
        value = bar["value"]
        size = abs(value) / peak * (plot_h / 2 - 20)
        x = svg.LEFT + slot * i + slot * 0.2
        y = zero - size if value >= 0 else zero
        out.append(svg.rect(x, y, slot * 0.6, size, svg.ROLE["accent" if value >= 0 else "negative"]))
        sign = "+" if value > 0 and not bar.get("total") else ""
        out.append(svg.text(x + slot * 0.3, y - 6 if value >= 0 else y + size + 16,
                            sign + svg.label(value), "ink", "middle"))
    for i in svg.tick_indexes(len(bars)):
        out.append(svg.text(svg.LEFT + slot * (i + 0.5), svg.HEIGHT - 12, bars[i]["label"],
                            anchor="middle"))
    rows = [[b["label"], svg.label(b["value"])] for b in bars]
    return svg.figure(data, "".join(out), [data.get("axis", "Period"), data.get("unit", "Value")], rows)
