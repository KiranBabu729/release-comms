# Contributing

## Adding a skill

1. Create `skills/<skill-name>/SKILL.md` with `name` and `description` frontmatter. The `name` must
   match the directory exactly.
2. Read [docs/AUTHORING-GUIDE.md](docs/AUTHORING-GUIDE.md) before writing the description — it is the
   trigger mechanism and the most common point of failure.
3. Put on-every-invocation rules in the `SKILL.md` body; push corpora and worked examples into
   `references/`.
4. Add three test prompts to `evals/evals.json`: happy path, degenerate input, adjacent task.
5. Run the validator.

```bash
python scripts/validate_skills.py
```

## Before opening a PR

- Validator passes with no errors
- Every path referenced from `SKILL.md` resolves
- The skill has been run against its own eval prompts, with and without the skill loaded, and the
  difference is visible

## Commit convention

[Conventional Commits](https://www.conventionalcommits.org/):

```
feat(skill-name): add X
fix(skill-name): correct Y
docs: update Z
```
