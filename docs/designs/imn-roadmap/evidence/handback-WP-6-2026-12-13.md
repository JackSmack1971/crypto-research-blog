# WP-6 handback (2026-12-13)

```text
IMN ROADMAP HANDBACK
Status: PAUSED_FOR_OWNER
Session: 2026-12-13 EST · Agent: Claude Code · Repo HEAD before: e43bd20 · Branch: imn/wp-6-verification
Work packages: WP-0..WP-5 [x] merged · WP-6 [!] 23/24 · total 143/144
Items completed this session: WP6-01..18, 20..24
Items blocked [!]: WP6-19 — adding tests/test_*.py changes what CI and Netlify run (D10)
Owner decisions needed:
  1. D10: move proposed-tests/*.py into tests/? (then raise min_tests to 151)
  2. Two optional browser tests are out of date since WP-5 (below): update them, or change the site?
Commands run and outcomes:
  python build.py → ok
  python -m unittest discover -s tests -p 'test_*.py' → Ran 148 tests, OK
  python tools/imn_quality_gate.py --mode enforce --checks all --base-url http://127.0.0.1:8000/ → PASS 16, FAIL 0; evidence/gate-WP-6.txt
  python tools/imn_gate_negative.py --previous-gate <gate at e43bd20> → 27 broken copies, 0 problems; evidence/negative-WP-6.txt
  npx playwright test --grep-invert "visual baseline" → 713 passed, 2 failed
  git diff --exit-code tests/fixtures/known-defects.json → unchanged
Changed files: tools/imn_quality_gate.py (tighter checks), tools/imn_gate_negative.py (broken-copy runner),
  gate-thresholds.json (ratchet), proposed-tests/ (drafts), evidence/ and the roadmap
Fixture changes: none · Visual baseline changes: none · Site changes: none (build.py, content, assets unchanged)
External actions: branch push and pull request, as requested. Not merged.
```

## The two browser test failures

Both are in the optional `tests/visual.spec.ts`, which CI does not run. Both come from WP-5, already on `main`.
The tests were left unchanged.

- `related notes › remains available without JavaScript` expects the related links plus "All notes"
  inside `#cr-related` (4). WP-5 put the article footer inside that block, so there are 11.
- `latest edition is chronological…` clicks a header link named "Latest" to clear a search. WP-5
  replaced the header links with the roadmap's list, which has no "Latest". "Home" still returns to
  an unfiltered page. This is a reader-visible change that WP-5's report did not mention.

## Not run or unverified

- Pixel baselines (need pinned Linux fonts; the home baselines are stale).
- The broken-copy runner was not re-run after its last edit, which only shortens long printed lines.
  That re-run was stopped by Claude Code because the machine was low on memory.
- Scorecard scores are the agent's own judgment, not a reader review.
- See `gate-change-WP-6.md` for what the gate cannot detect.
