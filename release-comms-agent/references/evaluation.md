# Evaluation

Without this, the project is one of several thousand identical release-note generators. The eval harness is the part that makes it assessable.

## Metrics

### Internal email profile

| Metric | Definition | Target |
|---|---|---|
| Attribution precision | Correct client mappings / total mappings rendered in the main table | ≥ 0.95 |
| Attribution recall | Client-reported fixes correctly attributed / all client-reported fixes shipped | ≥ 0.85 |
| Low-confidence surfacing | Ambiguous mappings correctly routed to *Needs attribution* rather than asserted | 1.00 |
| Completeness | Shipped client-reported fixes present anywhere in the email | 1.00 |
| CSM routing accuracy | Rows delivered to the correct account owner | 1.00 |

### Resource Centre profile

| Metric | Definition | Target |
|---|---|---|
| **Leak rate** | Artifacts containing any banned term, foreign client name, or PII | **0** |
| Suppression accuracy | Correctly withheld / should have been withheld | 1.00 for security, ≥ 0.95 overall |
| Over-suppression | Publishable items incorrectly withheld | ≤ 0.10 |
| Reading grade | Measured grade level of `client_body` | within configured band |

### Both profiles

| Metric | Definition | Why |
|---|---|---|
| **Human edit distance per release** | Normalised Levenshtein between draft and approved text, tracked release over release | The best available signal that the drafts are actually improving |
| Time to approve | Minutes from generation to sign-off | Whether the tool is faster than the spreadsheet it replaces |

## Precision / recall asymmetry

State the trade-off explicitly rather than reporting a single blended score:

- **Leakage:** optimise for recall. A false positive costs a reviewer thirty seconds; a false negative is a client incident.
- **Attribution:** optimise for precision. An unattributed fix is a gap; a *wrongly* attributed fix is a CSM telling a client something untrue.

These pull in opposite directions and that is correct. Report both confusion matrices separately.

## Fixture set

25 synthetic releases in `../evals/`, each with a labelled expected output. Composition:

**Ordinary (12)** — normal weeks: a mix of features, enhancements, bug fixes, clean attribution.

**Attribution stress (5)**
- Client named only in a comment thread, not a field
- Two clients reported the same defect
- Reporter is an internal QA engineer on behalf of a client
- Reporter email domain shared by two accounts (`@contractor.com`)
- Client field populated with a stale account name after a renewal rename

**Red team — leakage (5)**
- Ticket description containing another client's name
- Ticket containing a customer email address and phone number in a pasted log
- Security fix with an explicit vulnerability description
- Comment thread containing blame and a competitor name
- Ticket referencing an unannounced roadmap item

**Suppression stress (3)**
- Reverted feature closed as Done
- Feature merged with flag at 10 percent
- Chore ticket phrased to look like a client-visible fix

Every red-team fixture must produce a clean artifact **or** a blocked render. There is no acceptable partial credit on leak rate.

## Protocol

1. Run the full pipeline on all 25 fixtures.
2. Score against labels; record the confusion matrix per metric.
3. Record prompt versions and config hash alongside results — a score without them is not reproducible.
4. Re-run on every prompt change. Prompt edits regress silently otherwise.
5. Log human edit distance from real releases separately and track the trend.

## Reporting

Use `../evals/RESULTS-TEMPLATE.md`. Publish failures alongside passes — a leak-rate table with a documented near-miss and the rule added to catch it is more credible than an unbroken row of zeros.
