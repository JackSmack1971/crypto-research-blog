# IMN ROADMAP HANDBACK — WP-3

Status: PAUSED_FOR_OWNER (review the PR preview before merge)
Session: 2026-12-13 · Agent: Claude Code (Sonnet 5.5) · HEAD before/after: 8a1806d / see PR · Branch: imn/wp-3-charts

Work packages: WP-0 [x] 18/18 · WP-1 [x] 24/24 merged · WP-2 [x] 16/16 merged · WP-3 [~] 23/24 · WP-4 0/21 · WP-5 0/17 · WP-6 0/24 (total 81/144)

Items completed this session: WP3-01 … WP3-15, WP3-17 … WP3-24
Items blocked [!]: WP3-16

## Owner decisions needed
1. **WP3-16: Tier 1 sign-off was not obtained before Tier 2.** You asked for the whole of WP-3 with one pause, so Tiers 2 and 3 followed. Tier 1 is its own commit (516697b). Default: review it together with the rest in this PR.
2. **117 chart titles are new reader-visible text.** Each is logged with its supporting sentence in `chart-titles.csv`. They were written by the agent from article text and data. Default: read them in the preview; flag any that overstate.
3. **9 charts in 7 articles have no data table (needs owner data).** pu55y-dormant-supply-two-second-exit #2; bitcoin-bottom-when-selling-stops-working #0; bitcoin-rebound-spot-demand #0, #1; institutional-adoption-token-demand #0; bitcoin-holding-up #0; bitcoin-buying-imbalance #2, #3; weft-first-week #0. Their point values are not stated in the article. These 7 articles are recoloured but not listed in `migrated.json` `charts`, so G9 and G13 do not hold them. Default: leave until you supply the values.
4. **`updated` is left unset** (D20), although titles, subtitles, sources and tables are new visible text. `tests/test_dates` forbids setting it today. Default: revisit in WP-4.

## Commands run and outcomes
- `python tools/imn_quality_gate.py --mode enforce --checks G1-G5,G9,G12,G13 --out …/gate-WP-3.txt` at 6687dfe → PASS 8, FAIL 0, SKIP 0. G1 covers build and unittest (135 tests).
- `python -m unittest discover -s tests` → Ran 135, OK.
- Intermediate Tier 3 commits 8674bc5 and da75bfa, each checked out in a local clone → same gate PASS 8, unittest 135 OK.
- Two builds → byte-identical. `git diff --check` → clean.
- G12 against the WP-0 chart-data fingerprints → PASS, 117 baseline SVGs. Recoloured charts keep identical data.
- Local Chromium screenshots at 320 px and about 900–1000 px → no horizontal overflow in the figures checked (sampled, not every screenful).

## Metrics before → after
- Distinct chart colours (G9): 350 → 11
- Migrated chart articles: 0 → 49 (100 charts held by G13)
- Charts with a takeaway title: 18 → 117 (previously axis-only 96, takeaway 18, missing 3 including the new chart)

## Changed files
- `assets/chart-palette.json`, `assets/design-system.css` (details rule), `tools/charts/`, `tests/test_chart_templates.py`
- `content/*.html`: chart paints, titles, subtitles, source footers, data tables; one new chart in strategy-metaplanet-mnav
- `tests/fixtures/content-signatures.json`: only slugs listed in `allowed-slugs.txt`
- `docs/designs/imn-roadmap/`: roadmap, `migrated.json`, style guide, evidence
- Not changed: `build.py`, `tools/imn_quality_gate.py`, `gate-thresholds.json`, `known-defects.json`, `metadata.json`, `netlify.toml`, workflows

## Wording changes (colour names only, in `wording-changes.md`)
Three captions or legends that named a colour that changed: fully-diluted-valuation-crypto, crypto-rebound-without-conviction, bitcoin-exhaustion-test.

## Chart faults that predated this work, fixed by paint only
- bitcoin-cycle-institutional-stress: an axis path rendered as a black triangle.
- crypto-rebound-without-conviction, bitcoin-monday-76000-pressure-test, when-risk-off-is-not-a-crisis, tokenomics, liquidity: low-contrast lines, bars or labels.

## Limitations
- The Strategy bridge (WP3-21) uses signed bars from zero, not a floating waterfall. `tools/charts/bars.py` gained an optional axis label and `total` flag.
- SVG chart text scales down with the chart, so it is small on a 320 px screen; the data table is the readable fallback. Not fixed here.
- Netlify preview visual review and any browser other than local Chromium: not done.
- One command of mine that would have removed a scratch folder outside the repository was blocked by a safety check and was not run; a new folder was used instead.

Fabrication check: chart values unchanged (G12); table values and titles come from article text or the chart's own labels; nothing estimated.
Visual baseline changes: none.
External actions taken: push of this branch and PR creation (authorized in the owner's WP-3 message). No merge, no deploy.
Next step proposed: WP-4 after this PR is merged.
