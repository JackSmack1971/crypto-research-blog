# WP-5 handback (2026-12-13)

Branch `imn/wp-5-navigation`, from `main` at c648f9e. Work commit 6cf871c.

## Delivered
- Home page: featured, Start here (7), latest (3), topic hubs, archive. Thumbnails and reading time on cards.
- `/start-here/` and `/glossary/`, both in the sitemap.
- Header and footer links and the disclosure line on every page.
- First-use glossary links in the six WP4-16 articles.
- Home copy from f2fe604: "Editor's pick" and the archive helper line. Its colour tweaks and screenshot baselines were dropped.

## Verification
- `python build.py`: ok. Unit tests (PYTHONUTF8=1): 148 OK (7 new in `tests/test_navigation.py`).
- `tools/imn_quality_gate.py --mode enforce --checks G1-G16`: PASS 16, FAIL 0, SKIP 0 (`gate-WP-5.txt`).
- `verify()` in build.py now also expects the footer links inside `#cr-related`, in order.
- Local Chromium: screenshots at 390 and 1440; search, filters, reset, URL params, empty state; no-JS links.
- Not run: Playwright suite, axe, pixel baselines.

## Owner to decide
1. Approve the glossary term list and the three new definitions (perpetual, liquidation, basis). WP5-07 stays open until then.
2. Glossary links are only in the six articles. Extending them site-wide would be a further step.
