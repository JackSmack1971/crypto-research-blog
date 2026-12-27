---
name: imn-ux-change-validation
description: Implements one approved UX or accessibility change to Independent Market Notes (layout, styling, contrast, keyboard, responsive behavior) without altering essay composition. Use after the design is approved, whether in the request, a design doc or a ready ticket. Not for undecided redesigns or for search and related-note behavior.
---

# Independent Market Notes UX change validation

Use for one bounded UX or accessibility slice whose intended outcome and approval state are established. Approval may be explicit in the user's request or recorded in an applicable design/EGM artifact or a `ready` ticket from `write-tickets`; verify the source of approval and translate it into observable acceptance criteria before implementation. Read applicable instructions, `README.md`, relevant artifacts, and actual source. If a material product or editorial decision is unresolved, continue independent investigation but do not make that decision through implementation.

## Preserve design and editorial intent

- Treat approved contrast, interaction, and content-composition decisions as constraints; verify the relevant decision artifact instead of relying on a summary.
- Preserve each essay's individual typography, charts, tables, and layout. Shared tokens or wrappers may be changed only within the approved slice.
- Keep article links available in initial HTML if JavaScript is unavailable. Preserve keyboard access, visible focus, semantic structure, and responsive behavior.
- Do not select or ship a related-note ranking policy based on implementation convenience. For that work, use the content-discovery dry-run and wait for review of its candidate results and policy.

## Validate the slice

Define observable acceptance checks from the approved design and record the relevant route, interaction, or article structure for each check. Inspect affected routes at relevant viewports and representative article structures. Run the `imn-regression-gate` skill to choose and report the checks. For overflow and phone table layout the repository has `node scripts/check_layout.mjs` (build first). When browser tooling is already available and the task includes visual/accessibility review, inspect functional behavior, keyboard flow, overflow, accessibility output, and expected/actual/diff screenshots. Playwright is optional local evidence in this repository, not publication CI; do not install or repair it for routine validation.

Classify failures as behavioral, accessibility, intended visual change, accidental visual regression, or environment-specific rendering only when evidence supports that classification. Refresh only reviewed screenshot targets after confirming intended differences; never weaken thresholds or hide findings with exceptions. Report checks and any human review still needed. This skill does not authorize deployment.
