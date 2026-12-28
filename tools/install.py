"""Plan or explicitly apply user-scoped Dev Skills installation. Never edit settings directly."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/dev-skills"
OFFICIAL = "claude-plugins-official"
LOCK = Path(__file__).with_name("install-lock.json")


def fingerprint(folder):
    digest = hashlib.sha256()
    if not folder.is_dir() or folder.is_symlink():
        raise ValueError("Missing or linked plugin folder")
    for path in sorted(folder.rglob("*"), key=lambda p: p.relative_to(folder).as_posix()):
        if path.is_symlink():
            raise ValueError("Linked plugin content")
        if path.is_file():
            data = path.read_bytes()
            if b"\0" not in data:
                data = data.replace(b"\r\n", b"\n")
            digest.update(path.relative_to(folder).as_posix().encode() + b"\0" + hashlib.sha256(data).digest())
    return digest.hexdigest()


def cli(*args):
    run = subprocess.run(["claude", *args], capture_output=True, encoding="utf8", timeout=90)
    if run.returncode:
        raise ValueError("Claude CLI failed. Inspect plugin list before retrying.")
    return run.stdout


def inspect():
    version = cli("--version").strip().split()[0]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version) or tuple(map(int, version.split("."))) < (2, 1, 304):
        raise ValueError("Use Claude Code 2.1.304 or later and verify plugin CLI compatibility")
    plugins = json.loads(cli("plugin", "list", "--json"))
    markets = json.loads(cli("plugin", "marketplace", "list", "--json"))
    if not isinstance(plugins, list) or not isinstance(markets, list):
        raise ValueError("Unexpected CLI inventory")
    for item in plugins:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"]:
            raise ValueError("Unknown plugin identity")
    sources = {m["name"]: m for m in markets}
    if len(sources) != len(markets):
        raise ValueError("Duplicate marketplace names")
    return version, plugins, sources


def local_names():
    home = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude"))
    for parent in (home, Path.cwd() / ".claude"):
        for command in (parent / "commands").glob("*.md"):
            yield command.stem
        for skill in (parent / "skills").glob("*/SKILL.md"):
            yield skill.parent.name
        for manifest in (parent / "plugins").glob("*/.claude-plugin/plugin.json"):
            yield json.loads(manifest.read_text("utf8"))["name"]


def selected(lock, profile, extras):
    names = []
    for name, spec in lock["plugins"].items():
        if spec["group"] in extras or profile in spec["profiles"]:
            names.append(name)
    return names


def plan(lock, profile, extras, plugins, markets, local):
    changes, messages = [], []
    for name in ["dev-skills"] + selected(lock, profile, extras):
        spec = lock["plugins"].get(name, {"skills": [p.name for p in (PLUGIN / "skills").iterdir() if p.is_dir()]})
        market = "thisispivi" if name == "dev-skills" else OFFICIAL
        ident = name + "@" + market
        matches = [p for p in plugins if p["id"].split("@")[0].casefold() == name.casefold()]
        overlap = set(local).intersection([name] + spec.get("skills", []))
        if matches or overlap:
            messages.append(f"Keep {name} ({len(matches)} registrations, {len(overlap)} local overlaps). Review duplicates, disabled or stale versions manually.")
            continue
        if market not in markets:
            if market == OFFICIAL:
                raise ValueError("Official marketplace missing. Register the reviewed official source first.")
            changes.append(["marketplace", "add", str(ROOT), "--scope", "user"])
        if market == OFFICIAL:
            source = markets[market]
            if source.get("repo") != "anthropics/claude-plugins-official" or source.get("source") != "github":
                raise ValueError("Unexpected official marketplace source")
            directory = Path(source["installLocation"])
            catalog = json.loads((directory / ".claude-plugin/marketplace.json").read_text("utf8"))
            entries = [p for p in catalog["plugins"] if p["name"] == name]
            if len(entries) != 1 or hashlib.sha256(json.dumps(entries[0], sort_keys=True).encode()).hexdigest() != spec["entry_hash"] or fingerprint(directory / "plugins" / name) != spec["sha256"]:
                raise ValueError(f"{name} differs from reviewed source. Review and refresh lock before installation.")
            if spec.get("binary") and not shutil.which(spec["binary"]):
                messages.append("Unavailable " + name + ", missing " + spec["binary"])
                continue
        elif market in markets:
            location = Path(markets[market]["installLocation"])
            if location.resolve() != ROOT or not (location / ".claude-plugin/marketplace.json").is_file():
                raise ValueError("thisispivi already points elsewhere. Keep it and review the existing marketplace manually.")
        changes.append(["install", ident, "--scope", "user"])
    return changes, messages


def apply(changes):
    for change in changes:
        print("Applying", *change, flush=True)
        cli("plugin", *change)
        _, plugins, markets = inspect()
        if change[0] == "install" and not any(p["id"] == change[1] and p.get("scope") == "user" for p in plugins):
            raise ValueError("Installation unverified. Inspect versions before retrying.")
        if change[0] == "marketplace" and Path(markets["thisispivi"]["installLocation"]).resolve() != ROOT:
            raise ValueError("Unexpected marketplace path")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=["core", "recommended", "full", "versions"], nargs="?", default="core")
    parser.add_argument("--with", dest="extras", choices=["frontend", "python", "typescript", "development", "security"], action="append", default=[])
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--apply", action="store_true")
    group.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    lock = json.loads(LOCK.read_text("utf8"))
    version, plugins, markets = inspect()
    print("Claude Code", version, "| user scope | local marketplace and reviewed official cache")
    for p in plugins:
        print(p["id"], p.get("version", "?"), p.get("scope", "?"), "enabled" if p.get("enabled") else "disabled")
    local = set(local_names())
    if args.profile == "versions":
        print("Local names", sorted(local))
        return
    if "security" in args.extras or args.profile == "full":
        print("Security audits use scanners already installed and ask before adding any. This installer adds no hooks or scanners.")
        for binary in ("gitleaks", "semgrep", "osv-scanner", "trivy", "skill-scanner"):
            print(binary, "present" if shutil.which(binary) else "unavailable")
    changes, messages = plan(lock, args.profile, args.extras, plugins, markets, local)
    for message in messages:
        print(message)
    for change in changes:
        print("claude plugin", *change)
        if change[0] == "install":
            print(lock["plugins"].get(change[1].split("@")[0], {}).get("notice", "MIT, local Dev Skills, no hooks"))
    if not changes:
        print("No changes.")
    elif not args.apply:
        print("Dry run. No changes.")
    elif input("Type INSTALL to approve this plan for your user account: ") == "INSTALL":
        _, current, sources = inspect()
        if plan(lock, args.profile, args.extras, current, sources, set(local_names())) != (changes, messages):
            raise ValueError("Plan changed. Run again.")
        apply(changes)
    else:
        print("Cancelled.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError, EOFError, subprocess.SubprocessError) as exc:
        sys.exit("Stopped. Inspect versions before retrying. " + (str(exc) if type(exc) is ValueError else type(exc).__name__))
