#!/usr/bin/env python3
"""Takeaway bullets are copied from their article, so they cannot add a claim or figure."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

BOX = re.compile(r'<aside class="cr-takeaways"[^>]*>.*?</aside>', re.S)
GLOSS = re.compile(r' <span class="cr-gloss">.*?</span>', re.S)


class TakeawayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.sources = {n["slug"]: n["html"] for n in build.load_notes()}

    def test_every_article_has_one_takeaway_box(self) -> None:
        for slug, html in self.sources.items():
            with self.subTest(slug=slug):
                self.assertEqual(len(BOX.findall(html)), 1)

    def test_extracted_bullets_are_sentences_from_the_article_body(self) -> None:
        for slug, html in self.sources.items():
            for box in BOX.findall(html):
                if "data-cr-extractive" not in box:
                    continue
                body = build.visible_text(GLOSS.sub("", BOX.sub(" ", build.body_inner(html))))
                bullets = re.findall(r"<li>(.*?)</li>", box, flags=re.S)
                with self.subTest(slug=slug):
                    self.assertEqual(len(bullets), 3)
                    for bullet in bullets:
                        self.assertIn(build.visible_text(bullet), body)


if __name__ == "__main__":
    unittest.main()
