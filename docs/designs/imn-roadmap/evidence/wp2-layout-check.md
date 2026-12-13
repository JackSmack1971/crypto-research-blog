# WP-2 layout, accessibility and visual check

Local evidence only (Windows, installed Playwright Chromium and axe-core). It is not a publication or CI gate, and nothing was installed for it.

**Compared:** `dist/` built from `main` (6bc0b4b) against `dist/` built from the WP-2 branch at 3e7fc2d, all 97 articles.

| Measure | Result |
|---|---|
| Horizontal page overflow at 320 / 390 / 768 / 1440 px | 0 pages before, 0 after |
| axe `color-contrast` violations at 1440 px | 0 before, 0 after |
| SVG `<text>` extending past its SVG box | 1 before (`bitcoin-rebound-spot-demand`), no page worse after |
| Elements whose computed style changed at 1440 px | 17,160 of 28,749: line-height, font size, vertical margins, font family, padding, letter spacing, max-width |
| Text colour, background, font weight, display, border changes | none |

**Screenshots reviewed by the agent** (before and after, sampled sections, not every screenful): all 7 Tier 1 articles; `venice-ai-privacy`, `aero-at-0-68`, `crypto-due-diligence-checklist`, `relative-strength-liquidity-trap-november-2026` (the one dark article). The owner's review is the PR preview.

**Visible changes to expect**

- Table cells are now 14 px everywhere. Before, they ranged from 11 px to 16 px, so some tables read smaller and some larger.
- Chart labels that had no font of their own, or an `Arial`/`system-ui` attribute, now use the shared sans stack.
- Heading and paragraph spacing follows one scale.

## Visual baselines (`visual-baselines/*.png`)

Not updated. `npx playwright test tests/visual.spec.ts --grep "(home|aero-at-0-68|bitcoin-buying-imbalance|venice-ai-privacy) @"` failed 12 of 12 on this machine. That includes the three `home` shots, although the built `index.html` is byte-identical to `main` and every new CSS rule is scoped to `.cr-article`. The committed images therefore do not match this machine independently of WP-2. The article failures also contain WP-2 changes, so they were not separated from the older mismatch. Refreshing from Windows would replace the baselines with platform-specific renders; this needs an owner decision.
