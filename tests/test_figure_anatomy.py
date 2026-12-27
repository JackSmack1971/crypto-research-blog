"""Figure anatomy: shared classes and accessible data tables, nothing invented."""

from __future__ import annotations

import unittest

import build
import signatures
from scripts import chart_inventory


CHART = ('<figure><h3>Supply <em>split</em></h3><div class="bar"></div>'
         '<details><summary>Data</summary><table><thead><tr><th>Holder</th></tr></thead>'
         '<tbody><tr><th>Top</th><td>1</td></tr></tbody></table></details>'
         '<figcaption>Source: CoinGecko.</figcaption></figure>')


class FigureAnatomyTest(unittest.TestCase):
    def test_marks_existing_parts(self) -> None:
        rendered = build.add_figure_anatomy(CHART)
        self.assertIn('<figure class="cr-figure"><h3 class="cr-figure__title">', rendered)
        self.assertIn('<figcaption class="cr-figure__source">', rendered)
        self.assertIn('<th scope="col">Holder</th>', rendered)
        self.assertIn('<th scope="row">Top</th>', rendered)
        self.assertIn('<table><caption data-cr-presentation>Supply split</caption>', rendered)

    def test_never_invents_a_title_source_or_table(self) -> None:
        source = '<figure><div class="bar"></div><figcaption>USD millions.</figcaption></figure>'
        self.assertEqual(build.add_figure_anatomy(source),
                         source.replace("<figure>", '<figure class="cr-figure">'))

    def test_ambiguous_headings_are_not_promoted(self) -> None:
        source = '<figure><h3>Hold</h3><div class="bar"></div><h3>Trim</h3></figure>'
        self.assertNotIn("cr-figure__title", build.add_figure_anatomy(source))

    def test_diagrams_tables_and_illustrations_are_left_alone(self) -> None:
        source = ('<figure><img src="a.jpg"></figure><figure><div class="flow"></div></figure>'
                  '<figure><table><tr><th>A</th></tr></table></figure>')
        self.assertEqual(build.add_figure_anatomy(source), source)

    def test_signature_is_unchanged(self) -> None:
        source = f"<html><body>{CHART}</body></html>"
        self.assertEqual(signatures.signature(source, strip_bar=False),
                         signatures.signature(build.add_figure_anatomy(source), strip_bar=False))

    def test_every_built_chart_data_table_has_scoped_headers(self) -> None:
        build.main()
        figures = chart_inventory.figure_report()
        self.assertTrue(figures)
        self.assertEqual([f["id"] for f in figures if f["thWithoutScope"] or not f["crFigure"]], [])


if __name__ == "__main__":
    unittest.main()
