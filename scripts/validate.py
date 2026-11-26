#!/usr/bin/env python3
"""Check the repository's lightweight agent and skill definition conventions."""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = ("core-domain", "core-systems", "supporting", "general-purpose")
AGENTS = (
    "scientific-architect-lead",
    "chem-exposure-biophysics-specialist",
    "knowledge-and-evidence-synthesizer",
    "data-and-pipeline-engineer",
    "workbench-and-ui-builder",
    "adversarial-qa-and-provenance-auditor",
)
SKILL_SECTIONS = ("Purpose", "Inputs", "Procedure", "Outputs", "Review")
AGENT_SECTIONS = (
    "Role",
    "Primary trigger scenarios",
    "Skills",
    "Inputs",
    "Outputs",
    "Boundaries",
    "System prompt",
)
NAME_PATTERN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def check_definition(path, root, sections, expected_name, errors):
    label = path.relative_to(root)
    if not path.is_file():
        errors.append(f"{label}: missing file")
        return
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append(f"{label}: missing opening frontmatter delimiter")
        return
    try:
        end = lines.index("---", 1)
    except ValueError:
        errors.append(f"{label}: missing closing frontmatter delimiter")
        return

    fields = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.fullmatch(r"([a-z][a-z0-9_-]*):\s*(\S.*)", line)
        if not match:
            errors.append(f"{label}: frontmatter must use nonempty single-line key: value fields")
            continue
        key, value = match.groups()
        if key in fields:
            errors.append(f"{label}: duplicate frontmatter field {key}")
        fields[key] = value.strip()
    for field in ("name", "description"):
        if not fields.get(field):
            errors.append(f"{label}: missing {field} frontmatter")
    name = fields.get("name", "")
    if name and (not NAME_PATTERN.fullmatch(name) or name != expected_name):
        errors.append(f"{label}: name must be {expected_name!r} in lowercase kebab-case")
    for field in ("name", "description"):
        if fields.get(field) in ("''", '""', "null", "~"):
            errors.append(f"{label}: {field} must not be empty")

    body = "\n".join(lines[end + 1 :])
    headings = list(re.finditer(r"^## (.+?)\s*$", body, re.MULTILINE))
    for section in sections:
        matches = [i for i, heading in enumerate(headings) if heading.group(1) == section]
        if len(matches) != 1:
            errors.append(f"{label}: expected exactly one ## {section} section")
            continue
        index = matches[0]
        start = headings[index].end()
        stop = headings[index + 1].start() if index + 1 < len(headings) else len(body)
        if not body[start:stop].strip():
            errors.append(f"{label}: empty ## {section} section")


def validate(root):
    errors = []
    for name in AGENTS:
        path = root / "agents" / f"{name}.agent.md"
        check_definition(path, root, AGENT_SECTIONS, name, errors)
    for path in sorted((root / "agents").glob("*.agent.md")):
        name = path.name.removesuffix(".agent.md")
        if name not in AGENTS:
            check_definition(path, root, AGENT_SECTIONS, name, errors)

    template = root / "skills" / "SKILL.md"
    check_definition(template, root, SKILL_SECTIONS, "skill-name", errors)
    for category in CATEGORIES:
        if not (root / "skills" / category).is_dir():
            errors.append(f"skills/{category}: missing category directory")
    for path in sorted((root / "skills").rglob("SKILL.md")):
        if path == template:
            continue
        parts = path.relative_to(root / "skills").parts
        if len(parts) != 3 or parts[0] not in CATEGORIES:
            errors.append(f"{path.relative_to(root)}: expected skills/<category>/<skill-name>/SKILL.md")
            continue
        check_definition(path, root, SKILL_SECTIONS, parts[1], errors)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root (default: script parent)")
    args = parser.parse_args()
    root = args.root.resolve()
    errors = validate(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Agent and skill definitions are structurally valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
