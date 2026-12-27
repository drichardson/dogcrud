#!/usr/bin/env -S uv run
"""
Checks that .github/workflows/actions.lock covers every remote action
reference used by the workflows, and vice versa. Offline equivalent of
`gh actions-lock --verify-local`.
"""

import sys
from pathlib import Path

import yaml

root = Path(__file__).parent.parent
workflows_dir = root / ".github/workflows"

lock = yaml.safe_load((workflows_dir / "actions.lock").read_text())
locked_workflows = lock.get("workflows") or {}

problems: list[str] = []
seen: set[str] = set()
for path in sorted(workflows_dir.glob("*.y*ml")):
    rel = f".github/workflows/{path.name}"
    seen.add(rel)
    doc = yaml.safe_load(path.read_text()) or {}
    refs: set[str] = set()
    for job in (doc.get("jobs") or {}).values():
        if not isinstance(job, dict):
            continue
        if isinstance(job.get("uses"), str):
            refs.add(job["uses"])
        for step in job.get("steps") or []:
            if isinstance(step, dict) and isinstance(step.get("uses"), str):
                refs.add(step["uses"])
    refs = {r for r in refs if not r.startswith("./") and not r.startswith("docker://")}

    if rel not in locked_workflows:
        problems.append(f"{rel}: workflow is not onboarded in actions.lock")
        continue
    locked = set(locked_workflows[rel] or [])
    for ref in sorted(refs - locked):
        problems.append(
            f"{rel}: {ref} is missing from actions.lock; run `gh actions-lock`"
        )
    for ref in sorted(locked - refs):
        problems.append(f"{rel}: actions.lock lists unused {ref}")

for rel in sorted(set(locked_workflows) - seen):
    problems.append(f"{rel}: actions.lock lists a workflow that does not exist")

if problems:
    print("\n".join(problems))
    sys.exit(1)
print("actions lockfile ok")
