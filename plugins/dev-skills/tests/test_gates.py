"""Offline contracts for the needs map, the audit gates and the scanner runner."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))
import devskills
import gates
import scan

MAP = json.loads((PLUGIN / "scripts/capabilities.json").read_text("utf8"))
COMMANDS = ("prettier --check .\neslint .\nknip\ntsc --noEmit\nvitest run --coverage\nplaywright test\ngitleaks git\nsemgrep scan --config p/default\n"
            "osv-scanner scan .\nzizmor .\nactionlint\ndrizzle-kit check\npublint\nruff check .\nruff format --check .\nmypy .\nvulture .\ndeptry .\n"
            "pytest --cov\ntwine check dist/*\n")
GOOD = {
    ".github/workflows/ci.yml": "on: pull_request\njobs:\n  a:\n    steps:\n      - run: |\n" + "".join("          %s\n" % c for c in COMMANDS.splitlines()),
    ".github/dependabot.yml": "version: 2\nupdates:\n  - cooldown:\n      default-days: 7\n",
    ".husky/pre-commit": "pnpm exec lint-staged\n",
    ".nvmrc": "26\n", "pnpm-lock.yaml": "", "uv.lock": "", ".dockerignore": "node_modules\n", "Dockerfile": "FROM scratch\nHEALTHCHECK CMD x\n",
    "package.json": json.dumps({"name": "x", "version": "1.0.0", "exports": "./a.js", "dependencies": {
        "next": "1", "react": "1", "pg": "1", "drizzle-orm": "1", "drizzle-kit": "1", "zod": "1", "better-auth": "1", "argon2": "1",
        "rate-limiter-flexible": "1", "@nosecone/next": "1"}}),
    "app/lib.ts": "".join('import "%s"\n' % n for n in ("zod", "better-auth", "argon2", "rate-limiter-flexible", "@nosecone/next")) + "fetch(u, { signal: AbortSignal.timeout(5) })\n",
    "lib.py": "import pydantic\nimport authlib\nimport argon2\nimport slowapi\nget(u, timeout=5)\n",
    "tsconfig.json": '{"compilerOptions": {"strict": true}}',
    "eslint.config.mjs": "tseslint.configs.strictTypeChecked // typescript-eslint\nimport 'typescript-eslint'\nimport 'eslint-plugin-simple-import-sort'\n"
                         "import 'eslint-plugin-regexp'\nimport 'eslint-plugin-react-hooks'\nimport 'eslint-plugin-jsx-a11y'\n",
    "app/page.tsx": "export default 1\n",
    "tool.py": "pass\n",
    "pyproject.toml": '[build-system]\n[project]\nrequires-python = ">=3.12"\ndependencies = ["fastapi", "sqlalchemy", "alembic", "pydantic>=2", "authlib", "argon2-cffi", "argon2", "slowapi"]\n'
                      '[tool.ruff.lint]\nselect = ["E", "I", "BLE", "S"]\n',
}


class Repo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)

    def write(self, files):
        for name, text in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf8")


class Map(unittest.TestCase):
    def test_every_reference_exists_and_every_rule_compiles(self):
        used = {name for need in MAP["needs"] for names in need["tools"].values() for name in names}
        self.assertEqual(used - set(MAP["tools"]), set())
        parents = {spec["via"] for spec in MAP["tools"].values() if "via" in spec}
        self.assertEqual(set(MAP["tools"]) - used - parents, set())
        self.assertEqual(len({n["id"] for n in MAP["needs"]}), len(MAP["needs"]))
        for name, spec in MAP["tools"].items():
            self.assertRegex(spec["repo"], r"^[\w.-]+/[\w.-]+$", name)
            gates.tool_state(name, MAP["tools"], ["a"], {"a": "text"}, "text")
        for need in MAP["needs"]:
            self.assertIn(need["group"], gates.GROUPS)
            self.assertIn(need["level"], "BCA")


class Forgetting(Repo):
    """Remove one tool at a time without telling the audit, as an owner who forgot it would."""

    def test_each_base_need_is_noticed_when_its_tool_disappears(self):
        self.write(GOOD)
        files, texts = gates.load(self.root)
        before = gates.scan(self.root)["needs"]
        base = {k: v for k, v in before.items() if v["level"] == "B" and v["state"] != "not-applicable"}
        self.assertEqual({k: v["state"] for k, v in base.items() if v["state"] != "wired"}, {})
        self.assertGreater(len(base), 40)
        for key, need in base.items():
            hidden = {name: dict(repo="x/y", detect="(?!)") for name in need["found"]}
            with self.subTest(need=key), patch("gates.json.loads", side_effect=lambda text, real=json.loads: (
                    dict(MAP, tools={**MAP["tools"], **hidden}) if '"reviewed"' in text[:40] else real(text))), patch("gates.load", return_value=(files, texts)):
                after = gates.scan(self.root)
                self.assertEqual(after["needs"][key]["state"], "absent")
                lie = {"needs": {key: dict(answer="covered", tool="x", proof="trust me")}}
                self.assertTrue(any(p.startswith(key + ": called covered") for p in gates.check(after, lie, {})))
                self.assertIn(key + ": no answer", gates.check(after, {"needs": {}}, {}))

    def test_removing_real_files_and_lines(self):
        def state(key, files):
            self.write(files)
            return gates.scan(self.root)["needs"][key]["state"]
        ci = GOOD[".github/workflows/ci.yml"]
        self.assertEqual(state("unused-code/js", GOOD), "wired")
        self.assertEqual(state("unused-code/js", {".github/workflows/ci.yml": ci.replace("knip", "# knip")}), "absent")
        manifest = dict(json.loads(GOOD["package.json"]), scripts={"dead": "knip"})
        self.assertEqual(state("unused-code/js", {"package.json": json.dumps(manifest)}), "installed-not-enforced")
        self.assertEqual(state("unused-code/js", {".github/workflows/ci.yml": ci.replace("knip", "pnpm run dead")}), "wired")
        self.assertEqual(state("slow-regex/js", {"eslint.config.mjs": "// import 'eslint-plugin-regexp'\n"}), "absent")
        self.assertEqual(state("validation/server-js", {}), "wired")
        self.assertEqual(state("validation/server-js", {"app/lib.ts": "export {}\n"}), "installed-not-enforced")
        (self.root / "uv.lock").unlink()
        self.assertEqual(state("lockfile/python", {}), "absent")
        self.assertEqual(state("lockfile/js", {}), "wired")
        (self.root / ".dockerignore").unlink()
        self.assertEqual(state("docker-context/docker", {}), "absent")

    def test_a_plain_script_is_not_a_server(self):
        self.write({"package.json": '{"dependencies": {"next": "1", "pg": "1"}}', "worker.py": "pass\n", "requirements.txt": "requests==2\n"})
        needs = gates.scan(self.root)["needs"]
        self.assertEqual(needs["auth/server-python"]["state"], "not-applicable")
        self.assertEqual(needs["auth/server-js"]["state"], "absent")

    def test_unknown_language_is_not_silent(self):
        self.write({"main.ex": "x\n"})
        needs = gates.scan(self.root)["needs"]
        self.assertEqual(needs["lint/elixir"]["state"], "absent")
        self.assertIn("research", needs["lint/elixir"]["note"])


class Browsers(Repo):
    def states(self, files):
        self.write(files)
        needs = gates.scan(self.root, ("ui",))["needs"]
        return [needs[key]["state"] for key in ("browser-targets/ui", "browser-support/js+ui", "browser-support/css")]

    def test_targets_and_lint_rules(self):
        page = {"app/page.tsx": "export default 1\n", "a.css": "a{}\n", "package.json": '{"dependencies": {"browserslist": "4"}}'}
        self.assertEqual(self.states(page), ["absent"] * 3)
        lint = "import 'eslint-plugin-compat'\nconst rules = {'css/use-baseline': 'error'}\n"
        self.assertEqual(self.states({".browserslistrc": "baseline widely available\n", "eslint.config.mjs": lint}), ["wired"] + ["installed-not-enforced"] * 2)
        self.assertEqual(self.states({".husky/pre-commit": "eslint .\n"}), ["wired"] * 3)

    def test_server_only_code_needs_no_browser(self):
        self.assertEqual(self.states({"a.ts": "export {}\n"}), ["not-applicable"] * 3)


class Answers(Repo):
    def test_empty_boxes_and_weak_answers_are_refused(self):
        self.write({"a.py": "pass\n"})
        found = gates.scan(self.root, ["code"])
        key = "unused-code/python"
        answers = {k: dict(answer="missing", proposal="tool", why="reason") for k, v in found["needs"].items() if v["state"] != "not-applicable"}
        full = {"needs": answers, "sources": ["https://a.example", "https://b.example"]}
        self.assertEqual(gates.check(found, full, {}), [])
        for row in ({}, dict(answer="fine"), dict(answer="missing", proposal="vulture", why=" "), dict(answer="covered", tool="vulture", proof="ran"),
                    dict(answer="declined"), None):
            self.assertTrue(gates.check(found, dict(full, needs={**answers, key: row}), {}), row)
        self.assertEqual(gates.check(found, dict(full, needs={**answers, key: dict(answer="declined")}), {key: "2026-12-30 not useful"}), [])
        self.assertTrue(gates.check(found, dict(full, sources=["https://a.example"] * 2), {}))
        self.assertTrue(gates.check(found, dict(full, needs={**answers, "invented": dict(answer="missing", proposal="x", why="y")}), {}))


class Verdict(Repo):
    def setUp(self):
        super().setUp()
        self.write({"app/api/a/route.ts": "export async function POST() {}\n", "actions.ts": '"use server"\nexport async function save() {}\n',
                    "b.ts": "export const { GET, POST } = handler\n", "api.py": '@app.get("/items")\ndef items(): pass\n', "a.test.ts": "export function GET() {}\n"})
        self.places = gates.entries(self.root)
        note = dict(status="ok", note="checked at line 1")
        self.finding = json.loads((PLUGIN / "shared/finding-example.json").read_text())["findings"][0]
        self.report = dict(revision="h", complete=True, limitations=[], findings=[])
        self.review = dict(revision="h", scanners={k: dict(status="ran") for k in ("secrets", "sast", "dependencies")},
                           entries=[dict(location=p["location"], **{q: note for q in gates.QUESTIONS}) for p in self.places],
                           tokens=[dict(name="session", **{e: note for e in gates.EVENTS})],
                           areas={a: dict(status="reviewed", note="read") for a in gates.AREAS}, dynamic=dict(status="passed"), second_look=dict(status="done", note="reviewer"))

    def judge(self, **changes):
        return gates.verdict({**self.review, **changes}, self.report, {"any", "js"}, self.places, "h")["verdict"]

    def test_entry_points(self):
        self.assertEqual([p["location"] for p in self.places], ["actions.ts:2", "api.py:1", "app/api/a/route.ts:1", "b.ts:1"])

    def test_ready_needs_everything(self):
        self.assertEqual(self.judge(), "ready")
        for changes in (dict(scanners={}), dict(scanners={**self.review["scanners"], "dependencies": dict(status="partial")}), dict(entries=self.review["entries"][1:]), dict(areas={}), dict(revision="old"), dict(tokens=[]), dict(entries=None)):
            self.assertEqual(self.judge(**changes), "not ready", changes)
        self.assertEqual(self.judge(entries=self.review["entries"][1:], not_entries={"actions.ts:2": "never exposed"}), "ready")
        self.assertEqual(self.judge(dynamic={}), "ready with reservations")
        self.assertEqual(self.judge(second_look={}), "ready with reservations")
        rows = [dict(self.review["entries"][0], who=dict(status="unknown", note="?")), *self.review["entries"][1:]]
        self.assertEqual(self.judge(entries=rows), "not ready")
        rows[0] = dict(self.review["entries"][0], cost=dict(status="unknown", note="?"))
        self.assertEqual(self.judge(entries=rows), "ready with reservations")
        self.assertEqual(gates.verdict(self.review, self.report, {"docker", "workflows"}, self.places, "h")["blockers"],
                         ["scanner workflows did not run", "scanner containers did not run"])

    def test_severity(self):
        for severity, verification, expected in (("high", "suspected", "not ready"), ("critical", "rejected", "ready"), ("medium", "confirmed", "ready with reservations"),
                                                 ("info", "confirmed", "ready")):
            self.report["findings"] = [dict(self.finding, severity=severity, verification=verification)]
            self.assertEqual(self.judge(), expected)

    def test_gap_must_name_a_finding(self):
        rows = [dict(self.review["entries"][0], rate=dict(status="gap", note="no limit", finding="SA-X-missing")), *self.review["entries"][1:]]
        self.assertEqual(self.judge(entries=rows), "not ready")


class Epics(unittest.TestCase):
    def plan(self, **second):
        one = dict(id="E1", issues=[dict(findings=["A"]), dict(findings=["B"])], touches=["src/auth/"])
        two = dict(id="E2", issues=[dict(findings=["C"]), dict(findings=["D"])], touches=["src/ui"])
        return dict(epics=[one, {**two, **second}])

    def test_valid_and_colliding(self):
        self.assertEqual(gates.epics(self.plan(), 8, set("ABCD")), [])
        self.assertIn("merge them", gates.epics(self.plan(touches=["src/auth/login.ts"]), 8)[0])
        self.assertEqual(gates.epics(self.plan(touches=["src/auth/login.ts"], after=["E1"]), 8), [])
        self.assertEqual(gates.epics(self.plan(touches=["src/authority"]), 8), [])

    def test_lost_repeated_cycles_and_size(self):
        self.assertIn("E: lost", gates.epics(self.plan(), 8, set("ABCDE"))[0])
        self.assertEqual(gates.epics(dict(self.plan(), deferred={"E": "owner declined"}), 8, set("ABCDE")), [])
        late = gates.epics(self.plan(), 8, set("ABCD"), {"A": {"C"}})
        self.assertIn("put E1 after E2", late[0])
        self.assertEqual(gates.epics(self.plan(after=["E1"]), 8, set("ABCD"), {"C": {"A"}, "D": {"C"}}), [])
        self.assertIn("in both", gates.epics(self.plan(issues=[dict(findings=["A"]), dict(findings=["C"])]), 8)[0])
        self.assertIn("cycle", gates.epics(self.plan(after=["E2"]), 8)[-1])
        self.assertIn("unknown dependency", gates.epics(self.plan(after=["E9"]), 8)[-1])
        self.assertIn("expected 2 to 8", gates.epics(self.plan(issues=[dict(findings=["C"])]), 8)[0])
        self.assertTrue(gates.epics(dict(self.plan(), single=[dict(findings=["Z"], touches=["z"])]), 8))
        single = dict(id="S1", findings=["Z"], touches=["src/ui/a"], why="urgent")
        self.assertIn("merge them", gates.epics(dict(self.plan(), single=[single]), 8)[0])
        self.assertEqual(gates.epics(dict(self.plan(), single=[dict(single, after=["E2"])]), 8), [])


def git_bash():
    """Find a POSIX bash; on Windows the one shipped with Git, never the WSL launcher."""
    if sys.platform != "win32":
        return shutil.which("bash")
    found = [p / "bin/bash.exe" for p in Path(shutil.which("git") or ".").resolve().parents]
    return next((str(p) for p in found if p.is_file()), None)


@unittest.skipUnless(git_bash(), "needs bash")
class Release(Repo):
    """Run the documented tag step against a local bare remote."""

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), "-c", "user.name=F", "-c", "user.email=f@example.invalid", "-c", "commit.gpgsign=false", *args],
                              check=True, capture_output=True, text=True).stdout.strip()

    def change(self, name, text):
        self.write({name: text})
        self.git("add", ".")
        self.git("commit", "-qm", name)

    def step(self, version):
        text = (PLUGIN / "skills/repo-audit/references/release.md").read_text("utf8")
        script = text.split("```bash\n", 1)[1].split("```", 1)[0]
        return subprocess.run([git_bash(), "-c", script], cwd=self.root, capture_output=True, text=True, env=dict(os.environ, VERSION=version, SHIPPED="src"))

    def test_same_version_twice_is_never_silent(self):
        with tempfile.TemporaryDirectory() as remote:
            subprocess.run(["git", "init", "-q", "--bare", remote], check=True)
            self.git("remote", "add", "origin", remote)
            self.change("src/a", "1")
            self.assertEqual(self.step("1.0.0").returncode, 0)
            self.assertIn("refs/tags/v1.0.0", self.git("ls-remote", "origin"))
            self.assertIn("still missing", self.step("1.0.0").stdout)
            self.change("README.md", "docs")
            self.assertIn("nothing shipped", self.step("1.0.0").stdout)
            self.change("src/a", "2")
            second = self.step("1.0.0")
            self.assertEqual(second.returncode, 1)
            self.assertIn("raise the version", second.stdout)
            self.assertEqual(self.step("1.0.1").returncode, 0)


class Runner(Repo):
    def test_missing_tool_is_never_reported_as_run(self):
        self.write({"a.py": "pass\n"})
        row = ("secrets", "gitleaks-files", ["gitleaks", "dir", "."], (0,), "file", len)
        with patch("scan.shutil.which", return_value=None):
            result = scan.run(row, self.root, self.root, 5)
        self.assertEqual(result["status"], "not-installed")
        self.assertEqual(scan.summarize([result], ["secrets", "sast"]), {"secrets": dict(status="not-run", required=True), "sast": dict(status="not-run", required=True)})

    def test_unlocked_dependencies_make_the_scan_partial(self):
        self.write({"package.json": '{"dependencies": {"next": "1", "zod": "1", "own": "workspace:*"}}', "package-lock.json": '{"packages": {"node_modules/next": {}}}',
                    "requirements.txt": "requests\npandas==2.0\n"})
        self.assertEqual(scan.unlocked(self.root, gates.tracked(self.root)), ["requests", "zod"])
        row = dict(category="dependencies", status="partial")
        self.assertEqual(scan.summarize([row], ["dependencies"])["dependencies"]["status"], "partial")

    def test_failure_and_unreadable_output(self):
        python = sys.executable
        for code, expected in (("print('[]')", "ran"), ("print('{')", "failed"), ("raise SystemExit(3)", "failed")):
            with patch("scan.shutil.which", return_value=python):
                self.assertEqual(scan.run(("x", "x", ["python", "-c", code], (0,), "stdout", len), self.root, self.root, 30)["status"], expected)

    def test_epic_state(self):
        run = devskills.new_run("epic 1", "batch", "main", "s", ["#1:epic:#2,#3"])
        for stage in ("approved", "ready", "implementing"):
            devskills.set_stage(run, "#1", stage, {})
        devskills.set_stage(run, "#1", "implementing", {"done_issues": ["#2"]})
        self.assertEqual(run["items"][0]["done_issues"], ["#2"])
        with self.assertRaises(ValueError):
            devskills.set_stage(run, "#1", "local-verified", {"done_issues": ["#2"]})
        devskills.set_stage(run, "#1", "local-verified", {"done_issues": ["#2", "#3"]})
        for item in ("#1:epic", "#1:issue:#2", "#1:epic:#2,#2", "#1:epic:#2:x"):
            with self.assertRaises(ValueError):
                devskills.new_run("x", "batch", "main", "s", [item])

    def test_new_config_keys(self):
        good = dict(version=1, project_kind="personal", published_url="https://example.com/app", declined_needs={"links/md": "2026-12-30 no docs"}, epic_max_issues=5, work_unit="issue", releases="on-main")
        self.assertEqual(devskills.validate(good), [])
        for bad in (dict(published_url="http://example.com"), dict(published_url="https://u:p@example.com"), dict(declined_needs={"links/md": "no"}), dict(epic_max_issues=1), dict(project_kind="hobby")):
            self.assertTrue(devskills.validate(dict(version=1, **bad)), bad)


if __name__ == "__main__":
    unittest.main()
