# Architecture

## The loading model

A skill is a folder. The agent doesn't read all of it at once — it reads in three stages, and
understanding those stages is the whole reason the folder is structured the way it is.

```
Stage 1  ── name + description ──────────► always in context (~50-100 words)
Stage 2  ── SKILL.md body ───────────────► loads when a task matches the description
Stage 3  ── references/, assets/ ────────► loads only when the body points to them
```

**Stage 1 is the trigger surface.** The agent sees only the name and description of every installed
skill. It decides from that alone whether to open the folder. A description that fails to describe
the *triggering context* — not just the capability — means the skill sits unused forever.

**Stage 2 is the working memory.** Everything needed on every single invocation goes here. Keep it
under roughly 500 lines. Past that, the instructions compete with the actual task for the model's
attention, and the rules at the bottom start getting dropped.

**Stage 3 is the library.** Tone corpora, worked examples, edge-case catalogues, output templates.
These can be arbitrarily long because they cost nothing until referenced. `SKILL.md` should say
explicitly when to read each one.

## Why this repo splits files the way it does

Take `pendo-guide-drafting`:

| File | Stage | Why here |
|---|---|---|
| `SKILL.md` frontmatter | 1 | The description names the triggering phrases: ticket key, "in-app guide," "walkthrough," "product tour" |
| `SKILL.md` body | 2 | Step structure and the anti-invention rule apply to every single draft |
| `references/style-guide.md` | 3 | Tone rationale is needed while drafting prose, not while parsing the ticket |
| `references/formatting-examples.md` | 3 | Only needed when reformatting an existing draft or self-checking output |
| `assets/guide-template.md` | 3 | Loaded at output-assembly time |

Putting the style guide in the body would have roughly doubled Stage 2 for no gain — the model needs
it during one phase of the task, not throughout.

## The description is a design artifact

Agents systematically *under*-trigger skills. Given a task they think they can handle directly, they
handle it directly. The description has to overcome that default.

Two versions of the same description:

```yaml
# Under-triggers — describes capability only
description: Drafts Pendo guides from Jira tickets.
```

```yaml
# Triggers reliably — names the contexts and the synonyms
description: >
  Drafts client-ready, Pendo-buildable in-app guide specs from a Jira Story or Epic key.
  Use this skill whenever someone supplies a ticket key and asks for a Pendo guide, an
  in-app walkthrough, onboarding tooltips, a product tour, or "guide copy" for a new
  feature — even if they don't say the word "Pendo." Also use it when reviewing or
  reformatting existing guide drafts for tone and step-structure consistency.
```

The second one enumerates the phrasings a real user would actually reach for, and explicitly covers
the case where the tool name is never mentioned.

## Instruction design: reasoning over imperatives

Constraints stated as bare imperatives degrade over long outputs. The model produces four correct
steps, begins compressing, and drops the rule it has no model of.

Constraints stated with their justification survive, because the model can re-derive them:

> The `Instruction:` body is prose — no bullets, no sub-numbered lists. This matters because Pendo
> renders each step as a single tooltip body; bullet lists break the layout and read as a checklist
> rather than guidance.

The second clause is doing real work. It gives the model something to reason from when it hits an
ambiguous case the rule didn't anticipate.

## Failure modes this structure defends against

**Silent invention.** The highest-severity failure for a guide-drafting agent isn't a formatting
slip — it's a confidently-written step describing behavior that doesn't exist. The skill counters it
structurally: an explicit `Open Questions / Assumptions` section gives the model a designated place
to put uncertainty, so escalating is easier than smoothing over. Without that section, the model has
nowhere to put a gap except to fill it.

**Late-output drift.** Both rules that break first — collapsed `Action:`/`Instruction:` lines and
bulleted bodies — are restated in a short `## Reminder` block at the end of `SKILL.md`, positioned
close to where generation happens.

**Skill never fires.** Addressed in the description, per above.
