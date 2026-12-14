#!/usr/bin/env python3
"""PROPOSED (WP6-19, needs owner sign-off): one publication name, no leaked workflow text.

Not discovered by CI or Netlify while it lives outside tests/.
"""

from __future__ import annotations

import contextlib
import io
import re
import sys
import unittest
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "build.py").is_file())
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

BANNED = ("ARTOfficial", "VALUE LEDGER", "Crypto Research ·", "to be resolved by the site publisher",
          "Illustration unavailable", "PROMPT ZERO", "READY figure", "Jack Smack")


class PublicationIdentityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            build.main()
        cls.name = build.load_site()["title"]
        cls.pages = {p.relative_to(build.DIST).as_posix(): p.read_text(encoding="utf-8")
                     for p in sorted(build.DIST.rglob("*.html"))}

    def test_no_legacy_name_or_workflow_text_is_published(self) -> None:
        for page, html in self.pages.items():
            text = re.sub(r"data:image/[^\"')\s]+", "", html)
            for phrase in BANNED:
                with self.subTest(page=page, phrase=phrase):
                    self.assertNotIn(phrase.lower(), text.lower())

    def test_every_page_names_the_publication(self) -> None:
        for page, html in self.pages.items():
            with self.subTest(page=page):
                self.assertIn(self.name, html)


if __name__ == "__main__":
    unittest.main()
