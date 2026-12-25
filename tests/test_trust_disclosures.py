#!/usr/bin/env python3
"""Author page, review and position notes, trust footer links, and stale-snapshot labels."""

from __future__ import annotations

import contextlib
import io
import json
import re
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402


def read(relative: str) -> str:
    return (build.DIST / relative).read_text(encoding="utf-8")


class TrustDisclosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            build.main()
        cls.site = build.load_site()
        cls.notes = build.load_notes()

    def sitebar(self, slug: str) -> str:
        html = read(f"{slug}/index.html")
        start, end = build.site_bar_bounds(html)
        return html[start:end]

    def test_author_page_is_built_with_profile_schema(self) -> None:
        html = read("author/index.html")
        self.assertIn(f'<link rel="canonical" href="{self.site["url"]}/author/">', html)
        self.assertEqual(html.count("<h1>"), 1)
        self.assertIn("since 1995", html)
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
        items = [item for block in blocks for item in json.loads(block).get("@graph", [])]
        page = next(item for item in items if item["@type"] == "ProfilePage")
        self.assertEqual(page["mainEntity"]["name"], build.AUTHOR_NAME)
        self.assertIn(f'<loc>{self.site["url"]}/author/</loc>', read("sitemap.xml"))

    def test_every_article_links_its_author_and_review_status(self) -> None:
        for note in self.notes:
            with self.subTest(slug=note["slug"]):
                bar = self.sitebar(note["slug"])
                self.assertEqual(bar.count('class="cr-byline" href="../author/"'), 1)
                self.assertEqual(bar.count(f'href="../methodology/#review">{build.review_line(note)}<'), 1)

    def test_article_schema_author_points_at_author_page(self) -> None:
        html = read(f'{self.notes[0]["slug"]}/index.html')
        self.assertIn(f'"url": "{self.site["url"]}/author/"', html)

    def test_every_footer_states_position_and_links_trust_pages(self) -> None:
        for page in sorted(build.DIST.rglob("*.html")):
            html = page.read_text(encoding="utf-8")
            match = re.search(r'<div class="cr-sitefooter">.*?</div>', html, re.S) or re.search(
                r"<footer>.*?</footer>", html, re.S
            )
            relative = page.relative_to(build.DIST).as_posix()
            with self.subTest(page=relative):
                footer = match.group(0)
                for path, label in build.FOOTER_TRUST_LINKS:
                    self.assertRegex(footer, rf'href="(?:[^"]*/)?{re.escape(path)}">{label}<')
                if 'class="cr-sitefooter"' in html:
                    self.assertIn('<p class="cr-position">', footer)
                    self.assertIn('<p class="cr-ai-use">AI use in this note: ', footer)

    def test_methodology_documents_review_and_tools(self) -> None:
        html = read("methodology/index.html")
        for anchor in ("review", "tools-process", "corrections-log", "independence"):
            self.assertIn(f'id="{anchor}"', html)

    def test_stale_label_follows_newest_date(self) -> None:
        note = {"research_type": "market-snapshot", "date": "2026-11-01", "updated": "", "reverified": ""}
        self.assertFalse(build.is_stale_snapshot(note, date(2026, 12, 1)))
        self.assertTrue(build.is_stale_snapshot(note, date(2026, 12, 2)))
        self.assertFalse(build.is_stale_snapshot(dict(note, reverified="2026-11-20"), date(2026, 12, 2)))
        self.assertFalse(
            build.is_stale_snapshot(dict(note, research_type="investigative-analysis"), date(2030, 1, 1))
        )

    def test_only_stale_snapshots_carry_the_label(self) -> None:
        for note in self.notes:
            with self.subTest(slug=note["slug"]):
                self.assertEqual(build.STALE_LABEL in self.sitebar(note["slug"]), build.is_stale_snapshot(note))


    def test_articles_print_their_own_position_line(self) -> None:
        for note in self.notes:
            with self.subTest(slug=note["slug"]):
                html = read(f'{note["slug"]}/index.html')
                self.assertIn(f'<p class="cr-position">{build.escape(build.position_line(note))} ', html)

    def test_per_note_trust_fields_render(self) -> None:
        note = {
            "positions": "the author holds BTC and no other asset discussed here.",
            "positions_checked": "2026-12-19",
            "review": {"name": "A Reviewer", "credential": "CFA", "scope": "data method only", "date": "2026-12-19"},
        }
        self.assertEqual(
            build.position_line(note),
            "Positions: the author holds BTC and no other asset discussed here. Checked December 19, 2026.",
        )
        self.assertEqual(
            build.review_line(note),
            "Reviewed by A Reviewer, CFA, for data method only on December 19, 2026",
        )
        self.assertEqual(build.position_line({}), build.POSITION_NOTE)
        self.assertEqual(build.review_line({}), build.REVIEW_NOTE)

    def test_corrections_and_conflicts_pages(self) -> None:
        corrections = build.load_corrections(self.notes)
        html = read("corrections/index.html")
        self.assertIn(build.corrections_count_sentence(len(corrections)), html)
        for entry in corrections:
            self.assertIn(f'href="../{entry["note"]["slug"]}/"', html)
        self.assertIn("No other corrections have been issued.", build.corrections_count_sentence(1))
        self.assertIn("Author position in assets discussed: not disclosed.", read("conflicts/index.html"))
        methodology = read("methodology/index.html")
        self.assertIn('href="../corrections/"', methodology)
        self.assertIn(build.corrections_count_sentence(len(corrections)), methodology)
        sitemap = read("sitemap.xml")
        for slug in ("corrections", "conflicts"):
            self.assertIn(f'<loc>{self.site["url"]}/{slug}/</loc>', sitemap)

    def test_archive_cards_carry_freshness_labels(self) -> None:
        home = read("index.html")
        featured = build.select_featured(self.notes, self.site)["slug"]
        for note in self.notes:
            if note["slug"] == featured:
                continue
            card = re.search(rf'<article class="entry" data-slug="{re.escape(note["slug"])}".*?</article>', home, re.S).group(0)
            with self.subTest(slug=note["slug"]):
                self.assertEqual(build.STALE_LABEL in card, build.is_stale_snapshot(note) and not note["reverified"])
                self.assertEqual("Re-verified " in card, bool(note["reverified"]))


if __name__ == "__main__":
    unittest.main()
