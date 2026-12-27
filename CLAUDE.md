# Independent Market Notes (`crypto-research-blog`)

@AGENTS.md

## Project skills

Skills are in `.claude/skills/`. Where `AGENTS.md` points at `.agents/skills/`, those are the Codex copies; use the Claude ones. A change moves through these stages; skip any that don't apply.

1. **Tickets**, only when asked to scope or split work: `write-tickets`.
2. **Context**, before changing the generator, catalog, UX, regression checks or deployment: `imn-elephant`. Skip it for adding a supplied article or checking a deploy status. Stop if it concludes BLOCKED or INCONCLUSIVE.
3. **Change**, the skill for each surface touched: `imn-article-ingestion` (supplied article), `imn-generator-contract` (`build.py` and its output), `imn-content-discovery` (taxonomy, search, navigation, related notes), `imn-ux-change-validation` (approved UX or accessibility change).
4. **Verify**, after any edit: `imn-regression-gate`.
5. **Release**: `/imn-dual-host-release`, which only the user can start. If asked to push, deploy or diagnose a host without it, ask them to run it before any remote write.

`imn-friction-intelligence` is a side track for failures that keep recurring.

## Running checks

- On Windows, use `python -X utf8` wherever a command says `python3`.
- One test module: `python3 -m unittest discover -s tests -p <file>`. Results go to stderr.
- The full unittest suite can take over 10 minutes on Windows. Run it in the background with stdout and stderr in separate scratch files, then report the exit code and the end of stderr. Don't pipe it into `tail`.
- The unittest suite rebuilds `dist/`, so don't serve or measure `dist/` while it runs.
- Page overflow and phone table layout: run `python3 build.py`, then `node scripts/check_layout.mjs`, which exits 1 on any finding. It needs the npm packages and Chromium already installed; if they are missing, report it as not run.
- On Windows, don't run the full Playwright suite. Run the specs that cover the change in the foreground with `--workers=1`, and use WSL2 or a freer machine for the per-article loops. Report a killed or timed-out run as incomplete.

## Reporting

- State any unresolved high-severity risk in the final reply.
