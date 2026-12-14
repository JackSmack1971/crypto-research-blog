# Proposed tests, waiting for owner sign-off (D10)

CI and Netlify run every `tests/test_*.py`, so these two files stay here until approved. Approving
means moving them into `tests/`; nothing else changes.

| File | Guards against | Tests |
|---|---|---|
| `test_publication_identity.py` | old publication names or leaked workflow text on a built page | 2 |
| `test_chart_palette.py` | an off-palette colour in a migrated chart | 1 |

The other two files named in WP6-19, `test_about_page.py` and `test_reader_chrome.py`, were approved
and added in WP-1.

Run by hand:

    python3 -m unittest discover -s docs/designs/imn-roadmap/proposed-tests -p 'test_*.py'

Checked on 2026-12-13: 3 tests pass on the real tree. On a temporary copy with an old publication
name in an article and a red fill in a chart, each file failed.

If approved, raise `min_tests` in `gate-thresholds.json` from 148 to 151.
