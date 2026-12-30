"""Tests for scripts/devskills.py. Run: python -m unittest discover plugins/dev-skills/tests"""
import contextlib
import io
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import devskills


class ValidateTest(unittest.TestCase):
    def test_defaults_are_valid(self):
        self.assertEqual(devskills.validate(devskills.DEFAULTS), [])

    def test_unknown_key_and_bad_values_are_reported(self):
        problems = devskills.validate({"version": 1, "integartion": "batch", "batch_size": 0, "merge_method": "ff"})
        text = "\n".join(problems)
        self.assertIn("integartion: unknown key", text)
        self.assertIn("batch_size: must be an integer from 1 to 10", text)
        self.assertIn("merge_method: 'ff' is not one of squash, merge, rebase", text)

    def test_version_rules(self):
        self.assertIn("version: required", devskills.validate({})[0])
        self.assertIn("newer than this plugin", devskills.validate({"version": 99})[0])
        self.assertTrue(devskills.validate({"version": True}))

    def test_booleans_are_not_integers(self):
        self.assertTrue(devskills.validate({"version": 1, "retries": True}))

    def test_branch_pattern(self):
        self.assertEqual(devskills.validate({"version": 1, "branch_pattern": "{type}/{slug}"}), [])
        self.assertTrue(devskills.validate({"version": 1, "branch_pattern": "{type}/{title}"}))
        self.assertTrue(devskills.validate({"version": 1, "branch_pattern": "{type}"}))

    def test_nested_objects(self):
        self.assertTrue(devskills.validate({"version": 1, "optional_skills": {"other": True}}))
        self.assertTrue(devskills.validate({"version": 1, "optional_skills": {"taste": "yes"}}))
        self.assertTrue(devskills.validate({"version": 1, "ui_viewports": ["wide"]}))
        self.assertEqual(devskills.validate({"version": 1, "labels": {"type:bug": "bug"}}), [])

    def test_base_branch(self):
        self.assertEqual(devskills.validate({"version": 1, "base_branch": "develop"}), [])
        self.assertTrue(devskills.validate({"version": 1, "base_branch": "../main"}))


class RuntimeTest(unittest.TestCase):
    def check(self, runtime):
        return devskills.validate({"version": 1, "runtime": runtime})

    def test_valid_runtime(self):
        self.assertEqual(self.check(None), [])
        self.assertEqual(self.check({"dev": "compose", "start": "docker compose up -d", "url": "http://127.0.0.1:3000",
                                     "ready": "/healthz", "deploy": "paas"}), [])
        self.assertEqual(self.check({"dev": "native", "deploy": "none", "url": None}), [])

    def test_url_must_be_local(self):
        self.assertIn("runtime.url", self.check({"dev": "native", "deploy": "vm", "url": "https://example.com"})[0])
        self.assertTrue(self.check({"dev": "native", "deploy": "vm", "url": "http://localhost.evil.com"}))
        self.assertEqual(self.check({"dev": "native", "deploy": "vm", "url": "http://app.localhost:8080/"}), [])

    def test_required_and_unknown_fields(self):
        text = "\n".join(self.check({"start": "", "port": 3000}))
        self.assertIn("runtime.port: unknown key", text)
        self.assertIn("runtime.dev: required", text)
        self.assertIn("runtime.deploy: required", text)
        self.assertIn("runtime.start: must be", text)


class EffectiveTest(unittest.TestCase):
    def test_precedence_shared_local_run(self):
        config, sources = devskills.effective([
            ("shared", {"version": 1, "integration": "per-issue", "batch_size": 3}),
            ("local", {"version": 1, "batch_size": 2}),
            ("run", {"integration": "pr-only"}),
        ])
        self.assertEqual(config["integration"], "pr-only")
        self.assertEqual(sources["integration"], "run")
        self.assertEqual(config["batch_size"], 2)
        self.assertEqual(sources["batch_size"], "local")
        self.assertEqual(config["merge_method"], "squash")
        self.assertEqual(sources["merge_method"], "default")

    def test_nested_merge_keeps_other_keys(self):
        config, _ = devskills.effective([("shared", {"version": 1, "optional_skills": {"taste": True}})])
        self.assertEqual(config["optional_skills"], {"ponytail": False, "taste": True, "impeccable": False, "modern_web": False})

    def test_invalid_layer_names_its_source(self):
        with self.assertRaises(devskills.ConfigError) as ctx:
            devskills.effective([("local", {"retries": 9})])
        self.assertIn("local: retries", ctx.exception.problems[0])

    def test_defaults_are_not_mutated(self):
        devskills.effective([("shared", {"version": 1, "optional_skills": {"taste": True}})])
        self.assertFalse(devskills.DEFAULTS["optional_skills"]["taste"])

    def test_parse_set(self):
        self.assertEqual(devskills.parse_set(["batch_size=2", "integration=pr-only", 'ui_viewports=["800x600"]']),
                         {"batch_size": 2, "integration": "pr-only", "ui_viewports": ["800x600"]})
        with self.assertRaises(devskills.ConfigError):
            devskills.parse_set(["oops"])


class StateTest(unittest.TestCase):
    def run_record(self):
        return devskills.new_run("issues 1 2", "batch", "main", "abc", ["#1:issue", "#2:issue"])

    def test_happy_path(self):
        run = self.run_record()
        for stage in devskills.MAIN_STAGES[1:]:
            devskills.set_stage(run, "#1", stage, {})
        self.assertEqual(run["items"][0]["stage"], "done")

    def test_skipping_steps_is_refused(self):
        run = self.run_record()
        devskills.set_stage(run, "#1", "approved", {})
        devskills.set_stage(run, "#1", "ready", {})
        devskills.set_stage(run, "#1", "implementing", {})
        with self.assertRaises(ValueError) as ctx:
            devskills.set_stage(run, "#1", "merged", {})
        self.assertIn("allowed next: local-verified", str(ctx.exception))

    def test_red_checks_go_back_to_implementing(self):
        run = self.run_record()
        for stage in ["approved", "ready", "implementing", "local-verified", "pr-open", "checks-pending"]:
            devskills.set_stage(run, "#1", stage, {})
        devskills.set_stage(run, "#1", "implementing", {})
        self.assertEqual(run["items"][0]["stage"], "implementing")

    def test_no_going_back_after_merge(self):
        run = self.run_record()
        for stage in devskills.MAIN_STAGES[1:9]:
            devskills.set_stage(run, "#1", stage, {})
        with self.assertRaises(ValueError):
            devskills.set_stage(run, "#1", "implementing", {})

    def test_side_stage_needs_reason_and_reconcile_overrides(self):
        run = self.run_record()
        with self.assertRaises(ValueError):
            devskills.set_stage(run, "#2", "blocked", {})
        devskills.set_stage(run, "#2", "blocked", {"reason": "needs #1"})
        devskills.set_stage(run, "#2", "merged", {"merge_sha": "def"}, reconciled=True)
        self.assertEqual(run["items"][1]["merge_sha"], "def")

    def test_terminal_and_bad_fields(self):
        run = self.run_record()
        devskills.set_stage(run, "#1", "skipped", {"reason": "out of scope"})
        with self.assertRaises(ValueError):
            devskills.set_stage(run, "#1", "ready", {})
        with self.assertRaises(ValueError):
            devskills.set_stage(run, "#2", "approved", {"token": "x"})
        with self.assertRaises(ValueError):
            devskills.set_stage(run, "#9", "approved", {})

    def test_new_run_rejects_bad_items(self):
        with self.assertRaises(ValueError):
            devskills.new_run("x", "batch", "main", "a", ["#1:commit"])
        with self.assertRaises(ValueError):
            devskills.new_run("x", "batch", "main", "a", ["#1:issue", "#1:issue"])
        with self.assertRaises(ValueError):
            devskills.new_run("x", "yolo", "main", "a", ["#1:issue"])


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = pathlib.Path(self.tmp.name)
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)

    def tearDown(self):
        self.tmp.cleanup()

    def cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = devskills.main(["--repo", str(self.repo), *argv])
        return code, out.getvalue(), err.getvalue()

    def test_show_without_config_uses_defaults(self):
        code, out, _ = self.cli("config", "show", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out), devskills.DEFAULTS)

    def test_local_config_lives_in_git_dir(self):
        local = self.repo / ".git" / "dev-skills" / "config.local.json"
        local.parent.mkdir(parents=True)
        local.write_text('{"version": 1, "integration": "pr-only"}')
        code, out, _ = self.cli("config", "show")
        self.assertEqual(code, 0)
        self.assertRegex(out, r'integration\s+"pr-only"\s+local')

    def test_invalid_shared_config_exits_2(self):
        shared = self.repo / ".dev-skills" / "config.json"
        shared.parent.mkdir()
        shared.write_text('{"version": 1, "batch_size": 50}')
        code, _, err = self.cli("config", "show")
        self.assertEqual(code, 2)
        self.assertIn("shared: batch_size", err)

    def test_diff_against_proposed_file(self):
        proposed = self.repo / "proposed.json"
        proposed.write_text('{"version": 1, "merge_approval": "per-pr"}')
        code, out, _ = self.cli("config", "diff", str(proposed))
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out), {"merge_approval": ["per-batch", "per-pr"]})

    def test_state_round_trip(self):
        code, run_id, _ = self.cli("state", "new", "--scope", "issue 7", "--base", "main", "--base-sha", "abc", "--item", "#7:issue")
        self.assertEqual(code, 0)
        run_id = run_id.strip()
        self.assertEqual(self.cli("state", "set", run_id, "#7", "approved")[0], 0)
        code, _, err = self.cli("state", "set", run_id, "#7", "merged")
        self.assertEqual(code, 2)
        self.assertIn("skips steps", err)
        code, out, _ = self.cli("state", "show")
        self.assertEqual(json.loads(out)["items"][0]["stage"], "approved")


if __name__ == "__main__":
    unittest.main()
