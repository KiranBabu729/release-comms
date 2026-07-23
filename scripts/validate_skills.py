#!/usr/bin/env python3
"""Validate the structure of every skill in skills/.

Checks that each skill has the frontmatter fields an agent needs to load it, that the declared
name agrees with the directory name, that the instruction body stays within the length where
rules still hold, and that every file path referenced from SKILL.md actually resolves.

Usage:
    python scripts/validate_skills.py [--skills-dir skills]

Exits non-zero if any check fails, so it can gate CI.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_FIELDS = ("name", "description")
BODY_LINE_GUIDELINE = 500
MIN_DESCRIPTION_WORDS = 12

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", re.DOTALL)
# Matches markdown links and bare backticked paths pointing into the skill folder.
REFERENCE_RE = re.compile(r"(?:\]\(|`)((?:references|assets|evals|scripts)/[\w./-]+)(?:\)|`)")


class Findings:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, skill: str, message: str) -> None:
        self.errors.append(f"{skill}: {message}")

    def warn(self, skill: str, message: str) -> None:
        self.warnings.append(f"{skill}: {message}")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | None:
    """Return (fields, body) or None if no frontmatter block is present.

    This is a deliberately small parser: skill frontmatter is flat key/value with occasional
    folded scalars, so pulling in a YAML dependency for CI isn't worth it.
    """
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None

    raw, body = match.group(1), match.group(2)
    fields: dict[str, str] = {}
    current_key: str | None = None

    for line in raw.splitlines():
        if not line.strip():
            continue
        if line.startswith((" ", "\t")) and current_key:
            fields[current_key] = f"{fields[current_key]} {line.strip()}".strip()
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        current_key = key.strip()
        fields[current_key] = value.strip().lstrip(">|").strip()

    return fields, body


def validate_skill(skill_dir: Path, findings: Findings) -> None:
    name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"

    if not skill_md.is_file():
        findings.error(name, "missing SKILL.md")
        return

    text = skill_md.read_text(encoding="utf-8")
    parsed = parse_frontmatter(text)

    if parsed is None:
        findings.error(name, "SKILL.md has no YAML frontmatter block")
        return

    fields, body = parsed

    for field in REQUIRED_FIELDS:
        if not fields.get(field):
            findings.error(name, f"frontmatter missing required field '{field}'")

    declared = fields.get("name")
    if declared and declared != name:
        findings.error(name, f"frontmatter name '{declared}' does not match directory '{name}'")

    description = fields.get("description", "")
    if description and len(description.split()) < MIN_DESCRIPTION_WORDS:
        findings.warn(
            name,
            "description is very short; agents under-trigger skills, so it should name the "
            "contexts and phrasings that ought to load it",
        )

    body_lines = len(body.splitlines())
    if body_lines > BODY_LINE_GUIDELINE:
        findings.warn(
            name,
            f"body is {body_lines} lines (guideline {BODY_LINE_GUIDELINE}); consider moving "
            "detail into references/",
        )

    for ref in sorted(set(REFERENCE_RE.findall(text))):
        if not (skill_dir / ref).exists():
            findings.error(name, f"SKILL.md references '{ref}' which does not exist")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir", default="skills", type=Path)
    args = parser.parse_args()

    if not args.skills_dir.is_dir():
        print(f"No skills directory at '{args.skills_dir}'", file=sys.stderr)
        return 1

    skill_dirs = sorted(d for d in args.skills_dir.iterdir() if d.is_dir())
    if not skill_dirs:
        print(f"No skills found in '{args.skills_dir}'", file=sys.stderr)
        return 1

    findings = Findings()
    for skill_dir in skill_dirs:
        validate_skill(skill_dir, findings)

    for warning in findings.warnings:
        print(f"warning  {warning}")
    for error in findings.errors:
        print(f"error    {error}", file=sys.stderr)

    checked = len(skill_dirs)
    if findings.errors:
        print(f"\n{len(findings.errors)} error(s) across {checked} skill(s)", file=sys.stderr)
        return 1

    print(f"\nOK — {checked} skill(s) validated, {len(findings.warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
