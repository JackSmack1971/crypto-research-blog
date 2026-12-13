import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from tools.charts import render, svg

FIXTURES = Path(__file__).resolve().parents[1] / "tools" / "charts" / "fixtures"


def load(name: str) -> dict:
    return json.loads((FIXTURES / f"{name}.json").read_text(encoding="utf-8"))


class ChartTemplateTests(unittest.TestCase):
    def test_every_template_has_a_fixture_and_renders_deterministically(self):
        self.assertEqual(sorted(render.TEMPLATES), sorted(p.stem for p in FIXTURES.glob("*.json")))
        for name in render.TEMPLATES:
            with self.subTest(name):
                first = render.render(name, load(name))
                self.assertEqual(first, render.render(name, load(name)))
                ET.fromstring(first)  # well-formed
                self.assertIn("cr-figure__title", first)
                self.assertIn("IMN analysis", first)
                self.assertNotIn("data as of", first)  # fixtures supply no date

    def test_charts_carry_title_and_table_fallback(self):
        for name in render.TEMPLATES:
            if name == "comparison-table":
                continue
            with self.subTest(name):
                root = ET.fromstring(render.render(name, load(name)))
                self.assertIsNotNone(root.find("svg/title"))
                self.assertIsNotNone(root.find("details/div/table"))

    def test_invalid_input_is_rejected(self):
        series = load("time-series")
        series["events"] = [{"index": 1, "label": "e"}] * (svg.MAX_EVENTS + 1)
        depth = dict(load("depth-curve"), order_size=999)
        missing_source = dict(load("diverging-bars"), source="")
        for name, data in (("time-series", series), ("depth-curve", depth),
                           ("diverging-bars", missing_source)):
            with self.subTest(name), self.assertRaises(ValueError):
                render.render(name, data)

    def test_index_starts_at_100(self):
        from tools.charts.line import indexed
        self.assertEqual(indexed([4, 6]), [100.0, 150.0])


if __name__ == "__main__":
    unittest.main()
