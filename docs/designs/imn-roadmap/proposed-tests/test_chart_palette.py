#!/usr/bin/env python3
"""PROPOSED (WP6-19, needs owner sign-off): migrated charts paint only palette colours.

Not discovered by CI or Netlify while it lives outside tests/.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "build.py").is_file())

HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
SVG = re.compile(r"<svg\b.*?</svg>", re.S)
PAINT = re.compile(r"\b(?:fill|stroke|stop-color|style)=\"([^\"]*)\"")


def normalise(colour: str) -> str:
    colour = colour.lower()
    return "#" + "".join(c * 2 for c in colour[1:]) if len(colour) == 4 else colour


class ChartPaletteTests(unittest.TestCase):
    def test_migrated_charts_use_only_palette_colours(self) -> None:
        palette = {normalise(c) for c in HEX.findall((ROOT / "assets/chart-palette.json").read_text("utf-8"))}
        migrated = json.loads((ROOT / "docs/designs/imn-roadmap/migrated.json").read_text("utf-8"))["charts"]
        catalog = json.loads((ROOT / "content/articles.json").read_text("utf-8"))
        sources = {e["slug"]: e["source"] for e in catalog}
        self.assertGreaterEqual(len(migrated), 49)
        for slug in migrated:
            html = (ROOT / "content" / sources[slug]).read_text("utf-8")
            used = {normalise(c) for svg in SVG.findall(html)
                    for value in PAINT.findall(svg) for c in HEX.findall(value)}
            with self.subTest(slug=slug):
                self.assertEqual(used - palette, set())


if __name__ == "__main__":
    unittest.main()
