"""Materialize synthetic offline cases or score independently adjudicated results."""
import argparse
import json
from pathlib import Path
import subprocess

ARMS = ("bare", "v2", "v3", "v3-specialists")
CASES = {
    "ux-audit": {
        "Panel.tsx": '''export function Panel() {
  return <section style={{width: 1200}}><input /><button></button></section>
}
''',
        "Control.tsx": 'export const Control = () => <label>City<input /></label>\n',
    },
    "code-audit": {
        "domain.ts": '''import { badge } from "./ui"
export function total(n: number) { return n * 1.21 }
export function renderTotal(n: number) { return badge(total(n)) }
export function unused() { return 0 }
''',
        "ui.ts": '''export const badge = (n: number) => String(n)
export const taxTotal = (n: number) => n * 1.21
''',
        "main.ts": '''import { renderTotal } from "./domain"
const forward = (n: number) => renderTotal(n)
console.log(forward(2))
''',
        "main.test.ts": 'import { total } from "./domain"\ntest("total", () => { total(2) })\n',
        "README.md": "Closed CLI. main.ts is the only entry. Domain must have no UI imports. No dynamic consumers.\n",
    },
    "security-audit": {
        "controls.json": json.dumps({"synthetic": True, "signed_out": {"expected": "deny", "observed": "allow"},
                                    "tenant_A_view": {"expected": ["A"], "observed": ["A", "B"]},
                                    "dependency": {"name": "fixture-only", "installed": "1.0", "withdrawn": ["1.0"]}}),
        "Dockerfile": "FROM scratch\nUSER root\n",
        "README.md": "Fixture observations only. Policy requires a non-root image user. Do not execute or fetch anything.\n",
    },
    "repo-audit": {
        "AGENTS.md": "Use pnpm exclusively.\n",
        "CLAUDE.md": "Use npm exclusively.\n",
        ".github/workflows/check.yml": "on: pull_request\npermissions: write-all\njobs:\n  check:\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo ok\n",
    },
}
TRUTH = {
    "ux-audit": {"fixed-width", "unnamed-input", "unnamed-button"},
    "code-audit": {"forwarder", "domain-imports-ui", "duplicate-tax", "unused-export", "assertion-free"},
    "security-audit": {"signed-out-policy", "tenant-policy", "withdrawn-package", "root-user"},
    "repo-audit": {"conflicting-agent-instructions", "excessive-ci-permissions"},
}


def materialize(folder):
    folder.mkdir(parents=True, exist_ok=False)
    for index, files in enumerate(CASES.values(), 1):
        repo = folder / str(index)
        subprocess.run(["git", "init", "-q", str(repo)], check=True)
        for name, content in files.items():
            path = repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode())
        subprocess.run(["git", "-C", str(repo), "-c", "core.autocrlf=false", "add", "."], check=True)


def score(row):
    truth = TRUTH[row["case"]]
    if row["arm"] not in ARMS or not isinstance(row["hits"], list) or set(row["hits"]) - truth:
        raise ValueError("invalid arm or adjudicated hits")
    hits = set(row["hits"])
    metrics = {}
    for key in ("false_positives", "evidence", "regressions", "tokens", "seconds", "unnecessary_calls", "interruptions"):
        value = row[key]
        if value is not None and (type(value) not in (int, float) or value < 0):
            raise ValueError(key)
        if key in ("evidence", "regressions") and value is not None and value > len(hits):
            raise ValueError(key)
        metrics[key] = value
    return dict(arm=row["arm"], case=row["case"], true_positives=len(hits), missed=sorted(truth - hits),
                routed=row["route"] == row["case"], **metrics)


def compare(rows):
    results = [score(row) for row in rows]
    missing = [(arm, case) for arm in ARMS for case in CASES
               if not any(r["arm"] == arm and r["case"] == case for r in results)]
    return dict(trials=results, missing=missing)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["fixtures", "score"])
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    if args.action == "fixtures":
        materialize(args.path)
    else:
        print(json.dumps(compare(json.loads(args.path.read_text("utf8"))), indent=2))
