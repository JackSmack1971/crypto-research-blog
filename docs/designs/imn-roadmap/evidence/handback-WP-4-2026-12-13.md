# IMN ROADMAP HANDBACK — WP-4 (2026-12-13)

**Status:** 20 / 21 items done; WP4-16 partial. PR to be opened; not merged.
**Session:** Claude Code (Sonnet 5.5). **Branch:** `imn/wp-4-readability`, from main `ebe84af`; work commit `4930ad1`.

## Completed
WP4-01…15, 17…21, and WP3-16 (owner approved retroactively). Evidence is on each roadmap item.

## Blocked or partial
- **WP4-16:** 10 glosses in 5 of 6 priority articles. `bitcoin-55130-who-bought-the-flush` already
  defines CVD. "perpetual", "liquidation" and "basis" have no IMN definition and were not glossed.

## Owner decisions needed
1. **G14 (Q5):** fails on `main` and on this branch for the same 56 articles (WP-3 chart titles
   lack allowlist entries). Add reviewed entries, or re-baseline G14?
2. **`updated` policy (Q4):** seven articles now show "Updated December 13, 2026". Veto if unwanted.
3. **WP4-16:** accept as partial, or supply definitions for the three terms.
4. **Takeaways:** the sentences are verbatim, but which three were picked is editorial judgment.

## Commands and outcomes (Windows, Python 3.14)
- `python build.py` — exit 0.
- `python -m unittest discover -s tests -p 'test_*.py'` — 141 tests pass (gate G1).
- `python tools/imn_quality_gate.py --mode enforce --checks G1-G14,G16` — PASS 14, FAIL 1 (G14).
  Output: `evidence/gate-WP-4.txt` (run before the commit, so it records HEAD `ebe84af`).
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
Review the PR and Netlify preview, decide the four items above, then merge. WP-5 waits for that.
