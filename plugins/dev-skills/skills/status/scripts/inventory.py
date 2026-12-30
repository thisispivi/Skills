"""Read-only local inventory. Never execute discovered commands."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import devskills

HERE = Path(__file__).resolve().parent
LANG = dict(py="Python", ts="TypeScript", tsx="TypeScript", js="JavaScript", jsx="JavaScript",
            go="Go", rs="Rust", java="Java", kt="Kotlin", cs="C#", rb="Ruby", php="PHP",
            cpp="C++", c="C", swift="Swift", scala="Scala", vue="Vue", dart="Dart", ex="Elixir")
MODULES = {"package.json", "go.mod", "Cargo.toml", "pyproject.toml", "pom.xml", "build.gradle",
           "composer.json", "Gemfile", "mix.exs", "pubspec.yaml"}
SENSITIVE = re.compile(r"(^|/)(\.env|\.npmrc|\.netrc|\.ssh|id_rsa|credentials|secrets?|private[-_]key)|\.(pem|key|pfx|p12)$", re.I)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def registry():
    return json.loads((HERE / "registry.json").read_text("utf8"))


def capabilities(host, plugins=(), exposed=(), home=None, repo=None, packages=()):
    """Plugin metadata never grants access. Live exposure comes from the operator.

    Workspaces install tools per package, so packages lists the folders to check besides repo.
    """
    home = home or Path.home()
    roots = []
    if host == "codex":
        roots = [home / ".agents/skills", Path(os.environ.get("CODEX_HOME", home / ".codex")) / "skills"]
    if host == "claude":
        roots = [Path(os.environ.get("CLAUDE_CONFIG_DIR", home / ".claude")) / "skills"]
    if set(exposed) - {row["id"] for row in registry()}:
        raise ValueError("unknown capability")
    if repo and roots:
        roots.append(repo / (".claude/skills" if host == "claude" else ".agents/skills"))
    modules = [folder / "node_modules" for folder in {repo, *packages} if folder]
    result = {}
    for row in registry():
        name, kind = row["id"], row["method"]
        short = name.split(":")[-1]
        state = "unavailable"
        if kind == "cli":
            exe = name.split()[0]
            local = any((m / ".bin" / (exe + ext)).is_file() for m in modules for ext in ("", ".cmd"))
            if shutil.which(exe) or local:
                state = "present"
        elif kind == "library":
            if any((m / name / "package.json").is_file() for m in modules):
                state = "present"
        elif kind == "reference" and any((r / short / "SKILL.md").is_file() for r in roots):
            state = "present"
        if host == "claude" and "@" in row["install"]:
            matches = [p for p in plugins if p.get("id") == row["install"]]
            if matches:
                state = "present" if any(p.get("enabled") is True for p in matches) else "disabled"
        if name in exposed and state != "disabled" and (row["hosts"] != "Claude Code" or host == "claude"):
            state = "evidence" if kind == "report" else "usable"
        result[name] = state
    return result


def candidates(scope, profile, languages, frameworks, caps, opt_ins):
    """Shortlist evidence, never dispatch or grant permissions."""
    command = scope.split()[0].removesuffix("-audit")
    js = bool(set(languages) & {"JavaScript", "TypeScript", "Vue"})
    react = any(key.endswith(("#react", "#next")) for key in frameworks)
    selected = []
    for row in registry():
        name = row["id"]
        if (command not in row["category"].split() and command != "audit") or caps[name] not in (("evidence",) if row["method"] == "report" else ("present", "usable")):
            continue
        if profile == "quick" and (row["method"] not in ("cli", "library", "report") or row["cost"] != "low"):
            continue
        if name in ("knip", "depcruise", "eslint", "stryker", "typescript-lsp") and not js:
            continue
        if name == "tsc" and "TypeScript" not in languages:
            continue
        if name == "pyright-lsp" and "Python" not in languages:
            continue
        if name.startswith("vercel-") and not react:
            continue
        if name in ("mutation-testing", "stryker") and (profile != "deep" or "mutation" not in scope.lower()):
            continue
        if name == "ponytail-review" and not opt_ins["ponytail"]:
            continue
        if name.startswith("impeccable") and not opt_ins.get("impeccable"):
            continue
        if name.startswith("modern-web-guidance") and not (js and opt_ins.get("modern_web")):
            continue
        if name == "design-taste-frontend" and not opt_ins["taste"]:
            continue
        selected.append(name)
    return selected


def reuse(current, previous):
    """A match only permits manual consideration of a private static report."""
    return bool(current["reusable"] and previous.get("reusable") is True
                and current["fingerprint"] == previous.get("fingerprint"))


def git(root, *args):
    return subprocess.check_output(["git", "--no-optional-locks", "-C", str(root), *args],
                                   stderr=subprocess.DEVNULL)


def snapshot(repo, scope, profile=None, host="other", exposed=(), context=None, plugins=()):
    if not scope.strip():
        raise ValueError("empty scope")
    shared, local = devskills.paths(repo)
    root = shared.parents[1]
    config, _ = devskills.effective([("shared", devskills.load_json(shared)),
                                    ("local", devskills.load_json(local / "config.local.json")),
                                    ("run", {"research_depth": profile} if profile else {})])
    try:
        head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
    except subprocess.CalledProcessError:
        if git(root, "rev-list", "--all", "--max-count=1"):
            raise
        head = "unborn"
    status = git(root, "status", "--porcelain=v1", "-z", "-uall")
    names = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    manifests = (root / os.fsdecode(raw) for raw in names.split(b"\0") if raw.rpartition(b"/")[2] == b"package.json")
    packages = {path.parent for path in manifests if path.resolve().is_relative_to(root)}
    caps = capabilities(host, plugins, exposed, repo=root, packages=packages)
    result = dict(repository=digest(str(root.resolve())), revision=head, dirty=bool(status),
                  scope=scope, profile=config["research_depth"], host=host, capabilities=caps,
                  unread=0, modules=[], locks=[], entrypoints=[], deployment=[], checks=[], frameworks={},
                  runtime=(config["runtime"] or {}).get("dev"), limitations=[])
    changed = set(git(root, "diff", "--name-only", "-z").split(b"\0"))
    # "H" leaves out skip-worktree and assume-unchanged paths, whose edits Git hides.
    clean = {row[2:] for row in git(root, "ls-files", "-v", "-z").split(b"\0") if row.startswith(b"H ")} - changed
    languages = set()
    tree = hashlib.sha256(git(root, "ls-files", "--stage", "-z") + status)
    for raw in sorted(set(names.split(b"\0")) - {b""}):
        name = os.fsdecode(raw)
        path = root / name
        base = path.name
        if SENSITIVE.search(name) or path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(root):
            result["unread"] += 1
            # The index entry hashed above already pins clean tracked content, except links that leave the repo.
            if raw not in clean or not path.resolve().is_relative_to(root):
                result["limitations"].append("excluded sensitive, deleted or nonregular path")
            continue
        tree.update(raw + b"\0")
        content = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(131072), b""):
                content.update(chunk)
        tree.update(content.digest())
        ext = path.suffix[1:]
        if ext in LANG:
            languages.add(LANG[ext])
        if base in MODULES or ext == "csproj":
            result["modules"].append(name)
        if base.endswith((".lock", ".lockb", ".sum", "-lock.json", "-lock.yaml")) or base == "requirements.txt":
            result["locks"].append(name)
        if path.stem in ("main", "index", "app", "server", "manage", "Program", "__main__", "route", "page", "middleware", "proxy", "actions"):
            result["entrypoints"].append(name)
        if base.startswith(("Dockerfile", "compose.", "docker-compose.", "Procfile", ".python-version", ".nvmrc")) or ext == "tf":
            result["deployment"].append(name)
        if name.startswith(".github/workflows/") or base in ("Makefile", "justfile", "tox.ini", ".gitlab-ci.yml"):
            result["checks"].append(name)
        if base in ("package.json", "package-lock.json"):
            try:
                meta = json.loads(path.read_text("utf8"))
                for key in meta.get("scripts", {}):
                    if re.match(r"^(test|lint|check|typecheck|build)(:|$)", key):
                        result["checks"].append(name + "#" + key)
                for lib in ("react", "next", "vue", "svelte", "@angular/core", "express"):
                    version = meta.get("packages", {}).get("node_modules/" + lib, {}).get("version") or meta.get("dependencies", {}).get(lib)
                    if isinstance(version, str) and re.fullmatch(r"[~^0-9.x*-]+", version):
                        result["frameworks"][name + "#" + lib] = version
            except (ValueError, AttributeError, TypeError):
                result["limitations"].append("unreadable package metadata")
        elif base in ("requirements.txt", "pyproject.toml", "go.mod", "Cargo.toml", "Gemfile"):
            for lib, version in re.findall(r'(?i)\b(django|fastapi|flask|rails|axum|gin-gonic/gin)[\s=",~>]+(v?[\d.]+)', path.read_text("utf8", errors="replace")):
                result["frameworks"][name + "#" + lib] = version
    if git(root, "status", "--porcelain=v1", "-z", "-uall") != status:
        result["limitations"].append("worktree changed during inventory")
    result["languages"] = sorted(languages)
    result["limitations"] = sorted(set(result["limitations"]))
    result["tree"] = tree.hexdigest()
    result["candidates"] = candidates(scope, result["profile"], languages, result["frameworks"], caps,
                                      config["optional_skills"])
    result["fingerprint"] = digest([result, config, context, plugins, registry(), devskills.PLUGIN_VERSION])
    result["reusable"] = bool(head != "unborn" and not result["limitations"] and isinstance(context, dict) and
                              all(context.get(key) for key in ("tools", "advisories", "deployment", "dependencies", "policy")))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=".")
    parser.add_argument("--scope", required=True)
    parser.add_argument("--profile", choices=devskills.CHOICES["research_depth"])
    parser.add_argument("--host", choices=("claude", "codex", "other"), default="other")
    parser.add_argument("--exposed", action="append", default=[])
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--context", type=Path)
    parser.add_argument("--plugins", type=Path)
    args = parser.parse_args()
    try:
        result = snapshot(args.repo, args.scope, args.profile, args.host, args.exposed,
                          devskills.load_json(args.context) if args.context else None,
                          devskills.load_json(args.plugins) if args.plugins else [])
        if args.previous:
            result["matches_previous"] = reuse(result, devskills.load_json(args.previous) or {})
        print(json.dumps(result, indent=2))
    except (ValueError, OSError, subprocess.SubprocessError, AttributeError, TypeError):
        sys.exit("Inventory incomplete. Check Git, config and input formats. Do not reuse reports.")


if __name__ == "__main__":
    main()
