"""Evidence ladder, mechanism diagram and comparison table."""

from __future__ import annotations

from html import escape

from . import svg


def render(data: dict) -> str:
    """Evidence ladder. data: steps [{label, detail}] from weakest to strongest."""
    steps = data["steps"]
    if not 2 <= len(steps) <= 6:
        raise ValueError("a ladder has 2-6 steps")
    row = 52
    out = []
    for i, step in enumerate(steps):
        y = 8 + row * (len(steps) - 1 - i)
        x = 8 + 40 * i
        out.append(f'<rect x="{x}" y="{y}" width="{svg.WIDTH - x - 8}" height="44" '
                   f'fill="{svg.ROLE["surface"]}" stroke="{svg.ROLE["accent"]}"/>')
        out.append(svg.text(x + 12, y + 20, f"{i + 1}. {step['label']}", "ink"))
        out.append(svg.text(x + 12, y + 36, step["detail"]))
    rows = [[f"{i + 1}. {s['label']}", s["detail"]] for i, s in enumerate(steps)]
    return svg.figure(data, "".join(out), ["Step", "What it shows"], rows,
                      height=16 + row * len(steps))


def mechanism(data: dict) -> str:
    """Left-to-right flow. data: nodes [str] (2-4), links [str] (one fewer)."""
    nodes, links = data["nodes"], data["links"]
    if not 2 <= len(nodes) <= 4 or len(links) != len(nodes) - 1:
        raise ValueError("need 2-4 nodes and one link between each pair")
    gap = 60
    width = (svg.WIDTH - 16 - gap * (len(nodes) - 1)) / len(nodes)
    out = []
    for i, node in enumerate(nodes):
        x = 8 + i * (width + gap)
        out.append(f'<rect x="{svg.num(x)}" y="40" width="{svg.num(width)}" height="64" '
                   f'fill="{svg.ROLE["surface"]}" stroke="{svg.ROLE["ink"]}"/>')
        out.append(svg.text(x + width / 2, 77, node, "ink", "middle"))
        if i < len(links):
            start = x + width
            out.append(svg.line(start + 4, 72, start + gap - 4, 72, "accent"))
            out.append(f'<polygon points="{svg.num(start + gap - 4)},72 {svg.num(start + gap - 12)},68 '
                       f'{svg.num(start + gap - 12)},76" fill="{svg.ROLE["accent"]}"/>')
            out.append(svg.text(start + gap / 2, 24, links[i], "muted", "middle"))
    rows = [[nodes[i], links[i], nodes[i + 1]] for i in range(len(links))]
    return svg.figure(data, "".join(out), ["From", "Link", "To"], rows, height=120)


def comparison(data: dict) -> str:
    """Comparison table. data: headers [str], rows [[str]], source."""
    if not data.get("source") or any(len(r) != len(data["headers"]) for r in data["rows"]):
        raise ValueError("need a source and rectangular rows")
    return (f'<figure class="cr-figure" id="{escape(data["id"])}">\n'
            f'<p class="cr-figure__title">{escape(data["title"])}</p>\n'
            f'<p class="cr-figure__subtitle">{escape(data["subtitle"])}</p>\n'
            f'{svg.table(data["headers"], data["rows"])}\n'
            f'<figcaption class="cr-figure__source">{escape(svg.source_line(data))}</figcaption>\n'
            "</figure>\n")
