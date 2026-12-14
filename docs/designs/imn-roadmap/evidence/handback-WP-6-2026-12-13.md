# WP-6 handback (2026-12-13)

```text
IMN ROADMAP HANDBACK
Status: PAUSED_FOR_OWNER (merge only)
Session: 2026-12-13 EST · Agent: Claude Code · Repo HEAD before: e43bd20 · Branch: imn/wp-6-verification
Work packages: WP-0..WP-5 [x] merged · WP-6 [x] 24/24, PR #68 · total 144/144
Items completed: WP6-01..24
Items blocked [!]: none
Owner decisions needed: merge PR #68
Commands run and outcomes:
  python build.py → ok
  python tools/imn_quality_gate.py --mode enforce --checks all --base-url http://127.0.0.1:8000/ → PASS 16, FAIL 0 at 9c17384, 151 tests; evidence/gate-WP-6.txt
  python tools/imn_gate_negative.py --previous-gate <gate at e43bd20> --cases 1-6, 7-16, 17-27 → clean copy 16/16, 27 broken copies, 0 problems; evidence/negative-WP-6.txt
  npx playwright test --grep-invert "visual baseline" --fully-parallel --workers=1 --shard=1/4 .. 4/4 → 179 + 179 + 179 + 178 = 715 passed, 0 failed
  git diff --exit-code tests/fixtures/known-defects.json → unchanged
Changed files: tools/imn_quality_gate.py (tighter checks), tools/imn_gate_negative.py (broken-copy runner),
  gate-thresholds.json (ratchet), tests/test_publication_identity.py and tests/test_chart_palette.py (new),
  tests/visual.spec.ts (footer links), build.py (home header "Latest" link), evidence/ and the roadmap
Fixture changes: none · Visual baseline changes: none · Site changes: the "Latest" link in the home page header
External actions: branch push and pull request, as requested. Not merged.
```

## The two earlier browser test failures (fixed in 08c674e)

- `related notes › remains available without JavaScript` expected only the related links and "All notes"
  inside `#cr-related`. WP-5 put the article footer inside that block. The test now also asserts the
  footer link names and counts them.
- `latest edition is chronological…` clicks a header link named "Latest". WP-5 had removed it from the
  home page header. The link is restored in `build.py`.

## Not run or unverified

- Pixel baselines (12 tests; need pinned Linux fonts; the home baselines are stale).
- Scorecard scores are the agent's own judgment, not a reader review.
- See `gate-change-WP-6.md` for what the gate cannot detect.
