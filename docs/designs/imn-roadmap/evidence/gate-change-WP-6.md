# Gate changes in WP-6 and why

Each change only tightens. `negative-WP-6.txt` runs the same broken copy through the new gate and
through the previous one (`git show e43bd20:tools/imn_quality_gate.py`).

| Check | Change | Broken copy the previous gate passed |
|---|---|---|
| G2, G4 | Without `--base-url` they report SKIP, which fails in enforce mode | run without a server: previously PASS with 0 URLs crawled |
| G5 | Test files are also compared with where the branch left `main` and with `HEAD`, so files added after WP-0 are protected | `tests/test_navigation.py` deleted |
| G5 | Articles may not be removed from `migrated.json` | one chart article dropped |
| G5 | No colour may be added to `assets/chart-palette.json` | `#ff0000` added |
| G5 | `baseline.json`, `sitemap-baseline.txt` and `svg-data-fingerprint.json` are locked | fingerprint entry removed |
| G5 | Reports the number of new G14 allowlist entries for review | report only |
| G7 | An article missing from the build is a failure | article directory removed |
| G10 | Every family in a font list must be a shared token | `var(--cr-serif), Arial` |
| G15 | `glossary/` and `start-here/` are always required | page and all its links removed |
| G16 | `git diff --check` covers committed changes since `main`, not only uncommitted ones | committed trailing whitespace |

Thresholds: `min_tests` 124 → 151, `max_distinct_chart_colours` 350 → 11.

## What the gate still cannot detect

- An assertion loosened inside a test that keeps its name. G5 lists changed test files for review.
- A new G14 allowlist entry that the owner did not approve. G5 reports the count.
- Text added inside an element with class `cr-jumpnav`, which G14 skips.
- A change already merged into `main`: tamper checks compare against where the branch left `main`,
  plus the fixed WP-0 baseline.
- The gate is not part of CI or Netlify, so it protects only when someone runs it. D10 approval covered
  the two test files only.
