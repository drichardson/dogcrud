#!/usr/bin/env -S uv run
"""
Checks .github/dependabot.yml for cooldown options Dependabot rejects per
package ecosystem. Dependabot only validates the file after it lands on the
default branch, so a bad configuration silently stops version updates.
"""

import sys
from pathlib import Path

import yaml

root = Path(__file__).parent.parent

# SemVer-bump cooldown days are only supported for ecosystems that report
# SemVer versions; Dependabot rejects the whole file otherwise.
# https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference#cooldown
NO_SEMVER_COOLDOWN = {"github-actions", "docker", "docker-compose"}
SEMVER_KEYS = ("semver-major-days", "semver-minor-days", "semver-patch-days")
DAY_KEYS = ("default-days", *SEMVER_KEYS)

config = yaml.safe_load((root / ".github/dependabot.yml").read_text())

problems: list[str] = []
for entry in config.get("updates", []):
    ecosystem = entry.get("package-ecosystem")
    cooldown = entry.get("cooldown") or {}
    for key in DAY_KEYS:
        if key not in cooldown:
            continue
        days = cooldown[key]
        if not isinstance(days, int) or not 1 <= days <= 90:
            problems.append(
                f"{ecosystem}: cooldown.{key} must be an integer from 1 to 90"
            )
    if ecosystem in NO_SEMVER_COOLDOWN:
        for key in SEMVER_KEYS:
            if key in cooldown:
                problems.append(
                    f"{ecosystem}: cooldown.{key} is not supported for this ecosystem; use default-days"
                )

if problems:
    print("\n".join(problems))
    sys.exit(1)
print("dependabot config ok")
