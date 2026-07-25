# Release Comms Agent

Turns a release window of closed Jira tickets into two reviewed drafts: a client-facing Resource
Centre note, and an internal CSM email whose defect table attributes each fix to the client who
reported it.

Neither is sent automatically. The skill drafts; a human validates and publishes.

## The bottleneck

Release-note generation is a crowded category. Almost none of it answers the question a CSM actually
has on release day:

> *Which of my accounts reported something that got fixed this week, and what am I allowed to tell them?*

Product Ops answers that question manually, per release, by cross-referencing tickets against
accounts and then rewriting each fix into something safe to send. It is slow, it is the same work
every week, and it scales badly as release cadence rises.

## The shift

The mapping — ticket to reporting client to account owner to an approved sentence — is generated.
Product Ops reviews the exception queue rather than assembling the table, and CSMs get pre-approved
relay text instead of writing twelve different descriptions of the same fix.

## Design position

**Two audiences, two render profiles, one source object.** The same tickets render under opposite
rules: the internal email requires client names, the client-facing note forbids them. Policy is
enforced at the profile boundary rather than sprinkled through the pipeline.

**`UNKNOWN` is a first-class state.** An unresolved attribution is surfaced for review, never
guessed. A missing row is a gap; a wrong row is a CSM telling a client something untrue.

**The model handles language, not bookkeeping.** Classification thresholds, attribution joins,
suppression rules and table construction stay deterministic. Where the model is *not* used is the
deliberate part.

## Flow

```mermaid
flowchart LR
    A[Release window] --> B[Pull closed tickets]
    B --> C[Classify by<br/>client-observable effect]
    C --> D[Suppress:<br/>security, internal,<br/>reverted, flagged off]
    D --> E{Client<br/>resolvable?}
    E -->|high / medium| F[Attribution table]
    E -->|low / unknown| G[Needs attribution]
    F --> H[Translate to<br/>client voice]
    H --> I[Redact<br/>client-facing only]
    I --> J[Resource Centre draft]
    J --> K[Human approves]
    K --> L[Internal CSM email<br/>reusing approved relay text]
```

## Usage

```
Draft release communications for 2026-W30
```

The window or fix version is required. Without it the skill asks rather than guessing, because a
wrong window produces a note that is either premature or duplicated.

## Configuration

Every company's Jira is configured differently, which is the real portability problem — not the
number of connectors. Copy the skeletons from `assets/` and map them to your instance:

| File | Purpose |
|---|---|
| `assets/jira-mapping.example.yaml` | Which fields, types, statuses and projects mean what |
| `assets/accounts.example.yaml` | Account, domains, CSM owner, tier — the table that makes attribution work |
| `assets/suppression-rules.example.yaml` | What never reaches clients |
| `assets/vocabulary.example.yaml` | Controlled terms, banned phrases, reading grade |

Start with `references/configuration.md`. Most first-week errors are mapping problems, not model
problems — fix the config before touching the prompt.

## Documentation

| File | Contents |
|---|---|
| `references/architecture.md` | Pipeline stages, canonical object, attribution chain, failure modes |
| `references/safety-policy.md` | Suppression, redaction, security handling, forwarding risk |
| `references/stage-prompts.md` | Per-stage contracts with worked examples |
| `references/configuration.md` | Mapping onto a specific Jira instance |
| `references/evaluation.md` | Metrics, red-team fixtures, scoring protocol |
| `references/runbook.md` | Weekly operating procedure |

## Testing

`evals/evals.json` covers five cases: a standard release across both profiles, an unresolvable
attribution, a leak attempt carrying a foreign client name and personal data, suppression of a
partially-flagged and a reverted item, and a ticket too thin to describe honestly.

The leak case is the one that matters. Every other metric is a quality question; that one is an
incident.

Results template: `evals/RESULTS-TEMPLATE.md`.

## Known limits

- Attribution quality is capped by Jira hygiene. A team that does not record the reporting client
  gets a mostly-empty table, and no amount of prompting fixes that.
- Merged is not released. Without flag state in Jira, premature announcements stay possible.
- Entitlement data usually lives outside Jira. Without it, tier-gated features get announced to
  accounts that cannot buy them.
- The review step can be gamed under time pressure. A reviewer clearing a queue quickly is the
  realistic failure, not an adversarial one.

## Relationship to `pendo-guide-drafting`

Both convert Jira content into client-facing copy, so the trigger boundary matters:

| | `pendo-guide-drafting` | `release-comms-agent` |
|---|---|---|
| Unit | One ticket key | A release window of tickets |
| Output | One in-app guide spec | Two audience-specific artifacts |
| Question answered | How does a user do this? | What changed, and who do we tell? |
