# Independent Market Notes (`crypto-research-blog`)

@AGENTS.md

## Project skills

Claude Code does not discover skills under `.agents/`, so open the matching file at `.agents/skills/<name>/SKILL.md` and follow it.

| When the task is | Skill |
|---|---|
| Planning, reviewing or changing the generator, catalog, UX, regression checks or deployment | `imn-elephant`, before the others; stop if it concludes BLOCKED or INCONCLUSIVE |
| Adding a supplied article package (HTML, artwork, metadata) | `imn-article-ingestion` |
| `build.py`, routes, metadata, feeds, generated output | `imn-generator-contract` |
| Taxonomy, search, navigation, related notes | `imn-content-discovery` |
| An approved UX or accessibility change | `imn-ux-change-validation` |
| Choosing and interpreting verification for any change | `imn-regression-gate` |
| An authorized push or release, or checking either host | `imn-dual-host-release` |
| Recurring local tooling or shell friction | `imn-friction-intelligence` |
| Splitting a feature into tickets | `write-tickets` |

## Running checks

- On Windows, use `python -X utf8` wherever a command says `python3`.
- One test module: `python3 -m unittest discover -s tests -p <file>`. Results go to stderr.
- The full unittest suite can take over 10 minutes on Windows. Run it in the background with stdout and stderr in separate scratch files, then report the exit code and the end of stderr. Don't pipe it into `tail`.
- The unittest suite rebuilds `dist/`, so don't serve or measure `dist/` while it runs.
- Page overflow and phone table layout: run `python3 build.py`, then `node scripts/check_layout.mjs`, which exits 1 on any finding. It needs the npm packages and Chromium already installed; if they are missing, report it as not run.
- On Windows, don't run the full Playwright suite. Run the specs that cover the change in the foreground with `--workers=1`, and use WSL2 or a freer machine for the per-article loops. Report a killed or timed-out run as incomplete.

## Reporting

- State any unresolved high-severity risk in the final reply.
