#!/usr/bin/env python3
"""About page: routing, metadata, structured data, and site-wide identity links."""

from __future__ import annotations

import contextlib
import io
import json
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402


class AboutPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            build.main()
        cls.site = build.load_site()
        cls.html = (build.DIST / "about" / "index.html").read_text(encoding="utf-8")

    def test_page_structure_and_metadata(self) -> None:
        self.assertEqual(self.html.count("<h1>"), 1)
        self.assertIn(f'<link rel="canonical" href="{self.site["url"]}/about/">', self.html)
        title = re.search(r"<title>(.*?)</title>", self.html, flags=re.S).group(1)
        self.assertLessEqual(len(title), 70)
        description = re.search(r'name="description" content="([^"]*)"', self.html).group(1)
        self.assertTrue(120 <= len(description) <= 200, len(description))
        self.assertNotIn('content="noindex"', self.html)

    def test_structured_data_is_an_about_page_with_the_publication_as_publisher(self) -> None:
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', self.html, flags=re.S)
        items = [item for block in blocks for item in json.loads(block).get("@graph", [])]
        page = next(item for item in items if item["@type"] == "AboutPage")
        self.assertEqual(page["publisher"]["@type"], "Organization")
        self.assertEqual(page["publisher"]["name"], self.site["title"])

    def test_listed_in_sitemap_but_not_an_article(self) -> None:
        sitemap = (build.DIST / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn(f'<loc>{self.site["url"]}/about/</loc>', sitemap)
        self.assertNotIn("about", [note["slug"] for note in build.load_notes()])

    def test_every_page_links_to_about_and_methodology(self) -> None:
        pages = sorted(build.DIST.rglob("*.html"))
        self.assertGreater(len(pages), 100)
        for page in pages:
            relative = page.relative_to(build.DIST).as_posix()
            here = f'{self.site["url"]}/{relative}'
            links = {
                urljoin(here, href)
                for href in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', page.read_text(encoding="utf-8"))
            }
            for target in ("about", "methodology"):
                with self.subTest(page=relative, target=target):
                    self.assertIn(f'{self.site["url"]}/{target}/', links)


if __name__ == "__main__":
    unittest.main()
