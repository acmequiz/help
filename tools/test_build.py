"""Tests for tools/build.py and the leak check over a real Zensical build.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_build.py
Each test builds a copy of this repo's pages (a few seconds). The bad samples
are put together at run time, so this file itself passes the leak check.
"""
from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import check_public  # noqa: E402
import rules  # noqa: E402

ROOT = build.ROOT
COPY = ["mkdocs.yml", "docs", "overrides-zensical", "tools"]


def copy_repo(dest: Path) -> Path:
    for name in COPY:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, dest / name, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copy2(src, dest / name)
    return dest


def kept() -> rules.KeptWords:
    k = rules.KeptWords()
    k.by_hash[rules.term_hash("zorkfellowship")] = "org"
    return k


def run_check(src: Path) -> list[str]:
    rep = check_public.Report()
    rep.quiet = False
    with tempfile.TemporaryDirectory(prefix="help-test-site-") as tmp:
        if check_public.build(rep, kept(), src, Path(tmp) / "site"):
            check_public.check_site(rep, kept(), Path(tmp) / "site")
    return rep.problems


def plant(src: Path, lang: str, line: str) -> None:
    page = src / "docs" / lang / "question-editor" / "start" / "feedback.md"
    page.write_text(page.read_text(encoding="utf-8") + "\n" + line + "\n", encoding="utf-8")


class Configs(unittest.TestCase):
    def test_one_config_per_language(self):
        cfgs = build.configs(ROOT)
        self.assertEqual(set(cfgs), {"en", "es"})
        en, es = cfgs["en"]["config"], cfgs["es"]["config"]
        self.assertEqual((en["docs_dir"], es["docs_dir"]), ("docs/en", "docs/es"))
        self.assertEqual((en["site_name"], es["site_name"]), ("ACME Help", "Ayuda de ACME"))
        self.assertEqual((en["theme"]["language"], es["theme"]["language"]), ("en", "es"))
        self.assertEqual(en["theme"]["variant"], "modern")
        self.assertEqual([a["link"] for a in es["extra"]["alternate"]], ["/", "/es/"])
        self.assertEqual(es["extra"]["sections"]["question-editor"]["es"], "Ayuda del Editor de Preguntas")
        self.assertEqual(es["extra"]["sections_short"]["question-editor"]["es"], "Editor de Preguntas")
        self.assertIn("assets/search-close.js", es["extra_javascript"])
        self.assertNotIn("hooks", en)
        self.assertEqual(en["plugins"], ["search"])

    def test_spanish_nav_labels(self):
        es_nav = build.configs(ROOT)["es"]["config"]["nav"]
        titles = [next(iter(i)) for i in es_nav if isinstance(i, dict)]
        self.assertIn("Inicio", titles)
        self.assertIn("Editor de Preguntas", titles)
        self.assertEqual(build.nav_files(es_nav), build.nav_files(build.configs(ROOT)["en"]["config"]["nav"]))

    def test_site_url_per_language(self):
        import os
        old = os.environ.get("DOCS_SITE_URL")
        os.environ["DOCS_SITE_URL"] = "https://help.example.org/"
        try:
            cfgs = build.configs(ROOT)
        finally:
            if old is None:
                os.environ.pop("DOCS_SITE_URL")
            else:
                os.environ["DOCS_SITE_URL"] = old
        self.assertEqual(cfgs["en"]["config"]["site_url"], "https://help.example.org/")
        self.assertEqual(cfgs["es"]["config"]["site_url"], "https://help.example.org/es/")


class OutAndServe(unittest.TestCase):
    """--out must not touch a local site/, and a preview must carry the shared assets."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="help-test-src-")
        self.src = copy_repo(Path(self.tmp.name))

    def tearDown(self):
        self.tmp.cleanup()

    def test_out_leaves_a_local_site_alone(self):
        site = self.src / "site"
        site.mkdir()
        (site / "mine.txt").write_text("a developer's own build", encoding="utf-8")
        out = Path(self.tmp.name) / "elsewhere"
        self.assertEqual(build.build(self.src, out), 0)
        self.assertTrue((site / "mine.txt").is_file(), "--out wiped the local site/")
        self.assertEqual((site / "mine.txt").read_text(encoding="utf-8"), "a developer's own build")
        self.assertEqual([p.name for p in site.iterdir()], ["mine.txt"])
        self.assertTrue((out / "index.html").is_file())
        self.assertTrue((out / "es" / "index.html").is_file())
        self.assertTrue((out / "assets" / "extra.css").is_file())

    def test_the_default_build_still_fills_site(self):
        self.assertEqual(build.build(self.src, self.src / "site"), 0)
        self.assertTrue((self.src / "site" / "index.html").is_file())

    def test_the_preview_docs_hold_the_pages_and_the_shared_assets(self):
        docs = build.serve_docs_dir(self.src, "es")
        self.assertTrue((docs / "index.md").is_file())
        self.assertTrue((docs / "assets" / "extra.css").is_file())
        self.assertTrue((docs / "assets" / "search-close.js").is_file())

    def test_the_preview_follows_edits_and_removals(self):
        docs = build.serve_docs_dir(self.src, "es")
        page = self.src / "docs" / "es" / "index.md"
        page.write_text(page.read_text(encoding="utf-8") + "\nNueva linea.\n", encoding="utf-8")
        (self.src / "docs" / "assets" / "extra.css").unlink()
        (self.src / "docs" / "assets" / "new.js").write_text("var a = 1;", encoding="utf-8")
        build.serve_docs_dir(self.src, "es")
        self.assertIn("Nueva linea.", (docs / "index.md").read_text(encoding="utf-8"))
        self.assertFalse((docs / "assets" / "extra.css").exists())
        self.assertTrue((docs / "assets" / "new.js").is_file())

    def test_the_preview_config_keeps_to_its_own_folders(self):
        cfg = yaml.safe_load(build.serve_config(self.src, "es").read_text(encoding="utf-8"))
        self.assertEqual(cfg["docs_dir"], ".serve/es/docs")
        self.assertEqual(cfg["site_dir"], ".serve/es/site")
        self.assertEqual(cfg["theme"]["language"], "es")


class SiteCheckSawNothing(unittest.TestCase):
    """--site on a folder with nothing to check must fail, not pass."""

    def problems(self, site: Path) -> list[str]:
        rep = check_public.Report()
        check_public.check_site(rep, kept(), site)
        return rep.problems

    def test_missing_folder_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(any("no built site" in p for p in self.problems(Path(tmp) / "nope")))

    def test_empty_folder_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(any("no files to check" in p for p in self.problems(Path(tmp))))

    def test_only_skipped_files_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            js = Path(tmp) / "assets" / "javascripts"
            js.mkdir(parents=True)
            (js / "bundle.js").write_text("var a = 1;", encoding="utf-8")
            self.assertTrue(any("no files to check" in p for p in self.problems(Path(tmp))))

    def test_no_home_page_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "sitemap.xml").write_text("<urlset></urlset>", encoding="utf-8")
            self.assertTrue(any("no index.html" in p for p in self.problems(Path(tmp))))

    def test_command_line_exits_1(self):
        import subprocess
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run([sys.executable, str(ROOT / "tools" / "check_public.py"), "--site", tmp],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("FAIL", r.stdout)


class LeakCheckOnTheBuild(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="help-test-src-")
        self.src = copy_repo(Path(self.tmp.name))

    def tearDown(self):
        self.tmp.cleanup()

    def test_the_real_pages_pass(self):
        self.assertEqual(run_check(self.src), [])

    def test_a_bad_english_page_fails(self):
        plant(self.src, "en", "ACME " + "team only: ask the Zork" + "Fellowship, or " + "Clau" + "de.")
        problems = run_check(self.src)
        self.assertTrue(any(p.startswith("site/question-editor/start/feedback/") for p in problems), problems)
        self.assertTrue(any("search.json" in p and not p.startswith("site/es/") for p in problems), problems)
        self.assertFalse(any(p.startswith("site/es/") for p in problems), problems)

    def test_a_bad_spanish_page_fails(self):
        plant(self.src, "es", "Solo para el equipo " + "de ACME. sk-" + "ant-" + "x9" * 12)
        problems = run_check(self.src)
        self.assertTrue(any(p.startswith("site/es/question-editor/start/feedback/") for p in problems), problems)
        self.assertTrue(any(p.startswith("site/es/search.json") for p in problems), problems)
        self.assertTrue(any("a secret-shaped string" in p for p in problems), problems)

    def test_a_broken_link_fails_the_build(self):
        plant(self.src, "es", "Vea [esto](no-existe.md).")
        self.assertTrue(any("build failed" in p for p in run_check(self.src)))

    def test_a_page_missing_from_the_nav_fails_the_build(self):
        (self.src / "docs" / "en" / "stray.md").write_text("# Stray\n", encoding="utf-8")
        (self.src / "docs" / "es" / "stray.md").write_text("# Suelta\n", encoding="utf-8")
        problems = run_check(self.src)
        self.assertTrue(any("not in the nav" in p for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
