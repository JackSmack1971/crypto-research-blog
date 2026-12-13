# WP-0 evidence notes — 2026-12-12 (Windows 11, Python 3.14.3; CI uses 3.12 on Linux)

## Repo state
- Start: branch `wip/local-home-edits-pre-sync`, `git status --short` empty, no stash.
- `git fetch origin` exit 0; `git switch main`; `git pull --ff-only` 042d9a0 -> 3c91b7e
  (two commits past d30f722: a3b63a3 #62, 3c91b7e #43). `git merge-base --is-ancestor d30f722 HEAD` true.
- Branch for this WP: `imn/wp-0-preflight`.
- Not on main: f2fe604 and d0448cf (home page edits and home baselines) on the wip branch. Untouched.
- Second worktree `crypto-research-blog-imn-unlock` (c4272b0). Untouched.

## Catalog and live sitemap
- `content/articles.json`: 97 entries.
- Live sitemap: 105 URLs = 97 articles + home + methodology + 6 topic hubs.
  Catalog slugs not live: none. Live article slugs not in catalog: none.

## Build, tests, determinism
| Command | Result |
|---|---|
| `python3 build.py` (stdout redirected, default encoding) | exit 1: `UnicodeEncodeError` (cp1252) printing `→` at build.py:1565, after dist/ was written |
| `python3 -m unittest discover -s tests -p 'test_*.py'` (default encoding) | exit 1: Ran 83 tests, FAILED (errors=4), same cause |
| `PYTHONUTF8=1 python3 build.py` | exit 0, Built 97 notes |
| `PYTHONUTF8=1 python3 -m unittest discover -s tests -p 'test_*.py'` | exit 0, Ran 124 tests, OK |
| two builds + `diff -r` | NOT identical: only `feed.xml` `<lastBuildDate>` (build.py:1307 uses `datetime.now`) |
| `git diff --check` | clean |

The gate sets `PYTHONUTF8=1` for its own subprocesses. No source file was changed for either problem.

## Baseline metrics (`baseline.json`) against the roadmap review
| Metric | Review | Measured | Explanation |
|---|---|---|---|
| Articles | 97 | 97 | |
| With / without a figure | 75 / 22 | 83 / 14 | Measured = `<figure>` plus any non-hidden `<svg>`/`<img>` outside one. The 8 extra articles (aptos, avalanche, monday-76000, selling-pressure, midterms, institutional-adoption, mercado, while-clarity) do contain an image or inline SVG. |
| Visible bylines | 14 | 14 | |
| Takeaway-style openers | 7 | 7 | Same slugs as Appendix C |
| Reading times | 0 | 0 | |
| Paragraphs >=90 words / articles | 106 / 37 | 104 / 37 | Only `monad-scheduled-release-market-absorption` differs (4 vs 6); tokenisation |
| JSON-LD authors | Org 84, Bret 12, Jack 1 | same | |
| Distinct SVG chart colours | 329 (333 with 3-digit hex) | 333 | Literals in SVG paint/style attributes, hex 3+6 unexpanded. 325 six-digit only; 332 expanded; max 16 in one article |
| Ratchet value (stricter) | — | 350 | SVG colours plus page-CSS `fill/stroke/stop-color/flood-color`, hex expanded |

Body-rule first font: Georgia 68, var(--serif) 12, var(--sans) 7, Iowan Old Style 4, system-ui 3,
none 2, var(--cr-serif) 1. The review's split (system-ui 45, Georgia 26, Arial 21) used another
method; this one is what G10 reports.

## Gate
- `tools/imn_quality_gate.py` (stdlib). Hash in `gate-hashes.txt` (LF content, as committed).
- `--mode report` output: `gate-WP-0.txt` — PASS 5 (G1 G2 G5 G12 G14), FAIL 6 (G3 G4 G7 G8 G15 G16), SKIP 5.
- Negative test on a throwaway copy (`--root`): one SVG coordinate changed, one word added,
  `known-defects.json` changed, `tests/test_dates.py` deleted ->
  `--mode enforce --checks G5,G12,G14` reported FAIL 3/3, exit 1.
  Negative tests for the other checks are WP6-17.
- G5 compares fixtures to the baseline commit; intended changes must be listed in `allowed-slugs.txt`.
- G14 allows only replacements listed in `text-allowlist.json` and `.cr-takeaways` / `.cr-jumpnav` blocks.
- G13's "title is a finding sentence" test is a verb heuristic backed by the `chart-titles.csv` log.
- G12 covers numbers in SVG `<text>`, so chart titles and source footers added later belong in HTML, not SVG.

## Newly discovered (listed, not fixed)
1. Windows: build and tests fail with redirected output unless UTF-8 is forced.
2. `feed.xml` is not reproducible (blocks WP0-17 and G16).
3. 45 `svg[role=img]` use `aria-label` and have no `<title>` (G8 fails as the roadmap words it).
