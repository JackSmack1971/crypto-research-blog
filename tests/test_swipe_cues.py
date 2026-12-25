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


if __name__ == "__main__":
    unittest.main()
