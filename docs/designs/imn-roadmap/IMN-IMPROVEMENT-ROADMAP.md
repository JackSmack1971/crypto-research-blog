# IMN Improvement Roadmap — coding-agent blueprint

**Publication:** Independent Market Notes (IMN) · canonical https://independent-market-notes.netlify.app/ · repo `JackSmack1971/crypto-research-blog` (branch `main`), Python stdlib `build.py` static generator.
**Source review:** "IMN reader review and competitor visual audit — 12 Dec 2026" (live fetch of all 97 sitemap articles + Glassnode, Coin Metrics, Galaxy, Bankless, Tokenomist, Kaiko, Blockworks/Messari).
**Prepared:** 12 Dec 2026 (America/Detroit, EST). **Executor:** a coding agent (Claude Code or Codex CLI) using `DOWNSTREAM-AGENT-KICKOFF-PROMPT.md`.
**Authority order:** owner instructions › repo `AGENTS.md` (and `CLAUDE.md` for navigator roles) › this roadmap. Report conflicts; do not resolve them silently.

## 0. Master Progress Tracker

| WP | Title | Status | Done / Total | Gate run | Branch | Commit(s) | Owner sign-off |
|---|---|---|---|---|---|---|---|
| [WP-0](#wp-0-preflight-baseline-capture--repo-sync) | Preflight, Baseline Capture & Repo Sync | [x] done | 18 / 18 | report 5/6/5; G1,G16 enforce PASS | imn/wp-0-preflight | 46cbdf7 | Q1 approved 2026-12-13 |
| [WP-1](#wp-1-live-site-hygiene--trust-fixes) | Live Site Hygiene & Trust Fixes | [x] done, merged (#63, 6bc0b4b) | 24 / 24 | PASS 9/9 | imn/wp-1-hygiene | c28adef, 7fdbec7 | merged by owner 2026-12-13 |
| [WP-2](#wp-2-unified-design-system--shared-stylesheet) | Unified Design System & Shared Stylesheet | [x] done, merged (#64, 8a1806d) | 16 / 16 | PASS 6, SKIP 1 (G11) | imn/wp-2-design-system | fe87bd9…3e7fc2d | needed |
| [WP-3](#wp-3-standardized-data-visualization--chart-color-system) | Standardized Data Visualization & Chart Color System | [x] done, merged (#65, ebe84af) | 24 / 24 | PASS 8, SKIP 0 | imn/wp-3-charts | 451ce6d…6687dfe | approved 2026-12-13 |
| [WP-4](#wp-4-editorial-scannability--general-audience-accessibility) | Editorial Scannability & General-Audience Accessibility | [x] done, merged (#66, c648f9e) | 21 / 21 | PASS 15, FAIL 0 | imn/wp-4-readability | 4930ad1… | merged by owner 2026-12-13 |
| [WP-5](#wp-5-site-ux-discovery--reader-navigation) | Site UX, Discovery & Reader Navigation | [x] done, merged (#67, e43bd20) | 17 / 17 | PASS 16, FAIL 0 | imn/wp-5-navigation | 6cf871c, 46905b7 | term list and definitions approved; merged by owner 2026-12-13 |
| [WP-6](#wp-6-automated-regression-suite--anti-gaming-verification-gate) | Automated Regression Suite & Anti-Gaming Verification Gate | [x] done, awaiting merge (#68) | 24 / 24 | PASS 16, FAIL 0 | imn/wp-6-verification | 3c413b3, 08c674e, 9c17384 | D10 test files added; merge needed |
| **Total** | | | **144 / 144** | | | | |

Status values: `[ ]` not started · `[~]` in progress · `[x]` done (verified) · `[!]` blocked / needs owner. Update this table and the item checkboxes after **every** item.

**Run log** (append one line per session): `YYYY-MM-DD HH:MM EST · agent · WP · items moved · gate result · HEAD`
- 2026-12-12 18:58 EST · Claude Code (Sonnet 5.5) · WP-0 · WP0-01…16, 18 done; 17 blocked (Q1) · gate report 5 PASS / 6 FAIL / 5 SKIP · base 3c91b7e (origin/main moved past d30f722 by #62, #43; catalog unchanged at 97). Roadmap moved from docs/ to docs/designs/imn-roadmap/.
- 2026-12-13 · Claude Code (Sonnet 5.5) · WP-0 · WP0-17 done, WP-0 18/18 · G1,G16 PASS · ec4618f
- 2026-12-13 · Claude Code (Sonnet 5.5) · WP-1 · WP1-01…24 done; paused for /about/ wording and push approval · gate PASS 9/9 · c28adef, 7fdbec7
- 2026-12-13 · Owner · /about/ wording approved as written; push and one combined WP-0/WP-1 PR approved; merge waits for owner preview check; new test files approved; Q4: leave `updated` unset, revisit the test in WP-4 · draft marker removed, allow_draft_about tightened to false · gate PASS 9/9
- 2026-12-13 · Owner · PR #63 merged (6bc0b4b); proceed with WP-2 on imn/wp-2-design-system, D6–D8 as approved with no per-tier pause; open a PR and pause before merge · Pages deploy success; production /, /about/ and one article HTTP 200
- 2026-12-13 · Claude Code (Sonnet 5.5) · WP-2 · WP2-01…16 done, 97/97 article styles migrated · gate PASS 6, FAIL 0, SKIP 1 (G11, needs WP-4) · fe87bd9…3e7fc2d
- 2026-12-13 · Owner · PR #65 merged; WP3-16 and chart titles approved; 9 table-less charts stay; address `updated` policy in WP-4; open a PR and pause before merge
- 2026-12-13 · Claude Code (Sonnet 5.5) · WP-4 · 20 done, WP4-16 partial · gate PASS 14, FAIL 1 (G14, pre-existing) · 4930ad1
- 2026-12-13 · Owner · hold PR #66; add WP-3 G14 entries, replace dek-repeating takeaways, `updated` approved, WP4-16 approved as complete (definitions to WP-5 glossary)
- 2026-12-13 · Claude Code (Sonnet 5.5) · WP-4 · 21/21, 64 takeaway bullets replaced · gate PASS 15, FAIL 0 · PR #66
- 2026-12-13 · Owner · PR #66 merged; do not merge the WIP branch, re-apply the two f2fe604 home page copy edits in WP-5; proceed with WP-5, open a PR and pause before merge
- 2026-12-13 · Claude Code (Sonnet 5.5) · WP-5 · 16/17, WP5-07 awaits term-list approval · gate PASS 16, FAIL 0 · 6cf871c
- 2026-12-13 · Owner · approved the 3 new definitions and 7-term list; mark WP-5 17/17; make Start here cards compact on mobile
- 2026-12-13 · Claude Code (Sonnet 5.5) · WP-5 · 17/17, compact mobile rows · gate PASS 16, FAIL 0 · 46905b7
- 2026-12-13 · Owner · PR #67 merged; proceed with WP-6, no new tests/test_*.py in CI or Netlify without sign-off; open a PR and pause before merge
- 2026-12-13 · Claude Code (Sonnet 5.5) · WP-6 · 23/24, WP6-19 awaits D10 sign-off · gate PASS 16, FAIL 0 · 3c413b3
- 2026-12-13 · Owner · add the two drafted tests under tests/, finish WP-6 as 144/144, push to PR #68, pause before merge
- 2026-12-13 · Claude Code (Sonnet 5.5) · WP-6 · 24/24, "Latest" link restored, footer browser test updated · gate PASS 16, FAIL 0; 27/27 broken copies fail · 08c674e, 9c17384

---

## 1. Goal & Non-Goals

**Goal.** Raise IMN's reader impact to match or beat the competitor set on packaging while keeping its lead on evidence discipline: fix every live trust defect, give the site one design and chart language, make articles skimmable for a general crypto reader, and guide new readers to the best explainers — all verified by checks that cannot be gamed.

**In scope.** Local source edits in the repo (`build.py`, `assets/`, `content/`, `tests/`, `tools/`, `docs/`), local builds, local commits on per-WP branches, local preview, evidence files.

**Non-goals / hard boundaries.**
- No push, PR, merge, deploy, Netlify/GitHub setting change, or production config change without the owner's explicit approval for that exact action. A push to `main` triggers Netlify and GitHub Pages — it is publication.
- No fabricated data: no invented prices, figures, dates, sources, quotes, statistics, chart series, takeaways or "as of" dates. Every new chart value, takeaway bullet and title must trace to text/data already in the article (or owner-supplied data).
- No changes to article claims, numbers, conclusions or links beyond the exact edits listed here.
- No new runtime dependencies, web fonts, CDNs, trackers, ads, external scripts or embeds. `build.py` stays Python-stdlib-only. No new CI gates without approval.
- No changes to URLs, slugs, `site.json` `url`/`rss_guid_origin`, RSS GUIDs, or removal of RSS/sitemap/robots/404.
- No personal portfolio, holdings, positions, balances, orders, cost bases or performance anywhere (About page describes the publication, not the person).
- No new articles, and no rewriting of the voice of existing articles.

---

## 2. Verified Current State (as of 12 Dec 2026)

### 2.1 Repo vs live sync (important)
| Item | Value | Evidence |
|---|---|---|
| Upstream `origin/main` HEAD | `d30f722` "Add missing article stylesheet to GameStop bitcoin loss-claims article" (12 Dec 2026 10:48 EST) | `git ls-remote` + GitHub compare |
| Box clone `/workspace/blogrepo` HEAD | `1d3c358` "Publish WLFI collateral problem investigation" (1 Dec 2026 09:35 EST), clean tree | `git log -1`, `git status` |
| Gap | box clone is **44 commits behind**; 73 vs 97 articles; 25 added content files (24 articles + `content/pages/methodology.html`); upstream also changed `AGENTS.md`, `build.py` (1503 → 1570 lines; adds `STATIC_PAGES`/`render_static_page()`), `content/articles.json`, fixtures, and added `tests/test_methodology_page.py` | GitHub compare 1d3c358...main |
| Upstream catalog | 97 entries = 97 live sitemap articles; 0 entries missing featured image | upstream `content/articles.json` |
| Instruction | **Pull latest `main` and re-scan the live article set in WP-0 before editing.** Do not use the stale box clone. | — |

The 24 live articles absent from the stale clone: `ai-and-cryptography`, `ai-power-demand-bitcoin-miners`, `apecoin-billion-token-illusion`, `apro-rally-liquidity`, `arkm-value-capture`, `bitcoin-at-the-50000-fault-line`, `bitcoin-exchange-outflow-custody`, `blur-liquidity-illusion`, `does-global-liquidity-lead-bitcoin`, `does-hanukkah-move-crypto-markets`, `espresso-quantum-safe-bitcoin-unlock-risk`, `gamestop-bitcoin-exit-loss-claims`, `initia-recovery-premium`, `iren-ai-funding-gap`, `moonriver-liquidity-after-chain-shutdown`, `nmr-staking-demand-or-fund-illusion`, `opcat-wbtc-hidden-liquidity-risk`, `pu55y-dormant-supply-two-second-exit`, `second-unlock-supply-transmission`, `spark-buyback-capital-surplus`, `strategy-metaplanet-mnav`, `tokenized-stock-sellable-float`, `xten-scarcity-custody-demand`, `zetachain-migration-liquidity-shock`.

### 2.2 Evidence table (live audit of 97 articles + repo inspection)
| # | Finding | Exact evidence | Severity | WP |
|---|---|---|---|---|
| F01 | Broken hero image | `/pu55y-dormant-supply-two-second-exit/` shows "Illustration unavailable. The original image file is required at the referenced asset path." (`onerror` fallback, source ~line 94) | High | WP-1 |
| F02 | Leaked internal workflow text | `/minelius-bundles-are-not-ownership-proof/`: "The original PROMPT ZERO v3 A–G dossier and READY figure handoff were unavailable…" (source ~line 41) | High | WP-1 |
| F03 | Legacy publication name | `/aptos-unlock-calendar-discrepancy/` byline (line 24) + footer (line 76) "ARTOfficial Intelligence"; footer also says "Publication URL and social-sharing image URL are to be resolved by the site publisher." | Medium | WP-1 |
| F04 | Legacy publication name (found in sweep) | `/nmr-staking-demand-or-fund-illusion/` masthead (line 21) + "© 2026 ARTOfficial Intelligence" (line 119) | Medium | WP-1 |
| F05 | Legacy publication name (from PLAN.md, still live) | `/crypto-buybacks/` "THE VALUE LEDGER" (lines 12, 121); `/bitcoin-open-interest-filter-test/` (line 63) and `/institutional-adoption-token-demand/` (line 67) "Crypto Research ·" | Medium | WP-1 |
| F06 | `/about/` 404 | live 404; `/methodology/` now 200 (upstream `content/pages/methodology.html`); homepage does not link /about/ | Medium | WP-1 |
| F07 | Inconsistent bylines | visible bylines on 14/97 (Bret Tousignant 12, Jack Smack 2); 83 none; JSON-LD author: Organization 84, Person "Bret Tousignant" 12, Person "Jack" 1 (`bitcoin-holding-up` meta author) | Medium | WP-1 |
| F08 | Soft internal jargon in public text | "Prompt Zero frozen dataset" (ETF flows article), "analytic handoffs" (`bitcoin-55130-who-bought-the-flush`), "research dossier" (tokenomics fundamentals, wallet ownership), "market dossier" (`bitcoin-monday-76000-pressure-test`) | Low | WP-1 (owner) |
| F09 | Featured images | upstream 97/97 have catalog image fields (PLAN.md's "13 missing" is stale) | Resolved — verify | WP-1 |
| F10 | No shared article styling | 97/97 articles ship their own `<style>`; first font choice: system-ui 45, Georgia 26, Arial 21, var(--serif) 20, var(--sans) 8, others | High | WP-2 |
| F11 | Chart colour sprawl | 329 distinct chart colours across the 97 per-article stylesheets/SVGs (review method; a recount incl. 3-digit hex gives 333); up to 16 colours in one article | High | WP-3 |
| F12 | Axis-only chart titles | most chart titles describe axes, not the finding; takeaway titles only in a few (e.g. "One price, two valuations"; "Evidence confidence falls as claims move from transfers toward identity"); 56 articles carry inline SVG, 42 with SVG title text | High | WP-3 |
| F13 | Thin visuals | 75/97 have ≥1 figure, 22 have none; distribution 0:22 · 1:17 · 2:16 · 3:15 · 4:8 · 5+:19 (Glassnode WoC 15 figures, Galaxy leverage report 35) | Medium | WP-3 |
| F14 | No up-front summary | only 7/97 open with a Key findings / Bottom line style block although every article has ≥6 H2s | High | WP-4 |
| F15 | No reading time / data-as-of header | reading time on 0/97; `updated` catalog field used by 0 entries | Medium | WP-4 |
| F16 | Long paragraphs | median 52.3 words/paragraph (Bankless 31, Coin Metrics 45–46, Glassnode 50–56, Galaxy 66); 37 articles have ≥1 paragraph ≥90 words, 106 such paragraphs | Medium | WP-4 |
| F17 | Jargon density | `bitcoin-selloff-leverage` ~36 derivatives terms / 1,000 words (site high), `bitcoin-selling-pressure-investigation` 32.5 with 0 figures | Medium | WP-4 |
| F18 | Template feel | `stablecoin-dry-powder-what-supply-measures`: dek repeated as first paragraph; H2s "The claim and scope", "Evidence and method"; 0 figures | Medium | WP-4 |
| F19 | Length/difficulty | `crypto-due-diligence-checklist` 4,711 words, Flesch 21 (site low; site median 35) | Medium | WP-4 |
| F20 | Table overload | `does-hanukkah-move-crypto-markets` 14 tables, 8 figures, 135-word paragraph | Low | WP-4 |
| F21 | Walls of text | `pu55y-dormant-supply-two-second-exit` 14 paragraphs ≥90 words, longest 136 | Medium | WP-4 |
| F22 | Missing obvious chart | `strategy-metaplanet-mnav` strong "Bottom line" but 0 figures for a ratio story (bar bridge) | Low | WP-3 |
| F23 | Text-only homepage | homepage 1 image, 0 charts; cards have no thumbnail/sparkline; featured slug `deepbook-supply-transparency` | Medium | WP-5 |
| F24 | No guided entry | no "Start here" for the standout explainers; no glossary | Medium | WP-5 |
| F25 | Inconsistent footers | 79 distinct article footers, 14 empty; disclosure placement varies | Low | WP-5 |
| F26 | Visual-type gaps vs competitors | none: indicator status board, ranked leaderboard, regression panels (in tables), embedded social proof; rare: historical analogue overlays; strength to keep: mechanism/evidence diagrams | Medium | WP-3/WP-5 |
| F27 | Strengths to preserve | first-person investigator voice; "What would change my view" endings (16 articles with a counter-view section); "Questions readers ask" (28); dated provenance lines; accessible inline SVG with title/desc | — | Invariants |

### 2.3 Scorecard baseline (reviewer scores 1–5, re-score in WP-6)
Re-scored 2026-12-13: see `evidence/scorecard-WP-6.md`.
| Dimension | IMN | Glassnode | Coin Metrics | Galaxy | Bankless | IMN target |
|---|---|---|---|---|---|---|
| Hook and lede | 4 | 4 | 3 | 3 | 4 | 4–5 |
| Plain-English jargon | 3 | 3 | 3 | 2 | 5 | 4 |
| Scannability | 2 | 4 | 4 | 3 | 5 | 4 |
| Up-front summary | 2 | 5 | 5 | 4 | 3 | 5 |
| Takeaway chart titles | 2 | 5 | 3 | 2 | 1 | 5 |
| Visual consistency | 1 | 5 | 4 | 4 | 3 | 4–5 |
| Trust signals | 2 | 4 | 4 | 4 | 4 | 4–5 |
| Sourcing depth | 5 | 3 | 4 | 4 | 3 | 5 (keep) |

Benchmarks from the review: Glassnode chart titles are finished sentences ("Bitcoin Broke Its 2024 Support and Fell Below the Realized Price"; "Past Crashes Flushed Leverage, This One Added to It"; "After Most Crashes, Bitcoin Retested the Low and Ranged for Two Months"; "Everyone Who Bought in the Past Year Is Under Water"), Executive Summary up top, 7–8 min read labels, "Live Chart" links. Coin Metrics and Galaxy open with Key Takeaways. Bankless uses inline glosses and a 5 min read label. Competitor access limits: messari.io redirects to Blockworks Intel (paywalled), research.kaiko.com is a login, Tokenomist returns 403 to direct fetch (dashboard only), Delphi body is members-only — treat those as unverified benchmarks.

### 2.4 Reconciliation with `/workspace/output/seo-leftovers/PLAN.md` (baseline e020dec, 19 Nov)
| PLAN.md item | Status now | Handled in |
|---|---|---|
| WP1 `/methodology/` | Done upstream (commits b695a10, f396ccd, merged via PR #48; `render_static_page`) | — verify only (WP-1) |
| WP1 `/about/` | Still 404 | WP-1 (reuse `STATIC_PAGES` pattern, not PLAN's `render_about()`) |
| WP2 identity links everywhere | Partly (methodology linked; about not) | WP-1 step 6, WP-5 |
| WP3 foreign names (4 files) | All 4 still live + **new 5th file** `nmr-staking-demand-or-fund-illusion` + aptos "to be resolved" placeholder | WP-1 |
| WP4 author for `bitcoin-holding-up` | Still Person "Jack" | WP-1 (D1, default = PLAN D3) |
| Non-goal "13 of 47 missing featured images" | Resolved (97/97) | WP-1 verify |
| D1–D3 defaults | Carried over as D2, D3, D1 below | §4 |
**Rule:** this roadmap supersedes PLAN.md. Do not execute PLAN.md separately; its line numbers referenced `build.py` at e020dec and are stale.

### 2.5 Repo facts the agent must rely on
- Build: `python3 build.py` → `dist/` (never hand-edit `dist/`). Tests: `python3 -m unittest discover -s tests -p 'test_*.py'`. Preview: `python3 -m http.server -d dist`.
- Netlify (`netlify.toml`): build `python3 build.py && python3 -m unittest discover -s tests -p 'test_*.py'`, publish `dist`. GitHub Actions `.github/workflows/pages.yml`: build + content-check on PR/push; deploy Pages on `main` only.
- `verify()` in `build.py` dies if article "body text changed during the build" → new reader chrome (byline, reading time) must go in the generator bar/chrome, not into compared body text.
- Content integrity: `tests/test_content_integrity.py` + `tests/signatures.py` + `tests/fixtures/content-signatures.json` / `metadata.json`; refresh only with `python3 scripts/refresh_fixtures.py` after intentional edits, then review the diff. `tests/fixtures/known-defects.json` must not gain entries.
- Existing tests: `test_article_schema, test_collaboration, test_content_integrity, test_dates, test_editorial_design, test_featured_images, test_friction, test_image_structure, test_missing_routes, test_related_links, test_rss_stability, test_scroll_regions, test_seo_templates, test_site_structure, test_title_convention` (+ upstream `test_methodology_page`).
- Optional local browser suite: `tests/visual.spec.ts` via `npm run test:browser` (Playwright) — never a publication gate; baselines in `visual-baselines/`.
- Taxonomy (`AGENTS.md` rule 4): topics `bitcoin, market-structure, liquidity, tokenomics, protocol-research, risk-verification`; research types `market-snapshot, investigative-analysis, token-due-diligence`. Adding catalog fields/values = generator + UI + tests + fixtures change → stop-and-ask.
- No `prefers-color-scheme` exists in `design-system.css` or any article: the site is light-only today.

---

## 3. Invariants & Guardrails (must never break)

1. **URLs:** every URL in the WP-0 sitemap baseline still resolves; no slug renames; no redirects removed; canonical host and RSS GUID origin unchanged.
2. **Catalog integrity:** `content/articles.json` keeps all 97 entries, order, and schema; edit entries in place, never replace the file; only approved fields added.
3. **Factual fidelity:** no change to any number, date, source, quote, chart value or conclusion. Recoloured charts must keep an identical SVG data fingerprint (G12). Paragraph splits change no words (G14).
4. **No fabrication:** takeaways, chart titles, "data as of" lines, glossary definitions and new charts derive only from existing article text/data or owner-supplied material, with the supporting sentence logged.
5. **Readability:** light-mode contrast meets WCAG 2.2 AA (text 4.5:1, graphics 3:1). Dark mode is not supported today; if added (D11) it must also meet AA.
6. **Mobile:** no horizontal page overflow at 320/390/768 px; tables scroll in wrappers; SVGs scale via `viewBox`.
7. **Accessibility:** one h1 per page, unique ids, alt text, SVG title/desc, keyboard focus, JS-off access to all archive links, scroll-region labels.
8. **Build contracts:** `python3 build.py` and the unit suite pass; builds are deterministic; stdlib only; no root-absolute links (GitHub Pages project path).
9. **Tests are not weakened:** never delete/skip/loosen tests, add `known-defects.json` entries, raise screenshot tolerance or regenerate fixtures to hide unintended changes.
10. **Privacy:** no personal portfolio, balances, positions, orders, cost bases, allocation or performance; no personal details on /about/.
11. **External actions:** no push/PR/merge/deploy/config change without explicit owner approval for that action.
12. **Voice:** keep the first-person investigator voice, "What would change my view" endings, "Questions readers ask" sections and dated provenance lines.

---

## 4. Owner Decisions & Defaults (stop-and-ask triggers)

| ID | Decision | Default if owner is silent | Stop and ask when |
|---|---|---|---|
| D1 | Byline / author policy | Visible byline on all 97 via generator chrome; keep the 14 existing named bylines (Bret Tousignant 12, Jack Smack 2); others show "Independent Market Notes"; JSON-LD author = visible byline; `bitcoin-holding-up` "Jack" → publication (PLAN D3). Never invent person names. | Owner wants one person name everywhere, or a name not already on the site |
| D2 | `/about/` copy | Agent drafts neutral publication-level copy from `site.json` description + methodology page, marked `<!-- DRAFT: owner review -->` (PLAN D1) | Before any push; any personal detail requested |
| D3 | Legacy-name fix method | Option A: edit the 5 source files + reviewed fixture refresh (PLAN D2) | Fixture diff touches an unlisted slug |
| D4 | Reword leaked internal text | minelius sentence → neutral provenance note keeping the validation claim (wording shown for approval); soft items (F08) listed only | Any wording that alters a factual claim |
| D5 | pu55y hero | Restore original asset from git history if it exists; else remove the dead image + fallback; no generated substitute | Owner wants new artwork |
| D6 | Chart/brand palette lock | Anchor on `--cr-ink #211b30` + `--cr-accent #6c36c9`; agent proposes secondary, negative, muted, grid + 5-step ramp with contrast report | **Always stop** for approval before applying to any article |
| D7 | Legacy migration scope (CSS, charts, takeaways) | Tiered: T1 = 7 standouts; T2 = 7 hold-backs + 2 honourable mentions; T3 = remaining in batches ≤15. Written owner confirmation per tier (overrides AGENTS.md rule 2 "do not rewrite historical articles to improve design unless expressly requested") | Before each tier |
| D8 | Key Takeaways content | Extractive 3 bullets + optional plain-English "What this means for you", each mapped to a source sentence | Before committing each tier |
| D9 | Chart title rewrites / new charts | Takeaway titles supported by chart data + article text; new charts only from in-article data | Before committing each tier; when data is missing |
| D10 | Wiring new tests/gate into Netlify/CI | Gate stays a standalone tool; new `tests/test_*.py` files only after approval (they auto-run in Netlify/CI) | Before adding any auto-discovered test or touching `netlify.toml`/`pages.yml` |
| D11 | Dark mode | Out of scope | Owner requests it |
| D12 | Visual baseline updates (`visual-baselines/*.png`) | Only reviewed targets via documented command | Any homepage/article baseline change |
| D13 | Glossary + optional difficulty field | Static `/glossary/` page; no new catalog field | Adding a catalog field or taxonomy value |
| D14 | Market Snapshot status board | Template only; populated only from an article's own dated data; no live feeds | Any live data/external script |
| D15 | Chart-led OG cards / homepage thumbnails | Thumbnails use existing featured images; OG artwork unchanged | Replacing featured artwork |
| D16 | Embedded social proof | Out of scope (no external embeds/scripts); static cited blockquotes allowed | Any embed |
| D17 | Push / PR / merge / deploy | Never without explicit approval naming the action | Always |
| D18 | Paragraph splitting | Allowed within approved tiers; words unchanged | A split needs rewording |
| D19 | Splitting `crypto-due-diligence-checklist` into multiple URLs | No split; add summary + jump nav | Owner wants a series |
| D20 | `updated` date on edited articles | Set `updated` only when reader-visible article text changed beyond chrome/components | Unclear whether a change is "genuine revision" |

Also stop when: AGENTS.md/CLAUDE.md conflict with a step; the tree has foreign changes; any test must change to pass; `build.py` diff for one WP exceeds ~300 lines; a new defect or foreign name appears (list it, fix only if in a WP's scope); required data is not in the article; any check can only pass by weakening it.

### 4.1 Owner decisions from the kickoff message (2026-12-12; these override the defaults above)
| ID | Decision | Replaces |
|---|---|---|
| D1 | "By Bret Tousignant, Lead Quant Researcher" on every article; JSON-LD Person and author meta to match; every "Jack"/"Jack Smack" byline or author field becomes Bret Tousignant (closed). Prose is not replaced. | D1 default; WP1-07 wording; WP1-19 "preserve 14 named bylines exactly" |
| D2 | Neutral publication copy; DRAFT marker removed only after owner OKs the wording | — |
| D3 | Option A | — |
| D4 | Neutral provenance note; also remove AI/prompt/handoff/dossier mentions (F02 and six F08 items); wording shown in PR body | D4 "list only", WP1-12 |
| D5 | Restore pu55y hero from history, else generate an editorial image (not a chart, no numbers) | D5 default; WP-1 step 1 |
| D6 | Agent proposes and applies the palette | D6 "always stop" (see Q3) |
| D7, D8 | T1–T3 approved, batches ≤15; takeaways extractive with evidence log, no per-tier review | D7/D8 per-tier confirmation (see Q3) |
| D9–D16, D18–D20 | As stated in the kickoff message (tests may be added; netlify.toml and pages.yml untouched; dark mode only if it passes everywhere) | D10, D11 |
| D17 | Push, PR, merge, deploy authorized: branch per WP → PR → CI green → merge → confirm Netlify | §1 non-goal 1, §3.11 |

### 4.2 Conflicts recorded and open questions
- CLAUDE.md casts Claude as navigator, not driver. The owner's message assigns implementation, and owner messages rank first. No action needed.
- AGENTS.md rules 2 and 5 restrict design rewrites and inserted hero images. D7 and D5 are the express requests those rules require.
- **Q1 (closed 2026-12-13):** `lastBuildDate` now comes from the newest catalog `updated`/`date`.
- **Q2 (closed 2026-12-13):** leave wip/local-home-edits-pre-sync untouched; show a diff summary of its two commits before starting WP-5.
- **Q3 (closed 2026-12-13):** follow D6–D8. Pause only for /about/ wording, and before any push, merge to main or deploy (this narrows D17).
- **Q4 (resolved 2026-12-13, WP-4; approved by the owner 2026-12-13):** `updated` marks a change to an article's own body sentences. Reader chrome, takeaway boxes, glosses, headings, chart titles, data tables and paragraph breaks do not count. Set on the six articles whose provenance wording changed in WP-1 and on `stablecoin-dry-powder-what-supply-measures`. `tests/test_dates.py` lists every shipped value.
- **Q5 (resolved 2026-12-13):** owner asked for reviewed allowlist entries, baseline unchanged. 250 WP-3 entries added to `evidence/text-allowlist.json`; review in `evidence/g14-wp3-entries.md`. G14 passes.
- **Owner note (2026-12-13):** use `PYTHONUTF8=1` on Windows, no encoding refactor. G8 accepts `aria-label` or `<title>` on legacy SVGs; new or migrated charts require `<title>`.

---

## 5. Ordered Work Packages

Order follows dependency and ROI: hygiene (cheap, high trust) → shared design layer → chart system (needs tokens) → editorial blocks (need components) → discovery (needs pages/components) → gate hardening. The gate from WP-0 runs after **every** WP.

### WP-0: Preflight, Baseline Capture & Repo Sync

**Objective.** Start from the real current `main`, prove the baseline builds and passes, record every metric this roadmap will change (so improvements are measured, not asserted), and stand up the report-only quality gate that every later WP must run.

**Owner decisions involved.** None (read-only + new tooling).

**Exact target files / patterns.**
`AGENTS.md`, `CLAUDE.md`, `README.md`, `build.py`, `site.json`, `content/articles.json`, `content/*.html`, `content/pages/`, `assets/design-system.css`, `tests/*.py`, `tests/fixtures/*.json`, `scripts/refresh_fixtures.py`, `netlify.toml`, `.github/workflows/pages.yml`. New: `tools/imn_quality_gate.py` (stdlib only), `docs/designs/imn-roadmap/evidence/` (baseline JSON + notes).

**Implementation steps.**
1. Read `AGENTS.md` and `CLAUDE.md` in full. They outrank this roadmap; if they conflict, record the conflict in §4 and stop on that item.
2. Run `git status --short`, `git branch -vv`, `git log -1`. If the tree is dirty with someone else's work, stop (do not stash, reset or clean).
3. `git fetch origin && git switch main && git pull --ff-only`. Expected: HEAD at or after `d30f722` (12 Dec 2026 10:48 EST). The stale box clone `/workspace/blogrepo` is at `1d3c358` (1 Dec) with 73 articles; upstream has 97. Never work from the stale clone.
4. Confirm counts: `python3 -c "import json;print(len(json.load(open('content/articles.json'))))"` → 97 (if different, re-scan: the live site may have gained articles; update §2 numbers in place and note it).
5. Re-scan the live set: fetch `https://independent-market-notes.netlify.app/sitemap.xml` and compare its article URLs to the catalog slugs. Record diffs.
6. Baseline: `python3 build.py` and `python3 -m unittest discover -s tests -p 'test_*.py'`; record exit codes and the test count (a zero-test run is a failure).
7. Save `dist/sitemap.xml` URL list, per-article metrics (paragraph lengths, H2s, figures, SVG colours, font families, byline/JSON-LD author, footer text, presence of takeaway block, reading time) to `docs/designs/imn-roadmap/evidence/baseline.json`.
8. Snapshot every article's SVG "data fingerprint" (all numbers inside `<text>` nodes and geometry attributes `d, x, y, x1..y2, width, height, cx, cy, r, points`, excluding `fill/stroke/style/class`) to `evidence/svg-data-fingerprint.json`. WP-3 uses this to prove recolouring did not change data.
9. Create `tools/imn_quality_gate.py` in **report mode** implementing checks G1–G16 from WP-6 (as far as possible now). Each check prints PASS/FAIL/REPORT with counts. Record its sha256 in `evidence/gate-hashes.txt`.
10. Create a working branch per WP (e.g. `imn/wp-1-hygiene`). Commits stay local until the owner approves a push.

**Checklist** (18 items)
- [x] **WP0-01** Read AGENTS.md and CLAUDE.md fully; conflicts with this roadmap logged in §4\
  Evidence: §4.1–4.2 record the conflicts and which authority applies · Commit: 46cbdf7
- [x] **WP0-02** Tree clean and on main; no foreign uncommitted work disturbed\
  Evidence: `git status --short` empty; `git switch main` exit 0 (evidence/wp0-notes.md, Repo state) · Commit: 46cbdf7
- [x] **WP0-03** `git pull --ff-only` done; HEAD recorded (expected ≥ d30f722)\
  Evidence: `git pull --ff-only` exit 0, 042d9a0→3c91b7e; d30f722 is an ancestor · Commit: 46cbdf7
- [x] **WP0-04** Catalog count verified (expected 97); if different, §2 updated in place\
  Evidence: catalog length 97; §2 counts unchanged · Commit: 46cbdf7
- [x] **WP0-05** Live sitemap re-scanned; catalog vs live slug diff recorded (expected: none)\
  Evidence: live sitemap 105 URLs; 0 article slugs differ either way (evidence/wp0-notes.md) · Commit: 46cbdf7
- [x] **WP0-06** Baseline `python3 build.py` exit code recorded\
  Evidence: `python3 build.py` exit 1 (cp1252 print) · `PYTHONUTF8=1 python3 build.py` exit 0 · Commit: 46cbdf7
- [x] **WP0-07** Baseline unittest run: exit code + non-zero test count recorded\
  Evidence: `PYTHONUTF8=1 python3 -m unittest discover -s tests -p 'test_*.py'` exit 0, Ran 124 tests, OK · Commit: 46cbdf7
- [x] **WP0-08** Pre-existing failures (if any) listed as pre-existing, not fixed silently\
  Evidence: evidence/wp0-notes.md, Newly discovered (3 items; none fixed) · Commit: 46cbdf7
- [x] **WP0-09** `evidence/baseline.json` written with all per-article metrics\
  Evidence: `python3 tools/imn_quality_gate.py --write-baseline` exit 0 → evidence/baseline.json · Commit: 46cbdf7
- [x] **WP0-10** Baseline sitemap URL list saved (`evidence/sitemap-baseline.txt`)\
  Evidence: evidence/sitemap-baseline.txt (105 URLs) · Commit: 46cbdf7
- [x] **WP0-11** SVG data fingerprint saved (`evidence/svg-data-fingerprint.json`)\
  Evidence: evidence/svg-data-fingerprint.json (117 SVGs; G12 PASS) · Commit: 46cbdf7
- [x] **WP0-12** Baseline counts reproduced: 97 articles, 75 with ≥1 figure, 22 with none, 14 visible bylines, 7 takeaway-style openers, 0 reading times, 37 articles / 106 paragraphs ≥90 words (differences explained)\
  Evidence: bylines 14, openers 7, reading times 0, long-paragraph articles 37 match; figures 83/14 and paragraphs 104 differ, explained in evidence/wp0-notes.md · Commit: 46cbdf7
- [x] **WP0-13** Baseline distinct chart colour count recorded with the counting method (review reported 329; a 3-digit-hex-inclusive recount gave 333)\
  Evidence: 333 SVG colours (3+6 hex) reproduced; 325 six-digit; 350 with CSS paint (evidence/wp0-notes.md) · Commit: 46cbdf7
- [x] **WP0-14** `tools/imn_quality_gate.py` created (stdlib only) in report mode; sha256 recorded\
  Evidence: `sha256sum tools/imn_quality_gate.py` → evidence/gate-hashes.txt; negative test FAIL 3/3, exit 1 · Commit: 46cbdf7
- [x] **WP0-15** Gate run on baseline; output saved to `evidence/gate-WP-0.txt`\
  Evidence: `… --mode report --out …/gate-WP-0.txt` exit 0: PASS 5, FAIL 6, SKIP 5 · Commit: 46cbdf7
- [x] **WP0-16** Optional: local Playwright screenshots of home + the 7 standout articles at 390/768/1440 saved, or marked not_run with reason\
  Evidence: not_run: optional; browser capture is reproducible from 3c91b7e if WP-2 needs before/after images · Commit: 46cbdf7
- [x] **WP0-17** Two consecutive builds byte-identical (`diff -r`) recorded\
  Evidence: baseline differed in feed.xml; after the fix `diff -r` of two builds prints nothing and `… --mode enforce --checks G1,G16` exit 0 (125 tests; evidence/gate-WP-0-determinism.txt) · Commit: ec4618f
- [x] **WP0-18** Master Progress Tracker updated; WP-0 commit hash recorded\
  Evidence: §0 tracker and run log updated; commit hash recorded · Commit: 46cbdf7

**Verification command / acceptance criteria.**
```bash
git log -1 --format='%H %cd'            # ≥ d30f722
python3 build.py; echo "build=$?"
python3 -m unittest discover -s tests -p 'test_*.py' 2>&1 | tail -3   # "Ran N tests ... OK", N>0
python3 tools/imn_quality_gate.py --mode report --out docs/designs/imn-roadmap/evidence/gate-WP-0.txt
cp -r dist /tmp/imn-a && python3 build.py && diff -r /tmp/imn-a dist && echo DETERMINISTIC
```
Acceptance: all of the above recorded verbatim in the evidence notes; baseline numbers match §2 or the differences are explained.

**WP exit rule.** All items `[x]` (or `[!]` with an owner-acknowledged reason), gate output saved, tracker updated, local commit made. Do not start the next WP until the gate for this WP passes.

---

### WP-1: Live Site Hygiene & Trust Fixes

**Objective.** Remove every reader-visible defect and identity inconsistency found on 12 Dec 2026: broken hero, leaked pipeline text, foreign publication names, the /about/ 404, inconsistent bylines/authors, and confirm featured-image coverage. Supersedes WP1–WP4 of `/workspace/output/seo-leftovers/PLAN.md` (see §2.4 reconciliation).

**Owner decisions involved.** D1, D2, D3, D4, D5, D17

**Exact target files / patterns.**
- `content/pu55y-dormant-supply-two-second-exit.html` (fallback text at ~line 94; `onerror` handler swaps in "Illustration unavailable…")
- `content/minelius-bundles-are-not-ownership-proof.html` (~line 41: "The original PROMPT ZERO v3 A–G dossier and READY figure handoff were unavailable…")
- `content/aptos-unlock-calendar-discrepancy.html` (line 24 byline "ARTOfficial Intelligence"; line 76 footer "ARTOfficial Intelligence · … Publication URL and social-sharing image URL are to be resolved by the site publisher.")
- `content/nmr-staking-demand-or-fund-illusion.html` (line 21 masthead "ARTOfficial Intelligence"; line 119 "© 2026 ARTOfficial Intelligence…")
- `content/crypto-buybacks.html` (line 12 header "THE VALUE LEDGER"; line 121 footer)
- `content/bitcoin-open-interest-filter-test.html` (line 63 footer "Crypto Research ·")
- `content/institutional-adoption-token-demand.html` (line 67 footer "Crypto Research ·")
- `content/bitcoin-holding-up.html` (line 8 `<meta name="author" content="Jack">` → JSON-LD Person "Jack")
- `build.py`: `STATIC_PAGES` + `render_static_page()` (already serves `/methodology/` from `content/pages/methodology.html`); add `about`. `article_bar()` (line ~642) for the byline chrome; `article_posting()` (~454) for JSON-LD author; `render_sitemap()`; `render_home()`/`render_404()`/`render_topic_hub()` for nav/footer links.
- New: `content/pages/about.html`, `tests/test_about_page.py` (pattern: `tests/test_methodology_page.py`).
- Fixtures: `tests/fixtures/content-signatures.json`, `tests/fixtures/metadata.json` via `python3 scripts/refresh_fixtures.py` only.
Line numbers are from upstream `d30f722`; re-locate by string search before editing.

**Implementation steps.**
1. **Broken hero (pu55y).** Search git history for the referenced asset (`git log --all -- '<asset path>'`). If the original file exists, restore it at the referenced relative path and validate it (`image_validation.py` rules). If not, follow D5: remove the dead `<img>`/fallback pair so no "Illustration unavailable" text can render. Never substitute generated art that looks like data.
2. **Leaked pipeline text (minelius).** Replace only the internal-workflow sentence with a reader-facing provenance note that keeps the factual claim (the two figures were validated against the direct sources named in the article) — wording per D4. Do not touch the figures or numbers.
3. **Legacy publication names.** Run the full sweep (`grep -rnE "ARTOfficial|VALUE LEDGER|Crypto Research ·|to be resolved by the site publisher" content/`). Replace each publication name with "Independent Market Notes" (D3 option A). Remove the aptos "to be resolved by the site publisher" sentence. Keep dates, research cutoffs and disclaimers verbatim. Any additional name found → list it and fix it in the same way, recording it in §2.
4. **Soft internal-jargon sweep (report only).** List these for the owner (D4) — do not edit without approval: `bitcoin-etf-flows-spot-etf-creation-and-redemption-mechanics` ("checked against the Prompt Zero frozen dataset"), `bitcoin-55130-who-bought-the-flush` ("analytic handoffs are retained outside this publishable HTML"; "user-supplied derived 240-minute signed-volume CSV and handoff"), `tokenomics-fundamentals-circulating-versus-total-versus-max-supply` ("retained in research dossier"), `wallet-ownership-custodial-wallets-and-false-whale-claims` ("research dossier attribution rubric"), `bitcoin-monday-76000-pressure-test` ("November 8 market dossier"), `does-hanukkah-move-crypto-markets` ("No outcome entered." — calculator default; check it reads as intended).
5. **/about/.** Add `"about"` to `STATIC_PAGES`, create `content/pages/about.html` with DRAFT publication-level copy (D2) marked `<!-- DRAFT: owner review -->`, AboutPage JSON-LD with the same Organization publisher as articles, include in sitemap. No personal details about the owner.
6. **Identity links everywhere.** Home nav/footer, article bar/footer, topic hubs, 404, static pages link to both `about/` and `methodology/` (relative paths; no root-absolute links). Live homepage currently links methodology but not /about/.
7. **Bylines (D1).** Render a consistent visible byline in generator chrome (`article_bar()`) for all 97 articles: existing named bylines preserved (Bret Tousignant ×12, Jack Smack ×2: `nmr-staking-demand-or-fund-illusion`, `crypto-market-structure-after-midterms`), all others show the publication. JSON-LD `author` must equal the visible byline. Change `bitcoin-holding-up`'s `author` meta from "Jack" per D1. Chrome must sit outside the body text that `verify()` compares ("body text changed during the build"); confirm by reading `verify()`/`strip_site_bar()`.
8. **Featured images.** Verify all 97 catalog entries have `image*` fields and valid files (upstream check found 0 missing; PLAN.md's "13 missing" is stale). Record the result; no new artwork.
9. `python3 scripts/refresh_fixtures.py` only after the intentional source edits; inspect the fixture diff and confirm it touches only the slugs edited in this WP.

**Checklist** (24 items)
- [x] **WP1-01** pu55y: asset history searched; outcome recorded (restored file path OR dead img removed per D5)\
  Evidence: git log --all shows 3da809b added assets/featured/pu55y-…jpg; live URL 200 and byte-identical to the repo file. Asset was never missing: the sentence was a hidden fallback. Fallback and onerror removed, img kept; no new art (D5) · Commit: c28adef
- [x] **WP1-02** pu55y: built page contains no 'Illustration unavailable' string\
  Evidence: `grep -c 'Illustration unavailable' dist/pu55y-dormant-supply-two-second-exit/index.html` → 0; image src still resolves (build link check) · Commit: c28adef
- [x] **WP1-03** minelius: D4 wording approved/defaulted; leaked sentence replaced; figures untouched\
  Evidence: D4 note: 'These two narrowly scoped figures were validated against the directly retrieved vendor rows; they are not presented as on-chain forensic graphics.' G12/G14 confirm figures and other text unchanged · Commit: c28adef
- [x] **WP1-04** minelius: built page contains no 'PROMPT ZERO', 'READY figure', 'A–G dossier'\
  Evidence: `grep -E 'PROMPT ZERO|READY figure|A–G dossier' dist/minelius-bundles-are-not-ownership-proof/index.html` → no match · Commit: c28adef
- [x] **WP1-05** aptos: byline (line 24) and footer (line 76) name Independent Market Notes\
  Evidence: both strings present in dist/aptos-unlock-calendar-discrepancy/index.html · Commit: c28adef
- [x] **WP1-06** aptos: 'to be resolved by the site publisher' sentence removed\
  Evidence: `grep 'to be resolved' dist/aptos-unlock-calendar-discrepancy/index.html` → no match · Commit: c28adef
- [x] **WP1-07** nmr-staking: masthead (line 21) and © footer (line 119) name Independent Market Notes\
  Evidence: masthead and footer replaced; byline now Bret Tousignant (D1) · Commit: c28adef
- [x] **WP1-08** crypto-buybacks: 'THE VALUE LEDGER' header (line 12) and footer (line 121) replaced\
  Evidence: header and footer replaced; `grep -i 'VALUE LEDGER' dist/crypto-buybacks/index.html` → no match · Commit: c28adef
- [x] **WP1-09** bitcoin-open-interest-filter-test: 'Crypto Research ·' footer (line 63) replaced\
  Evidence: footer replaced, plus the '<strong>Crypto Research</strong>' masthead the roadmap did not list · Commit: c28adef
- [x] **WP1-10** institutional-adoption-token-demand: 'Crypto Research ·' footer (line 67) replaced\
  Evidence: footer replaced, plus the brand masthead the roadmap did not list · Commit: c28adef
- [x] **WP1-11** Full-repo legacy-name sweep re-run on content/ and dist/: zero hits; any extra names found are listed in §2\
  Evidence: roadmap grep plus '>Crypto Research<' over content/ and dist/ → exit 1 (no matches). Extra names found: the two 'Crypto Research' mastheads. 'Independent Crypto Research' is the site.json tagline and stays · Commit: c28adef
- [x] **WP1-12** Soft internal-jargon list (6 items in step 4) delivered to owner; edits only if approved\
  Evidence: D4 (owner-approved) edits applied to 5 articles, wording in evidence/wording-changes.md; hanukkah 'No outcome entered.' is a calculator default and reads as intended (unchanged) · Commit: c28adef
- [x] **WP1-13** STATIC_PAGES has 'about'; content/pages/about.html created with DRAFT marker\
  Evidence: STATIC_PAGES['about'] + content/pages/about.html; DRAFT marker present until owner approves wording · Commit: c28adef
- [x] **WP1-14** tests/test_about_page.py written first, shown failing on baseline, then passing\
  Evidence: before the change: setUpClass FileNotFoundError dist/about/index.html (errors=1); after: Ran 4 tests, OK · Commit: c28adef
- [x] **WP1-15** dist/about/index.html: one h1, self canonical, unique title, valid JSON-LD; in sitemap.xml\
  Evidence: tests/test_about_page.py: one h1, self canonical, title ≤70, AboutPage JSON-LD with Organization publisher, in sitemap.xml · Commit: c28adef
- [x] **WP1-16** Every dist HTML page links to about/ and methodology/ (relative)\
  Evidence: tests/test_about_page.py checks every dist page (>100) for both links, OK; `grep -rL` lists 0 pages. 404 uses absolute canonical URLs because it is served at any depth · Commit: c28adef
- [x] **WP1-17** Visible byline present on 97/97 articles (generator chrome)\
  Evidence: tests/test_reader_chrome.py: exactly one 'By Bret Tousignant, Lead Quant Researcher' on each of 97 pages (chrome adds it unless the essay already prints it), OK · Commit: c28adef
- [x] **WP1-18** JSON-LD author equals visible byline on 97/97; bitcoin-holding-up no longer emits Person 'Jack' (or per D1)\
  Evidence: same test: one BlogPosting, author Person 'Bret Tousignant', one author meta, on 97/97; holding-up 'Jack' gone · Commit: c28adef
- [x] **WP1-19** Existing 14 named bylines preserved exactly\
  Evidence: superseded by owner D1: the 12 Bret Tousignant source bylines are unchanged; nmr and midterms changed from 'Jack Smack'; no other byline edits in git diff · Commit: c28adef
- [x] **WP1-20** verify() body-text guard still passes (chrome outside compared body text)\
  Evidence: `python3 build.py` exit 0; verify() compares body text with the generator bar stripped · Commit: c28adef
- [x] **WP1-21** Featured-image coverage 97/97 verified; result recorded\
  Evidence: all 97 entries have the five image fields and an existing file (97/97); build validates bytes and dimensions · Commit: c28adef
- [x] **WP1-22** Fixtures refreshed via scripts/refresh_fixtures.py; diff limited to edited slugs; each changed line explained\
  Evidence: `python3 scripts/refresh_fixtures.py`: content-signatures.json changes 13 slugs ('text' 13, 'blocks' 9; no link, table, SVG, image or script hashes); metadata.json unchanged; reasons in evidence/allowed-slugs.txt; G5 and G14 PASS · Commit: c28adef
- [x] **WP1-23** build + unittest pass; gate run saved to evidence/gate-WP-1.txt with G1–G5 enforced\
  Evidence: `… --mode enforce --checks G1-G5,G8,G14-G16` exit 0, PASS 9/9, 131 tests (evidence/gate-WP-1.txt); G2,G4 with --base-url: 174 URLs crawled, PASS · Commit: c28adef
- [x] **WP1-24** Master Progress Tracker updated; commit hash(es) recorded\
  Evidence: §0 tracker, run log and handback updated; site changes c28adef, gate change 7fdbec7 · Commit: c28adef

**Verification command / acceptance criteria.**
```bash
python3 build.py && python3 -m unittest discover -s tests -p 'test_*.py'
grep -rnE "ARTOfficial|VALUE LEDGER|Crypto Research ·|to be resolved by the site publisher|Illustration unavailable|PROMPT ZERO|READY figure" content dist; echo "hits=$? (expect 1 = no matches)"
test -f dist/about/index.html && test -f dist/methodology/index.html && echo PAGES_OK
grep -cE "/(about|methodology)/</loc>" dist/sitemap.xml        # expect 2
grep -rL 'href="[^"]*about/"' dist --include='*.html'                 # expect no output
git diff --stat tests/fixtures/                                         # only edited slugs
python3 tools/imn_quality_gate.py --mode enforce --checks G1,G2,G3,G4,G5 --out docs/designs/imn-roadmap/evidence/gate-WP-1.txt
```

**WP exit rule.** All items `[x]` (or `[!]` with an owner-acknowledged reason), gate output saved, tracker updated, local commit made. Do not start the next WP until the gate for this WP passes.

---

### WP-2: Unified Design System & Shared Stylesheet

**Objective.** Replace 97 one-off article stylesheets (font stacks split system-ui 45 / Georgia 26 / Arial 21 / var(--serif) 20 / others) with a shared, token-driven article layer in `assets/design-system.css`: one type scale, readable measure, spacing, and reusable components (finding/takeaways box, callout, table, figure, source footer, glossary term, evidence ladder). Migrate articles in owner-approved tiers.

**Owner decisions involved.** D6, D7, D11, D12

**Exact target files / patterns.**
- `assets/design-system.css` (existing tokens: `--cr-bg #f6f4fa`, `--cr-ink #211b30`, `--cr-muted #625b70`, `--cr-accent #6c36c9`, `--cr-gold #ba89ff`, `--cr-line #e0d9ea`, `--cr-serif`, `--cr-sans`, `--cr-measure 70ch`, `--cr-container 72.5rem`, `--cr-space`, `--cr-focus`, `--cr-bar*`)
- `build.py`: `DESIGN_SYSTEM` constant, `render_article()` (adds `cr-article` body class), `page_shell()`
- `content/*.html` `<style>` blocks (one per article) — tier-by-tier only
- `tests/test_editorial_design.py`, `tests/test_scroll_regions.py`, `tests/visual.spec.ts` (optional local), `visual-baselines/*.png` (home, aero-at-0-68, bitcoin-buying-imbalance, venice-ai-privacy at 390/768/1440)

**Implementation steps.**
1. Inventory all article `<style>` blocks: class names (review found a shared vocabulary such as `deck, eyebrow, figure, lead, note, pull, scenario, source, table-scroll, wide`), font stacks, colours, widths. Save `evidence/style-inventory.json` (extend the existing `docs/designs/ux-audit/evidence/style-inventory.md` approach).
2. Define article tokens in `design-system.css` under a `.cr-article` scope: type scale (body, dek, H2, H3, caption, table), line-height, measure (keep `--cr-measure`), spacing scale, table and figure tokens. Reuse `--cr-serif/--cr-sans`; do not add web fonts or network dependencies.
3. Build components: `.cr-takeaways`, `.cr-callout` (note/warning/definition), `.cr-table` (+ scroll wrapper keeping existing scroll-region accessibility), `.cr-figure` with `.cr-figure__title / __subtitle / __source`, `.cr-term` (glossary), `.cr-ladder` (evidence ladder from the wallet/forensics articles), `.cr-readers-q` (FAQ).
4. Mobile polish: tables scroll inside their wrapper, figures use `viewBox` and `max-width:100%`, no horizontal page overflow at 320px.
5. Tier migration (D7): for each article in the approved tier, remove or reduce its `<style>` block to genuinely article-specific rules, map classes to shared components, and confirm visual parity (screenshots) and text parity (content signatures change only in style content). Tier 1 = 7 standouts; stop for owner review before Tier 2.
6. Do not restyle chart series in this WP (that is WP-3) — README: "the shared reading layer must not restyle chart series".
7. Refresh fixtures per tier; update only reviewed visual baselines with the documented command (D12).

**Checklist** (16 items)
- [x] **WP2-01** Owner confirmation recorded for D7 (tier scope) — AGENTS.md rule 2 override is explicit and written\
  Evidence: owner kickoff D7 (T1–T3 approved, batches ≤15) and owner message 2026-12-13 'Follow D6–D8 as approved (no need to pause per migration tier)'; this is the express request AGENTS.md rule 2 requires (roadmap §4.2) · Commit: fe87bd9
- [x] **WP2-02** Style inventory of all article <style> blocks saved (evidence/style-inventory.json)\
  Evidence: scratchpad inventory.py wrote evidence/style-inventory.json: 97 articles, style bytes/classes/font declarations/max-widths/colour counts per article · Commit: fe87bd9
- [x] **WP2-03** Article tokens (type scale, spacing, measure, table, figure) added under .cr-article\
  Evidence: design-system.css: .cr-article tokens (--cr-text, --cr-lead, --cr-small, --cr-caption, --cr-table-size, --cr-h1/h2/h3/dek, --cr-s1…s5, --cr-surface) and one shared type scale; measure stays --cr-measure · Commit: fe87bd9
- [x] **WP2-04** No new fonts, CDNs or network dependencies added\
  Evidence: git diff main...HEAD -- assets/design-system.css adds no @font-face, @import or url(); G3 PASS; no new script or link element · Commit: fe87bd9
- [x] **WP2-05** Components added: .cr-takeaways, .cr-callout, .cr-table, .cr-figure (+title/subtitle/source), .cr-term, .cr-ladder, .cr-readers-q\
  Evidence: .cr-takeaways, .cr-callout (--warning/--definition), .cr-table, .cr-figure (+__title/__subtitle/__source), .cr-term, .cr-ladder, .cr-readers-q defined; no article uses the new-only classes yet (WP-4 content); existing .callout/.table-wrap classes map by selector, no source class renames · Commit: fe87bd9
- [x] **WP2-06** Scroll-region accessibility preserved (tests/test_scroll_regions.py passes)\
  Evidence: unit suite inside gate G1 at 3e7fc2d: exit 0, 131 tests, includes tests/test_scroll_regions.py (unchanged) · Commit: 3e7fc2d
- [x] **WP2-07** No horizontal overflow at 320/390/768 on migrated pages (screenshot or measured evidence)\
  Evidence: measured with local Playwright on all 97: 0 pages with horizontal overflow at 320/390/768/1440 (evidence/wp2-layout-check.md) · Commit: 3e7fc2d
- [x] **WP2-08** Tier 1 (7 standouts) migrated: 7 articles, each listed with its before/after <style> byte size\
  Evidence: 7 migrated, style bytes before->after: liquidity-basics 2633->2121; tokenomics-supply 2101->1617; fdv 3858->3364; wallet-ownership 2739->2292; etf-flows 2169->1709; on-chain-forensics 2423->2321; binance-takeover 2148->1546 (all 97: evidence/style-sizes.json, 374213->325947) · Commit: 7295e1e
- [x] **WP2-09** Tier 1 text unchanged: content-signature diff limited to style content; explained\
  Evidence: batch check before commit: visible body text identical; content-signature changes limited to svgSha256 on 3 of the 7 (SVG font-family attributes removed); metadata.json unchanged; G12 PASS 117 SVGs · Commit: 7295e1e
- [x] **WP2-10** Tier 1 screenshots reviewed (or not_run with reason); owner sign-off recorded before Tier 2\
  Evidence: agent reviewed before/after screenshots of all 7 (sampled sections); per-tier owner sign-off waived by owner message 2026-12-13 'no need to pause per migration tier'; owner review is the PR preview before merge · Commit: 7295e1e
- [x] **WP2-11** Tier 2 (7 hold-back + 2 honourable mentions) migrated after sign-off\
  Evidence: 9 articles (7 hold-backs + gamestop, token-unlocks) migrated; fixtures svgSha256 only; G3,G10,G12 PASS; sign-off per the owner waiver above · Commit: 2708a90
- [x] **WP2-12** Tier 3 (remaining articles) migrated in batches of ≤15 after sign-off\
  Evidence: 81 articles in 6 commits (15,15,15,15,15,6): 537ffb6 c91e9f2 abc97b7 95d1c63 d04601e 3e7fc2d; each checked G3,G10,G12 PASS with fixtures limited to svgSha256 · Commit: 3e7fc2d
- [x] **WP2-13** Distinct font-family first-choices across articles reduced to the shared stacks (gate G10)\
  Evidence: gate G10 enforce PASS: 97 migrated; every font declaration in article sources is var(--cr-serif|sans) or inherit (before: 588 declarations) · Commit: 3e7fc2d
- [x] **WP2-14** Visual baselines updated only for reviewed targets with documented command\
  Evidence: no baseline updated. The 4 targets fail 12/12 locally including home, whose built HTML is byte-identical to main; refresh needs an owner decision (evidence/wp2-layout-check.md) · Commit: 3e7fc2d
- [x] **WP2-15** build + unittest pass; gate saved to evidence/gate-WP-2.txt\
  Evidence: evidence/gate-WP-2.txt: G1 PASS (build ok, unittest exit 0, 131 tests), G2-G5 and G10 PASS, G11 SKIP (no paragraph migration until WP-4; ratchet 104/104); gate run on every commit, no FAIL (gate-WP-2-per-commit.txt) · Commit: 3e7fc2d
- [x] **WP2-16** Master Progress Tracker updated; commit hash(es) recorded\
  Evidence: tracker row, run log and handback-WP-2-2026-12-13.md updated; commits fe87bd9, 7295e1e, 2708a90, 537ffb6, c91e9f2, abc97b7, 95d1c63, d04601e, 3e7fc2d · Commit: 3e7fc2d

**Verification command / acceptance criteria.**
```bash
python3 build.py && python3 -m unittest discover -s tests -p 'test_*.py'
python3 tools/imn_quality_gate.py --mode enforce --checks G1-G5,G10,G11 --out docs/designs/imn-roadmap/evidence/gate-WP-2.txt
# optional local, never a CI gate:
PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH=/usr/bin/chromium npm run test:browser || echo "browser suite not_run/failed: record why"
```
Acceptance: migrated articles render from shared tokens; per-article residual CSS justified; no text, number or link change.

**WP exit rule.** All items `[x]` (or `[!]` with an owner-acknowledged reason), gate output saved, tracker updated, local commit made. Do not start the next WP until the gate for this WP passes.

---

### WP-3: Standardized Data Visualization & Chart Color System

**Objective.** Replace ~329 ad-hoc chart colours with a strict semantic palette, give every chart a takeaway-first title plus subtitle and a 'Source · IMN analysis · data as of' footer (Glassnode/Coin Metrics model), and provide reusable SVG templates for the visuals the review identified — without changing a single data value.

**Owner decisions involved.** D6, D7, D9, D14

**Exact target files / patterns.**
- New: `assets/chart-palette.json` (or tokens in `design-system.css`) — the single allowed colour list
- New: `tools/charts/` (stdlib Python SVG renderer: `line.py`, `bars.py` incl. diverging, `stacked.py`/waterfall, `heatmap.py`, `depth_curve.py`, `ladder.py`) fed by per-article JSON data files the author supplies; output is inline SVG pasted into `content/<slug>.html` (no runtime JS)
- New: `docs/designs/imn-roadmap/chart-style-guide.md`
- Existing inline SVGs in `content/*.html` (56 live articles carry inline SVG; 42 have SVG `<title>` text; the highest colour counts are `wallet-ownership-custodial-wallets-and-false-whale-claims` 16, `crypto-edge-evidence-gap` 15, `minelius-bundles-are-not-ownership-proof` 14, `pu55y-dormant-supply-two-second-exit` 14, `tokenomics-fundamentals-circulating-versus-total-versus-max-supply` 14, `bitcoin-cycle-institutional-stress` 12)
- Raster charts: `assets/inline/aero-at-0-68-*.png` (screenshots of third-party charts — caption only, never recolour) and `assets/inline/pyth-revenue-unlock-*.webp`

**Implementation steps.**
1. **Palette (D6).** Propose 6 semantic colours anchored to existing tokens: ink `#211b30` (primary series/price in neutral role), accent `#6c36c9` (the metric being argued), one secondary, one negative (single muted red), muted `#625b70`, grid/line `#e0d9ea`; plus a 5-step sequential ramp for heatmaps. Provide a contrast report (≥3:1 for graphical objects vs `#f6f4fa` and `#ffffff`, WCAG 1.4.11) and colour-blind check. **Stop for approval.**
2. **Chart style guide.** Rules from the review: title = finished sentence stating the finding ("Inflows rose while the fund shrank", not "IBIT net assets, Q1–Q2"); subtitle = what is measured + units; footer = "Source: … · IMN analysis · data as of DATE" small and muted with an IMN mark bottom-right; ≤6 x-ticks; direct labels instead of legends; up to 3 labelled event markers; zero line on diverging bars; indexed overlay (=100) instead of dual axes; % of supply in waterfall labels; table fallback behind `<details>` for every chart; SVG `viewBox`; `<title>`/`<desc>` kept for accessibility.
3. **Templates** for the review's chart playbook: (a) annotated time series; (b) indexed overlay (price grey, metric accent); (c) diverging net-flow bars (ETF creations/redemptions, exchange netflows); (d) supply waterfall / stacked bar (circulating, locked, unlock tranches, FDV gap); (e) depth & slippage curve with the retail order size annotated; (f) status heatmap (Market Snapshot board, session/holiday effects; 5-step ramp, legend words "weak"→"strong"); (g) evidence ladder diagram; plus comparison table and mechanism diagram components. Each template ships with a fixture JSON and renders deterministically.
4. **Inventory existing chart titles** (all SVG `<title>`, figcaptions and visible chart headings) into `evidence/chart-titles.csv` with a classification: takeaway sentence / axis-only / missing. The review found takeaway titles only in a few pieces (e.g. "One price, two valuations"; "Evidence confidence falls as claims move from transfers toward identity").
5. **Recolour by tier (D7).** Map each existing SVG colour to a palette role. Change only `fill/stroke/stop-color/style` colour values. Re-run the WP-0 SVG data fingerprint: it must be identical for every recoloured chart.
6. **Rewrite titles by tier (D9).** New takeaway titles must be supported by the chart's own data and the article's text (log the supporting sentence). Add subtitle and source footer using the article's existing source attribution and dates only.
7. **New charts for zero-figure articles (optional, D14/D9).** 22 articles have no figure (Appendix B). Only chart data already stated in the article (e.g. a bar bridge for `strategy-metaplanet-mnav` using its own reported figures). If the needed data is not in the article, list it as "needs owner data" — never fabricate or estimate.
8. **Visual gaps vs competitors (backlog, owner-approved):** indicator status board (Glassnode Market Pulse), historical analogue overlay, regression/statistical panels instead of tables, ranked leaderboard (Tokenomist), "live chart / data source" link under each chart (Glassnode). Templates exist after step 3; use only where the article already contains the data.

**Checklist** (24 items)
- [x] **WP3-01** Palette proposal with contrast + colour-blind report delivered; owner lock recorded (D6)\
  Evidence: evidence/palette-report.md (contrast, ramp, colour-blind simulation); lock by owner kickoff D6, roadmap §4.1 · Commit: 451ce6d
- [x] **WP3-02** assets/chart-palette.json (single allowlist) committed\
  Evidence: assets/chart-palette.json: 8 roles + 5-step ramp · Commit: 451ce6d
- [x] **WP3-03** chart-style-guide.md written (title, subtitle, source footer, ticks, labels, markers, mobile, table fallback)\
  Evidence: docs/designs/imn-roadmap/chart-style-guide.md · Commit: 451ce6d
- [x] **WP3-04** Template: annotated time series + fixture\
  Evidence: tools/charts/line.py + fixtures/time-series.json; tests/test_chart_templates.py OK · Commit: 451ce6d
- [x] **WP3-05** Template: indexed overlay (=100) + fixture\
  Evidence: tools/charts/line.py (index) + fixtures/indexed-overlay.json · Commit: 451ce6d
- [x] **WP3-06** Template: diverging net-flow bars + fixture\
  Evidence: tools/charts/bars.py + fixtures/diverging-bars.json · Commit: 451ce6d
- [x] **WP3-07** Template: supply waterfall / stacked bar + fixture\
  Evidence: tools/charts/stacked.py + fixtures/supply-waterfall.json · Commit: 451ce6d
- [x] **WP3-08** Template: depth & slippage curve + fixture\
  Evidence: tools/charts/depth_curve.py + fixtures/depth-curve.json · Commit: 451ce6d
- [x] **WP3-09** Template: status heatmap (5-step ramp) + fixture\
  Evidence: tools/charts/heatmap.py + fixtures/heatmap.json; every cell carries its word · Commit: 451ce6d
- [x] **WP3-10** Template: evidence ladder diagram + mechanism diagram + comparison table components\
  Evidence: tools/charts/ladder.py: ladder, mechanism, comparison table, each with a fixture; fixtures are synthetic test input · Commit: 451ce6d
- [x] **WP3-11** Templates render deterministically (byte-identical on rerun)\
  Evidence: test_every_template_has_a_fixture_and_renders_deterministically OK (4 tests) · Commit: 451ce6d
- [x] **WP3-12** Chart-title inventory (evidence/chart-titles.csv) with axis-only/missing/takeaway classification and counts\
  Evidence: 117 charts logged; previous classification: axis-only 96, takeaway 18, missing 3 (the missing count includes the new mNAV chart). All 117 now carry a takeaway title with its supporting sentence · Commit: 451ce6d…6687dfe
- [x] **WP3-13** Tier 1 charts recoloured to palette; SVG data fingerprint identical (diff output pasted)\
  Evidence: 7 Tier 1 articles, 16 charts recoloured; python3 tools/imn_quality_gate.py --mode enforce --checks G9,G12,G13 → G9 PASS, G12 PASS 117 baseline SVGs compared, G13 PASS 16 · Commit: 516697b
- [x] **WP3-14** Tier 1 chart titles rewritten as takeaways with supporting sentence logged; subtitle + source/as-of footer added\
  Evidence: evidence/chart-titles.csv (supporting sentence verified verbatim against article text); footer carries a date only where the article states one · Commit: 516697b
- [x] **WP3-15** Tier 1 table fallbacks (<details>) added where missing\
  Evidence: 16 charts have a table inside <details>; values copied from the article or the chart's own labels · Commit: 516697b
- [x] **WP3-16** Owner sign-off on Tier 1 charts before Tier 2\
  Evidence: Owner approved retroactively on 2026-12-13 ("WP3-16: Approved retroactively"); chart titles approved as written; the 9 charts without data tables stay as they are, as owner-supplied follow-ups · Commit: ebe84af (#65)
- [x] **WP3-17** Tier 2 charts done (same checks)\
  Evidence: 4 articles, 15 charts (the Tier 2 articles that have charts); G9/G12/G13 PASS on 10 migrated articles; pu55y#2 has no table (needs owner data), so pu55y is not listed in migrated.charts · Commit: 8a5073b
- [x] **WP3-18** Tier 3 charts done (same checks)\
  Evidence: 45 articles, 85 charts, in three commits of 15 articles; SVG data fingerprint identical (G12 PASS 117); G9/G13 PASS. 7 articles across all tiers keep at least one chart without a data table (needs owner data) and are not listed in migrated.charts · Commit: 8674bc5, da75bfa, 151bc2c
- [x] **WP3-19** Raster third-party chart screenshots (aero-at-0-68-*.png) left untouched; captions only\
  Evidence: git diff main -- *.png *.jpg *.webp is empty; no raster chart was edited · Commit: —
- [x] **WP3-20** Zero-figure articles: candidate charts listed with in-article data source or 'needs owner data'; none fabricated\
  Evidence: evidence/zero-figure-candidates.md: all 22 Appendix B articles, each with an in-article data source or needs owner data; none drawn except WP3-21 · Commit: 6687dfe
- [x] **WP3-21** strategy-metaplanet-mnav mNAV bar bridge built from in-article figures only (or deferred with reason)\
  Evidence: Signed bar bridge from the December briefing figures (41.54 + 4.51 − 6.71 − 11.94 = 27.40), using the diverging-bars template · Commit: 6687dfe
- [x] **WP3-22** Site-wide distinct chart colours reduced; migrated articles 100% palette-compliant (gate G9)\
  Evidence: G9: 350 distinct chart colours at baseline → 11, across 49 migrated articles, all from assets/chart-palette.json · Commit: 6687dfe
- [x] **WP3-23** build + unittest pass; gate saved to evidence/gate-WP-3.txt\
  Evidence: build OK and byte-identical on rerun; unittest Ran 135 OK; git diff --check clean; evidence/gate-WP-3.txt PASS 8, FAIL 0, SKIP 0 · Commit: 6687dfe
- [x] **WP3-24** Master Progress Tracker updated; commit hash(es) recorded\
  Evidence: Tracker row and totals updated · Commit: this commit

**Verification command / acceptance criteria.**
```bash
python3 build.py && python3 -m unittest discover -s tests -p 'test_*.py'
python3 tools/imn_quality_gate.py --mode enforce --checks G1-G5,G9,G12,G13 --out docs/designs/imn-roadmap/evidence/gate-WP-3.txt
# G12 = SVG data fingerprint identical to WP-0 for every recoloured chart; G13 = every migrated chart has title(verb)+source footer
```

**WP exit rule.** All items `[x]` (or `[!]` with an owner-acknowledged reason), gate output saved, tracker updated, local commit made. Do not start the next WP until the gate for this WP passes.

---

### WP-4: Editorial Scannability & General-Audience Accessibility

**Objective.** Make every article skimmable for a general crypto reader while preserving IMN's first-person investigator voice and evidence discipline: Key Takeaways block (7/97 today), 'Data as of … UTC' + reading time + updated date in the header, thesis-first opening, plain-English jargon glosses, paragraph pacing and heading hierarchy.

**Owner decisions involved.** D7, D8, D18, D19, D20

**Exact target files / patterns.**
- `build.py`: `article_bar()` (reading time = ceil(words/230), data-as-of, updated) — chrome only; catalog field `updated` (supported, used by 0 entries)
- `content/articles.json`: `updated` only for genuinely revised entries (D20); optional new field e.g. `data_as_of` / `difficulty` requires generator + tests + fixtures + AGENTS.md taxonomy rules (stop-and-ask)
- `content/<slug>.html` for takeaway blocks, paragraph splits, glosses (tiered)
- `tests/test_article_schema.py`, `tests/test_dates.py`, `tests/test_title_convention.py`

**Implementation steps.**
1. **Reading time** for 97/97 in `article_bar()` from visible body word count (words/230, rounded up). **Data as of**: show only when the article itself states a cutoff/snapshot date (many footers say "Research cutoff …"); never infer one. **Updated**: from catalog `updated`.
2. **Key Takeaways block** (`.cr-takeaways`, heading "Key takeaways", 3 bullets + optional "What this means for you" in plain English) placed under the dek. Bullets must be extractive: each maps to a sentence already in the article (log it). No new numbers or claims. Existing 7 articles with a takeaway-style section (Appendix C) are normalised to the component, not rewritten. Tiers per D7/D8.
3. **Thesis-first check**: first 2 paragraphs state the question and the answer/stakes. Fix the known "dek repeated as first paragraph" (`stablecoin-dry-powder-what-supply-measures`) and generic H2s there ("The claim and scope", "Evidence and method") — rename H2s to reader questions (keep anchor IDs).
4. **Paragraph pacing**: split paragraphs ≥90 words at natural sentence boundaries without changing words (37 articles / 106 paragraphs; Appendix D). Target: 0 paragraphs ≥90 words in migrated tiers; site median words/paragraph from 52 toward ≤45 (Coin Metrics 45, Bankless 31).
5. **Jargon**: inline gloss on first use in market snapshots (Bankless pattern "i.e. futures with no expiry date") or `.cr-term` linking to the glossary (WP-5). Priority: `bitcoin-selloff-leverage` (~36 derivatives terms/1,000 words), `bitcoin-selling-pressure-investigation` (32.5), `bitcoin-open-interest-filter-test`, `bitcoin-55130-who-bought-the-flush`, `bitcoin-exhaustion-test`, `bitcoin-bottom-liquidation-reversal` (~21 each). Definitions must come from existing IMN explainers.
6. **Hold-back fixes**: `pu55y-dormant-supply-two-second-exit` (14 paragraphs ≥90 words, longest 136); `does-hanukkah-move-crypto-markets` (14 tables, 8 figures, 135-word paragraph — collapse secondary tables into `<details>`); `crypto-due-diligence-checklist` (4,711 words, FRE 21 — add summary + jump nav; split only per D19); `strategy-metaplanet-mnav` (keep its strong "Bottom line"; chart via WP-3).
7. **Standardised ending**: keep the IMN "What would change my view" pattern as the closing section where an article has one (16 live articles already have a counter-view section); do not invent new conclusions.
8. **Preserve the standout voice**: do not edit wording in the 7 standout explainers beyond takeaway block, splits and components; their ledes are quoted in Appendix A as voice references.

**Checklist** (21 items)
- [x] **WP4-01** Reading time rendered on 97/97 articles (generator chrome; gate G7)\
  Evidence: gate-WP-4.txt G7: reading time 97/97 · Commit: 4930ad1
- [x] **WP4-02** Reading-time formula documented and unit-tested (words/230, ceil)\
  Evidence: tests/test_reader_chrome.py (formula boundaries, chart and script text excluded) · Commit: 4930ad1
- [x] **WP4-03** 'Data as of' shown only where the article states a date; source sentence logged; never inferred\
  Evidence: content/data-as-of.json: 52 entries with source text; build.py fails if the article does not state it; unit test · Commit: 4930ad1
- [x] **WP4-04** 'Updated' line driven by catalog field; D20 policy recorded\
  Evidence: §4.2 Q4 resolution; 7 entries have `updated`; tests/test_dates.py pins the list · Commit: 4930ad1
- [x] **WP4-05** Key Takeaways component normalised on the 7 existing articles (Appendix C)\
  Evidence: 7 existing blocks wrapped as .cr-takeaways; words unchanged (removals listed in text-allowlist.json) · Commit: 4930ad1
- [x] **WP4-06** Tier 1 Key Takeaways (7 standouts) drafted extractively; source-sentence log in evidence/takeaways-tier1.md\
  Evidence: 90 boxes of 3 sentences copied verbatim from each article; tests/test_takeaways.py; log is evidence/takeaways-log.md (one file for all tiers, not takeaways-tier1.md). Optional "What this means for you" not added: it needs new wording. 64 bullets in 49 boxes replaced on 2026-12-13 because they repeated the dek · Commit: 4930ad1
- [x] **WP4-07** Owner approved Tier 1 takeaways (D8) before commit\
  Evidence: Owner override §4.1 (D7/D8: extractive with evidence log, no per-tier review) · Commit: 4930ad1
- [x] **WP4-08** Tier 2 takeaways (hold-back + honourable mentions) done + approved\
  Evidence: Same method and approval as WP4-07; evidence/takeaways-log.md · Commit: 4930ad1
- [x] **WP4-09** Tier 3 takeaways done + approved (target 97/97, gate G6)\
  Evidence: gate-WP-4.txt G6: takeaways 97/97 · Commit: 4930ad1
- [x] **WP4-10** stablecoin-dry-powder: dek no longer duplicated as first paragraph; generic H2s renamed (anchors kept)\
  Evidence: Repeated dek removed; H2s are now "What is the “dry powder” claim?" and "What did IMN check?"; anchors are order-based and unchanged · Commit: 4930ad1
- [x] **WP4-11** Thesis-first check run on each migrated article; failures listed\
  Evidence: evidence/thesis-check.md: 2 weak openings listed, not rewritten (judgment read of clipped paragraphs) · Commit: 4930ad1
- [x] **WP4-12** Paragraphs ≥90 words split in migrated tiers (words unchanged, verified by normalised-text diff)\
  Evidence: G11: 0 paragraphs >=90 words; main-to-branch word comparison has no unexplained difference · Commit: 4930ad1
- [x] **WP4-13** pu55y: 14 long paragraphs split; longest now <90 words\
  Evidence: G11: no paragraph >=90 words · Commit: 4930ad1
- [x] **WP4-14** does-hanukkah: secondary tables collapsed into <details>; 135-word paragraph split\
  Evidence: 13 supplementary tables inside <details>; the frozen 2026 forecast table stays open; long paragraph split · Commit: 4930ad1
- [x] **WP4-15** crypto-due-diligence-checklist: summary + jump nav added; split decision recorded (D19)\
  Evidence: Takeaway box plus "Jump to a section" list; no split (D19) · Commit: 4930ad1
- [x] **WP4-16** Jargon glosses added to the 6 priority high-density articles; definitions sourced from IMN explainers\
  Evidence: evidence/glosses.md: 10 glosses in 5 of the 6 articles. bitcoin-55130 already defines CVD in its text. "perpetual", "liquidation" and "basis" are not glossed: no IMN definition was found, and none was written. Owner approved as complete on 2026-12-13; canonical definitions for those three terms move to the WP-5 glossary · Commit: 4930ad1
- [x] **WP4-17** 'What would change my view' endings preserved; none invented\
  Evidence: No closing section removed or added; main-to-branch word comparison shows only listed changes · Commit: 4930ad1
- [x] **WP4-18** Standout explainers' wording unchanged apart from approved components (normalised-text diff)\
  Evidence: None of the 7 Appendix A articles has a word change outside the takeaway box · Commit: 4930ad1
- [x] **WP4-19** Fixtures refreshed per tier; diffs explained\
  Evidence: Refreshed once for the whole work package, not per tier: content-signatures changed for takeaways, splits and inserts; metadata fixture unchanged · Commit: 4930ad1
- [x] **WP4-20** build + unittest pass; gate saved to evidence/gate-WP-4.txt\
  Evidence: build + 141 tests pass; evidence/gate-WP-4.txt: PASS 14, FAIL 1 (G14, same 56 articles fail on main; see §4.2 Q5) · Commit: 4930ad1
- [x] **WP4-21** Master Progress Tracker updated; commit hash(es) recorded\
  Evidence: Tracker and run log updated · Commit: 4930ad1

**Verification command / acceptance criteria.**
```bash
python3 build.py && python3 -m unittest discover -s tests -p 'test_*.py'
python3 tools/imn_quality_gate.py --mode enforce --checks G1-G8,G14 --out docs/designs/imn-roadmap/evidence/gate-WP-4.txt
# G14 = normalised word sequence of each edited article equals baseline except approved inserted blocks (takeaways, glosses, renamed H2s)
```

**WP exit rule.** All items `[x]` (or `[!]` with an owner-acknowledged reason), gate output saved, tracker updated, local commit made. Do not start the next WP until the gate for this WP passes.

---

### WP-5: Site UX, Discovery & Reader Navigation

**Objective.** Turn the text-only homepage (1 image, 0 charts, no thumbnails) into a guided entry point: clear hierarchy, a 'Start here' shelf of the standout explainers, topic/difficulty discovery, consistent header/footer with About/Methodology/disclosure, glossary, and visual cards — without breaking search, JS-off access or related-note ranking.

**Owner decisions involved.** D12, D13, D14, D15, D16

**Exact target files / patterns.**
- `build.py`: `render_home()` (~959), `render_topic_hub()` + `TOPIC_INTROS`, `render_static_page()`/`STATIC_PAGES` (add `glossary`, optionally `start-here`), `render_related_notes()` (ranking unchanged), `render_404()`, `render_sitemap()`
- `site.json` (`featured_slug` currently `deepbook-supply-transparency` — change only per owner)
- `assets/search.js` (preserve ticker/title/dek/topic matching, combined filters, reset, URL params, empty-state announcement, server-rendered links)
- New: `content/pages/glossary.html` (+ optional `content/glossary.json`), `content/pages/start-here.html`
- `tests/test_site_structure.py`, `tests/test_related_links.py`, `tests/test_missing_routes.py`, `tests/test_seo_templates.py`, `tests/visual.spec.ts` + `visual-baselines/home-*.png`

**Implementation steps.**
1. **Start here shelf** on the homepage + `/start-here/` page listing, in reading order: `crypto-liquidity-basics-liquidity-versus-daily-volume` → `tokenomics-fundamentals-circulating-versus-total-versus-max-supply` → `fully-diluted-valuation-crypto` → `wallet-ownership-custodial-wallets-and-false-whale-claims` → `bitcoin-etf-flows-spot-etf-creation-and-redemption-mechanics` → `on-chain-forensics-tracing-funds-across-wallet-clusters` → `binance-four-hour-wallet-takeover`, then honourable mentions `gamestop-bitcoin-exit-loss-claims`, `token-unlocks-cliff-vesting-versus-linear-vesting`. One-line "best for" per card from the review (e.g. "Anyone who trusts 24h volume", "First tokenomics lesson", "New token buyers", "Whale-alert followers", "ETF headline readers", "Hack and scam news readers", "Narrative readers").
2. **Homepage hierarchy**: featured → Start here → latest 3 → topic hubs → archive. Cards show the existing featured image thumbnail (all 97 have one upstream), topic, type, date, reading time. Lazy-load images with width/height set (no CLS).
3. **Difficulty / format filter (optional, D13-adjacent)**: only via an approved catalog field; otherwise use research_type + topic which already exist.
4. **Glossary** `/glossary/` via `render_static_page`; terms from the jargon list in WP-4 with definitions taken from IMN explainers; `.cr-term` links from articles (no JS required; optional `<abbr title>`).
   Owner requirement (2026-12-13): write canonical definitions for **perpetual**, **liquidation** and **basis** in the glossary and link their first use in the six WP4-16 articles.
5. **Consistent chrome**: header and footer on every page link Home, Archive, Start here, Methodology, About, Glossary, RSS; one disclosure line ("Research, not investment advice" — reuse existing site wording) in the footer and near the top of market-snapshot articles.
6. **Related reading**: keep `RELATED_LINKS = 3` and ranking; add a "Start here" link block on explainer-type pages only if approved.
7. **OG/social**: keep featured artwork; chart-led OG cards only per D15.
8. **Market Snapshot status board** template (WP-3 heatmap) available for new snapshot articles; no live data feeds or external scripts (D14).
9. Update `TOPIC_INTROS` copy only with owner approval. Update home visual baselines only after reviewed diffs (D12).

**Checklist** (17 items)
- [x] **WP5-01** Start-here shelf on homepage with the 7 standouts in the specified order\
  Evidence: Home shelf lists the 7 in order; tests/test_navigation.py · Commit: 6cf871c
- [x] **WP5-02** /start-here/ page built via render_static_page; in sitemap; tests added\
  Evidence: content/pages/start-here.html + STATIC_PAGES; in sitemap; 7 plus 2 honourable mentions; tests added · Commit: 6cf871c
- [x] **WP5-03** Homepage order: featured → Start here → latest → topic hubs → archive\
  Evidence: render_home order asserted in tests/test_navigation.py; topic links moved from the masthead into the hubs section · Commit: 6cf871c
- [x] **WP5-04** Cards show featured thumbnail with width/height + alt; JS-off links intact\
  Evidence: Archive, latest, start-here and hub cards use the catalog image with width, height, alt and lazy loading; no-JS load shows 96 entry links, 7 shelf links, 6 hub links · Commit: 6cf871c
- [x] **WP5-05** Reading time and topic/type/date on cards\
  Evidence: Reading time on every card with topic/type/date · Commit: 6cf871c
- [x] **WP5-06** search.js behaviours preserved (ticker/title/dek/topic, combined filters, reset, URL params, empty state)\
  Evidence: Chromium check: ticker, combined filters, reset, URL params and empty state behave; the only change is that start-here and hubs hide while filtering, like latest · Commit: 6cf871c
- [x] **WP5-07** Glossary page built; term list approved; definitions sourced from IMN explainers\
  Evidence: /glossary/ built with 7 terms; 4 copied from articles, perpetual, liquidation and basis newly written (evidence/glossary-sources.md). Owner approved the 7-term list and the three new definitions as written on 2026-12-13 · Commit: 6cf871c
- [x] **WP5-08** Articles link first-use terms to glossary in migrated tiers\
  Evidence: First use linked in the six WP4-16 articles, as the owner scoped it (not all migrated articles); basis linked in the 2 that use the derivative sense · Commit: 6cf871c
- [x] **WP5-09** Header/footer on every page links Home, Archive, Start here, Methodology, About, Glossary, RSS\
  Evidence: site_links() on every header and footer; article footer sits inside #cr-related so it stays the last body child; G15 PASS · Commit: 6cf871c
- [x] **WP5-10** Disclosure line placed in footer + top of market-snapshot articles using existing wording\
  Evidence: "This publication is independent research, not investment advice." (existing article wording) in every footer and atop market-snapshot articles · Commit: 6cf871c
- [x] **WP5-11** Related-note ranking unchanged (tests/test_related_links.py passes, no fixture change)\
  Evidence: tests/test_related_links.py passes, unchanged; ranking code and metadata fixture unchanged · Commit: 6cf871c
- [x] **WP5-12** Featured artwork kept for OG; chart-led OG only if D15 approved\
  Evidence: No artwork or social metadata change; D15 not used · Commit: 6cf871c
- [x] **WP5-13** Market Snapshot status board template documented; no external scripts or live feeds\
  Evidence: docs/designs/imn-roadmap/status-board-template.md; static, no script or feed · Commit: 6cf871c
- [x] **WP5-14** No root-absolute links introduced; GitHub Pages project path still works\
  Evidence: G8 PASS (no root-absolute links); all new links are relative · Commit: 6cf871c
- [x] **WP5-15** Home visual baselines updated only after reviewed diff (or not_run with reason)\
  Evidence: not_run: pixel baselines need the pinned Linux fonts; layout reviewed with local Chromium screenshots at 390 and 1440, no horizontal overflow on home, start-here, glossary and one article · Commit: 6cf871c
- [x] **WP5-16** build + unittest pass; gate saved to evidence/gate-WP-5.txt\
  Evidence: Build ok, 148 tests OK, gate G1-G16 PASS 16 FAIL 0 (evidence/gate-WP-5.txt) · Commit: 6cf871c
- [x] **WP5-17** Master Progress Tracker updated; commit hash(es) recorded\
  Evidence: Tracker updated; commit 6cf871c · Commit: 6cf871c

**Verification command / acceptance criteria.**
```bash
python3 build.py && python3 -m unittest discover -s tests -p 'test_*.py'
python3 -m http.server -d dist 8000 &  # local only
python3 tools/imn_quality_gate.py --mode enforce --checks G1-G8,G15 --base-url http://127.0.0.1:8000/ --out docs/designs/imn-roadmap/evidence/gate-WP-5.txt
kill %1
```

**WP exit rule.** All items `[x]` (or `[!]` with an owner-acknowledged reason), gate output saved, tracker updated, local commit made. Do not start the next WP until the gate for this WP passes.

---

### WP-6: Automated Regression Suite & Anti-Gaming Verification Gate

**Objective.** Finalise `tools/imn_quality_gate.py` (created in WP-0, run after every WP) into a complete, ratcheting, tamper-evident gate, plus focused stdlib unittest files, so none of these regressions can return and no WP can be marked done on weakened checks.

**Owner decisions involved.** D10, D17

**Exact target files / patterns.**
- `tools/imn_quality_gate.py` (stdlib only), `docs/designs/imn-roadmap/gate-thresholds.json` (owner-locked), `docs/designs/imn-roadmap/evidence/`
- New tests (stdlib unittest, against built `dist/`): `tests/test_about_page.py` (WP-1), `tests/test_publication_identity.py`, `tests/test_reader_chrome.py` (byline/reading time), `tests/test_chart_palette.py`
- Wiring into `netlify.toml` / `.github/workflows/pages.yml`: **only with owner approval (D10)**. New files under `tests/` named `test_*.py` ARE auto-discovered by the existing Netlify/CI command, so adding them is itself a gate change — get D10 sign-off first.

**Implementation steps.**
Checks (each prints PASS/FAIL with counts and offending slugs):
- **G1** Build + unit suite exit 0; test count > 0 and ≥ baseline count.
- **G2** Zero broken internal links/assets across `dist/` (reuse `check_page_links` logic; also crawl the local server for 404s).
- **G3** Zero banned strings in `dist/` and `content/`: "ARTOfficial", "VALUE LEDGER", "Crypto Research ·", "to be resolved by the site publisher", "Illustration unavailable", "PROMPT ZERO", "READY figure", "lorem", "TODO", "[INSERT", "DRAFT: owner review" (the last one allowed only before owner approval of /about/).
- **G4** Every sitemap URL in `evidence/sitemap-baseline.txt` still present; `/about/` and `/methodology/` return 200 locally.
- **G5** Fixture integrity: `git diff --exit-code tests/fixtures/known-defects.json`; fixture diffs limited to slugs listed in the WP's evidence note; no existing test file weakened (diff of `tests/` reviewed; deletions/skips = FAIL).
- **G6** Key Takeaways coverage = articles in approved tiers (ratchet: never decreases; target 97/97).
- **G7** Visible byline + reading time on 97/97 articles; JSON-LD author equals visible byline.
- **G8** HTML sanity (stdlib parser): one `<h1>`, unique ids, every `<img>` has alt, every `<svg role="img">` has `<title>` (legacy SVGs may use `aria-label` instead; new or migrated charts require `<title>`, owner 2026-12-13), no root-absolute `href="/` or `src="/`.
- **G9** Chart palette: every colour in migrated SVGs ∈ `assets/chart-palette.json`; site-wide distinct chart colours ≤ previous run (ratchet).
- **G10** Font stacks: migrated articles declare no font-family outside the shared tokens.
- **G11** Paragraph pacing: migrated articles have 0 paragraphs ≥90 words; site count ≤ previous run.
- **G12** SVG data fingerprint of recoloured charts identical to WP-0 baseline.
- **G13** Every migrated chart has a takeaway title (contains a verb, not just axis nouns), a source/as-of footer and a table fallback.
- **G14** Text preservation: normalised word sequence of edited articles equals baseline except approved inserted blocks (listed in an allowlist the owner approves).
- **G15** Navigation: every page links about/, methodology/, glossary/ (once built), start-here/ (once built).
- **G16** Determinism: two builds byte-identical; `git diff --check` clean.
- Optional local only: Playwright visual + axe (WCAG 2.2 AA) at 320/390/768/1024/1440; screenshot diffs reviewed by a human. Never a publication gate (AGENTS.md).

Anti-gaming rules: thresholds live in `gate-thresholds.json` and may only tighten; the agent records sha256 of the gate script and thresholds after each WP; any change to a check's logic needs its own commit with rationale and must make the baseline FAIL where it should (show the failing run). Checks run on built `dist/`, not on helper return values. Do not add entries to `known-defects.json`, raise screenshot tolerances, skip tests, or special-case slugs to pass.

**Checklist** (24 items)
- [x] **WP6-01** G1 build/unit/test-count check enforced\
  Evidence: gate-WP-6.txt G1 PASS: build ok, 151 tests, ratchet 151. Fails on a failing test and on a removed test file (evidence/negative-WP-6.txt) · Commit: 3c413b3
- [x] **WP6-02** G2 internal link/asset 404 check enforced (static + local crawl)\
  Evidence: G2 PASS: 109 pages, 223 URLs crawled; SKIP without --base-url. Fails on a link to a missing page · Commit: 3c413b3
- [x] **WP6-03** G3 banned-string check enforced on content/ and dist/\
  Evidence: G3 PASS: 219 files. Fails on placeholder text in a source page · Commit: 3c413b3
- [x] **WP6-04** G4 sitemap preservation + /about/ /methodology/ 200 enforced\
  Evidence: G4 PASS: 105 baseline URLs; SKIP without --base-url. Fails when a published article is not built · Commit: 3c413b3
- [x] **WP6-05** G5 fixture/known-defects/test-weakening check enforced\
  Evidence: G5 PASS. Fails on 7 broken copies: known-defects entry, added skip, deleted later test, loosened threshold, dropped migrated article, added palette colour, rewritten fingerprint baseline. Limits in evidence/gate-change-WP-6.md · Commit: 3c413b3
- [x] **WP6-06** G6 key-takeaways ratchet enforced\
  Evidence: G6 PASS 97/97. Fails when a takeaway box is deleted · Commit: 3c413b3
- [x] **WP6-07** G7 byline + reading time + JSON-LD author consistency enforced (97/97)\
  Evidence: G7 PASS byline and reading time 97/97. Fails on a doubled byline and on an unbuilt article · Commit: 3c413b3
- [x] **WP6-08** G8 HTML sanity check enforced\
  Evidence: G8 PASS 109 pages. Fails on a second h1 · Commit: 3c413b3
- [x] **WP6-09** G9 chart palette compliance + colour ratchet enforced\
  Evidence: G9 PASS 11 colours (ratchet 11). Fails on an off-palette fill · Commit: 3c413b3
- [x] **WP6-10** G10 font-stack check enforced\
  Evidence: G10 PASS 97 migrated. Fails on a page font and on a foreign fallback after a shared token · Commit: 3c413b3
- [x] **WP6-11** G11 paragraph pacing ratchet enforced\
  Evidence: G11 PASS 0 long paragraphs. Fails on a 100-word paragraph · Commit: 3c413b3
- [x] **WP6-12** G12 SVG data fingerprint check enforced\
  Evidence: G12 PASS 117 SVGs. Fails when one bar is resized · Commit: 3c413b3
- [x] **WP6-13** G13 chart title/source/fallback check enforced\
  Evidence: G13 PASS 100 charts. Fails when a source footer is removed · Commit: 3c413b3
- [x] **WP6-14** G14 text preservation check enforced\
  Evidence: G14 PASS 97 compared. Fails when one word is added to article prose · Commit: 3c413b3
- [x] **WP6-15** G15 navigation link check enforced\
  Evidence: G15 PASS 109 pages, all four links required. Fails on removed glossary links and on a removed glossary page · Commit: 3c413b3
- [x] **WP6-16** G16 determinism + git diff --check enforced\
  Evidence: G16 PASS 228 files. Fails on a build that differs each run and on committed trailing whitespace · Commit: 3c413b3
- [x] **WP6-17** Each check demonstrated to FAIL on a deliberately broken temp copy (not committed); output saved\
  Evidence: evidence/negative-WP-6.txt: clean clone 16/16 PASS; 27 broken copies each FAIL the intended check, 0 problems; reproducible with tools/imn_gate_negative.py (run in three --cases slices: 1-6, 7-16, 17-27) · Commit: 3c413b3, 9c17384
- [x] **WP6-18** gate-thresholds.json locked; sha256 of gate + thresholds recorded\
  Evidence: gate-thresholds.json ratcheted (min_tests 151, max colours 11); G5 rejects loosening; sha256 of gate, thresholds and harness in evidence/gate-hashes.txt · Commit: 3c413b3, 08c674e, 9c17384
- [x] **WP6-19** Focused unittest files added (about, identity, reader chrome, palette) — after D10 approval\
  Evidence: D10 approved by the owner; test_publication_identity.py and test_chart_palette.py moved from proposed-tests/ to tests/, so CI and Netlify run them (148 → 151 tests). about and reader-chrome tests exist since WP-1. Before the move both were shown passing on the tree and failing on broken copies · Commit: 08c674e
- [x] **WP6-20** CI/Netlify wiring left unchanged unless D10 approved (record decision)\
  Evidence: netlify.toml and .github are unchanged from main; D10 approved for the two test files only, which the existing unittest command discovers. The gate itself is not wired in · Commit: 08c674e
- [x] **WP6-21** Optional Playwright/axe run recorded or not_run with reason\
  Evidence: Local Chromium, Playwright without screenshot tests: 715 passed, 0 failed, axe checks included, in four shards with one worker (179, 179, 179, 178). An earlier run had 2 failures, fixed in 08c674e. 12 pixel baselines not_run: they need the pinned Linux fonts · Commit: 3c413b3, 08c674e
- [x] **WP6-22** Final full gate run: all enforced checks PASS; saved to evidence/gate-WP-6.txt\
  Evidence: evidence/gate-WP-6.txt: mode=enforce, checks=all, HEAD 9c17384, PASS 16, FAIL 0, SKIP 0 · Commit: 9c17384
- [x] **WP6-23** Scorecard re-scored (8 rows, §2.3) with evidence; review numbers in §2 re-measured\
  Evidence: evidence/scorecard-WP-6.md: 8 rows re-scored (agent judgment) and section 2 measures re-taken; jargon and up-front summary remain short of target · Commit: 3c413b3
- [x] **WP6-24** Master Progress Tracker updated; commit hash(es) recorded\
  Evidence: Tracker, run log and handback-WP-6 updated; gate change commit 3c413b3; completion commits 08c674e, 9c17384 · Commit: 9c17384

**Verification command / acceptance criteria.**
```bash
python3 build.py && python3 -m unittest discover -s tests -p 'test_*.py'
python3 tools/imn_quality_gate.py --mode enforce --checks all --base-url http://127.0.0.1:8000/ --out docs/designs/imn-roadmap/evidence/gate-WP-6.txt
sha256sum tools/imn_quality_gate.py docs/designs/imn-roadmap/gate-thresholds.json
git diff --exit-code tests/fixtures/known-defects.json && echo KNOWN_DEFECTS_UNCHANGED
```

**WP exit rule.** All items `[x]` (or `[!]` with an owner-acknowledged reason), gate output saved, tracker updated, local commit made. Do not start the next WP until the gate for this WP passes.


---

## 6. Finding → work-item traceability (nothing missed)

| Review finding | Items |
|---|---|
| F01 broken pu55y hero | WP1-01, WP1-02 |
| F02 minelius leaked text | WP1-03, WP1-04 |
| F03 aptos ARTOfficial + placeholder | WP1-05, WP1-06 |
| F04 nmr ARTOfficial | WP1-07 |
| F05 VALUE LEDGER / Crypto Research footers | WP1-08, WP1-09, WP1-10, WP1-11 |
| F06 /about/ 404 + links | WP1-13 … WP1-16, WP5-09 |
| F07 bylines / JSON-LD author | WP1-17 … WP1-20, WP6-07 |
| F08 soft internal jargon | WP1-12 |
| F09 featured images | WP1-21 |
| F10 per-article CSS / fonts | WP2-01 … WP2-14 |
| F11 329 chart colours | WP3-01, WP3-02, WP3-13, WP3-17, WP3-18, WP3-22, WP6-09 |
| F12 axis-only titles + source footers | WP3-03, WP3-12, WP3-14, WP3-15, WP6-13 |
| F13 thin visuals / 22 with none | WP3-04 … WP3-11, WP3-20 |
| F14 key takeaways 7/97 | WP4-05 … WP4-09, WP6-06 |
| F15 reading time / data-as-of / updated | WP4-01 … WP4-04, WP6-07 |
| F16 long paragraphs | WP4-12, WP4-13, WP6-11 |
| F17 jargon density | WP4-16, WP5-07, WP5-08 |
| F18 stablecoin dry powder template feel | WP4-10 |
| F19 due-diligence checklist length | WP4-15 |
| F20 Hanukkah table overload | WP4-14 |
| F21 pu55y walls of text | WP4-13 |
| F22 Strategy/Metaplanet mNAV chart | WP3-21 |
| F23 text-only homepage | WP5-03 … WP5-05 |
| F24 Start here + glossary | WP5-01, WP5-02, WP5-07 |
| F25 footers / disclosure | WP5-09, WP5-10 |
| F26 competitor visual gaps (status board, analogue overlay, regression, leaderboard, live-chart links, social proof) | WP3 step 8, WP3-09, WP5-13, D16 |
| F27 strengths to preserve | §3 invariant 12, WP4-17, WP4-18 |
| Roadmap matrix items (chart-led OG cards, homepage thumbnails, glossary tooltips, Market Snapshot board) | WP5-04, WP5-12, WP5-07, WP5-13 |
| Chart playbook 4 style rules (one palette, takeaway title, source footer w/ IMN mark, mobile first) | WP3-01 … WP3-03, WP3-15 |
| Scorecard re-score | WP6-23 |
| Repo sync (73 vs 97) | WP0-03 … WP0-05 |

---

## 7. Handback Protocol

At the end of every WP, when blocked, or when stopping, produce **both** (a) the updated roadmap file and (b) this report in chat (and save it to `docs/designs/imn-roadmap/evidence/handback-<WP>-<date>.md`):

```text
IMN ROADMAP HANDBACK
Status: COMPLETE | PAUSED_FOR_OWNER | BLOCKED
Session: <date time EST> · Agent: <Claude Code|Codex CLI> · Repo HEAD before/after: <sha>/<sha> · Branch: <name>
Work packages: WP-0 [x] 18/18 · WP-1 [~] 12/24 · ... (copy from tracker)
Items completed this session: <IDs>
Items blocked [!]: <ID — reason — decision needed (D#) — options and consequences>
Owner decisions needed: <D# — question — default that will apply>
Commands run (exact) and outcomes:
  python3 build.py → exit <n>
  python3 -m unittest discover -s tests -p 'test_*.py' → Ran <N> tests, <OK|FAILED (n)>
  python3 tools/imn_quality_gate.py ... → <PASS n / FAIL n>; report: <path>
Metrics before → after: takeaways 7→<n>/97 · bylines 14→<n>/97 · reading time 0→<n>/97 · distinct chart colours 329→<n> · ≥90-word paragraphs 106→<n> · articles with 0 figures 22→<n> · legacy-name hits <n>→0 · /about/ 404→<200>
Changed files: <list with one-line purpose>
Fixture changes: <files, slugs touched, why each line changed>
Visual baseline changes: <none | targets + reviewed diff paths>
Fabrication check: every new takeaway/title/chart value traced in <evidence path>
Not run / unverified: <e.g. Playwright not installed; live Netlify not verified>
External actions taken: none (or exact owner-approved action + evidence)
Pre-existing failures (not introduced): <list>
Next step proposed: <one WP/item>
```

Never report "deployed", "live" or "production verified" from local results. Local commit ≠ push ≠ PR ≠ merge ≠ deploy.

---

## Appendix A — Standout explainers (Tier 1) and voice references
| Slug | Best for | Words | Figures | FRE | Opening line (voice reference) |
|---|---|---|---|---|---|
| `crypto-liquidity-basics-liquidity-versus-daily-volume` | Anyone who trusts 24h volume | 1,437 | 3 | 54.5 | "I can point to a big trading-volume number and still be unable to tell you what a sale will fetch." |
| `tokenomics-fundamentals-circulating-versus-total-versus-max-supply` | First tokenomics lesson | 1,185 | 3 | 33.7 | "I expected a token supply audit to begin with a number. It began with a disagreement over what the number meant." |
| `fully-diluted-valuation-crypto` | New token buyers | 2,252 | 2 | 41.3 | "Imagine a token trading for fifty cents. Its market cap is $50 million…" |
| `wallet-ownership-custodial-wallets-and-false-whale-claims` | Whale-alert followers | 1,399 | 3 | 31.9 | "It is tempting to turn that number into a character…" |
| `bitcoin-etf-flows-spot-etf-creation-and-redemption-mechanics` | ETF headline readers | 1,420 | 3 | 39.8 | Q1 2026 IBIT inflows vs falling net assets paradox |
| `on-chain-forensics-tracing-funds-across-wallet-clusters` | Hack and scam news readers | 1,259 | 2 | 47.8 | "A blockchain can tell me with unusual precision…" |
| `binance-four-hour-wallet-takeover` | Narrative readers | 1,533 | 3 | 28.8 | "The revealing number in the Binance wallet compromise is not the multibillion-dollar loss. It is one." |
Honourable mentions (Tier 2): `gamestop-bitcoin-exit-loss-claims` (778 words, "Five numbers, five questions", no visuals), `token-unlocks-cliff-vesting-versus-linear-vesting` (3 figures, "The denominator trap").
Values are from the review's live measurement; re-measure in WP-0.

## Appendix B — Articles with zero figures (22)
| Slug | Words | Figures | ≥90-word paras | Longest para | FRE | H2s |
|---|---|---|---|---|---|---|
| `ai-and-cryptography` | 2259 | 0 | 6 | 106 | 40.3 | 16 |
| `aptos-unlock-calendar-discrepancy` | 1732 | 0 | 0 | 78 | 22.7 | 10 |
| `avalanche-nyse-rally-token-economics` | 1502 | 0 | 0 | 83 | 31.9 | 7 |
| `bitcoin-55130-who-bought-the-flush` | 1215 | 0 | 1 | 94 | 42.7 | 6 |
| `bitcoin-exchange-outflow-custody` | 1320 | 0 | 0 | 72 | 40.1 | 7 |
| `bitcoin-monday-76000-pressure-test` | 1637 | 0 | 1 | 93 | 44.5 | 8 |
| `bitcoin-selling-pressure-investigation` | 1292 | 0 | 0 | 81 | 33.6 | 7 |
| `crypto-buybacks` | 2152 | 0 | 1 | 107 | 32.4 | 10 |
| `crypto-market-structure-after-midterms` | 992 | 0 | 0 | 80 | 44.1 | 7 |
| `does-global-liquidity-lead-bitcoin` | 1069 | 0 | 0 | 80 | 43.5 | 7 |
| `gamestop-bitcoin-exit-loss-claims` | 778 | 0 | 2 | 118 | 53.2 | 8 |
| `institutional-adoption-token-demand` | 1630 | 0 | 0 | 74 | 35.6 | 7 |
| `iren-ai-funding-gap` | 1730 | 0 | 0 | 79 | 42.7 | 8 |
| `mercado-bitcoin-hack-containment-timeline` | 2100 | 0 | 0 | 77 | 22 | 11 |
| `monad-scheduled-release-market-absorption` | 1559 | 0 | 6 | 133 | 49.9 | 13 |
| `rune-quiet-repricing` | 1653 | 0 | 0 | 74 | 34.6 | 8 |
| `second-unlock-supply-transmission` | 1015 | 0 | 0 | 70 | 37.6 | 9 |
| `stablecoin-dry-powder-what-supply-measures` | 1407 | 0 | 4 | 128 | 35 | 11 |
| `strategy-metaplanet-mnav` | 2160 | 0 | 0 | 85 | 44.7 | 8 |
| `token-unlock-price-impact` | 878 | 0 | 0 | 83 | 47.4 | 12 |
| `tokenized-stock-sellable-float` | 1717 | 0 | 3 | 108 | 55.7 | 11 |
| `while-clarity-stalls-agencies-write-crypto-rules` | 1694 | 0 | 0 | 85 | 26.2 | 9 |

## Appendix C — Articles already opening with a takeaway-style section (7)
- `ai-and-cryptography`
- `monad-scheduled-release-market-absorption`
- `second-unlock-supply-transmission`
- `stablecoin-dry-powder-what-supply-measures`
- `strategy-metaplanet-mnav`
- `token-unlock-price-impact`
- `tokenized-stock-sellable-float`
(`bitcoin-etf-flows-spot-etf-creation-and-redemption-mechanics` and `token-unlocks-cliff-vesting-versus-linear-vesting` use a "finding" block elsewhere in the body; normalise only if approved.)

## Appendix D — Articles with paragraphs ≥90 words (37 articles, 106 paragraphs)
| Slug | Words | Figures | ≥90-word paras | Longest para | FRE | H2s |
|---|---|---|---|---|---|---|
| `pu55y-dormant-supply-two-second-exit` | 3513 | 8 | 14 | 136 | 67.5 | 12 |
| `zcash-momentum-single-trade-test` | 3343 | 5 | 13 | 119 | 35.1 | 11 |
| `xten-scarcity-custody-demand` | 3967 | 17 | 11 | 110 | 35.6 | 13 |
| `ai-and-cryptography` | 2259 | 0 | 6 | 106 | 40.3 | 16 |
| `monad-scheduled-release-market-absorption` | 1559 | 0 | 6 | 133 | 49.9 | 13 |
| `bitcoin-exhaustion-test` | 3864 | 15 | 5 | 124 | 34.8 | 11 |
| `stablecoin-dry-powder-what-supply-measures` | 1407 | 0 | 4 | 128 | 35 | 11 |
| `blur-liquidity-illusion` | 2990 | 4 | 3 | 102 | 32.5 | 9 |
| `crypto-due-diligence-checklist` | 4711 | 1 | 3 | 109 | 21 | 15 |
| `crypto-liquidity-basics-liquidity-versus-daily-volume` | 1437 | 3 | 3 | 105 | 54.5 | 8 |
| `tokenized-stock-sellable-float` | 1717 | 0 | 3 | 108 | 55.7 | 11 |
| `wallet-ownership-custodial-wallets-and-false-whale-claims` | 1399 | 3 | 3 | 104 | 31.9 | 8 |
| `apro-rally-liquidity` | 2604 | 5 | 2 | 100 | 31 | 8 |
| `bitcoin-selling-chain-etfs-basis-treasuries` | 1796 | 1 | 2 | 98 | 37 | 7 |
| `dacity-the-contract-was-not-the-whole-risk` | 1693 | 2 | 2 | 101 | 28.3 | 8 |
| `gamestop-bitcoin-exit-loss-claims` | 778 | 0 | 2 | 118 | 53.2 | 8 |
| `minelius-bundles-are-not-ownership-proof` | 1295 | 3 | 2 | 92 | 32.5 | 7 |
| `small-cap-crypto-liquidity-illusion` | 1817 | 3 | 2 | 107 | 33.1 | 7 |
| `spark-buyback-capital-surplus` | 2646 | 9 | 2 | 99 | 28.7 | 11 |
| `arkm-value-capture` | 2232 | 11 | 1 | 101 | 24.4 | 8 |
| `bitcoin-55130-who-bought-the-flush` | 1215 | 0 | 1 | 94 | 42.7 | 6 |
| `bitcoin-at-the-50000-fault-line` | 1739 | 6 | 1 | 157 | 43.2 | 8 |
| `bitcoin-bottom-evidence` | 2133 | 3 | 1 | 98 | 36.1 | 8 |
| `bitcoin-bottom-liquidation-reversal` | 1611 | 3 | 1 | 90 | 39.9 | 7 |
| `bitcoin-bottom-when-selling-stops-working` | 1737 | 4 | 1 | 93 | 35.6 | 8 |
| `bitcoin-etf-flows-spot-etf-creation-and-redemption-mechanics` | 1420 | 3 | 1 | 125 | 39.8 | 10 |
| `bitcoin-leverage-without-conviction` | 2814 | 6 | 1 | 101 | 36.8 | 9 |
| `bitcoin-monday-76000-pressure-test` | 1637 | 0 | 1 | 93 | 44.5 | 8 |
| `crypto-buybacks` | 2152 | 0 | 1 | 107 | 32.4 | 10 |
| `crypto-momentum-risk-control` | 2204 | 10 | 1 | 114 | 30.1 | 9 |
| `does-hanukkah-move-crypto-markets` | 1839 | 8 | 1 | 135 | 31.3 | 9 |
| `fully-diluted-valuation-crypto` | 2252 | 2 | 1 | 92 | 41.3 | 10 |
| `initia-recovery-premium` | 1416 | 7 | 1 | 107 | 23.5 | 9 |
| `monday-market-selloff-crypto-liquidity-test` | 1342 | 2 | 1 | 91 | 42.1 | 8 |
| `moonriver-liquidity-after-chain-shutdown` | 1401 | 4 | 1 | 91 | 33.1 | 9 |
| `pyth-revenue-unlock` | 2701 | 5 | 1 | 99 | 33.6 | 11 |
| `relative-strength-liquidity-trap-november-2026` | 1208 | 1 | 1 | 100 | 36.3 | 7 |

## Appendix E — Hold-back articles (Tier 2)
- `pu55y-dormant-supply-two-second-exit`
- `does-hanukkah-move-crypto-markets`
- `bitcoin-selloff-leverage`
- `bitcoin-selling-pressure-investigation`
- `stablecoin-dry-powder-what-supply-measures`
- `crypto-due-diligence-checklist`
- `strategy-metaplanet-mnav`

## Appendix F — Full live article metrics (97)
| Slug | Words | Figures | ≥90-word paras | Longest para | FRE | H2s |
|---|---|---|---|---|---|---|
| `aero-at-0-68` | 1885 | 8 | 0 | 69 | 43 | 10 |
| `ai-and-cryptography` | 2259 | 0 | 6 | 106 | 40.3 | 16 |
| `ai-power-demand-bitcoin-miners` | 1304 | 1 | 0 | 76 | 28.7 | 8 |
| `allora-unlock-accounting-versus-selling` | 1127 | 2 | 0 | 70 | 29.1 | 7 |
| `apecoin-billion-token-illusion` | 1855 | 5 | 0 | 81 | 30.2 | 9 |
| `apro-rally-liquidity` | 2604 | 5 | 2 | 100 | 31 | 8 |
| `aptos-unlock-calendar-discrepancy` | 1732 | 0 | 0 | 78 | 22.7 | 10 |
| `arkm-value-capture` | 2232 | 11 | 1 | 101 | 24.4 | 8 |
| `avalanche-nyse-rally-token-economics` | 1502 | 0 | 0 | 83 | 31.9 | 7 |
| `binance-four-hour-wallet-takeover` | 1533 | 3 | 0 | 71 | 28.8 | 10 |
| `binance-stablecoin-freeze-race` | 1976 | 1 | 0 | 87 | 31.6 | 10 |
| `bitcoin-2026-breakout-failure-etf-reversal` | 1540 | 1 | 0 | 87 | 35.1 | 7 |
| `bitcoin-55130-who-bought-the-flush` | 1215 | 0 | 1 | 94 | 42.7 | 6 |
| `bitcoin-at-the-50000-fault-line` | 1739 | 6 | 1 | 157 | 43.2 | 8 |
| `bitcoin-bearish-trap` | 1909 | 7 | 0 | 85 | 35 | 10 |
| `bitcoin-bottom-evidence` | 2133 | 3 | 1 | 98 | 36.1 | 8 |
| `bitcoin-bottom-liquidation-reversal` | 1611 | 3 | 1 | 90 | 39.9 | 7 |
| `bitcoin-bottom-when-selling-stops-working` | 1737 | 4 | 1 | 93 | 35.6 | 8 |
| `bitcoin-buying-imbalance` | 1319 | 4 | 0 | 89 | 40.6 | 8 |
| `bitcoin-cycle-institutional-stress` | 1676 | 2 | 0 | 81 | 35.9 | 7 |
| `bitcoin-etf-flows-spot-etf-creation-and-redemption-mechanics` | 1420 | 3 | 1 | 125 | 39.8 | 10 |
| `bitcoin-exchange-outflow-custody` | 1320 | 0 | 0 | 72 | 40.1 | 7 |
| `bitcoin-exhaustion-test` | 3864 | 15 | 5 | 124 | 34.8 | 11 |
| `bitcoin-holding-up` | 1729 | 6 | 0 | 89 | 40.1 | 8 |
| `bitcoin-leverage-without-conviction` | 2814 | 6 | 1 | 101 | 36.8 | 9 |
| `bitcoin-monday-76000-pressure-test` | 1637 | 0 | 1 | 93 | 44.5 | 8 |
| `bitcoin-open-interest-filter-test` | 1738 | 1 | 0 | 87 | 31.7 | 6 |
| `bitcoin-quiet-divergence` | 1342 | 2 | 0 | 65 | 37.8 | 7 |
| `bitcoin-rebound-spot-demand` | 2313 | 3 | 0 | 75 | 38.8 | 9 |
| `bitcoin-rebound-unproven-trading-edge` | 1771 | 1 | 0 | 85 | 39.8 | 7 |
| `bitcoin-recovery-beneath-resistance` | 1285 | 2 | 0 | 76 | 37.5 | 7 |
| `bitcoin-selling-chain-etfs-basis-treasuries` | 1796 | 1 | 2 | 98 | 37 | 7 |
| `bitcoin-selling-pressure-investigation` | 1292 | 0 | 0 | 81 | 33.6 | 7 |
| `bitcoin-selloff-leverage` | 1621 | 3 | 0 | 77 | 38.3 | 8 |
| `blur-liquidity-illusion` | 2990 | 4 | 3 | 102 | 32.5 | 9 |
| `circle-arc-revenue-valuation-investigation` | 1364 | 1 | 0 | 72 | 33.4 | 7 |
| `crypto-breadth-beneath-bitcoin` | 1369 | 2 | 0 | 79 | 30.5 | 7 |
| `crypto-buybacks` | 2152 | 0 | 1 | 107 | 32.4 | 10 |
| `crypto-chokepoints-november-2026` | 1535 | 2 | 0 | 80 | 32.1 | 8 |
| `crypto-due-diligence-checklist` | 4711 | 1 | 3 | 109 | 21 | 15 |
| `crypto-edge-evidence-gap` | 2159 | 3 | 0 | 79 | 36.9 | 10 |
| `crypto-leverage-liquidity-trap` | 2094 | 1 | 0 | 75 | 34.8 | 11 |
| `crypto-liquidity-basics-liquidity-versus-daily-volume` | 1437 | 3 | 3 | 105 | 54.5 | 8 |
| `crypto-market-fear-beneath-the-surface` | 1526 | 2 | 0 | 75 | 37 | 7 |
| `crypto-market-structure-after-midterms` | 992 | 0 | 0 | 80 | 44.1 | 7 |
| `crypto-momentum-risk-control` | 2204 | 10 | 1 | 114 | 30.1 | 9 |
| `crypto-rebound-without-breadth` | 814 | 3 | 0 | 71 | 35 | 7 |
| `crypto-rebound-without-conviction` | 1917 | 4 | 0 | 84 | 32.5 | 10 |
| `crypto-recovery-without-participation` | 1887 | 3 | 0 | 83 | 30.3 | 10 |
| `dacity-the-contract-was-not-the-whole-risk` | 1693 | 2 | 2 | 101 | 28.3 | 8 |
| `deepbook-supply-transparency` | 1443 | 1 | 0 | 72 | 24.5 | 10 |
| `does-global-liquidity-lead-bitcoin` | 1069 | 0 | 0 | 80 | 43.5 | 7 |
| `does-hanukkah-move-crypto-markets` | 1839 | 8 | 1 | 135 | 31.3 | 9 |
| `espresso-quantum-safe-bitcoin-unlock-risk` | 1137 | 2 | 0 | 70 | 32.8 | 8 |
| `fully-diluted-valuation-crypto` | 2252 | 2 | 1 | 92 | 41.3 | 10 |
| `gamestop-bitcoin-exit-loss-claims` | 778 | 0 | 2 | 118 | 53.2 | 8 |
| `initia-recovery-premium` | 1416 | 7 | 1 | 107 | 23.5 | 9 |
| `inj-bridge-concentration-accounting` | 1857 | 4 | 0 | 84 | 36.7 | 7 |
| `institutional-adoption-token-demand` | 1630 | 0 | 0 | 74 | 35.6 | 7 |
| `iren-ai-funding-gap` | 1730 | 0 | 0 | 79 | 42.7 | 8 |
| `mercado-bitcoin-hack-containment-timeline` | 2100 | 0 | 0 | 77 | 22 | 11 |
| `minelius-bundles-are-not-ownership-proof` | 1295 | 3 | 2 | 92 | 32.5 | 7 |
| `monad-november-unlock-liquidity-test` | 1754 | 2 | 0 | 75 | 34.5 | 10 |
| `monad-scheduled-release-market-absorption` | 1559 | 0 | 6 | 133 | 49.9 | 13 |
| `monday-market-selloff-crypto-liquidity-test` | 1342 | 2 | 1 | 91 | 42.1 | 8 |
| `moonriver-liquidity-after-chain-shutdown` | 1401 | 4 | 1 | 91 | 33.1 | 9 |
| `nmr-staking-demand-or-fund-illusion` | 1611 | 1 | 0 | 72 | 47.1 | 10 |
| `on-chain-forensics-tracing-funds-across-wallet-clusters` | 1259 | 2 | 0 | 74 | 47.8 | 9 |
| `opcat-wbtc-hidden-liquidity-risk` | 1733 | 6 | 0 | 70 | 33.9 | 9 |
| `pu55y-dormant-supply-two-second-exit` | 3513 | 8 | 14 | 136 | 67.5 | 12 |
| `pyth-revenue-unlock` | 2701 | 5 | 1 | 99 | 33.6 | 11 |
| `quid-edge-kor-token-value-capture` | 1429 | 1 | 0 | 74 | 24.3 | 6 |
| `relative-strength-liquidity-trap-november-2026` | 1208 | 1 | 1 | 100 | 36.3 | 7 |
| `rune-quiet-repricing` | 1653 | 0 | 0 | 74 | 34.6 | 8 |
| `rwa-token-demand-vs-narrative` | 1687 | 1 | 0 | 67 | 33 | 10 |
| `second-unlock-supply-transmission` | 1015 | 0 | 0 | 70 | 37.6 | 9 |
| `small-cap-crypto-liquidity-illusion` | 1817 | 3 | 2 | 107 | 33.1 | 7 |
| `solz-launch-investigation` | 1592 | 4 | 0 | 86 | 36.7 | 7 |
| `spark-buyback-capital-surplus` | 2646 | 9 | 2 | 99 | 28.7 | 11 |
| `stablecoin-dry-powder-what-supply-measures` | 1407 | 0 | 4 | 128 | 35 | 11 |
| `strategy-metaplanet-mnav` | 2160 | 0 | 0 | 85 | 44.7 | 8 |
| `token-unlock-liquidity-illusion-90-day-calendar` | 1458 | 2 | 0 | 77 | 29.7 | 8 |
| `token-unlock-price-impact` | 878 | 0 | 0 | 83 | 47.4 | 12 |
| `token-unlocks-cliff-vesting-versus-linear-vesting` | 1330 | 3 | 0 | 88 | 37.5 | 8 |
| `tokenized-stock-sellable-float` | 1717 | 0 | 3 | 108 | 55.7 | 11 |
| `tokenomics-fundamentals-circulating-versus-total-versus-max-supply` | 1185 | 3 | 0 | 81 | 33.7 | 8 |
| `uni-rebound-liquidity-test` | 1516 | 1 | 0 | 82 | 35.5 | 9 |
| `venice-ai-privacy` | 1567 | 1 | 0 | 83 | 26.2 | 8 |
| `virtual-alpha-risk` | 1885 | 2 | 0 | 79 | 29.5 | 7 |
| `wallet-ownership-custodial-wallets-and-false-whale-claims` | 1399 | 3 | 3 | 104 | 31.9 | 8 |
| `weft-first-week` | 1973 | 2 | 0 | 83 | 34.7 | 7 |
| `when-risk-off-is-not-a-crisis` | 1485 | 1 | 0 | 79 | 35.3 | 7 |
| `while-clarity-stalls-agencies-write-crypto-rules` | 1694 | 0 | 0 | 85 | 26.2 | 9 |
| `wlfi-collateral-problem` | 2758 | 6 | 0 | 83 | 25.6 | 10 |
| `xten-scarcity-custody-demand` | 3967 | 17 | 11 | 110 | 35.6 | 13 |
| `zcash-momentum-single-trade-test` | 3343 | 5 | 13 | 119 | 35.1 | 11 |
| `zetachain-migration-liquidity-shock` | 1450 | 4 | 0 | 82 | 38.8 | 8 |

_Source data: `/workspace/imn-review-2026-12-12/imn-articles-metrics.json` and `audit-notes.json` (12 Dec 2026). FRE = Flesch reading ease (higher is easier)._
