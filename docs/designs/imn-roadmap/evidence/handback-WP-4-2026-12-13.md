# IMN ROADMAP HANDBACK — WP-4 (2026-12-13)

**Status:** 21 / 21 items done; quality gate 15 / 15. PR #66 open, not merged.
**Session:** Claude Code (Sonnet 5.5). **Branch:** `imn/wp-4-readability`, from main `ebe84af`; work commit `4930ad1`.

## Completed
WP4-01…15, 17…21, and WP3-16 (owner approved retroactively). Evidence is on each roadmap item.

## Owner decisions (2026-12-13, second round)
- Hold the merge. Add reviewed G14 entries for WP-3 and keep the baseline: done, 250 entries
  (245 titles, source lines and data tables; 5 colour names). Review in `evidence/g14-wp3-entries.md`.
- Replace takeaway bullets that repeat the dek: done, 64 bullets in 49 boxes. Log in
  `evidence/takeaways-log.md`.
- `updated` on 7 articles: approved.
- WP4-16: approved as complete. "perpetual", "liquidation" and "basis" go into the WP-5 glossary.

## Commands and outcomes (Windows, Python 3.14)
- `python build.py` — exit 0.
- `python -m unittest discover -s tests -p 'test_*.py'` — 141 tests pass (gate G1).
- `python tools/imn_quality_gate.py --mode enforce --checks G1-G14,G16` — PASS 15, FAIL 0.
  Output: `evidence/gate-WP-4.txt` (run before the commit, so it records the parent HEAD).
- `G8,G14` on a clean `origin/main` worktree — both fail there (39 and 56 problems).
- Headless Chromium, all 97 articles at 390px and 1280px — no horizontal overflow. It found one
  takeaway box between an image and its caption (fixed); a source scan found one before a
  byline line (fixed).

## Metrics, before → after
Takeaway boxes 7 → 97. Reading time 0 → 97. Paragraphs of 90+ words 104 → 0.
Unit tests: minimum 124, now 141. G8 problems 39 → 0.

## Changed files
`build.py`, `assets/design-system.css`, 97 articles, `content/articles.json`,
`content/data-as-of.json` (new), tests (`test_dates.py`, `test_reader_chrome.py`,
new `test_takeaways.py`), roadmap, gate inputs and evidence.

## Fixtures and baselines
`content-signatures.json` refreshed (reader-visible text, headings, blocks). `metadata.json`
unchanged. `known-defects.json` unchanged. No screenshot baseline refreshed.
Gate thresholds only tightened: `min_takeaways` 7 → 97, `max_long_paragraphs` 104 → 0.

## Fabrication check
New takeaway bullets are copied by script and tested against the body text. Data-as-of values
must appear in their article or the build fails. Glosses reuse the source sentences in
`evidence/glosses.md`. No figure was added.

## Not run or unverified
Playwright suite and axe; Linux CI and the Netlify preview (pending the PR); a visual read of
every article (a sample was viewed).

## Follow-ups
9 charts without data tables remain owner-supplied. Two weak openings in `evidence/thesis-check.md`.

## External actions
Push of this branch and one PR, as requested. No merge, no deployment.

## Next step
Review the PR and Netlify preview, then merge. Decide Q2 (the WIP branch) before WP-5.
