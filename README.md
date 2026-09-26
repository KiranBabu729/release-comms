# Claude Agent Skills

*Built by Kiran Babu Ganesha.*

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-2-blue)](skills/)
[![Validated](https://img.shields.io/badge/frontmatter-validated-brightgreen)](scripts/validate_skills.py)

Production-grade [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
for Claude — reusable, versioned capability modules that encode domain procedure, tone rules, and
output contracts so an agent produces consistent, review-ready work instead of plausible-sounding
prose.

Each skill here was built from a real operational bottleneck, not a demo prompt.

---

## Skills

| Skill | Does | Trigger unit |
|---|---|---|
| [`pendo-guide-drafting`](skills/pendo-guide-drafting) | Converts a Jira Story or Epic into a build-ready in-app guide specification a Product Ops team can paste straight into Pendo. | One ticket key |
| [`release-comms-agent`](skills/release-comms-agent) | Turns a release window of closed tickets into a client-facing release note plus an internal CSM email attributing each fix to the client who reported it. | A release window |

Each skill folder carries its own README, references, configuration assets, evals, and sample
output. Start there for depth — this page covers only what applies across all of them.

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

With more than one skill installed, the risk sharpens — two skills describing adjacent work will
compete. The two here both convert Jira content into client-facing copy, so their descriptions
separate explicitly on the unit of work, and each names the other for the case it does not cover.

---

## Quick start

```bash
git clone https://github.com/KiranBabu729/claude-agent-skills.git
mkdir -p ~/.claude/skills
cp -r claude-agent-skills/skills/<skill-name> ~/.claude/skills/
```

Restart Claude Code; the skill loads automatically. For project scope instead of global, copy into
`.claude/skills/` inside the target repo.

**Claude.ai / Desktop** — zip the folder and upload under Settings → Capabilities → Skills:

```bash
cd skills && zip -r <skill-name>.zip <skill-name>
```

Invocation examples are in each skill's README.

---

## Repository layout

```
claude-agent-skills/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── docs/
│   ├── ARCHITECTURE.md         # how skills load, and why they're structured this way
│   └── AUTHORING-GUIDE.md      # how to write a skill that actually triggers
├── scripts/
│   └── validate_skills.py      # frontmatter + structure validator
├── .github/workflows/
│   └── validate.yml            # CI: runs the validator on every push
└── skills/
    ├── pendo-guide-drafting/
    └── release-comms-agent/
```

Every skill follows the same internal shape:

```
<skill-name>/
├── SKILL.md            # frontmatter + instructions loaded on trigger
├── README.md           # human-facing docs
├── references/         # loaded on demand
├── assets/             # templates, schemas, config skeletons
├── evals/              # test prompts + assertions
└── examples/           # real generated output
```

Nothing skill-specific lives at the repository root. `docs/` covers the skill format itself, not any
individual skill.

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
covering the happy path, a degenerate input, and at least one case where the correct behaviour is to
refuse or flag rather than produce.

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

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). New skills go in `skills/<name>/` following the shape above,
and must pass the validator before merge.

---

## License

Designed and built by **Kiran Babu Ganesha**. Apache License 2.0 — see [LICENSE](LICENSE).

Use these skills, change them, ship them, commercially or not. If you redistribute them or anything built from them, keep the copyright line and include the [NOTICE](NOTICE) file. [CITATION.cff](CITATION.cff) shows how to credit them.

