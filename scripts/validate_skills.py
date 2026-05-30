#!/usr/bin/env python3
"""Validate repository SKILL.md files for basic frontmatter and required sections."""
from __future__ import annotations
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REQUIRED_SECTIONS = [
    "## Overview",
    "## Current Human Workflow",
    "## Atomic Step Breakdown",
    "## Agentic Replacement Map",
    "## Inputs",
    "## Outputs",
    "## EHR / FHIR Touchpoints",
    "## Safety and Human Review",
    "## Demo Test Cases",
    "## Implementation Checklist",
]

errors: list[str] = []
for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
    text = skill.read_text(encoding="utf-8")
    rel = skill.relative_to(ROOT)
    if not text.startswith("---\n"):
        errors.append(f"{rel}: missing opening frontmatter")
        continue
    match = re.search(r"\n---\n", text[4:])
    if not match:
        errors.append(f"{rel}: missing closing frontmatter")
        continue
    frontmatter = text[4: 4 + match.start()]
    if "name:" not in frontmatter or "description:" not in frontmatter:
        errors.append(f"{rel}: frontmatter must include name and description")
    for section in REQUIRED_SECTIONS:
        if section not in text:
            errors.append(f"{rel}: missing {section}")
    if len(text) > 100_000:
        errors.append(f"{rel}: too large")

if errors:
    print("Skill validation failed:")
    for err in errors:
        print("-", err)
    sys.exit(1)
print("OK: validated", len(list((ROOT / "skills").glob("*/SKILL.md"))), "skill files")
