import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import signatures  # noqa: E402  (also puts the repository root on sys.path)

import build  # noqa: E402


def chart(shapes: str) -> str:
    return (
        '<html><body><figure><div class="chart-scroll">\n'
        f'<svg viewBox="0 0 640 140">{shapes}</svg>\n'
        "</div></figure></body></html>"
    )


ROW = (
    '<text x="10" y="{t}">{label}</text><text x="630" y="{t}" text-anchor="end">{value}</text>'
    '<rect x="10" y="{y}" width="620" height="13" fill="#e0d9ea"/>'
    '<rect x="10" y="{y}" width="{w}" height="13" fill="#6c36c9"/>'
)
FIRST = ROW.format(t=23, y=33, w=310, label="Fees &amp; rebates", value="$5.000M")
SECOND = ROW.format(t=78, y=88, w=62, label="Returned", value="−$1.000M")


class MobileBarsTest(unittest.TestCase):
    def test_rows_copy_text_and_scale_to_the_track(self) -> None:
        source = chart(FIRST + SECOND)
        built = build.add_mobile_bars(source)
        self.assertIn('</div><div class="cr-chart-bars" data-cr-presentation>', built)
        self.assertIn('<div class="cr-bar-label">Fees &amp; rebates</div>', built)
        self.assertIn('style="--bar-pct: 50%"', built)
        self.assertIn('style="--bar-pct: 10%"', built)
        self.assertIn('class="cr-bar-row cr-bar-row--neg"', built)
        self.assertEqual(build.MOBILE_BARS_RE.sub("", built), source)
        self.assertEqual(
            signatures.editorial_body(built, strip_bar=False),
            signatures.editorial_body(source, strip_bar=False),
        )

    def test_unattached_text_is_kept_as_a_note(self) -> None:
        note = '<text x="10" y="135">USD millions, zero baseline</text>'
        built = build.add_mobile_bars(chart(FIRST + SECOND + note))
        self.assertIn('<p class="cr-bar-note">USD millions, zero baseline</p>', built)

    def test_charts_needing_a_guess_stay_as_svg(self) -> None:
        untracked = (
            '<text x="10" y="23">A</text><text x="630" y="23">40</text>'
            '<rect x="10" y="33" width="240" height="13"/>'
            '<text x="10" y="78">B</text><text x="630" y="78">20</text>'
            '<rect x="10" y="88" width="120" height="13"/>'
        )
        self.assertIn("cr-chart-bars", build.add_mobile_bars(chart(untracked)))
        for shapes in (
            FIRST + SECOND.replace('<text x="10" y="78">Returned</text>', ""),
            FIRST + SECOND + '<text x="300" y="78">second series</text>',
            untracked + '<text x="10" y="135">RSI · 0–100 scale</text>',
        ):
            with self.subTest(shapes=shapes[-60:]):
                self.assertNotIn("cr-chart-bars", build.add_mobile_bars(chart(shapes)))


if __name__ == "__main__":
    unittest.main()
