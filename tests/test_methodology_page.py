#!/usr/bin/env python3
"""Methodology page: routing, metadata, links, and the owner-confirmation gate."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402


class MethodologyPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.site = build.load_site()
        cls.notes = build.load_notes()
        cls.html = build.render_static_page("methodology", cls.site)

    def test_page_structure_and_metadata(self) -> None:
        self.assertEqual(self.html.count("<h1>"), 1)
        canonical = f'{self.site["url"]}/methodology/'
        self.assertIn(f'<link rel="canonical" href="{canonical}">', self.html)
        title = re.search(r"<title>(.*?)</title>", self.html, flags=re.S).group(1)
        self.assertLessEqual(len(title), 70)
        description = re.search(r'name="description" content="([^"]*)"', self.html).group(1)
        self.assertTrue(120 <= len(description) <= 200, len(description))
        self.assertNotIn('content="noindex"', self.html)
        self.assertNotIn('href="/', self.html)
        self.assertNotIn('src="/', self.html)

    def test_headings_are_unique_ids(self) -> None:
        ids = re.findall(r'<h2 id="([^"]+)"', self.html)
        self.assertEqual(len(ids), len(set(ids)))
        for required in ("evidence-labels", "dates-snapshots", "corrections", "corrections-log", "independence", "not-advice"):
            self.assertIn(required, ids)

    def test_sitemap_and_home_link_to_page(self) -> None:
        sitemap = build.render_sitemap(self.notes, self.site)
        self.assertIn(f'<loc>{self.site["url"]}/methodology/</loc>', sitemap)
        self.assertIn('href="methodology/"', build.render_home(self.notes, self.site))

    def test_homepage_tagline(self) -> None:
        home = build.render_home(self.notes, self.site)
        self.assertIn("Evidence before conviction.", home)
        self.assertNotIn("Conviction second", home)

    def test_page_is_not_an_article(self) -> None:
        # Static pages stay out of the catalog, archive, feed and search index.
        self.assertNotIn("methodology", [n["slug"] for n in self.notes])
        self.assertNotIn("/methodology/", build.render_feed(self.notes, self.site))

    def test_no_unresolved_owner_placeholders(self) -> None:
        """Fails until the owner confirms the independence policy and corrections log."""
        source = (ROOT / "content" / "pages" / "methodology.html").read_text(encoding="utf-8")
        self.assertFalse("OWNER TO CONFIRM" in source, "owner-confirmation placeholders remain in content/pages/methodology.html")
        # Any stray bracketed note, such as "[Independent Market Notes accepts ...]", is also unresolved.
        stray = re.findall(r"\[[A-Z][^\]]*\]", source)
        self.assertEqual(stray, [], "bracketed placeholder text remains in content/pages/methodology.html")


if __name__ == "__main__":
    unittest.main()
