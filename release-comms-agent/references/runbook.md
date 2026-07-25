# Weekly Runbook

Assumes a weekly production deployment. Adjust the offsets, not the order.

## T-1 day — generate

1. Run config validation. Fix mapping errors before generating anything.
2. Run the pipeline for the release window.
3. Review the **exception queue** only:
   - suppressed items and their reasons
   - low-confidence and `UNKNOWN` attributions
   - redaction findings
   - model-assigned categories

Do not read the whole output. If the exception queue is empty, the run is either clean or the rules have stopped matching — the config validator's dead-rule check is what distinguishes those.

## T-1 day — validate the Resource Centre draft

Client-facing artifact first, always. Check:

- No client names, internal service names, or security specifics
- Every announced feature has `flag_state = on`
- Entitlement-gated items are marked
- Reading level is appropriate for the audience, not for the engineer who wrote the ticket

Approve. The approved `relay_snippet` values now become the source for the internal email.

## T-1 day — validate the internal email

- Attribution table rows resolve to the right accounts
- Every row's CSM owner is correct
- Security rows are marked **DO NOT RELAY** and carry no `relay_snippet`
- *Needs attribution* block is populated rather than suppressed

Approve and send. Per-CSM by default; the digest version goes to leadership and support.

## T-0 — publish

1. Copy the paste-safe HTML from the draft view, not from the PDF or DOCX.
2. Paste into the Resource Centre editor. Spot-check list and link rendering.
3. Record the published `content_hash` against the release.

## T+1 day — reconcile

- Diff published content against the approved draft. Any delta is either a paste-fidelity bug or an unlogged edit; both are worth knowing about.
- Record human edit distance for the release.
- Log any CSM correction as a fixture candidate. Real corrections are better test cases than invented ones.

## Failure handling

| Situation | Action |
|---|---|
| Attribution table mostly `UNKNOWN` | Configuration or Jira hygiene problem. Do not send a mostly-empty table; send the feature section and flag the gap. |
| Redaction blocked most items | Check for a bad vocabulary rule before assuming the content is at fault. |
| Client-facing content published in error | Pull it, notify the CSMs before clients ask, add a fixture reproducing the case, then fix the rule. In that order. |
| Reviewer approved without reading | Not a tooling bug. Reduce queue size or reduce release frequency; do not add another confirmation dialog. |
