"""Print a chart's HTML: python3 -m tools.charts.render TEMPLATE data.json"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from . import bars, depth_curve, heatmap, ladder, line, stacked

TEMPLATES = {
    "time-series": line.render,
    "indexed-overlay": line.render,
    "diverging-bars": bars.render,
    "supply-waterfall": stacked.render,
    "depth-curve": depth_curve.render,
    "heatmap": heatmap.render,
    "evidence-ladder": ladder.render,
    "mechanism": ladder.mechanism,
    "comparison-table": ladder.comparison,
}


def render(name: str, data: dict) -> str:
    return TEMPLATES[name](data)


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[0] not in TEMPLATES:
        print(f"usage: render TEMPLATE data.json  ({', '.join(TEMPLATES)})", file=sys.stderr)
        return 2
    data = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    sys.stdout.buffer.write(render(argv[0], data).encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
