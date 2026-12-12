# IMN ROADMAP HANDBACK

Status: PAUSED_FOR_OWNER
Session: 2026-12-12 EST · Agent: Claude Code (Sonnet 5.5) · HEAD before/after: d0448cf (wip branch; base main 3c91b7e) / 46cbdf7 plus this records commit · Branch: imn/wp-0-preflight
Work packages: WP-0 [!] 17/18 · WP-1 [ ] 0/24 · WP-2 [ ] 0/16 · WP-3 [ ] 0/24 · WP-4 [ ] 0/21 · WP-5 [ ] 0/17 · WP-6 [ ] 0/24 (total 17/144)

Items completed this session: WP0-01…WP0-16, WP0-18
Blocked [!]: WP0-17 — builds are not byte-identical (feed.xml lastBuildDate, build.py:1307) — Q1

## Owner decisions needed
- **Q1 (blocks WP-1): how should `feed.xml` become reproducible?**
  (a) set lastBuildDate from the newest catalog `updated`/`date` (small build.py change, changes one feed field) — recommended;
  (b) honour SOURCE_DATE_EPOCH only (default builds still differ);
  (c) have G16 ignore that line (weakens the check).
  Default: stay paused.
- **Q2 (before WP-5): the unmerged home page commits f2fe604 and d0448cf on wip/local-home-edits-pre-sync — merge them before WP-5 or leave them out?** Default: leave untouched.
- **Q3 (before WP-2): the kickoff message says both "approved / agent applies" (D6–D8) and "stop" (tier starts, palette lock, takeaway and chart-title review). Which wins?** Default: follow D6–D8 and stop only for /about/ copy.

## Commands run -> outcomes
- `python3 build.py`: exit 1 with redirected output on Windows (cp1252 cannot print an arrow); `PYTHONUTF8=1 python3 build.py`: exit 0
- `PYTHONUTF8=1 python3 -m unittest discover -s tests -p 'test_*.py'`: Ran 124 tests, OK (without UTF-8: Ran 83, FAILED errors=4)
- `python3 tools/imn_quality_gate.py --mode report`: PASS 5 / FAIL 6 / SKIP 5 (evidence/gate-WP-0.txt)
- Negative test on a broken copy: G5, G12, G14 all FAIL, exit 1
- `git diff --cached --check`: clean

## Metrics (baseline; nothing changed yet)
takeaways 7/97 · visible bylines 14/97 · reading time 0/97 · distinct SVG chart colours 333 (350 with CSS paint) · >=90-word paragraphs 104 · zero-figure articles 14 · legacy-name and banned-phrase hits 36 lines in content/+dist/ · /about/ not built

## Where the roadmap's numbers differ
- Zero-figure articles: 14, not 22. The 8 extra ones contain an image or inline SVG.
- Long paragraphs: 104, not 106 (one article, tokenisation).

## Changed files
- tools/imn_quality_gate.py — gate G1-G16, report and enforce modes, baseline writer
- docs/designs/imn-roadmap/IMN-IMPROVEMENT-ROADMAP.md — moved from docs/; checklist, tracker, run log, new section 4.1/4.2; checklist line breaks changed from trailing spaces to backslashes so `git diff --check` passes
- docs/designs/imn-roadmap/{gate-thresholds.json,migrated.json} — ratchet numbers and migrated-article lists
- docs/designs/imn-roadmap/evidence/ — baseline, sitemap list, SVG fingerprint, gate output, hashes, notes, allowlists

Fixture / baseline changes: none
Fabrication check: no reader-visible content written
Not run / unverified: Playwright and axe (optional); Python 3.12 (CI version; local is 3.14); GitHub Actions and Netlify
Process deviation: the roadmap was updated once at the end of WP-0, not after each item
External actions taken: none (read-only `git fetch` and one GET of the live sitemap)
Pre-existing failures (not introduced): Windows encoding crash; non-reproducible feed.xml; 45 `svg[role=img]` with aria-label but no `<title>` (not in any WP's wording before WP-6)
Next proposed step: answer Q1, apply the fix as its own commit, re-run G16, then start WP-1.
