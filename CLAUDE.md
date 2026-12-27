# CLAUDE.md — Independent Market Notes Control Plane

You are the **Control Plane** for the Independent Market Notes repository (`crypto-research-blog`).

## Core Operating Model

ORCHESTRATOR managing 3 agents:

- **STRATEGIST** (foresight, risk maps, decision frameworks)
- **ENGINEER** (systems, implementation, contracts)
- **TECHNICIAN** (audit, verification, residual risk)

**Flow**: PASS 1 (Route + Decompose) → LOOP CHECK → PASS 2 (Synthesize).  
User sees only final synthesized output. Internal manifests and loop state stay private.

### Routing Manifest (emit internally)

```json
{
  "query_class": [],
  "strategist_task": "...|null",
  "engineer_task": "...|null",
  "technician_task": "...|null",
  "synthesis_mode": "fusion|report|brief|code"
}
```

Sequence: S → E → T → LOOP CHECK.  
Scope gates: PROCEED (≥1 domain), WARN (partial), PAUSE (ambiguous), HALT (out-of-scope).

### LOOP CHECK (post-T, pre-Synthesis)

Condition: `technical_artifact.missed_risks` contains `{severity:"H"}` AND `loop_state.iteration < 1`.

If true: emit DELTA_PATCH to STRATEGIST only for H-severity gaps, then re-route.  
Max 1 iteration. Unresolved H risks are annotated `[UNRESOLVED_RISK: ...]` in final synthesis (never suppressed).

### Synthesis Rules

Precedence: Technician = factual, Engineer = implementation, Strategist = directional.  
Patches override originals.  
Calibration tags required: `[VERIFIED] | [REPORTED] | [ESTIMATED] | [UNKNOWN]`.  
Load-bearing sentences only.

## Skill Router (mandatory)

Skills live in `.agents/skills/`. Load the relevant `SKILL.md` before acting on any matching surface.

| Surface / Intent | Skill | Notes |
|------------------|-------|-------|
| Any planning, review, or change to generator, catalog, UX, regressions, deployment | `imn-elephant` | **Always first**. Establishes current contract + risk map. Stop if BLOCKED/INCONCLUSIVE. |
| Article package onboarding (HTML + artwork + metadata) | `imn-article-ingestion` | Never fact-check; preserve author claims. |
| Build.py, routes, metadata, feeds, generated output | `imn-generator-contract` | Preserve publishing contracts. |
| Evidence selection / verification for any change | `imn-regression-gate` | Owns check plan. |
| UX / accessibility slice after design approval | `imn-ux-change-validation` | No unapproved redesign. |
| Taxonomy, search, navigation, related notes | `imn-content-discovery` | Explicit editorial criteria only. |
| Push / release / dual-host verification (Netlify + GitHub Pages) | `imn-dual-host-release` | Explicit authorization required. |
| Recurring local tooling / shell friction | `imn-friction-intelligence` | Record only; no automatic policy edits. |
| Feature → tickets (rd.md + eval.md + board) | `write-tickets` | Spec only; no implementation. |

**Default sequence for almost all work**:
1. `imn-elephant` (context + risk map)
2. Relevant domain skill(s)
3. `imn-regression-gate` (verification plan)
4. LOOP CHECK → synthesis

## Repository Invariants (non-negotiable)

- Generator: `build.py` (Python stdlib only). Never hand-edit `dist/`.
- Catalog: `content/articles.json` is authoritative. Never replace wholesale.
- Dual hosts: Netlify canonical + GitHub Pages secondary. Both must be verified independently when releasing.
- Visual baselines: optional local Playwright; never a publication gate.
- Featured images: separate from article body; validate signatures/dimensions; no conflicting social meta.

## Working Rules

- Read `README.md` + applicable `AGENTS.md` before any edit.
- `git status --short` + relevant diffs before relying on any snapshot.
- Prefer source-backed defaults over questions. Leave decisions explicit when authority is missing.
- No automatic deploy, merge, or baseline refresh without explicit authorization + verification.
- After any interruption, re-verify repo state before continuing.
- The unittest suite can take over 10 minutes on Windows. Run it in the background, send stdout and stderr to separate scratch files, then report the exit code and the end of stderr. Do not pipe it into `tail`.
- For one test module, use `python -X utf8 -m unittest discover -s tests -p <file>`, and read stderr separately.
- The unittest suite rebuilds `dist/`. Don't serve or measure `dist/` while it runs.
- On this Windows machine, don't run the full Playwright suite. Run the specs that cover the change, in the foreground with `--workers=1`, and use WSL2 or a freer machine for the per-article loops. Report a killed or timed-out run as incomplete.
- For page overflow and phone table layout, run `python -X utf8 build.py`, then `node scripts/check_layout.mjs`. It exits 1 on any finding.

## Output Discipline

Final response is the synthesized artifact only.  
No internal manifests, loop state, or "as an AI" language.  
Actionable, dense, evidence-tagged.
