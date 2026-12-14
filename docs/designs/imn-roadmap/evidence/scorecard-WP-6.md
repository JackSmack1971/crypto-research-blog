# Scorecard re-score and re-measurement (WP6-23, 2026-12-13)

The scores are the coding agent's own judgment from the measurements below, not an independent
reader review. Competitor sites were not re-fetched, so their columns in §2.3 are unchanged.

## Scores (1–5)

| Dimension | 12 Dec | Now | Target | Evidence and gap |
|---|---|---|---|---|
| Hook and lede | 4 | 4 | 4–5 | Openings not rewritten; `thesis-check.md` lists 2 weak ones |
| Plain-English jargon | 3 | 3 | 4 | **Short of target.** 10 glosses in 5 articles; 7-term glossary linked from 6 of 97 |
| Scannability | 2 | 4 | 4 | Takeaways and reading time 97/97; no paragraph of 90+ words |
| Up-front summary | 2 | 4 | 5 | **Short of target.** 97/97 boxes, but sentences copied verbatim; no plain-English "what this means" |
| Takeaway chart titles | 2 | 4 | 5 | 117/117 logged as takeaway titles; classification was done by the agent |
| Visual consistency | 1 | 4 | 4–5 | 11 chart colours; shared type on 97/97; some charts still lack a data table |
| Trust signals | 2 | 4 | 4–5 | Byline 97/97, About page, disclosure on 109/109 pages, "data as of" on 52 |
| Sourcing depth | 5 | 5 | 5 | G14: no unapproved text change |

## Section 2 numbers, same method before and after

Before: `baseline.json` (WP-0). After: the same metric functions over the WP-6 build.

| Measure | Before | After |
|---|---|---|
| Takeaway blocks | 7 | 97 |
| Visible bylines | 14 | 97 |
| JSON-LD author consistent | 3 different values | 97 × Bret Tousignant |
| Reading time shown | 0 | 97 |
| "Data as of" in header | 0 | 52 |
| Catalog `updated` entries | 0 | 7 |
| Distinct chart colours (SVG and CSS paint) | 350 | 11 |
| Paragraphs of 90+ words | 104 | 0 |
| Median words per paragraph | 53 | 49 (roadmap aim was ≤45: not met) |
| Articles without a figure | 14 | 13 |
| `/about/` | 404 | 200 |

The review's own figures (52.3 median words, 22 articles without figures, 106 long paragraphs) used
a different method; the table compares like with like.

Production checked on 2026-12-13 with plain GET requests: `/`, `/about/`, `/methodology/`,
`/start-here/`, `/glossary/` and `/sitemap.xml` all returned 200.
