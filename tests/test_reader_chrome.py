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


if __name__ == "__main__":
    unittest.main()
