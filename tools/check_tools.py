#!/usr/bin/env python3
"""List tools in the dev-skills needs map whose repository is archived, gone or quiet for over a year.

  python3 tools/check_tools.py        # needs an authenticated gh
"""
from concurrent.futures import ThreadPoolExecutor
import datetime
import json
import pathlib
import subprocess
import sys

MAP = pathlib.Path(__file__).resolve().parent.parent / "plugins/dev-skills/scripts/capabilities.json"


def problem(repo, today, stable):
    """Return why a repository should not be recommended, or None; finished standards may be quiet."""
    out = subprocess.run(["gh", "api", "repos/" + repo, "--jq", "[.archived, .pushed_at, .full_name]"], capture_output=True, text=True)
    if out.returncode:
        return "unreadable: " + out.stderr.strip()[:80]
    archived, pushed, name = json.loads(out.stdout)
    if archived:
        return "archived"
    if not stable and (today - datetime.date.fromisoformat(pushed[:10])).days > 365:
        return "last push " + pushed[:10]
    return "moved to " + name if name.lower() != repo.lower() else None


def main():
    """Check each repository once and print the tools that need a decision."""
    tools = json.loads(MAP.read_text(encoding="utf-8"))["tools"]
    repos = sorted({spec["repo"] for spec in tools.values()})
    stable = {spec["repo"] for spec in tools.values() if spec.get("stable")}
    with ThreadPoolExecutor(8) as pool:
        found = dict(zip(repos, pool.map(lambda repo: problem(repo, datetime.date.today(), repo in stable), repos)))
    rows = ["%s (%s): %s" % (repo, ", ".join(n for n, s in tools.items() if s["repo"] == repo), why) for repo, why in found.items() if why]
    print("\n".join(rows) or "all %d repositories active" % len(repos))
    return 1 if rows else 0


if __name__ == "__main__":
    sys.exit(main())
