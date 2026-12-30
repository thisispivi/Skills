"""Run the installed scanners on a disposable copy of the repository and record what really ran.

  scan.py --repo . --out FOLDER [--only secrets,sast] [--list]

Raw results go to FOLDER, which must stay outside the repository or inside .git. The summary on stdout has
counts only. Network: Semgrep downloads rules, OSV-Scanner sends package names and versions to osv.dev,
Trivy downloads its checks. No source code is uploaded and metrics are off.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

import devskills
import gates

SEMGREP = ["p/default", "p/security-audit", "p/owasp-top-ten"]
SEMGREP_TAGS = {"js": ["p/javascript", "p/nodejs"], "ts": ["p/typescript"], "react": ["p/react"], "python": ["p/python"], "docker": ["p/dockerfile"]}


def semgrep_count(data):
    return len(data["results"])


def osv_count(data):
    return sum(len(p.get("groups") or p.get("vulnerabilities", [])) for r in data.get("results") or [] for p in r.get("packages", []))


def trivy_count(data):
    return sum(len(r.get("Misconfigurations") or []) for r in data.get("Results") or [])


def typos_count(data):
    return sum(row.get("type") == "typo" for row in data)


def plan(root, copy, out, present, files):
    """Return (category, name, command, accepted exit codes, result file, counter) for this repository."""
    configs = SEMGREP + [c for tag, names in SEMGREP_TAGS.items() if tag in present for c in names]
    docker = [n for n in files if re.search(gates.FILE_TAGS["docker"], n)]
    workflows = [n for n in files if re.search(gates.FILE_TAGS["workflows"], n)]
    shell = [n for n in files if re.search(r"\.(sh|bash)$", n)]
    rows = [
        ("secrets", "gitleaks-files", ["gitleaks", "dir", ".", "--no-banner", "--redact", "--exit-code", "0", "--report-format", "json", "--report-path", out / "gitleaks-files.json"], (0,), "file", len),
        ("secrets", "gitleaks-history", ["gitleaks", "git", root, "--no-banner", "--redact", "--exit-code", "0", "--report-format", "json", "--report-path", out / "gitleaks-history.json"], (0,), "file", len),
        ("sast", "semgrep", ["semgrep", "scan", "--metrics=off", "--disable-version-check", "--no-git-ignore", "--json", "--output", out / "semgrep.json", *[a for c in configs for a in ("--config", c)], "."], (0,), "file", semgrep_count),
        ("dependencies", "osv-scanner", ["osv-scanner", "scan", "source", "--recursive", "--format", "json", "."], (0, 1), "stdout", osv_count),
    ]
    if docker:
        rows.append(("containers", "trivy", ["trivy", "config", "--quiet", "--disable-telemetry", "--format", "json", "--output", out / "trivy.json", "."], (0,), "file", trivy_count))
        rows.append(("containers", "hadolint", ["hadolint", "--no-fail", "--format", "json", *docker], (0,), "stdout", len))
    if workflows:
        rows.append(("workflows", "zizmor", ["zizmor", "--offline", "--no-progress", "--format", "json", *workflows], (0, 10, 11, 12, 13, 14), "stdout", len))
        rows.append(("workflows", "actionlint", ["actionlint", "-format", "{{json .}}", *workflows], (0, 1), "stdout", len))
    if shell:
        rows.append(("shell", "shellcheck", ["shellcheck", "--format", "json", *shell], (0, 1), "stdout", len))
    rows.append(("spelling", "typos", ["typos", "--format", "json", "."], (0, 2), "lines", typos_count))
    return rows


def unlocked(copy, files):
    """List declared dependencies a scanner cannot see because no lockfile or exact version fixes them."""
    locks = "\n".join(gates.read(copy / n) for n in files if re.search(r"(package-lock\.json|pnpm-lock\.yaml|yarn\.lock|bun\.lock|uv\.lock|poetry\.lock|pdm\.lock)$", n))
    names = set()
    for name in files:
        if name.endswith("package.json"):
            try:
                data = json.loads(gates.read(copy / name))
                declared = {**(data.get("dependencies") or {}), **(data.get("devDependencies") or {})}
            except (ValueError, AttributeError, TypeError):
                continue
            names |= {key for key, value in declared.items() if not re.match(r"(workspace|file|link|catalog):", str(value))
                      and not re.search(r"(^|[\s\"'/])%s([\"'@:]|$)" % re.escape(key), locks, re.M)}
        elif re.search(r"requirements[\w.-]*\.txt$", name) and "requirements.lock" not in name:
            names |= {m for m in re.findall(r"(?m)^([A-Za-z][\w.-]*)(?![^\n]*==)", gates.read(copy / name))}
    return sorted(names)


def run(row, copy, out, timeout):
    """Run one scanner and describe the outcome without its raw messages."""
    category, name, command, accepted, source, count = row
    command = [str(part) for part in command]
    shown = " ".join(command).replace(str(out), "<out>")
    result = dict(category=category, tool=name, command=shown, status="not-installed", findings=None)
    binary = shutil.which(command[0])
    if not binary:
        return result
    version = subprocess.run([binary, "version" if command[0] == "gitleaks" else "--version"], capture_output=True, text=True, encoding="utf8", errors="replace", timeout=60)
    result["version"] = next((line.strip() for line in (version.stdout + version.stderr).splitlines() if re.search(r"\d+\.\d+", line)), "unknown")
    started = time.monotonic()
    try:
        done = subprocess.run([binary, *command[1:]], cwd=copy, capture_output=True, text=True, encoding="utf8", errors="replace",
                              timeout=timeout, env=dict(os.environ, PYTHONUTF8="1", SEMGREP_SEND_METRICS="off"))
    except subprocess.TimeoutExpired:
        return dict(result, status="failed", reason="timeout after %d seconds" % timeout)
    result["seconds"] = round(time.monotonic() - started, 1)
    target = out / (name + ".json")
    if source != "file":
        target.write_text(done.stdout, encoding="utf8")
    if name == "osv-scanner" and done.returncode == 128:
        return dict(result, status="failed", reason="no lockfile or package source found")
    if done.returncode not in accepted:
        (out / (name + ".stderr.txt")).write_text(done.stderr, encoding="utf8")
        return dict(result, status="failed", reason="exit code %d" % done.returncode)
    try:
        text = target.read_text("utf8")
        data = [json.loads(line) for line in text.splitlines() if line.strip()] if source == "lines" else json.loads(text or "null")
        result["findings"] = count(data or ([] if count in (len, typos_count) else {"results": []}))
    except (OSError, ValueError, KeyError, TypeError):
        return dict(result, status="failed", reason="unreadable result")
    if name == "semgrep" and data.get("errors"):
        result["partial"] = len(data["errors"])
    return dict(result, status="ran")


def summarize(rows, needed):
    """A category ran only when each of its tools ran."""
    result = {}
    for category in sorted({r["category"] for r in rows} | set(needed)):
        states = [r["status"] for r in rows if r["category"] == category]
        result[category] = dict(status="ran" if states and all(s == "ran" for s in states) else
                                "partial" if states and all(s in ("ran", "partial") for s in states) else "not-run", required=category in needed)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo", default=".")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--only", help="comma-separated categories")
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--list", action="store_true", help="show the commands without running them")
    args = parser.parse_args()
    shared, _ = devskills.paths(args.repo)
    root = shared.parents[1].resolve()
    files = gates.tracked(root)
    present = gates.tags(*gates.load(root))
    needed = gates.mandatory(present)
    out = (args.out or root / ".git").resolve()
    if not args.list:
        if not args.out or (out.is_relative_to(root) and not out.is_relative_to(root / ".git")):
            parser.error("--out must be a folder outside the repository or inside .git")
        out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="dev-skills-scan-") as folder:
        copy = Path(folder)
        rows = [r for r in plan(root, copy, out, present, files) if not args.only or r[0] in args.only.split(",")]
        if args.list:
            print("\n".join(" ".join(map(str, r[2])) for r in rows))
            return 0
        for name in files:
            (copy / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(root / name, copy / name)
        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(lambda row: run(row, copy, out, args.timeout), rows))
        unseen = unlocked(copy, files)
    for row in results:
        if row["tool"] == "osv-scanner" and row["status"] == "ran" and unseen:
            row.update(status="partial", reason="not locked, so not checked: " + ", ".join(unseen))
    head = gates.git(root, "rev-parse", "HEAD").strip()
    summary = dict(revision=head, dirty=bool(gates.git(root, "status", "--porcelain")), scanners=summarize(results, needed), tools=results)
    (out / "scan.json").write_text(json.dumps(summary, indent=2), encoding="utf8")
    print(json.dumps(summary, indent=2))
    return 0 if all(v["status"] == "ran" for k, v in summary["scanners"].items() if k in needed) else 1


if __name__ == "__main__":
    sys.exit(main())
