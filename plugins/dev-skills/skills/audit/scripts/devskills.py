#!/usr/bin/env python3
"""dev-skills helper: repository config and solver run state.

Standard library only, Python 3.9+.

  devskills.py config show [--set KEY=VALUE ...] [--json]
  devskills.py config validate FILE
  devskills.py config diff FILE
  devskills.py version
  devskills.py state new --scope TEXT --integration MODE --base BRANCH --base-sha SHA --item REF:KIND[:ISSUES] ...
  devskills.py state set RUN_ID REF STAGE [FIELD=VALUE ...] [--reconciled]
  devskills.py state show [RUN_ID]

Shared config: <repo>/.dev-skills/config.json. Local config and runs: <git-common-dir>/dev-skills/.
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

CURRENT_VERSION = 1
PLUGIN_VERSION = "4.2.0"
PLUGIN_REPO = "thisispivi/Skills"

DEFAULTS = {
    "version": 1,
    "base_branch": None,
    "project_kind": None,
    "integration": "batch",
    "batch_size": 4,
    "work_unit": "epic",
    "epic_max_issues": 8,
    "merge_method": "squash",
    "merge_approval": "per-batch",
    "branch_cleanup": "merged-own",
    "branch_pattern": "{type}/{issue}-{slug}",
    "commit_footer": "refs",
    "issue_publish": "ask",
    "no_ci": "pr-only",
    "failure_policy": "skip-independent",
    "retries": 2,
    "research_depth": "standard",
    "deep_tokens": 40000,
    "deep_requests": 30,
    "deep_seconds": 1200,
    "ui_viewports": ["1440x900", "390x844"],
    "reduced_motion_check": True,
    "releases": "off",
    "published_url": None,
    "declined_needs": {},
    "optional_skills": {"ponytail": False, "taste": False, "impeccable": False, "modern_web": False},
    "labels": {},
    "runtime": None,
}

CHOICES = {
    "project_kind": [None, "personal", "public", "commercial"],
    "integration": ["batch", "per-issue", "pr-only"],
    "merge_method": ["squash", "merge", "rebase"],
    "merge_approval": ["per-batch", "per-pr", "auto"],
    "branch_cleanup": ["merged-own", "keep"],
    "commit_footer": ["refs", "none"],
    "issue_publish": ["ask", "routine"],
    "no_ci": ["pr-only", "local-checks"],
    "failure_policy": ["stop", "skip-independent"],
    "research_depth": ["quick", "standard", "deep"],
    "releases": ["off", "ask", "on-main"],
    "work_unit": ["epic", "issue"],
}

RANGES = {"batch_size": (1, 10), "epic_max_issues": (2, 10), "retries": (0, 5), "deep_tokens": (1, 1000000),
          "deep_requests": (0, 10000), "deep_seconds": (1, 86400)}
OPTIONAL_SKILLS = {"ponytail", "taste", "impeccable", "modern_web"}
BRANCH_FIELDS = {"type", "issue", "slug"}
RUNTIME_DEV = ["native", "docker", "compose"]
RUNTIME_DEPLOY = ["none", "static", "paas", "serverless", "containers", "vm", "other"]
RUNTIME_KEYS = {"dev", "start", "url", "ready", "deploy"}
LOCAL_URL = re.compile(r"^https?://(localhost|127\.0\.0\.1|\[::1\]|[a-z0-9-]+\.localhost)(:\d{1,5})?(/\S*)?$")
PUBLISHED_URL = re.compile(r"^https://[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+(/[^\s?#@]*)?$")
NEED_ID = re.compile(r"^[a-z0-9-]+(/[a-z0-9+]+)?$")
DECISION = re.compile(r"^\d{4}-\d{2}-\d{2} \S")
VIEWPORT = re.compile(r"^[1-9]\d{1,4}x[1-9]\d{1,4}$")
BRANCH_NAME = re.compile(r"^(?!/)(?!.*//)(?!.*\.\.)[A-Za-z0-9._/-]+(?<!/)$")

MAIN_STAGES = [
    "planned", "approved", "ready", "implementing", "local-verified", "pr-open",
    "checks-pending", "merge-ready", "merged", "base-verified", "done",
]
SIDE_STAGES = ["blocked", "needs-decision", "failed", "cancelled", "skipped", "pr-only"]
TERMINAL = {"done", "cancelled", "skipped"}
ITEM_KINDS = {"issue", "pr", "epic"}


class ConfigError(ValueError):
    """Raised with a list of human-readable problems in a config."""

    def __init__(self, problems):
        super().__init__("\n".join(problems))
        self.problems = problems


def validate(config):
    """Return the problems in a config mapping; an empty list means valid."""
    if not isinstance(config, dict):
        return ["config: must be a JSON object"]
    problems = []
    version = config.get("version")
    if version is None:
        problems.append("version: required, use %d" % CURRENT_VERSION)
    elif not isinstance(version, int) or isinstance(version, bool) or version < 1:
        problems.append("version: must be a positive integer")
    elif version > CURRENT_VERSION:
        problems.append("version: %d is newer than this plugin supports (%d); update dev-skills" % (version, CURRENT_VERSION))
    for key, value in config.items():
        if key == "version":
            continue
        if key not in DEFAULTS:
            problems.append("%s: unknown key; allowed: %s" % (key, ", ".join(sorted(DEFAULTS))))
            continue
        problems.extend(_check_value(key, value))
    return problems


def _check_value(key, value):
    """Return the problems with one known key's value."""
    if key in CHOICES:
        if value not in CHOICES[key]:
            return ["%s: %r is not one of %s" % (key, value, ", ".join(map(json.dumps, CHOICES[key])) if None in CHOICES[key] else ", ".join(CHOICES[key]))]
        return []
    if key in RANGES:
        low, high = RANGES[key]
        if not isinstance(value, int) or isinstance(value, bool) or not low <= value <= high:
            return ["%s: must be an integer from %d to %d" % (key, low, high)]
        return []
    if key == "base_branch":
        if value is None or (isinstance(value, str) and BRANCH_NAME.match(value)):
            return []
        return ["base_branch: must be null or a valid branch name"]
    if key == "branch_pattern":
        if not isinstance(value, str):
            return ["branch_pattern: must be a string"]
        fields = set(re.findall(r"{(\w+)}", value))
        unknown = fields - BRANCH_FIELDS
        if unknown:
            return ["branch_pattern: unknown placeholder(s) %s; use {type}, {issue}, {slug}" % ", ".join(sorted(unknown))]
        if "slug" not in fields and "issue" not in fields:
            return ["branch_pattern: needs {issue} or {slug} so branches are unique"]
        return []
    if key == "ui_viewports":
        if not isinstance(value, list) or not value or not all(isinstance(v, str) and VIEWPORT.match(v) for v in value):
            return ["ui_viewports: must be a non-empty list like [\"1440x900\", \"390x844\"]"]
        return []
    if key == "reduced_motion_check":
        return [] if isinstance(value, bool) else ["reduced_motion_check: must be true or false"]
    if key == "optional_skills":
        if not isinstance(value, dict):
            return ["optional_skills: must be an object"]
        problems = ["optional_skills.%s: unknown skill; allowed: %s" % (k, ", ".join(sorted(OPTIONAL_SKILLS))) for k in value if k not in OPTIONAL_SKILLS]
        problems += ["optional_skills.%s: must be true or false" % k for k, v in value.items() if k in OPTIONAL_SKILLS and not isinstance(v, bool)]
        return problems
    if key == "runtime":
        return _check_runtime(value)
    if key == "published_url":
        if value is None or (isinstance(value, str) and PUBLISHED_URL.match(value)):
            return []
        return ["published_url: must be null or an https address without credentials or query"]
    if key == "declined_needs":
        if not isinstance(value, dict) or not all(NEED_ID.match(k) and isinstance(v, str) and DECISION.match(v) for k, v in value.items()):
            return ["declined_needs: must map a need ID to \"YYYY-MM-DD reason\""]
        return []
    if key == "labels":
        if not isinstance(value, dict) or not all(isinstance(k, str) and isinstance(v, str) and v for k, v in value.items()):
            return ["labels: must map taxonomy labels to existing label names (strings)"]
        return []
    return []


def _check_runtime(value):
    """Return the problems with the runtime object; null means not configured."""
    if value is None:
        return []
    if not isinstance(value, dict):
        return ["runtime: must be null or an object with dev, start, url, ready, deploy"]
    problems = ["runtime.%s: unknown key; allowed: %s" % (k, ", ".join(sorted(RUNTIME_KEYS))) for k in value if k not in RUNTIME_KEYS]
    if value.get("dev") not in RUNTIME_DEV:
        problems.append("runtime.dev: required, one of %s" % ", ".join(RUNTIME_DEV))
    if value.get("deploy") not in RUNTIME_DEPLOY:
        problems.append("runtime.deploy: required, one of %s" % ", ".join(RUNTIME_DEPLOY))
    for key in ("start", "ready"):
        if key in value and value[key] is not None and not (isinstance(value[key], str) and value[key].strip()):
            problems.append("runtime.%s: must be a non-empty command or path, or null" % key)
    url = value.get("url")
    if url is not None and not (isinstance(url, str) and LOCAL_URL.match(url)):
        problems.append("runtime.url: must be a local URL (localhost, 127.0.0.1, [::1] or *.localhost), or null")
    return problems


def parse_set(pairs):
    """Turn KEY=VALUE strings into a dict, reading VALUE as JSON when it parses."""
    result = {}
    for pair in pairs:
        if "=" not in pair:
            raise ConfigError(["--set %s: expected KEY=VALUE" % pair])
        key, raw = pair.split("=", 1)
        try:
            result[key] = json.loads(raw)
        except json.JSONDecodeError:
            result[key] = raw
    return result


def effective(layers):
    """Merge (source, mapping) layers over the defaults; return (config, sources)."""
    config = json.loads(json.dumps(DEFAULTS))
    sources = {key: "default" for key in DEFAULTS}
    for name, layer in layers:
        if layer is None:
            continue
        if not isinstance(layer, dict):
            raise ConfigError([name + ": expected an object"])
        problems = validate(dict(layer, version=layer.get("version", CURRENT_VERSION)))
        if problems:
            raise ConfigError(["%s: %s" % (name, p) for p in problems])
        for key, value in layer.items():
            if key == "version":
                continue
            if isinstance(value, dict) and isinstance(config.get(key), dict):
                config[key] = dict(config[key], **value)
            else:
                config[key] = value
            sources[key] = name
    return config, sources


def git(repo, *args):
    """Run git in repo and return stripped stdout."""
    out = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if out.returncode != 0:
        raise SystemExit("git %s failed: %s" % (" ".join(args), out.stderr.strip()))
    return out.stdout.strip()


def paths(repo):
    """Return (shared config path, local dev-skills dir) for a repository."""
    top = pathlib.Path(git(repo, "rev-parse", "--show-toplevel"))
    common = pathlib.Path(git(repo, "rev-parse", "--git-common-dir"))
    if not common.is_absolute():
        common = (pathlib.Path(repo) / common).resolve()
    return top / ".dev-skills" / "config.json", common / "dev-skills"


def load_json(path):
    """Read a JSON file, or return None when it does not exist."""
    path = pathlib.Path(path)
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        raise ConfigError(["%s: invalid JSON (%s)" % (path, err)])


def write_json(path, data):
    """Write JSON with a trailing newline, creating parent folders."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf8", newline="\n") as stream:
        json.dump(data, stream, indent=2)
        stream.write("\n")


def check_transition(current, new, reconciled=False):
    """Raise ValueError unless an item may move from current to new stage."""
    if new not in MAIN_STAGES and new not in SIDE_STAGES:
        raise ValueError("unknown stage %r; stages: %s" % (new, ", ".join(MAIN_STAGES + SIDE_STAGES)))
    if reconciled or new in SIDE_STAGES or new == current:
        return
    if current in TERMINAL:
        raise ValueError("%s is final; use --reconciled if GitHub shows otherwise" % current)
    if current in SIDE_STAGES:
        return
    allowed = allowed_next(current)
    if new not in allowed:
        raise ValueError("%s -> %s skips steps; allowed next: %s (or --reconciled after checking GitHub)" % (current, new, ", ".join(allowed)))


def allowed_next(current):
    """Return the main stages reachable from current without reconciliation."""
    index = MAIN_STAGES.index(current)
    nxt = MAIN_STAGES[index + 1:index + 2]
    if MAIN_STAGES.index("implementing") < index < MAIN_STAGES.index("merged"):
        nxt = nxt + ["implementing"]
    return nxt


def new_run(scope, integration, base, base_sha, items, now=None):
    """Build a fresh run record."""
    if integration not in CHOICES["integration"]:
        raise ValueError("integration must be one of %s" % ", ".join(CHOICES["integration"]))
    parsed = []
    for item in items:
        ref, kind, *rest = item.split(":")
        issues = [i for i in rest[0].split(",") if i] if len(rest) == 1 else []
        if not ref or kind not in ITEM_KINDS or len(rest) > 1 or (kind == "epic") != bool(issues) or len(set(issues)) != len(issues):
            raise ValueError("--item %s: expected REF:issue, REF:pr or REF:epic:#1,#2" % item)
        parsed.append({"ref": ref, "kind": kind, "stage": "planned", "branch": None, "pr": None,
                       "head_sha": None, "merge_sha": None, "reason": None, "next": None})
        if issues:
            parsed[-1].update(issues=issues, done_issues=[])
    if len({i["ref"] for i in parsed}) != len(parsed):
        raise ValueError("duplicate item refs")
    now = now or datetime.datetime.now()
    return {"run_id": now.strftime("%Y%m%d-%H%M%S"), "scope": scope, "integration": integration,
            "base_branch": base, "base_sha": base_sha, "items": parsed, "decisions": [], "next_action": None}


def set_stage(run, ref, stage, fields, reconciled=False):
    """Move one item to a stage and update its fields; return the item."""
    item = next((i for i in run["items"] if i["ref"] == ref), None)
    if item is None:
        raise ValueError("no item %s in run %s" % (ref, run["run_id"]))
    check_transition(item["stage"], stage, reconciled)
    issues = fields.get("issues", item.get("issues", []))
    done = fields.get("done_issues", item.get("done_issues", []))
    if not isinstance(issues, list) or not isinstance(done, list) or set(done) - set(issues):
        raise ValueError("issues and done_issues must be lists, and done_issues part of issues")
    if stage in MAIN_STAGES[MAIN_STAGES.index("local-verified"):] and set(issues) - set(done):
        raise ValueError("epic %s has unfinished issues: %s" % (ref, ", ".join(sorted(set(issues) - set(done)))))
    for key in fields:
        if key not in item or key in ("ref", "kind", "stage"):
            raise ValueError("field %s cannot be set; settable: branch, pr, head_sha, merge_sha, reason, next, and for epics issues, done_issues" % key)
    if stage in SIDE_STAGES and not (fields.get("reason") or item.get("reason")):
        raise ValueError("stage %s needs reason=..." % stage)
    item.update(fields)
    item["stage"] = stage
    return item


def latest_run(runs_dir):
    """Return the newest run file path, or None."""
    files = sorted(runs_dir.glob("*.json"))
    return files[-1] if files else None


def cmd_config(args):
    """Handle the config subcommands."""
    if args.action == "validate":
        data = load_json(args.file)
        if data is None:
            raise ConfigError(["%s: not found" % args.file])
        problems = validate(data)
        if problems:
            raise ConfigError(problems)
        print("valid")
        return
    shared_path, local_dir = paths(args.repo)
    layers = [("shared", load_json(shared_path)), ("local", load_json(local_dir / "config.local.json"))]
    if args.action == "diff":
        current, _ = effective(layers)
        proposed, _ = effective([("proposed", load_json(args.file))] + layers[1:])
        changes = {k: [current[k], proposed[k]] for k in DEFAULTS if current[k] != proposed[k]}
        print(json.dumps(changes, indent=2) if changes else "no changes")
        return
    layers.append(("run", parse_set(args.set or [])))
    config, sources = effective(layers)
    if args.json:
        print(json.dumps(config, indent=2))
        return
    for key in DEFAULTS:
        print("%-22s %-40s %s" % (key, json.dumps(config[key]), sources[key]))


def compare_versions(installed, latest):
    """Say whether the installed plugin is current; an unreadable release is unknown, never current."""
    if not re.fullmatch(r"v?\d+\.\d+\.\d+", latest or ""):
        return "dev-skills %s; latest release unknown (offline or no gh)" % installed
    latest = latest.lstrip("v")
    if [int(n) for n in latest.split(".")] > [int(n) for n in installed.split(".")]:
        return "dev-skills %s is outdated: %s is released. Update the plugin and start a new session." % (installed, latest)
    return "dev-skills %s is current" % installed


def latest_release():
    """Return the latest released tag, or an empty string when it cannot be read."""
    try:
        out = subprocess.run(["gh", "release", "view", "--repo", PLUGIN_REPO, "--json", "tagName", "--jq", ".tagName"],
                             capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return out.stdout.strip() if out.returncode == 0 else ""


def cmd_state(args):
    """Handle the state subcommands."""
    _, local_dir = paths(args.repo)
    runs = local_dir / "runs"
    if args.action == "new":
        run = new_run(args.scope, args.integration, args.base, args.base_sha, args.item)
        target = runs / (run["run_id"] + ".json")
        if target.exists():
            raise ValueError("run %s already exists" % run["run_id"])
        write_json(target, run)
        print(run["run_id"])
        return
    run_id = getattr(args, "run_id", None)
    if run_id and not re.fullmatch(r"[0-9]{8}-[0-9]{6}", run_id):
        raise ValueError("invalid run ID")
    path = runs / (run_id + ".json") if run_id else latest_run(runs)
    if not path or not path.exists():
        raise ValueError("no run found in %s" % runs)
    run = json.loads(path.read_text(encoding="utf-8"))
    if args.action == "set":
        fields = parse_set(args.fields)
        decision, following = fields.pop("decision", None), fields.pop("next_action", run["next_action"])
        set_stage(run, args.ref, args.stage, fields, args.reconciled)
        run["next_action"] = following
        if decision:
            run["decisions"].append(str(decision))
        write_json(path, run)
    print(json.dumps(run, indent=2))


def build_parser():
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description="dev-skills config and run state helper")
    parser.add_argument("--repo", default=".", help="repository path (default: current directory)")
    sub = parser.add_subparsers(dest="group", required=True)
    config = sub.add_parser("config").add_subparsers(dest="action", required=True)
    show = config.add_parser("show")
    show.add_argument("--set", action="append", metavar="KEY=VALUE")
    show.add_argument("--json", action="store_true")
    config.add_parser("validate").add_argument("file")
    config.add_parser("diff").add_argument("file")
    sub.add_parser("version")
    state = sub.add_parser("state").add_subparsers(dest="action", required=True)
    new = state.add_parser("new")
    new.add_argument("--scope", required=True)
    new.add_argument("--integration", default="batch")
    new.add_argument("--base", required=True)
    new.add_argument("--base-sha", required=True)
    new.add_argument("--item", action="append", required=True, metavar="REF:KIND")
    setp = state.add_parser("set")
    setp.add_argument("run_id")
    setp.add_argument("ref")
    setp.add_argument("stage")
    setp.add_argument("fields", nargs="*", metavar="FIELD=VALUE")
    setp.add_argument("--reconciled", action="store_true")
    state.add_parser("show").add_argument("run_id", nargs="?")
    return parser


def main(argv=None):
    """Entry point; returns a process exit code."""
    args = build_parser().parse_args(argv)
    if args.group == "version":
        print(compare_versions(PLUGIN_VERSION, latest_release()))
        return 0
    try:
        (cmd_config if args.group == "config" else cmd_state)(args)
    except ConfigError as err:
        print("config error:\n  " + "\n  ".join(err.problems), file=sys.stderr)
        return 2
    except ValueError as err:
        print("error: %s" % err, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
