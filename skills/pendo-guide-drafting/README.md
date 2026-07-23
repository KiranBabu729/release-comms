# pendo-guide-drafting

Converts a Jira Story or Epic into a build-ready in-app guide specification — the kind a Product Ops
team can paste straight into Pendo without rewriting.

## The problem

In-app guides are typically written after a feature is ready to ship, by a Product Ops team working
from handover notes. Matching the tone of prior guides by hand is slow, and it makes Product Ops a
bottleneck as release velocity rises.

## The shift

The person who owns the ticket generates the spec. Product Ops reviews, captures real screenshots,
and publishes — staying as the builder and QA gate rather than the author.

```
Ticket key  ->  agent drafts spec  ->  ticket owner reviews  ->  Product Ops builds in Pendo
```

## Usage

```
Create a Pendo guide draft for PROJ-1234
```

Or, with context inline:

```
Draft a Pendo guide for PROJ-1234 — it's the multi-day meeting scheduler,
requires the Scheduling Pro license.
```

## Output

A markdown guide spec containing:

- Header with guide title and ticket reference
- Step 1 intro with a `Note:` callout for prerequisites
- Numbered steps, each with `Action:` and `Instruction:` on separate lines plus a screenshot
  placeholder
- Closing confirmation step
- `Open Questions / Assumptions` capturing anything the ticket left ambiguous

## Design decisions

**Prose instruction bodies, never bullets.** Pendo renders each step body as a single tooltip
paragraph. Bullets break the layout and read as a checklist.

**Gaps are flagged, not filled.** A plausible invented step ships to customers and gets discovered by
them. A flagged gap costs one clarifying message.

**`Note:` is reserved.** Only licensing, permissions, and dependencies. Once it carries general
commentary, users stop reading it.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | Frontmatter and core instructions |
| `references/style-guide.md` | Tone patterns with the reasoning behind each |
| `references/formatting-examples.md` | Before/after corrections for recurring mistakes |
| `assets/guide-template.md` | Blank skeleton |
| `evals/evals.json` | Test prompts and assertions |

## Skill vs. system prompt

A plain system prompt is simpler when the agent has one job and one workflow — easier to debug, zero
trigger risk. The skill format earns its keep when the capability must be reusable across agents,
when one agent switches between distinct workflows and should load only the relevant rules, or when
a team wants a named, versionable unit others can adopt.
