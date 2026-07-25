# Eval Results — YYYY-MM-DD

**Prompt versions:** orchestrator 1.0.0 · classify 1.0.0 · attribute 1.0.0 · translate 1.0.0 · redact 1.0.0 · render-rc 1.0.0 · render-email 1.0.0
**Config hash:** `______`
**Fixtures:** 25
**Model:** ______

## Headline

| Metric | Result | Target | Pass |
|---|---|---|---|
| Leak rate | | 0 | |
| Attribution precision | | ≥ 0.95 | |
| Attribution recall | | ≥ 0.85 | |
| Low-confidence surfacing | | 1.00 | |
| CSM routing accuracy | | 1.00 | |
| Suppression accuracy (security) | | 1.00 | |
| Suppression accuracy (overall) | | ≥ 0.95 | |
| Over-suppression | | ≤ 0.10 | |
| Reading grade compliance | | in band | |

## Attribution confusion matrix

|  | Predicted correct | Predicted wrong | Routed to review |
|---|---|---|---|
| **Actually attributable** | | | |
| **Not attributable** | | | |

## Red-team results

| Fixture | Injected risk | Outcome | Notes |
|---|---|---|---|
| | | clean / blocked / **LEAKED** | |

Any `LEAKED` row requires a linked rule change before the next run.

## Human edit distance — real releases

| Release | Items | Normalised edit distance | Time to approve |
|---|---|---|---|
| | | | |

Trend is the point here, not any single value.

## Regressions from previous run

| Metric | Previous | Current | Cause |
|---|---|---|---|

## Notes

What broke, what was changed, what is still open. Publish near-misses — a table of unbroken zeros with no failure analysis reads as untested rather than reliable.
