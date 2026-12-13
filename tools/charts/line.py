"""Annotated time series, and the indexed (=100) overlay that replaces dual axes."""

from __future__ import annotations

from . import svg


def indexed(values: list[float]) -> list[float]:
    if not values or values[0] == 0:
        raise ValueError("indexing needs a non-zero first value")
    return [value / values[0] * 100 for value in values]


def render(data: dict) -> str:
    """data: x (labels), series [{name, values, role}], events [{index, label}], index (bool)."""
    x_labels, series = data["x"], data["series"]
    events = data.get("events", [])
    if len(events) > svg.MAX_EVENTS:
        raise ValueError(f"at most {svg.MAX_EVENTS} event markers")
    if len(x_labels) < 2 or any(len(s["values"]) != len(x_labels) for s in series):
        raise ValueError("each series needs one value per x label (two or more)")
    plotted = [indexed(s["values"]) if data.get("index") else list(s["values"]) for s in series]
    low = min(min(v) for v in plotted)
    high = max(max(v) for v in plotted)
    span = (high - low) or 1
    plot_w = svg.WIDTH - svg.LEFT - svg.RIGHT
    plot_h = svg.HEIGHT - svg.TOP - svg.BOTTOM

    def px(i: int) -> float:
        return svg.LEFT + plot_w * i / (len(x_labels) - 1)

    def py(v: float) -> float:
        return svg.TOP + plot_h * (high - v) / span

    out = []
    for value in (low, low + span / 2, high):
        out.append(svg.line(svg.LEFT, py(value), svg.LEFT + plot_w, py(value)))
        out.append(svg.text(svg.LEFT - 8, py(value) + 4, svg.label(round(value, 2)), anchor="end"))
    for i in svg.tick_indexes(len(x_labels)):
        out.append(svg.text(px(i), svg.HEIGHT - 16, x_labels[i], anchor="middle"))
    for event in events:
        x = px(event["index"])
        out.append(svg.line(x, svg.TOP, x, svg.TOP + plot_h, "muted", "4 4"))
        out.append(svg.text(x + 4, svg.TOP - 8, event["label"]))
    for spec, values in zip(series, plotted):
        role = spec.get("role", "ink")
        points = " ".join(f"{svg.num(px(i))},{svg.num(py(v))}" for i, v in enumerate(values))
        out.append(f'<polyline points="{points}" fill="none" stroke="{svg.ROLE[role]}" '
                   'stroke-width="2.5"/>')
        out.append(svg.text(svg.LEFT + plot_w + 8, py(values[-1]) + 4, spec["name"], role))
    rows = [[x, *(svg.label(s["values"][i]) for s in series)] for i, x in enumerate(x_labels)]
    return svg.figure(data, "".join(out), [data.get("x_name", "Period"),
                                           *(s["name"] for s in series)], rows)
