"""Depth and slippage curve with the retail order size annotated."""

from __future__ import annotations

from . import svg


def render(data: dict) -> str:
    """data: points [{size, slippage}] ascending by size, order_size (one of the sizes)."""
    points = data["points"]
    sizes = [p["size"] for p in points]
    if len(points) < 2 or sizes != sorted(sizes) or data["order_size"] not in sizes:
        raise ValueError("need ascending points that include order_size (no interpolation)")
    top = max(p["slippage"] for p in points) or 1
    plot_w = svg.WIDTH - svg.LEFT - svg.RIGHT
    plot_h = svg.HEIGHT - svg.TOP - svg.BOTTOM

    def px(size: float) -> float:
        return svg.LEFT + plot_w * (size - sizes[0]) / ((sizes[-1] - sizes[0]) or 1)

    def py(value: float) -> float:
        return svg.TOP + plot_h * (top - value) / top

    out = []
    for value in (0, top / 2, top):
        out.append(svg.line(svg.LEFT, py(value), svg.LEFT + plot_w, py(value)))
        out.append(svg.text(svg.LEFT - 8, py(value) + 4, f"{svg.label(round(value, 3))}%",
                            anchor="end"))
    for i in svg.tick_indexes(len(sizes)):
        out.append(svg.text(px(sizes[i]), svg.HEIGHT - 16, svg.label(sizes[i]), anchor="middle"))
    path = " ".join(f"{svg.num(px(p['size']))},{svg.num(py(p['slippage']))}" for p in points)
    out.append(f'<polyline points="{path}" fill="none" stroke="{svg.ROLE["accent"]}" '
               'stroke-width="2.5"/>')
    mark = points[sizes.index(data["order_size"])]
    x = px(mark["size"])
    out.append(svg.line(x, svg.TOP, x, svg.TOP + plot_h, "negative", "4 4"))
    out.append(svg.text(x + 4, svg.TOP - 8, f"Order {svg.label(mark['size'])}: "
                        f"{svg.label(mark['slippage'])}% slippage", "negative"))
    rows = [[svg.label(p["size"]), f"{svg.label(p['slippage'])}%"] for p in points]
    return svg.figure(data, "".join(out), [data.get("unit", "Order size"), "Slippage"], rows)
