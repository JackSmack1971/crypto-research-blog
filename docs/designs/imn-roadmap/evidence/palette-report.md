# WP-3 palette report (WP3-01)

Lock authority: owner kickoff D6 ("agent proposes and applies the palette"), recorded in roadmap §4.1.

## Roles and WCAG contrast

| Role | Hex | on #ffffff | on #f6f4fa | Use |
|---|---|---|---|---|
| ink | `#211b30` | 16.61 | 15.22 | primary series, labels |
| accent | `#6c36c9` | 6.98 | 6.39 | the metric being argued |
| secondary | `#8a5a00` | 5.93 | 5.43 | second series |
| negative | `#b23a48` | 5.85 | 5.36 | single muted red |
| muted | `#625b70` | 6.46 | 5.92 | reference series, axis text |
| grid | `#e0d9ea` | 1.37 | 1.26 | gridlines and box outlines (decorative) |
| surface | `#f6f4fa` | 1.09 | 1.00 | panel fill |
| paper | `#ffffff` | 1.00 | 1.09 | background |

ink, accent, secondary, negative and muted pass 4.5:1 (text) and 3:1 (graphics, WCAG 1.4.11) on both backgrounds.
grid, surface and paper are backgrounds or decoration and must never carry information alone.

## Sequential ramp (heatmaps)

| Step | Hex | vs #ffffff | ink on it | white on it |
|---|---|---|---|---|
| 1 | `#ede7f8` | 1.21 | 13.75 | 1.21 |
| 2 | `#cdbcec` | 1.75 | 9.49 | 1.75 |
| 3 | `#a98bdd` | 2.83 | 5.87 | 2.83 |
| 4 | `#8251cc` | 5.25 | 3.16 | 5.25 |
| 5 | `#56289f` | 9.55 | 1.74 | 9.55 |

**Limit:** steps 1–3 are below 3:1 against the page. Every heatmap cell therefore carries its word and an outline; colour is never the only signal.

## Colour-blind check

CIE76 ΔE between series roles under simulated colour-vision deficiency (Machado et al. 2009, severity 1.0). Closest three pairs per condition:

| Vision | Closest pairs (ΔE) |
|---|---|
| normal | ink/muted 28.7, secondary/negative 47.7, negative/muted 51.8 |
| deuteranopia | secondary/negative 25.7, ink/muted 28.7, negative/muted 35.4 |
| protanopia | negative/muted 20.4, ink/muted 28.6, ink/negative 33.2 |
| tritanopia | accent/muted 17.7, ink/muted 28.4, ink/accent 32.6 |

Every pair stays above ΔE 14. Charts must still label series directly (style guide), never rely on a legend of swatches.
