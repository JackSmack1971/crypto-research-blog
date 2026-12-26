import unittest

import build


class SwipeCueTest(unittest.TestCase):
    def test_labels_and_existing_attributes(self):
        source = ('<p class="cr-figure__title">Figure <b>one</b></p>'
                  '<div class="chart-scroll" role="group" aria-label="Existing"><svg></svg></div>'
                  '<caption>Next table</caption><div class="table-scroll"><table></table></div>')
        rendered = build.add_swipe_cues(source)
        self.assertEqual(rendered.count(build.SWIPE_CUE), 2)
        self.assertIn('<div class="chart-scroll" role="group" aria-label="Existing" tabindex="0">', rendered)
        self.assertIn('<div class="table-scroll" tabindex="0" role="region" aria-label="Next table">', rendered)

    def test_fallback_and_non_wrapper(self):
        rendered = build.add_swipe_cues('<div class="chart-scroll"></div><span class="chart-scroll"></span>')
        self.assertEqual(rendered.count(build.SWIPE_CUE), 1)
        self.assertIn('aria-label="Data table"', rendered)

    def test_column_counts_decide_cue_and_wrapper(self):
        rows = "<tr><th colspan='2'>A</th><th>B</th></tr><tr><td>1</td></tr>"
        narrow = build.add_swipe_cues(f'<div class="table-wrap"><table>{rows}</table></div>')
        self.assertIn('<div class="table-wrap" data-cols="3">', narrow)
        self.assertNotIn(build.SWIPE_CUE, narrow)
        self.assertNotIn("tabindex", narrow)
        wide = rows.replace("<th>B</th>", "<th>B</th><th>C</th>")
        wrapped = build.add_swipe_cues(f'<div class="table-wrap"><table><caption>Ledger</caption>{wide}</table></div>')
        self.assertIn('<div class="cr-table-scroll table-wrap" data-cols="4" tabindex="0" role="region" aria-label="Ledger">', wrapped)
        self.assertEqual(wrapped.count(build.SWIPE_CUE), 1)

    def test_bare_tables(self):
        wide = "<table><tr><td>1</td><td>2</td><td>3</td><td>4</td></tr></table>"
        self.assertEqual(
            build.add_swipe_cues(wide),
            build.SWIPE_CUE + '<div class="cr-table-scroll" data-cr-presentation="wrapper" data-cols="4" '
            'tabindex="0" role="region" aria-label="Data table">' + wide + "</div>",
        )
        self.assertEqual(build.add_swipe_cues("<table><tr><td>1</td></tr></table>"),
                         '<table data-cols="1"><tr><td>1</td></tr></table>')


if __name__ == "__main__":
    unittest.main()
