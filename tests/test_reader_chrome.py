#!/usr/bin/env python3
"""Every article shows one byline and names the same Person in its metadata."""

from __future__ import annotations

import contextlib
import io
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

AUTHOR = "Bret Tousignant"
BYLINE = f"By {AUTHOR}, Lead Quant Researcher"


class BylineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            build.main()
        cls.pages = {
            note["slug"]: (build.DIST / note["slug"] / "index.html").read_text(encoding="utf-8")
            for note in build.load_notes()
        }

    def test_exactly_one_visible_byline(self) -> None:
        for slug, html in self.pages.items():
            with self.subTest(slug=slug):
                self.assertEqual(build.visible_text(build.body_inner(html)).count(BYLINE), 1)

    def test_structured_data_and_meta_author_name_the_same_person(self) -> None:
        for slug, html in self.pages.items():
            with self.subTest(slug=slug):
                posts = [
                    post
                    for block in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", html, flags=re.S)
                    for post in build.blog_postings(json.loads(block))
                ]
                self.assertEqual(len(posts), 1)
                self.assertEqual(posts[0]["author"]["@type"], "Person")
                self.assertEqual(posts[0]["author"]["name"], AUTHOR)
                self.assertEqual(build.meta_values(html, "author"), [AUTHOR])


class ReadingTimeAndDataAsOfTests(unittest.TestCase):
    @staticmethod
    def page(words: int, extra: str = "") -> str:
        return "<html><body><p>" + "word " * words + "</p>" + extra + "</body></html>"

    def test_minutes_are_words_over_230_rounded_up(self) -> None:
        for words, minutes in ((0, 1), (1, 1), (230, 1), (231, 2), (460, 2), (461, 3)):
            with self.subTest(words=words):
                self.assertEqual(build.reading_minutes(self.page(words)), minutes)

    def test_chart_and_script_text_is_not_counted(self) -> None:
        extra = "<svg><text>" + "label " * 500 + "</text></svg><script>var a = 1;</script>"
        self.assertEqual(build.reading_minutes(self.page(230, extra)), 1)

    def test_every_article_header_shows_one_reading_time(self) -> None:
        for note in build.load_notes():
            with self.subTest(slug=note["slug"]):
                bar = build.article_bar({"title": "t"}, note, [])
                self.assertEqual(bar.count('class="cr-reading-time"'), 1)
                self.assertEqual("Data as of " in bar, bool(note["data_as_of"]))

    def test_data_as_of_must_be_stated_by_the_article(self) -> None:
        entry = {"value": "May 1, 2026", "source": "Data as of May 1, 2026"}
        self.assertEqual(
            build.stated_data_as_of(entry, "x", "Intro. Data as of May 1, 2026."), "May 1, 2026"
        )
        with self.assertRaises(SystemExit):
            build.stated_data_as_of(entry, "x", "Intro. Data as of June 1, 2026.")
        with self.assertRaises(SystemExit):
            build.stated_data_as_of({"value": "June 2", "source": entry["source"]}, "x", entry["source"])


if __name__ == "__main__":
    unittest.main()
