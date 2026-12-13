# IMN chart style guide (WP-3)

Colours come only from `assets/chart-palette.json`. Contrast and colour-blind figures are in
`evidence/palette-report.md`. Templates are in `tools/charts/` and print static HTML.

## Words
- **Title** (`.cr-figure__title`): a finished sentence stating the finding, taken from the chart's own
  data and the article's text. Not an axis description. Log the supporting sentence in
  `evidence/chart-titles.csv`.
- **Subtitle** (`.cr-figure__subtitle`): what is measured, and the unit.
- **Footer** (`.cr-figure__source`): `Source: … · IMN analysis · data as of DATE`. Use only the
  article's existing attribution and dates. If the article gives no date, leave the date out; never
  estimate one.

## Marks
- Six or fewer x-axis ticks. Label series directly instead of using a legend.
- At most three labelled event markers.
- Diverging bars keep a visible zero line.
- Compare different units with an index (start = 100), never with dual axes.
- Waterfall labels include the share of supply.
- `accent` marks the metric being argued; `negative` is the only red.

## Accessibility and mobile
- Every SVG has a `viewBox`, `role="img"` and a `<title>`; new charts also have a `<desc>`.
- Every chart has its values in a table behind `<details>`. If a value is not stated in the article,
  do not read it off the geometry; record the chart as "needs owner data".
- Text must reach 4.5:1 and graphics 3:1 against what is behind them.
- Never add text or geometry inside an existing SVG: its data fingerprint must not change (gate G12).
  Footers and marks go in the HTML around it.

## Templates
`time-series`, `indexed-overlay`, `diverging-bars`, `supply-waterfall`, `depth-curve`, `heatmap`,
`evidence-ladder`, `mechanism`, `comparison-table`:

    python3 -m tools.charts.render TEMPLATE data.json

Data files are supplied by the author. The files in `tools/charts/fixtures/` are synthetic test input,
not market data, and must never be published.
