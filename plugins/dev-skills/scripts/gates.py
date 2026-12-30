"""Refuse incomplete audits. Reads the repository, runs nothing and changes nothing.

  gates.py scan [--group G]             needs that apply here and what the files show for each
  gates.py check ANSWERS [--group G]    every applicable need has a valid answer
  gates.py entries                      places where outside input enters, to be reviewed one by one
  gates.py verdict REVIEW REPORT        ready, ready with reservations or not ready
  gates.py epics PLAN [--findings F]    epics cover every finding once and do not collide

Exit code 0 means the gate passed, 1 means it did not, 2 means unusable input.
"""
import argparse
import datetime
import difflib
import json
from pathlib import Path
import re
import subprocess
import sys

import devskills
import findings

HERE = Path(__file__).resolve().parent
GROUPS = ("code", "security", "ui", "data", "delivery", "docs", "library")
SKIP = re.compile(r"(^|/)(node_modules|vendor|dist|build|\.next|\.venv|venv|__pycache__|coverage)/")
TEST = re.compile(r"(^|/)(tests?|__tests__|e2e|fixtures|mocks?)/|\.(test|spec|stories)\.\w+$|(^|/)(test_\w+|\w+_test|conftest)\.py$")
CONFIG = re.compile(
    r"(^|/)(package\.json|pnpm-workspace\.yaml|pyproject\.toml|setup\.(cfg|py)|tox\.ini|noxfile\.py|Pipfile|requirements[\w.-]*\.txt|"
    r"\.pre-commit-config\.yaml|\.?lefthook\.ya?ml|Makefile|[Jj]ustfile|Taskfile\.ya?ml|tsconfig[\w.-]*\.json|[\w.-]+\.config\.[cm]?[jt]s|"
    r"\.[\w-]+rc(\.\w+)?|\.npmrc|biome\.jsonc?|go\.mod|Cargo\.toml|composer\.json|pom\.xml|build\.gradle(\.kts)?|[\w.-]+\.csproj|"
    r"Directory\.Build\.props|\.golangci\.ya?ml|uv\.toml|ruff\.toml|knip\.jsonc?)$|(^|/)\.husky/[\w-]+$|^\.github/.+\.ya?ml$|^\.gitlab-ci\.yml$|^azure-pipelines\.yml$")
GATE = re.compile(r"^\.github/workflows/|^\.gitlab-ci\.yml$|^azure-pipelines\.yml$|(^|/)\.husky/[\w-]+$|\.pre-commit-config\.yaml$|lefthook\.ya?ml$")
SOURCE = {"js": r"\.[cm]?jsx?$", "ts": r"\.[cm]?tsx?$", "python": r"\.py$", "go": r"\.go$", "rust": r"\.rs$", "java": r"\.(java|kt)$",
          "csharp": r"\.cs$", "php": r"\.php$", "ruby": r"\.rb$", "swift": r"\.swift$", "dart": r"\.dart$", "elixir": r"\.exs?$",
          "cpp": r"\.(c|cc|cpp|h|hpp)$", "scala": r"\.scala$"}
LANGUAGES = tuple(key for key in SOURCE if key != "ts")
FILE_TAGS = {"css": r"\.(css|scss|less)$", "docker": r"(^|/)([\w.-]*\.)?(Dockerfile|Containerfile)(\.[\w-]+)?$",
             "workflows": r"^\.github/workflows/.+\.ya?ml$", "shell": r"\.(sh|bash)$|(^|/)\.husky/pre-", "sql": r"\.sql$",
             "npm-lock": r"(^|/)(package-lock\.json|yarn\.lock)$", "openapi": r"(^|/)(openapi|swagger)[\w.-]*\.(json|ya?ml)$", "md": r"\.mdx?$", "ui": r"\.(tsx|jsx|vue|svelte|astro|html)$"}
PACKAGE_TAGS = {
    "react": r'"(react|next|preact)"\s*:', "ui": r'"(react|next|vue|svelte|@angular/core|solid-js|preact)"\s*:',
    "server": r'"(next|express|fastify|hono|koa|@nestjs/core|@remix-run/node|nuxt|@sveltejs/kit|h3|elysia)"\s*:|(?i)\b(django|flask|fastapi|starlette|aiohttp|litestar)\b',
    "db": r'"(pg|postgres|mysql2|better-sqlite3|mongodb|mongoose|drizzle-orm|@prisma/client|knex|kysely|typeorm|sequelize)"\s*:|(?i)\b(sqlalchemy|psycopg2?|asyncpg|django|pymongo|peewee|sqlmodel)\b',
    "postgres": r'"(pg|postgres|@neondatabase/serverless)"\s*:|(?i)\b(psycopg2?|asyncpg)\b', "monorepo": r'(?m)"workspaces"\s*:|^packages:'}
METHODS = "GET|POST|PUT|PATCH|DELETE"
ENTRIES = [
    ("route", r"\.[cm]?[jt]sx?$", r"^export\s+(?:async\s+function|const|function)\s+(%s)\b" % METHODS),
    ("route", r"\.[cm]?[jt]sx?$", r"^export\s+const\s*\{\s*((?:%s)\b[^}]*)\}" % METHODS),
    ("route", r"\.[cm]?[jt]sx?$", r"\b(?:app|router|server|fastify|\w*[Rr]outer)\.(get|post|put|patch|delete|all)\(\s*[\"'`](/[^\"'`]*)"),
    ("route", r"\.[cm]?tsx?$", r"^\s*@(Get|Post|Put|Patch|Delete|All)\("),
    ("route", r"\.py$", r"^\s*@\w+\.(route|get|post|put|patch|delete|websocket)\(\s*[\"']([^\"']*)"),
    ("route", r"(^|/)urls\.py$", r"\b(?:re_)?path\(\s*r?[\"']([^\"']*)"),
    ("route", r"\.go$", r"\.(?:HandleFunc|Handle|GET|POST|PUT|PATCH|DELETE)\(\s*\"([^\"]*)"),
    ("route", r"\.php$", r"\bRoute::(get|post|put|patch|delete|any)\(\s*[\"']([^\"']*)"),
    ("route", r"\.(java|kt)$", r"^\s*@(Get|Post|Put|Patch|Delete|Request)Mapping\b"),
    ("page", r"(^|/)page\.[jt]sx?$", r"^export\s+default\s+(?:async\s+)?(?:function\s+)?(\w+)"),
    ("middleware", r"(^|/)(middleware|proxy)\.[jt]s$", r"^export\s+(?:default\s+)?(?:async\s+)?(?:function|const)\s+(\w+)"),
    ("workflow", r"^\.github/workflows/.+\.ya?ml$", r"\b(pull_request_target|issue_comment|workflow_run|repository_dispatch|issues|discussion)\b\s*:"),
    ("socket", r"\.[cm]?[jt]sx?$", r"new\s+(WebSocketServer|SocketServer)\(|\bio\.on\(\s*[\"']connection"),
    ("job", r"\.([cm]?[jt]sx?|py)$", r"\b(?:cron\.schedule|new\s+Worker|setInterval)\(|^\s*@(?:shared_task|celery\.task|app\.task)\b"),
    ("command", r"\.(py|[cm]?[jt]s)$", r"\A(?s:.*?)(sys\.argv|process\.argv|^if __name__ == [\"']__main__)"),
]
QUESTIONS = ("who", "authorization", "size", "cost", "rate", "effects")
EVENTS = ("expiry", "logout", "password_change", "email_change", "role_change")
CORE_AREAS = ("authentication", "authorization", "secrets")
AREAS = CORE_AREAS + ("sessions", "injection", "web", "business_logic", "data", "supply_chain", "infrastructure", "operations")
STATUSES = ("ok", "gap", "na", "unknown")


def read(path):
    return path.read_text("utf8", errors="replace")


def git(root, *args):
    return subprocess.check_output(["git", "--no-optional-locks", "-C", str(root), *args], stderr=subprocess.DEVNULL).decode("utf8", "replace")


def tracked(root):
    """List tracked and new files that Git does not ignore, without generated folders."""
    names = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0")
    return sorted({n for n in names if n and not SKIP.search(n) and (root / n).is_file() and not (root / n).is_symlink()})


def without_comments(name, text):
    """Drop whole-line comments so a tool that is commented out does not count."""
    mark = r"^\s*//.*$" if re.search(r"\.([cm]?[jt]s|jsonc?)$", name) else r"^\s*#.*$"
    return re.sub(mark, "", text, flags=re.M)


def load(root):
    """Return (files, config texts) of a repository."""
    files = tracked(root)
    return files, {n: without_comments(n, read(root / n)) for n in files if CONFIG.search(n)}


def tags(files, texts):
    """Return the facts that decide which needs apply."""
    found = {tag for tag, rule in {**SOURCE, **FILE_TAGS}.items() if any(re.search(rule, n) for n in files if not TEST.search(n))}
    manifests = {n: t for n, t in texts.items() if re.search(r"package\.json$|pyproject\.toml$|requirements|Pipfile$|setup\.|pnpm-workspace", n)}
    found |= {tag for tag, rule in PACKAGE_TAGS.items() for text in manifests.values()
              if any(re.search(part, text) for part in split_rule(rule))}
    for tag in ("server", "db"):
        for language, rule in (("js", r"package\.json$"), ("python", r"(pyproject\.toml|requirements[\w.-]*\.txt|Pipfile|setup\.\w+)$")):
            if any(re.search(part, text) for name, text in manifests.items() if re.search(rule, name) for part in split_rule(PACKAGE_TAGS[tag])):
                found.add("%s-%s" % (tag, language))
    if "ts" in found or any(n.endswith("package.json") for n in files):
        found.add("js")
    for name, text in manifests.items():
        if name.endswith("package.json"):
            try:
                data = json.loads(text)
            except ValueError:
                continue
            if isinstance(data, dict) and not data.get("private") and data.get("version") and {"main", "exports", "bin", "files"} & set(data):
                found.add("publish")
        elif name.endswith("pyproject.toml") and "[build-system]" in text and "[project]" in text:
            found.add("publish")
    return found | {"any"}


def split_rule(rule):
    """Separate the case-insensitive tail of a rule, since inline flags must lead a pattern."""
    head, flag, tail = rule.partition("|(?i)")
    return [head] + (["(?i)" + tail] if flag else [])


def gate_text(texts):
    """Join what CI and hooks run, following package scripts and make targets they call."""
    text = "\n".join(t for n, t in texts.items() if GATE.search(n))
    scripts = {}
    for name, content in texts.items():
        if name.endswith("package.json"):
            try:
                for key, value in (json.loads(content).get("scripts") or {}).items():
                    scripts.setdefault(key, []).append(str(value))
            except (ValueError, AttributeError):
                continue
        elif re.search(r"(Makefile|[Jj]ustfile)$", name):
            for key, value in re.findall(r"(?m)^([\w-]+)[^\n:=]*:[^\n]*\n((?:[ \t]+[^\n]*\n?)*)", content):
                scripts.setdefault(key, []).append(value)
    pending, seen = [text], set()
    while pending:
        current = pending.pop()
        for key, values in scripts.items():
            called = r"(?:\b(?:npm|pnpm|yarn|bun|make|just|run|turbo|nx)\b[^\n&|;]*?|run-[sp]\b[^\n]*?)(?<![\w:-])%s(?![\w:-])" % re.escape(key)
            if key not in seen and re.search(called, current):
                seen.add(key)
                pending += values
                text += "\n" + "\n".join(values)
    return text


def package_state(packages, texts, sources):
    """A library counts as wired only when source code imports it, not when a manifest lists it."""
    names = "|".join(map(re.escape, packages))
    listed = [n for n, t in texts.items() if re.search(r"[\"'](%s)[\"'\s=<>~\[:;,]" % names, t) or re.search(r"(?m)^(%s)\s*($|[=<>~\[;])" % names, t)]
    modules = "|".join(re.escape(p.lower().replace("-", "_")) for p in packages)
    used = re.compile(r"(?:from|import|require\()\s*[\"'](?:%s)(?:/[^\"']*)?[\"']|^\s*(?:from|import)\s+(?:%s)\b" % (names, modules), re.M)
    importing = next((n for n, t in sources.items() if used.search(t)), None)
    return ("wired", importing) if listed and importing else ("installed", listed[0]) if listed else ("absent", None)


def tool_state(name, tools, files, texts, gates, sources=None):
    """Return (state, where): absent, installed or wired, meaning a gate, config or import really uses it."""
    spec = tools[name]
    sources = sources or {}
    if "packages" in spec:
        return package_state(spec["packages"], texts, sources)
    if "source" in spec:
        where = next((n for n, t in {**sources, **texts}.items() if re.search(spec["source"], t)), None)
        return ("wired" if where else "absent"), where
    where = [n for n in files if "files" in spec and re.search(spec["files"], n)]
    if where and "detect" not in spec:
        return "wired", where[0]
    rule = spec.get("detect") or r"(?<![\w@/-])%s(?![\w-])" % re.escape(name)
    parts = re.split(r"\|(?=\(\?m\))", rule)
    updates = re.compile(r"dependabot|renovate")
    where += [n for n, text in texts.items() if (name == "release-age" or not updates.search(n)) and any(re.search(p, text) for p in parts)]
    if not where:
        return "absent", None
    if "via" in spec:
        parent = tool_state(spec["via"], tools, files, texts, gates, sources)[0]
        configured = [n for n in where if not n.endswith("package.json")] or ([] if "package.json" in where[0] else where)
        return ("wired" if parent == "wired" and configured else "installed"), (configured or where)[0]
    return ("wired" if any(re.search(p, gates) for p in parts) else "installed"), where[0]


def scan(root, groups=GROUPS):
    """Return every need split by the language or part that activates it."""
    data = json.loads(read(HERE / "capabilities.json"))
    files, texts = load(root)
    present = tags(files, texts)
    gates = gate_text(texts)
    sources = {n: read(root / n) for n in files if re.search("|".join([*SOURCE.values(), FILE_TAGS["sql"], FILE_TAGS["docker"]]), n) and not TEST.search(n)}
    test_files = {n: read(root / n) for n in files if TEST.search(n)}
    languages = [tag for tag in LANGUAGES if tag in present]
    result = {}
    for need in data["needs"]:
        if need["group"] not in groups:
            continue
        columns = dict(need["tools"])
        if need.get("core"):
            columns.update({lang: [] for lang in languages if lang not in columns})
        for key, names in columns.items():
            row = dict(level=need["level"], group=need["group"], need=need["need"], gate=need["gate"], candidates=names)
            if not set(key.split("+")) <= present:
                row.update(state="not-applicable", reason="no %s in this repository" % key)
            else:
                states = {name: tool_state(name, data["tools"], files, texts, gates, test_files if need["id"] == "property-tests" else sources) for name in names}
                present_tools = {name: value for name, value in states.items() if value[0] != "absent"}
                passive = need["gate"] in ("config", "release", "periodic")
                live = [n for n, value in present_tools.items() if value[0] == "wired" or passive]
                row["state"] = "wired" if live else "installed-not-enforced" if present_tools else "absent"
                row["found"] = {name: value[1] for name, value in present_tools.items()}
                if need["group"] == "library" and live:
                    row["note"] = "the library is imported; confirm it really covers this need everywhere"
                if not names:
                    row["note"] = "no candidate recorded for %s: research the ecosystem standard" % key
            result[need["id"] + ("" if key == "any" else "/" + key)] = row
    return dict(tags=sorted(present), needs=result)


def text_of(row, key):
    value = row.get(key)
    return value.strip() if isinstance(value, str) else ""


def check(found, answers, declined):
    """Return the reasons why the answers do not cover every applicable need."""
    given = answers.get("needs")
    if not isinstance(given, dict):
        return ["needs: expected an object keyed by need ID"]
    problems = ["%s: unknown need%s" % (key, "".join(", did you mean %s?" % n for n in difflib.get_close_matches(key, found["needs"], 1)))
                for key in given if key not in found["needs"]]
    for key, need in found["needs"].items():
        if need["state"] == "not-applicable" or (need["level"] == "A" and key not in given):
            continue
        row = given.get(key)
        if not isinstance(row, dict):
            problems.append("%s: no answer" % key)
            continue
        answer = row.get("answer")
        required = {"covered": ("tool", "proof"), "configured": ("tool", "evidence"), "misconfigured": ("tool", "problem"), "missing": ("proposal", "why"),
                    "not-applicable": ("reason",), "declined": ()}.get(answer)
        if required is None:
            problems.append("%s: answer must be covered, configured, misconfigured, missing, not-applicable or declined" % key)
            continue
        problems += ["%s: %s needs %s" % (key, answer, field) for field in required if not text_of(row, field)]
        if answer in ("covered", "configured") and need["state"] != "wired" and not text_of(row, "outside"):
            problems.append("%s: called %s but the files show %s; add outside with where it is enforced" % (key, answer, need["state"]))
        if answer == "missing" and need["state"] == "wired":
            problems.append("%s: called missing but found in %s" % (key, ", ".join(filter(None, need["found"].values()))))
        if answer == "declined" and key not in declined:
            problems.append("%s: declined only counts when saved in declined_needs" % key)
    sources = answers.get("sources")
    if not isinstance(sources, list) or len({s for s in sources if isinstance(s, str) and s.startswith("https://")}) < 2:
        problems.append("sources: list at least two https sources searched for needs this map does not know")
    return problems


def entries(root):
    """List source locations where outside input enters."""
    rows = []
    for name in tracked(root):
        if TEST.search(name) or not re.search("|".join([*SOURCE.values(), FILE_TAGS["workflows"]]), name):
            continue
        text = without_comments(name, read(root / name)) if name.startswith(".github/") else read(root / name)
        for kind, path_rule, rule in ENTRIES:
            if re.search(path_rule, name):
                rows += [dict(kind=kind, location="%s:%d" % (name, text.count("\n", 0, m.start(1) if m.lastindex else m.start()) + 1),
                              name=" ".join(g for g in m.groups() if g) or m.group(0).strip()) for m in re.finditer(rule, text, re.M)]
        if re.search(r"^\s*[\"']use server[\"']", text, re.M):
            rows += [dict(kind="action", location="%s:%d" % (name, text.count("\n", 0, m.start()) + 1), name=m.group(1))
                     for m in re.finditer(r"^export\s+(?:async\s+function|const)\s+(\w+)", text, re.M)]
    unique = {(r["location"], r["name"]): r for r in rows}
    return sorted(unique.values(), key=lambda r: (r["location"].rsplit(":", 1)[0], int(r["location"].rsplit(":", 1)[1])))


def answered(row, keys, label, known, problems):
    """Validate one row of question answers and return the unknown keys."""
    unknown = []
    for key in keys:
        value = row.get(key)
        if not isinstance(value, dict) or value.get("status") not in STATUSES or not text_of(value, "note"):
            problems.append("%s.%s: needs status (%s) and note" % (label, key, ", ".join(STATUSES)))
        elif value["status"] == "gap" and value.get("finding") not in known:
            problems.append("%s.%s: gap must name a finding in the report" % (label, key))
        elif value["status"] == "unknown":
            unknown.append(key)
    return unknown


def mandatory(present):
    """Scanner categories without which an audit cannot say ready."""
    return ["secrets", "sast", "dependencies"] + ["workflows"] * ("workflows" in present) + ["containers"] * ("docker" in present)


def verdict(review, report, present, places, head):
    """Compute the release verdict; unknown never counts as passed."""
    problems, blockers, reservations = [], [], []
    for row in report["findings"]:
        findings.validate(row)
    if review.get("revision") != head or report.get("revision") != head:
        problems.append("revision: review and report must match the current commit %s" % head)
    known = {row["id"] for row in report["findings"]}
    accepted = review.get("accepted") or {}
    for row in report["findings"]:
        if row["verification"] == "rejected":
            continue
        if row["severity"] in ("critical", "high"):
            blockers.append("%s: open %s finding" % (row["id"], row["severity"]))
        elif row["severity"] in ("medium", "low"):
            reservations.append("%s: open %s finding%s" % (row["id"], row["severity"], ", accepted" if row["id"] in accepted else ""))
    scanners = review.get("scanners") or {}
    for name in mandatory(present):
        if (scanners.get(name) or {}).get("status") != "ran":
            blockers.append("scanner %s %s" % (name, "saw only part of its input" if (scanners.get(name) or {}).get("status") == "partial" else "did not run"))
    given = review.get("entries")
    if not isinstance(given, list):
        problems.append("entries: expected a list")
        given = []
    reviewed = {row.get("location") for row in given if isinstance(row, dict)}
    dismissed = review.get("not_entries") or {}
    for place in places:
        if place["location"] not in reviewed and not text_of(dismissed, place["location"]):
            blockers.append("entry %s (%s) was not reviewed" % (place["location"], place["name"]))
    for row in given:
        if not isinstance(row, dict):
            problems.append("entries: every row must be an object")
            continue
        unknown = answered(row, QUESTIONS, "entry %s" % row.get("location"), known, problems)
        for key in unknown:
            (blockers if key in ("who", "authorization") else reservations).append("entry %s: %s unknown" % (row.get("location"), key))
    tokens = review.get("tokens")
    if not isinstance(tokens, list) or (not tokens and not text_of(review, "no_tokens")):
        problems.append("tokens: list every session, link and key, or explain in no_tokens")
    for row in tokens if isinstance(tokens, list) else []:
        label = "token %s" % row.get("name")
        reservations += ["%s: %s unknown" % (label, key) for key in answered(row, EVENTS, label, known, problems)]
    areas = review.get("areas") or {}
    for name in AREAS:
        row = areas.get(name) or {}
        if row.get("status") not in ("reviewed", "na") or not text_of(row, "note"):
            (blockers if name in CORE_AREAS else reservations).append("area %s not reviewed" % name)
    if (review.get("dynamic") or {}).get("status") != "passed":
        reservations.append("no passed local dynamic test for this revision")
    second = review.get("second_look") or {}
    if second.get("status") != "done" or not text_of(second, "note"):
        reservations.append("no second look tried to disprove the ok answers")
    if report.get("complete") is not True:
        reservations.append("report is partial, %d limitations listed in it" % len(report.get("limitations") or []))
    result = "not ready" if blockers or problems else "ready with reservations" if reservations else "ready"
    return dict(verdict=result, revision=head, date=datetime.date.today().isoformat(), problems=problems, blockers=blockers, reservations=reservations)


def overlap(left, right):
    """Return the paths two lists share, treating a folder as everything under it."""
    clean = lambda p: p.strip("/")
    return sorted({a for a in map(clean, left) for b in map(clean, right) if a == b or a.startswith(b + "/") or b.startswith(a + "/")})


def epics(plan, limit, known=None, needs=None):
    """Return the problems that would make epics collide, repeat or lose findings."""
    rows, problems, owner = {}, [], {}
    for row in plan["epics"]:
        key = row["id"]
        if key in rows:
            problems.append("%s: repeated epic" % key)
        rows[key] = row
        if not 2 <= len(row["issues"]) <= limit:
            problems.append("%s: has %d issues, expected 2 to %d" % (key, len(row["issues"]), limit))
        if not row.get("touches"):
            problems.append("%s: list the files or folders it touches" % key)
        for issue in row["issues"]:
            for finding in issue["findings"]:
                if finding in owner:
                    problems.append("%s: in both %s and %s" % (finding, owner[finding], key))
                owner[finding] = key
    for row in plan.get("single", []):
        label = row.get("id") or "single %s" % ", ".join(row["findings"])
        rows[label] = row
        if not row.get("touches"):
            problems.append("%s: list the files or folders it touches" % label)
        for finding in row["findings"]:
            if finding in owner:
                problems.append("%s: in both %s and a single issue" % (finding, owner[finding]))
            owner[finding] = label
        if not text_of(row, "why"):
            problems.append("%s: say why it stays outside an epic" % label)
    deferred = plan.get("deferred") or {}
    if known is not None:
        problems += ["%s: not in the report" % key for key in owner if key not in known]
        problems += ["%s: lost, put it in an epic or in deferred with a reason" % key for key in sorted(known) if key not in owner and not text_of(deferred, key)]
    before = {}

    def ancestors(key, path=()):
        if key in path:
            raise ValueError("cycle: " + " -> ".join(path + (key,)))
        if key not in rows:
            raise ValueError("%s: unknown dependency" % key)
        if key not in before:
            before[key] = set()
            for parent in rows[key].get("after", []):
                before[key] |= {parent} | ancestors(parent, path + (key,))
        return before[key]

    try:
        for key in rows:
            before.clear()
            ancestors(key)
        before.clear()
        for key in rows:
            ancestors(key)
    except ValueError as err:
        return problems + [str(err)]
    for finding, parents in (needs or {}).items():
        for parent in parents:
            first, then = owner.get(parent), owner.get(finding)
            if first and then and first != then and first not in before[then]:
                problems.append("%s in %s depends on %s in %s: put %s after %s" % (finding, then, parent, first, then, first))
    keys = list(rows)
    for index, left in enumerate(keys):
        for right in keys[index + 1:]:
            shared = overlap(rows[left].get("touches", []), rows[right].get("touches", []))
            shared += sorted(set(rows[left].get("contracts", [])) & set(rows[right].get("contracts", [])))
            if shared and left not in before[right] and right not in before[left]:
                problems.append("%s and %s both change %s: merge them or put one after the other" % (left, right, ", ".join(shared)))
    return problems


def finding_ids(data):
    """Return the open finding IDs of one report or of merged groups."""
    if "groups" in data:
        return {g["id"] for g in data["groups"].values() if g["verification"] != "rejected"}
    return {r["id"] for r in data["findings"] if r["verification"] != "rejected"}


def dependencies(data):
    """Map each finding to the findings it says it depends on."""
    rows = data["findings"] if "findings" in data else [dict(o, id=g["id"]) for g in data["groups"].values() for o in g["observations"]]
    result = {}
    for row in rows:
        result.setdefault(row["id"], set()).update(row["dependencies"])
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("mode", choices=("scan", "check", "entries", "verdict", "epics"))
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--repo", default=".")
    parser.add_argument("--group", default=",".join(GROUPS), help="comma-separated: " + ", ".join(GROUPS))
    parser.add_argument("--findings", type=Path)
    args = parser.parse_args(argv)
    try:
        shared, local = devskills.paths(args.repo)
        root = shared.parents[1]
        config, _ = devskills.effective([("shared", devskills.load_json(shared)), ("local", devskills.load_json(local / "config.local.json"))])
        data = [json.loads(p.read_text("utf-8-sig")) for p in args.files]
        groups = args.group.split(",")
        if set(groups) - set(GROUPS):
            raise ValueError("unknown group")
        if args.mode == "scan":
            print(json.dumps(scan(root, groups), indent=2))
            return 0
        if args.mode == "entries":
            print(json.dumps(entries(root), indent=2))
            return 0
        if args.mode == "check":
            problems = check(scan(root, groups), data[0], config["declined_needs"])
        elif args.mode == "epics":
            report = json.loads(args.findings.read_text("utf-8-sig")) if args.findings else None
            problems = epics(data[0], config["epic_max_issues"], *((finding_ids(report), dependencies(report)) if report else ()))
        else:
            result = verdict(data[0], data[1], tags(*load(root)), entries(root), git(root, "rev-parse", "HEAD").strip())
            print(json.dumps(result, indent=2))
            return 0 if result["verdict"] != "not ready" else 1
        print("\n".join(problems) or "complete")
        return 1 if problems else 0
    except (ValueError, KeyError, IndexError, TypeError, AttributeError, OSError, subprocess.SubprocessError) as err:
        print("unusable input: %s: %s" % (type(err).__name__, err), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
