# Claude Agent Skills

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-1-blue)](skills/)
[![Validated](https://img.shields.io/badge/frontmatter-validated-brightgreen)](scripts/validate_skills.py)

Production-grade [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
for Claude — reusable, versioned capability modules that encode domain procedure, tone rules, and
output contracts so an agent produces consistent, review-ready work instead of plausible-sounding
prose.

Each skill here was built from a real operational bottleneck, not a demo prompt.

---

## Why skills rather than prompts

A system prompt is a single block loaded on every turn. A skill is a folder the agent loads in three
stages: name and description are always resident, the instruction body loads when a task matches,
and reference files load only when the task actually needs them.

That progressive disclosure is what makes a capability *detailed* without making it *expensive*. A
2,000-line tone corpus can sit in `references/` and cost nothing until the moment a draft needs
checking against it.

| | System prompt | Skill |
|---|---|---|
| Context cost | Always resident | Loads on match |
| Reusable across agents | Copy-paste | Reference the folder |
| Multiple workflows in one agent | All rules always loaded | Only relevant rules load |
| Versionable / shareable | Ad hoc | Named unit, git-tracked |
| Trigger risk | None — always applies | Depends on description quality |

The tradeoff is real: a skill only fires if the agent recognizes it should. That makes the
`description` field the most important line in the file, which is why every skill here treats it as
the primary design artifact.

---

## Skills

### [`pendo-guide-drafting`](skills/pendo-guide-drafting)

Converts a Jira Story or Epic into a build-ready in-app guide specification — the kind a Product Ops
team pastes straight into Pendo without rewriting.

**The bottleneck.** In-app guides get written after a feature is ready to ship, by a Product Ops team
working from handover notes. Matching the tone of every prior guide by hand is slow, and it makes
Product Ops the constraint on release velocity.

**The shift.** The person who owns the ticket generates the spec. Product Ops reviews, captures real
screenshots, and publishes — staying as the builder and QA gate rather than the author.

```mermaid
flowchart LR
    A[Jira ticket key] --> B[Agent loads skill]
    B --> C[Retrieve ticket:<br/>title, AC, designs]
    C --> D[Decompose into<br/>discrete UI steps]
    D --> E{Behavior<br/>documented?}
    E -->|Yes| F[Draft step]
    E -->|No| G[Flag in Open Questions]
    F --> H[Check against<br/>tone corpus]
    G --> H
    H --> I[Guide spec:<br/>steps + placeholders + gaps]
    I --> J[Ticket owner reviews]
    J --> K[Product Ops builds in Pendo]
```

[Full documentation →](skills/pendo-guide-drafting) · [Sample output →](examples/sample-output.md)

---

## Quick start

```bash
git clone https://github.com/KiranBabu729/claude-agent-skills.git
mkdir -p ~/.claude/skills
cp -r claude-agent-skills/skills/pendo-guide-drafting ~/.claude/skills/
```

Restart Claude Code; the skill loads automatically. For project scope instead of global, copy into
`.claude/skills/` inside the target repo.

**Claude.ai / Desktop** — zip the folder and upload under Settings → Capabilities → Skills:

```bash
cd skills && zip -r pendo-guide-drafting.zip pendo-guide-drafting
```

Then invoke it:

```
Create a Pendo guide draft for PROJ-1234
```

---

## Repository layout

```
claude-agent-skills/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── docs/
│   ├── ARCHITECTURE.md         # how skills load, and why it's structured this way
│   └── AUTHORING-GUIDE.md      # how to write a skill that actually triggers
├── examples/
│   └── sample-output.md        # real generated output from the skill
├── scripts/
│   └── validate_skills.py      # frontmatter + structure validator
├── .github/workflows/
│   └── validate.yml            # CI: runs the validator on every push
└── skills/
    └── pendo-guide-drafting/
        ├── SKILL.md            # frontmatter + core instructions
        ├── README.md           # human-facing docs
        ├── references/         # loaded on demand
        │   ├── style-guide.md
        │   └── formatting-examples.md
        ├── assets/
        │   └── guide-template.md
        └── evals/
            └── evals.json      # test prompts + assertions
```

---

## Design principles

**Explain the reasoning, not just the rule.** "Bullets break the tooltip layout because Pendo renders
the body as a single paragraph" survives a long generation. "DO NOT USE BULLETS" gets dropped around
step six. Every constraint in these skills carries its justification.

**Flag gaps; never fill them.** A plausible invented step ships to customers and gets discovered by
them. A flagged gap costs one clarifying message. The skills are written so the model's path of least
resistance is to escalate uncertainty rather than smooth over it.

**Split by load frequency.** Rules needed on every invocation live in `SKILL.md`. Worked examples,
corpora, and edge-case catalogues live in `references/` and load only when relevant.

**Design the trigger first.** The `description` field is the only thing the agent sees before the
skill fires. Vague description means the skill never loads, and an unloaded skill is worth exactly
zero. See [AUTHORING-GUIDE.md](docs/AUTHORING-GUIDE.md).

---

## Testing

Each skill ships an `evals/evals.json` with realistic prompts and objectively checkable assertions —
covering the happy path, a degenerate input, and a reformatting job.

The meaningful test is comparative: run each prompt with the skill loaded and without it. If the two
outputs are indistinguishable, the skill isn't earning its context and should be cut or sharpened.

Structural validation runs in CI:

```bash
python scripts/validate_skills.py
```

It checks that every skill has required frontmatter fields, that `name` matches the directory, that
the body stays under the 500-line guideline, and that every file referenced from `SKILL.md` actually
exists.

---

## License

MIT — see [LICENSE](LICENSE).
