# Market Snapshot status board (WP5-13)

A static block for a new `market-snapshot` article. It uses the shared `cr-figure`, `cr-table` styles; no script, no live feed, no external request.

Rules: every reading is a dated observation with a source that the article also cites. Leave a row out rather than estimate it. State each row in words; colour is never the only signal.

```html
<figure class="cr-figure">
  <p class="cr-figure__title">[One sentence stating what the board shows]</p>
  <div class="cr-table">
    <table>
      <thead><tr><th scope="col">Indicator</th><th scope="col">Reading</th><th scope="col">Status</th><th scope="col">As of</th><th scope="col">What would change it</th></tr></thead>
      <tbody>
        <tr><th scope="row">[Indicator]</th><td>[Value and unit]</td><td>[Supports / Against / Unclear]</td><td>[Date and UTC time]</td><td>[Condition]</td></tr>
      </tbody>
    </table>
  </div>
  <figcaption class="cr-figure__source">Source: [named source]. Historical observations, not live quotes.</figcaption>
</figure>
```

Replace every bracketed field before publishing.
