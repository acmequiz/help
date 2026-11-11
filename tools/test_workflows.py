"""Tests for the workflows and pins that guard a deploy: they read the files, nothing runs.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_workflows.py
A real deploy cannot be tested here, so these pin the conditions it depends on.
"""
from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rules  # noqa: E402

ROOT = rules.ROOT
WORKFLOWS = ROOT / ".github" / "workflows"
DISCOVER = 'python -m unittest discover -s tools -p "test_*.py"'


def workflow(name: str) -> dict:
    return yaml.safe_load((WORKFLOWS / name).read_text(encoding="utf-8"))


def triggers(wf: dict) -> dict:
    # YAML reads the bare key `on` as the boolean true.
    return wf[True]


def runs(wf: dict) -> list[str]:
    return [s["run"] for job in wf["jobs"].values() for s in job.get("steps", []) if "run" in s]


class Deploy(unittest.TestCase):
    def setUp(self) -> None:
        self.jobs = workflow("pages.yml")["jobs"]

    def test_the_deploy_runs_only_on_main_and_only_once_switched_on(self):
        self.assertEqual(self.jobs["deploy"]["if"], "github.ref == 'refs/heads/main' && vars.HELP_PAGES == 'on'")

    def test_the_deploy_waits_for_the_build_and_the_build_for_the_checks(self):
        self.assertEqual(self.jobs["deploy"]["needs"], "build")
        self.assertEqual(self.jobs["build"]["needs"], "check")
        self.assertEqual(self.jobs["check"]["uses"], "./.github/workflows/check.yml")

    def test_no_job_on_the_way_to_the_deploy_runs_after_a_failure(self):
        for name in ("build", "deploy"):
            condition = str(self.jobs[name].get("if", ""))
            self.assertNotRegex(condition, r"always\(|failure\(|cancelled\(", name)

    def test_the_check_workflow_can_be_called(self):
        self.assertIn("workflow_call", triggers(workflow("check.yml")))

    def test_a_push_to_main_runs_the_check_once(self):
        # pages.yml calls check.yml on every push to main, so check.yml's own
        # push trigger skips main; other branches and pull requests still run it.
        self.assertEqual(triggers(workflow("pages.yml"))["push"]["branches"], ["main"])
        self.assertEqual(triggers(workflow("check.yml"))["push"]["branches-ignore"], ["main"])
        self.assertEqual(triggers(workflow("check.yml"))["push"]["tags"], ["**"])
        self.assertIn("pull_request", triggers(workflow("check.yml")))

    def test_the_built_files_are_still_checked_before_the_upload(self):
        steps = self.jobs["build"]["steps"]
        names = [s.get("run") or s.get("uses", "") for s in steps]
        site = next(i for i, n in enumerate(names) if "check_public.py --site site" in n)
        upload = next(i for i, n in enumerate(names) if "upload-pages-artifact" in n)
        self.assertLess(site, upload)

    def test_the_history_check_runs_in_the_called_workflow(self):
        self.assertIn("python tools/check_public.py --history", runs(workflow("check.yml")))


class TestsAreFoundByName(unittest.TestCase):
    def test_ci_finds_the_tests_by_name(self):
        self.assertIn(DISCOVER, runs(workflow("check.yml")))

    def test_no_workflow_or_readme_lists_test_files_by_hand(self):
        for path in [*WORKFLOWS.glob("*.yml"), ROOT / "README.md"]:
            for line in path.read_text(encoding="utf-8").splitlines():
                if "unittest" in line:
                    self.assertNotRegex(line, r"test_[a-z_]+\.py", f"{path.name}: {line}")

    def test_discovery_finds_every_test_file(self):
        found = {p.name for t in unittest.defaultTestLoader.discover(str(ROOT / "tools"), "test_*.py")
                 for p in self.modules(t)}
        self.assertEqual(found, {p.name for p in (ROOT / "tools").glob("test_*.py")})

    def modules(self, suite: unittest.TestSuite):
        for item in suite:
            if isinstance(item, unittest.TestSuite):
                yield from self.modules(item)
            else:
                yield Path(sys.modules[type(item).__module__].__file__)


class Pins(unittest.TestCase):
    def requirements(self) -> list[str]:
        """Each requirement of requirements.txt, with its continuation lines joined."""
        text = (ROOT / "requirements.txt").read_text(encoding="utf-8").replace("\\\n", " ")
        return [x.strip() for x in text.splitlines() if x.strip() and not x.startswith("#")]

    def test_every_pin_is_exact_and_carries_hashes(self):
        reqs = self.requirements()
        self.assertGreater(len(reqs), 0)
        for req in reqs:
            self.assertRegex(req, r"^[A-Za-z0-9_.-]+==[^\s]+\s+--hash=sha256:[0-9a-f]{64}", req)

    def test_every_install_refuses_a_package_without_a_matching_hash(self):
        installs = [r for name in ("check.yml", "pages.yml") for r in runs(workflow(name)) if "pip install" in r]
        self.assertEqual(len(installs), 2)
        for run in installs:
            self.assertIn("--require-hashes", re.split(r"\s+", run))


if __name__ == "__main__":
    unittest.main()
