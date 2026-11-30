#!/usr/bin/env python3
"""Validate the documentation foundation without third-party dependencies."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "AGENTS.md",
    "README.md",
    "docs/00-EMPIRE-CHARTER.md",
    "docs/01-PRODUCT-BLUEPRINT.md",
    "docs/02-ORCHESTRATION.md",
    "docs/03-KNOWLEDGE-GOVERNANCE.md",
    "docs/04-ROADMAP.md",
]

def main() -> int:
    failures = []
    checks = 0
    for rel in REQUIRED:
        checks += 1
        if not (ROOT / rel).is_file():
            failures.append(f"Missing required file: {rel}")
    for rel in REQUIRED:
        path = ROOT / rel
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        if rel.endswith(".md"):
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_path = (path.parent / target.split("#", 1)[0]).resolve()
                checks += 1
                if not target_path.exists():
                    failures.append(f"Broken local link in {rel}: {target}")
    agent_text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    for token, label in [
        ("ROCKSOUL", "human founder identity"),
        ("MYLUFT", "coordinator identity"),
        ("TaskOS", "task coordination policy"),
        ("atomic", "atomic delivery policy"),
    ]:
        checks += 1
        if token.casefold() not in agent_text.casefold():
            failures.append(f"Missing required operating principle: {label}")
    if failures:
        print("\n".join(f"FAIL: {item}" for item in failures))
        print(f"Blueprint validation: FAILED ({len(failures)} findings / {checks} checks)")
        return 1
    print(f"Blueprint validation: PASS ({checks} checks)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
