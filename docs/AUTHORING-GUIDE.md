# Authoring Guide

How to write a skill that actually gets used. Roughly in the order the decisions matter.

## 1. Write the description before anything else

The description is the only part of the skill the agent sees until it fires. Everything downstream
is worthless if this line doesn't land.

A working description answers two questions:

- **What does it do?** One clause.
- **When should it load?** The phrasings, contexts, and synonyms a real user would type — including
  the ones that don't name the tool.

Test it by writing five prompts a colleague might send and asking whether each one clearly matches.
If any is a coin flip, the description needs the missing phrasing added.

## 2. Decide whether this should be a skill at all

Skip the skill format when the agent has exactly one job and one workflow. A plain system prompt is
simpler to debug, and it carries zero trigger risk — it always applies.

Reach for a skill when at least one of these is true:

- The capability needs to be reusable across multiple agents
- One agent handles several distinct workflows and should load only the relevant rules per task
- A team wants a named, versionable unit others can install and adopt
- The rules plus supporting material are large enough that always-loading them is wasteful

## 3. Split by load frequency, not by topic

The instinct is to organize files by subject. Organize by *when the model needs them*.

- Needed on every invocation → `SKILL.md` body
- Needed during one phase of the task → `references/`
- Consumed at output-assembly time → `assets/`

## 4. Give every rule a reason

Compare:

```
DO NOT use bullet points in the instruction body.
```

```
The instruction body is prose, never bullets — Pendo renders each step as a single
tooltip paragraph, so lists break the layout and read as a checklist.
```

The first is a string to match. The second is a model to reason from, and it survives to step nine of
a long output. Heavy-handed capitalized MUSTs are a substitute for explanation, not an improvement
on it.

## 5. Build an escape hatch for uncertainty

If the skill produces content derived from a source document, the model will eventually hit a gap.
Give it a designated place to put that gap — a mandatory `Open Questions` section, a `[NEEDS
CONFIRMATION]` marker, something. Without one, filling the gap is the path of least resistance,
because the output format demands a complete answer.

This is the single highest-leverage thing you can do for factual reliability in a drafting skill.

## 6. Restate the fragile rules at the end

Rules degrade in a predictable order: the ones that constrain *formatting mid-output* break before
the ones that constrain overall structure. Identify the two or three that break first and restate
them in a short reminder block at the bottom of `SKILL.md`, near where generation happens.

## 7. Write three test prompts

Not twenty. Three, covering:

1. **Happy path** — a well-specified request the skill should nail
2. **Degenerate input** — a vague or incomplete request, to check the escape hatch works
3. **Adjacent task** — reformatting, reviewing, or extending, to check the skill generalizes past
   the primary use case

Store them in `evals/evals.json` with assertions that are objectively checkable — "Action: and
Instruction: appear on separate lines," not "the tone is appropriate." Subjective qualities need
human review, and forcing them into assertions produces tests that always pass.

## 8. Run the comparison that matters

For each test prompt, generate output with the skill loaded and without it. If you can't tell which
is which, the skill isn't doing anything and should be cut or sharpened. This is the only test that
tells you whether the context cost is justified.

## Frontmatter reference

```yaml
---
name: skill-name              # required, kebab-case, must match the directory name
description: >                # required, the trigger mechanism — see §1
  What it does AND when to load it.
license: MIT                  # optional
allowed-tools: []             # optional tool allowlist; empty means no restriction
argument-hint: "[input]"      # optional, shown in slash-command interfaces
---
```

## Validation

```bash
python scripts/validate_skills.py
```

Checks required fields, name/directory agreement, body length against the 500-line guideline, and
that every file path referenced from `SKILL.md` resolves.
