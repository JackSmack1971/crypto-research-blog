#!/usr/bin/env python3
"""Start-here shelf, glossary links and the site-wide header and footer links."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402


def setUpModule() -> None:
    build.main()


def read(relative: str) -> str:
    return (build.DIST / relative).read_text(encoding="utf-8")


class NavigationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.site = build.load_site()
        cls.notes = build.load_notes()
        cls.base = cls.site["url"] + "/"

    def links(self, relative: str, html: str) -> set[str]:
        here = self.base + relative
        return {urljoin(here, href) for href in re.findall(r'<a\b[^>]*?\bhref="([^"]+)"', html)}

    def test_start_here_lists_the_seven_explainers_in_order(self) -> None:
        wanted = [slug for slug, _ in build.START_HERE]
        self.assertEqual(len(wanted), 7)
        home_shelf = re.search(r'<ol class="shelf">.*?</ol>', read("index.html"), re.S).group(0)
        self.assertEqual(re.findall(r'<a href="([^"]+)/">', home_shelf), wanted)
        page = read("start-here/index.html")
        self.assertEqual(re.findall(r'<li class="shelf-card"><a href="\.\./([^"]+)/">', page), wanted)
        for slug in build.ALSO_WORTH_READING:
            self.assertIn(f'href="../{slug}/"', page)

    def test_new_pages_are_in_the_sitemap(self) -> None:
        sitemap = read("sitemap.xml")
        for slug in ("start-here", "glossary"):
            self.assertIn(f"<loc>{self.base}{slug}/</loc>", sitemap)

    def test_homepage_section_order(self) -> None:
        home = read("index.html")
        marks = ['class="feature wrap"', 'id="start-here"', 'id="latest"', 'id="topics"', 'id="notes"']
        positions = [home.index(mark) for mark in marks]
        self.assertEqual(positions, sorted(positions))

    def test_cards_carry_a_sized_thumbnail_and_reading_time(self) -> None:
        home = read("index.html")
        thumbs = re.findall(r'<img class="card-thumb"[^>]*>', home)
        self.assertEqual(len(thumbs), (len(self.notes) - 1) + 3 + len(build.START_HERE))
        for tag in thumbs:
            self.assertRegex(tag, r'alt="[^"]+" width="1200" height="630" loading="lazy"')
        self.assertEqual(home.count('class="card-reading"'), len(thumbs) + 1)

    def test_header_and_footer_link_every_destination_on_every_page(self) -> None:
        targets = {urljoin(self.base, path) for path, _ in build.SITE_LINKS}
        for page in sorted(build.DIST.rglob("*.html")):
            relative = page.relative_to(build.DIST).as_posix()
            html = page.read_text(encoding="utf-8")
            start, end = build.site_bar_bounds(html)
            header = html[start:end]
            self.assertEqual(html.count('id="cr-sitebar"'), 1, relative)
            self.assertIn('class="cr-monogram"', header, relative)
            header_links = {link.removesuffix("index.html") for link in self.links(relative, header)}
            self.assertLessEqual(targets | {self.base + "#latest"}, header_links, relative)
            if 'class="cr-sitefooter"' in html:
                footer = re.search(r'<div class="cr-sitefooter">.*?</div>', html, re.S).group(0)
            else:
                footer = re.search(r"<footer>.*?</footer>", html, re.S).group(0)
            found = self.links(relative, footer)
            found |= {self.base + "#notes"} if urljoin(self.base + relative, "#notes") in found else set()
            self.assertLessEqual(targets - found, set(), relative)
            self.assertIn(build.DISCLOSURE, footer, relative)

    def test_market_snapshots_state_the_disclosure_at_the_top(self) -> None:
        for note in self.notes:
            html = read(f"{note['slug']}/index.html")
            start, end = build.site_bar_bounds(html)
            header = html[start:end]
            self.assertEqual(build.DISCLOSURE in header, note["research_type"] == "market-snapshot", note["slug"])

    def test_current_page_is_marked_in_both_responsive_menus(self) -> None:
        for page, href in (("index.html", "./"), ("about/index.html", "../about/"),
                           ("methodology/index.html", "../methodology/"),
                           ("glossary/index.html", "../glossary/"),
                           ("start-here/index.html", "../start-here/")):
            with self.subTest(page=page):
                html = read(page)
                start, end = build.site_bar_bounds(html)
                self.assertEqual(html[start:end].count(f'href="{href}" aria-current="page"'), 2)

    def test_site_bar_strip_keeps_following_article_content(self) -> None:
        bar = build.site_header(self.site, "../", "article/", '<span>Metadata</span>')
        self.assertEqual(build.strip_site_bar(bar + '<main><p>Article</p></main>'), '<main><p>Article</p></main>')

    def test_every_glossary_link_has_a_definition(self) -> None:
        ids = set(re.findall(r'<h2 id="([^"]+)">', read("glossary/index.html")))
        self.assertGreaterEqual(ids, {"perpetual", "liquidation", "basis"})
        used = set()
        for note in self.notes:
            used |= set(re.findall(r'class="cr-term" href="\.\./glossary/#([^"]+)"', note["html"]))
        self.assertTrue({"perpetual", "liquidation", "basis"} <= used)
        self.assertLessEqual(used, ids)


if __name__ == "__main__":
    unittest.main()
