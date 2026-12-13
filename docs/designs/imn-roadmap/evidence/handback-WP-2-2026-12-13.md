# IMN ROADMAP HANDBACK — WP-2

Status: PAUSED_FOR_OWNER (review the PR preview before merge)
Session: 2026-12-13 · Agent: Claude Code (Sonnet 5.5) · HEAD before/after: 6bc0b4b / see PR · Branch: imn/wp-2-design-system

Work packages: WP-0 [x] 18/18 · WP-1 [x] 24/24 merged · WP-2 [x] 16/16 · WP-3 0/24 · WP-4 0/21 · WP-5 0/17 · WP-6 0/24 (total 58/144)

Items completed this session: WP2-01 … WP2-16
Items blocked [!]: none

## Owner decisions needed
1. **G11 cannot pass in WP-2.** The roadmap lists it in the WP-2 gate, but it reports SKIP until some article is in `migrated.json` `paragraphs`, which is WP-4 work. Its ratchet half did run: 104 long paragraphs, ceiling 104. Gate logic and lists were left alone. Default: accept the SKIP for WP-2.
2. **Visual baselines.** All four targets fail locally, including `home`, whose HTML is unchanged from `main`. Refreshing from Windows would store platform-specific images. Default: leave them; the suite is not a gate.
3. **Table text size.** Now 14 px everywhere (was 11–16 px). Default: keep; change `--cr-table-size` if it reads too small in the preview.

## Commands run and outcomes
- `python3 tools/imn_quality_gate.py --mode enforce --checks G1-G5,G10,G11 --out …/gate-WP-2.txt` at 3e7fc2d → exit 1: PASS 6, FAIL 0, SKIP 1 (G11). G1 covers build exit 0 and unittest exit 0, 131 tests.
- Same command on each of the nine commits → no FAIL (`gate-WP-2-per-commit.txt`).
- Two builds → identical. `git diff --check main...HEAD` → clean.
- Local layout/contrast measurement on all 97 → no new overflow, contrast or SVG-label regressions (`wp2-layout-check.md`).

## Metrics before → after
- Article `<style>` bytes: 374,213 → 325,947
- Articles whose font declarations are all shared tokens: 0 → 97 (588 declarations before)
- Long (≥90-word) paragraphs: 104 → 104 · takeaways, reading time, chart colours: not touched in WP-2

## Changed files
- `assets/design-system.css`: article tokens, shared type scale, spacing, components
- `content/*.html` (97): `<style>` blocks reduced, font stacks moved to tokens, SVG `font-family` attributes removed
- `tests/fixtures/content-signatures.json`: see below
- `docs/designs/imn-roadmap/`: roadmap, `migrated.json`, evidence
- Not changed: `build.py`, tests, `articles.json`, `known-defects.json`, `metadata.json`, `netlify.toml`, workflows

Fixture changes: `svgSha256` only, on the articles listed with a WP-2 reason in `allowed-slugs.txt`. SVG data fingerprint unchanged (G12).
Visual baseline changes: none.
Fabrication check: no text, number, link or chart value changed; no new content.
Not run / unverified: Netlify preview visual review; screenshots were sampled, not every screenful; no browser other than local Chromium.
External actions taken: push of this branch and PR creation (authorized in the owner's WP-2 message). No merge, no deploy.
Pre-existing failures: visual baseline mismatch (above).
Next step proposed: WP-3 (palette and charts) after this PR is merged.
