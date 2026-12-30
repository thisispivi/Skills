"""Offline contracts for profiles, inventory, evidence, installer and fixture grading."""
import copy
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

PLUGIN = Path(__file__).resolve().parents[1]
ROOT = PLUGIN.parents[1]
sys.path[:0] = [str(PLUGIN / "scripts"), str(ROOT / "tools")]
import benchmark
import devskills
import findings
import install
import inventory


class Temporary(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)


class Inventory(Temporary):
    def setUp(self):
        super().setUp()
        self.context = dict(tools="1", advisories="2", deployment="3", dependencies="4", policy="5")
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        (self.root / "main.py").write_text("pass")
        (self.root / "requirements.txt").write_text("Django==5.1")
        (self.root / "package.json").write_text('{"dependencies":{"react":"^19"},"scripts":{"test":"never"}}')
        (self.root / "package-lock.json").write_text('{"packages":{"node_modules/react":{"version":"19.0.0"}}}')
        subprocess.run(["git", "-C", str(self.root), "add", "."], check=True)

    def test_workspace_package_tools(self):
        app = self.root / "apps/web"
        for folder in (app / "node_modules/.bin", app / "node_modules/axe-core", self.root / "stray/node_modules/.bin"):
            folder.mkdir(parents=True)
        (app / "package.json").write_text("{}")
        (app / "node_modules/.bin/knip").write_text("")
        (app / "node_modules/axe-core/package.json").write_text("{}")
        (self.root / "stray/node_modules/.bin/eslint").write_text("")
        with patch("inventory.shutil.which", return_value=None):
            caps = inventory.snapshot(self.root, "code")["capabilities"]
        self.assertEqual([caps[key] for key in ("knip", "axe-core", "eslint")], ["present", "present", "unavailable"])

    def test_inventory(self):
        data = inventory.snapshot(self.root, "app")
        self.assertEqual(data["revision"], "unborn")
        self.assertFalse(data["reusable"])
        self.assertEqual(data["frameworks"]["requirements.txt#Django"], "5.1")
        self.assertEqual(data["frameworks"]["package-lock.json#react"], "19.0.0")
        self.assertEqual(data["languages"], ["Python"])
        self.assertEqual(data["checks"], ["package.json#test"])
        self.assertEqual(data["entrypoints"], ["main.py"])
        self.assertIn("package-lock.json", data["locks"])

    def test_dirty_and_context(self):
        subprocess.run(["git", "-C", str(self.root), "-c", "user.name=Fixture", "-c",
                        "user.email=fixture@example.invalid", "-c", "commit.gpgsign=false",
                        "commit", "-qm", "fixture"], check=True)
        def snap(scope="code", **changes):
            return inventory.snapshot(self.root, scope, context={**self.context, **changes})
        clean = snap()
        self.assertTrue(clean["reusable"])
        self.assertFalse(clean["dirty"])
        self.assertEqual(clean, snap())
        self.assertTrue(inventory.reuse(clean, snap()))
        self.assertFalse(inventory.reuse(clean, snap(tools="changed")))
        for key in self.context:
            self.assertNotEqual(clean["fingerprint"], snap(**{key: "x"})["fingerprint"])
        self.assertNotEqual(clean["fingerprint"], snap("ux")["fingerprint"])
        for name in ("main.py", "untracked.go", "requirements.txt"):
            (self.root / name).write_text("one")
            first = snap()
            self.assertTrue(first["dirty"])
            (self.root / name).write_text("two")
            self.assertNotEqual(first["fingerprint"], snap()["fingerprint"])
        local = self.root / ".git/dev-skills/config.local.json"
        local.parent.mkdir()
        local.write_text('{"version":1,"research_depth":"deep"}')
        self.assertEqual(snap()["profile"], "deep")
        self.assertEqual(inventory.snapshot(self.root, "code", "quick")["profile"], "quick")
        (self.root / ".env").write_text("synthetic")
        self.assertFalse(snap()["reusable"])
        self.assertNotIn("synthetic", json.dumps(snap()))

    def test_committed_sensitive_files(self):
        def git(*args):
            subprocess.run(["git", "-C", str(self.root), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                            "-c", "commit.gpgsign=false", *args], check=True, capture_output=True)
        def snap():
            return inventory.snapshot(self.root, "code", context=self.context)
        sample = self.root / ".env.example"
        sample.write_text("KEY=one")
        self.assertFalse(snap()["reusable"])
        git("add", ".")
        git("commit", "-qm", "one")
        first = snap()
        self.assertTrue(first["reusable"])
        self.assertEqual(first["unread"], 1)
        sample.write_text("KEY=changed")
        self.assertFalse(snap()["reusable"])
        git("update-index", "--skip-worktree", ".env.example")
        self.assertFalse(snap()["reusable"])
        git("update-index", "--no-skip-worktree", ".env.example")
        git("commit", "-qam", "two")
        self.assertTrue(snap()["reusable"])
        self.assertNotEqual(first["tree"], snap()["tree"])
        sample.unlink()
        self.assertFalse(snap()["reusable"])

    def test_registry(self):
        rows = inventory.registry()
        self.assertEqual(len(rows), len({r["id"] for r in rows}))
        for row in rows:
            self.assertEqual(set(row), set(rows[0]))
            self.assertTrue(all(row.values()))
            self.assertRegex(row["revision"], "^[a-f0-9]{40}$")
        with patch("inventory.shutil.which", return_value=None):
            self.assertEqual(inventory.capabilities("other")["knip"], "unavailable")
            agent = "pr-review-toolkit:pr-test-analyzer"
            self.assertEqual(inventory.capabilities("other", exposed=[agent])[agent], "unavailable")
            installed = [{"id": "pr-review-toolkit@claude-plugins-official", "enabled": False}]
            self.assertEqual(inventory.capabilities("claude", installed, [agent])[agent], "disabled")
            installed[0]["enabled"] = True
            self.assertEqual(inventory.capabilities("claude", installed)[agent], "present")
            self.assertEqual(inventory.capabilities("claude", installed, [agent])[agent], "usable")
            self.assertEqual(inventory.capabilities("codex", exposed=["fp-check"])["fp-check"], "evidence")
            with self.assertRaises(ValueError):
                inventory.capabilities("other", exposed=["unknown"])

    def test_stack_shortlist(self):
        names = ["tsc", "stryker", "vercel-composition-patterns", "ponytail-review", "eslint"]
        caps = inventory.capabilities("codex", exposed=names)
        def select(profile, languages, scope="code-audit", opt=False):
            return inventory.candidates(scope, profile, languages, {"package.json#react": "19"} if "TypeScript" in languages else {},
                                        caps, {"ponytail": opt, "taste": False})
        self.assertEqual(select("standard", ["Python"]), [])
        self.assertEqual(set(select("quick", ["TypeScript"])), {"eslint", "tsc"})
        self.assertNotIn("stryker", select("deep", ["TypeScript"]))
        self.assertEqual(set(select("deep", ["TypeScript"], "code-audit mutation", True)), set(names))

    def test_modern_web_needs_opt_in_and_browser_code(self):
        guide = "modern-web-guidance"
        caps = inventory.capabilities("codex", exposed=[guide])
        def select(languages, **opt):
            return guide in inventory.candidates("ux-audit", "standard", languages, {}, caps, {"ponytail": False, "taste": False, **opt})
        self.assertTrue(select(["TypeScript"], modern_web=True))
        self.assertFalse(select(["TypeScript"]))
        self.assertFalse(select(["Python"], modern_web=True))

    def test_installed_tools_are_shortlisted(self):
        def select(scope, languages, found):
            with patch("inventory.shutil.which", return_value=found):
                caps = inventory.capabilities("claude", [{"id": "claude-security@claude-plugins-official", "enabled": True}])
            return set(inventory.candidates(scope, "standard", languages, {}, caps, {"ponytail": False, "taste": False}))
        scanners = {"gitleaks", "semgrep", "osv-scanner", "trivy"}
        self.assertEqual(select("security-audit", {"Python"}, "/bin/tool"), scanners)
        self.assertEqual(select("security-audit", {"Python"}, None), set())
        self.assertIn("knip", select("code-audit", {"TypeScript"}, "/bin/tool"))
        self.assertNotIn("knip", select("code-audit", {"Python"}, "/bin/tool"))

    def test_config(self):
        for key in ("deep_requests", "deep_tokens", "deep_seconds"):
            for value in (True, -1, 1000001):
                self.assertTrue(devskills.validate({"version": 1, key: value}))
        self.assertFalse(devskills.validate({"version": 1, "deep_requests": 0}))
        with self.assertRaises(devskills.ConfigError):
            devskills.effective([("local", [])])


class Version(unittest.TestCase):
    def test_constant_matches_manifests(self):
        for manifest in ("plugin.json", ".claude-plugin/plugin.json"):
            self.assertEqual(json.loads((PLUGIN / manifest).read_text())["version"], devskills.PLUGIN_VERSION)

    def test_comparison(self):
        self.assertIn("outdated", devskills.compare_versions("3.0.1", "v4.0.0"))
        self.assertIn("outdated", devskills.compare_versions("4.9.0", "v4.10.0"))
        self.assertIn("current", devskills.compare_versions("4.1.0", "v4.0.0"))
        self.assertIn("unknown", devskills.compare_versions("4.1.0", ""))


class Evidence(unittest.TestCase):
    def setUp(self):
        self.report = json.loads((PLUGIN / "shared/finding-example.json").read_text())

    def test_repeat_cross_audit_and_dispute(self):
        second = copy.deepcopy(self.report)
        second["complete"] = False
        second["findings"][0].update(id="CA-E4-search-label", source="code-audit", verification="suspected")
        merged = findings.merge([self.report, self.report, second])
        self.assertFalse(merged["complete"])
        group, = merged["groups"].values()
        self.assertEqual(len(group["observations"]), 2)
        self.assertEqual(group["verification"], "disputed")
        second["tree"] = "different"
        with self.assertRaises(ValueError):
            findings.merge([self.report, second])

    def test_refusal_names_the_field(self):
        del self.report["findings"][0]["effort"]
        with self.assertRaisesRegex(ValueError, "report 1, finding 1: missing fields: effort"):
            findings.merge([self.report])
        self.report["findings"][0].update(effort="s", impact="", severity="private value")
        with self.assertRaises(ValueError) as caught:
            findings.merge([self.report])
        self.assertIn("impact must be", str(caught.exception))
        self.report["findings"][0]["impact"] = "x"
        with self.assertRaises(ValueError) as caught:
            findings.merge([self.report])
        self.assertIn("severity must be one of", str(caught.exception))
        self.assertNotIn("private value", str(caught.exception))

    def test_bad_evidence(self):
        for invalid in (dict(regression_tests=[]), dict(severity="fatal"), dict(source=""),
                        dict(raw="forbidden"), dict(cause_key="different")):
            second = copy.deepcopy(self.report)
            second["findings"][0].update(invalid)
            with self.assertRaises(ValueError):
                findings.merge([self.report, second])

    def test_sarif(self):
        run = dict(results=[{"message": {"text": "fake-secret"}}], invocations=[dict(executionSuccessful=False)])
        log = dict(version="2.1.0", runs=[run])
        self.assertEqual(findings.summarize_sarif(log), [dict(candidates=1, execution="incomplete")])
        del run["results"]
        with self.assertRaises(ValueError):
            findings.summarize_sarif(log)

    def test_coverage(self):
        key = "v5.0.0-1.1.1"
        self.assertEqual(findings.coverage([key], {})[key]["status"], "unverified")
        with self.assertRaises(ValueError):
            findings.coverage([key], {key: dict(status="gap", reason="missing")})
        with self.assertRaises(ValueError):
            findings.coverage([key], {"wrong": {}})
        record = dict(status="gap", reason="missing", finding="SA-X-example")
        self.assertEqual(findings.coverage([key], {key: record})[key], record)


class Installer(Temporary):
    def setUp(self):
        super().setUp()
        self.lock = json.loads(install.LOCK.read_text())
        self.plugins = [{"id": "dev-skills@sync", "scope": "project", "enabled": False}]

    def test_profiles_and_duplicates(self):
        self.assertEqual(install.selected(self.lock, "core", []), [])
        self.assertEqual(len(install.selected(self.lock, "recommended", [])), 2)
        self.assertIn("skill-creator", install.selected(self.lock, "full", []))
        self.assertIn("pyright-lsp", install.selected(self.lock, "core", ["python"]))
        changes, messages = install.plan(self.lock, "core", [], self.plugins * 2, {}, {"dev-skills"})
        self.assertFalse(changes)
        self.assertIn("2 registrations", messages[0])
        with self.assertRaises(ValueError):
            install.plan(self.lock, "full", [], [], {}, set())

    def test_content_lock(self):
        name = "frontend-design"
        folder = self.root / "plugins" / name
        folder.mkdir(parents=True)
        manifest = self.root / ".claude-plugin/marketplace.json"
        manifest.parent.mkdir()
        entry = dict(name=name, source="./plugins/" + name)
        manifest.write_text(json.dumps(dict(plugins=[entry])))
        spec = self.lock["plugins"][name]
        spec["entry_hash"] = inventory.digest(entry)
        spec["sha256"] = install.fingerprint(folder)
        markets = {install.OFFICIAL: dict(installLocation=str(self.root), source="github",
                                         repo="anthropics/claude-plugins-official")}
        args = (self.lock, "core", ["frontend"], self.plugins, markets, [])
        self.assertEqual(install.plan(*args)[0], [["install", name + "@" + install.OFFICIAL, "--scope", "user"]])
        (folder / "added").write_text("changed")
        with self.assertRaises(ValueError):
            install.plan(*args)

    def test_dry_run_and_consent(self):
        for flags, answer, expected in [(["--dry-run"], "", False), (["--apply"], "no", False), (["--apply"], "INSTALL", True)]:
            with patch.object(sys, "argv", ["install.py", *flags]), patch("install.local_names", return_value=[]), \
                    patch("install.inspect", return_value=("2.1.304", [], {})), patch("builtins.input", return_value=answer), \
                    patch("install.apply") as apply, contextlib.redirect_stdout(io.StringIO()):
                install.main()
                self.assertEqual(apply.called, expected)

    def test_install_and_failure(self):
        actions, _ = install.plan(self.lock, "core", [], [], {}, [])
        markets = {"thisispivi": {"installLocation": str(ROOT)}}
        with patch("install.cli") as cli, patch("install.inspect", side_effect=[
                ("v", [], markets), ("v", [dict(id="dev-skills@thisispivi", scope="user")], markets)]):
            install.apply(actions)
            self.assertEqual(cli.call_count, 2)
            cli.assert_called_with("plugin", "install", "dev-skills@thisispivi", "--scope", "user")
        with patch("install.cli", side_effect=ValueError("failed")) as cli, self.assertRaises(ValueError):
            install.apply(actions)
        self.assertEqual(cli.call_count, 1)


class Benchmark(Temporary):
    def test_fixtures(self):
        target = self.root / "cases"
        benchmark.materialize(target)
        self.assertTrue((target / "1/Panel.tsx").exists())
        self.assertTrue((target / "4/.github/workflows/check.yml").exists())
        with self.assertRaises(FileExistsError):
            benchmark.materialize(target)

    def test_score(self):
        trial = dict(case="ux-audit", arm="v3", route="ux-audit", hits=["fixed-width"] * 2,
                     false_positives=0, evidence=1, regressions=0, tokens=None, seconds=None,
                     unnecessary_calls=0, interruptions=0)
        data = benchmark.compare([trial])
        self.assertEqual(len(data["missing"]), 15)
        self.assertEqual(data["trials"][0]["true_positives"], 1)
        self.assertEqual(len(data["trials"][0]["missed"]), 2)
        with self.assertRaises(ValueError):
            benchmark.score(dict(trial, hits=["unknown"]))
