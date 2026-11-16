"""Tests for tools/siteshape.py (the languages, apps and sections) and for the
tools that read it: a third language is seen by the build, the leak check and
the label check, not treated as English.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_siteshape.py
"""
from __future__ import annotations

import contextlib
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import check_labels  # noqa: E402
import check_public  # noqa: E402
import siteshape  # noqa: E402

ROOT = siteshape.ROOT
THREE = [siteshape.Language("en", True, "English"), siteshape.Language("es", False, "Español"),
         siteshape.Language("fr", False, "Français")]


def repo_with_french(dest: Path) -> Path:
    """A copy of mkdocs.yml and apps.json with a third language, French."""
    base = siteshape.load_mkdocs(ROOT)
    siteshape.language_block(base).append(
        {"locale": "fr", "name": "Français", "site_name": "Aide d'ACME",
         "nav_translations": {"Home": "Accueil"}})
    (dest / "tools").mkdir(parents=True)
    (dest / "mkdocs.yml").write_text(yaml.safe_dump(base, allow_unicode=True, sort_keys=False), encoding="utf-8")
    shutil.copy2(ROOT / "tools" / "apps.json", dest / "tools" / "apps.json")
    return dest


class Shape(unittest.TestCase):
    def test_languages_come_from_mkdocs_yml(self):
        langs = siteshape.languages(ROOT)
        self.assertEqual(siteshape.codes(langs), ["en", "es"])
        self.assertEqual([lang.name for lang in langs], ["English", "Español"])
        self.assertEqual(siteshape.default_language(langs).code, "en")
        self.assertEqual(langs[1].nav_translations["Home"], "Inicio")

    def test_apps_leave_out_the_notes(self):
        apps = siteshape.apps(ROOT)
        self.assertIn("question-editor", apps)
        self.assertFalse([k for k in apps if k.startswith("_")])

    def test_section_of_with_two_languages(self):
        langs = siteshape.languages(ROOT)
        self.assertEqual(siteshape.section_of("question-editor/start/index.html", langs), ("en", "question-editor"))
        self.assertEqual(siteshape.section_of("es/question-editor/start/index.html", langs), ("es", "question-editor"))
        self.assertEqual(siteshape.section_of("es/index.html", langs), ("es", ""))
        self.assertEqual(siteshape.section_of("index.html", langs), ("en", ""))

    def test_a_third_language_is_not_english(self):
        self.assertEqual(siteshape.section_of("fr/question-editor/x/index.html", THREE), ("fr", "question-editor"))
        self.assertEqual(siteshape.section_of("fr/index.html", THREE), ("fr", ""))
        self.assertEqual(siteshape.section_of("es/swordful/x/index.html", THREE), ("es", "swordful"))
        self.assertEqual(siteshape.section_of("swordful/x/index.html", THREE), ("en", "swordful"))

    def test_page_section(self):
        self.assertEqual(siteshape.page_section("question-editor/start/index.md"), "question-editor")
        self.assertEqual(siteshape.page_section("index.md"), "")


class Readers(unittest.TestCase):
    def test_the_build_writes_a_config_for_a_third_language(self):
        with tempfile.TemporaryDirectory(prefix="help-test-shape-") as tmp:
            cfgs = build.configs(repo_with_french(Path(tmp)))
        self.assertEqual(list(cfgs), ["en", "es", "fr"])
        fr = cfgs["fr"]["config"]
        self.assertEqual((fr["docs_dir"], fr["site_name"], fr["theme"]["language"]), ("docs/fr", "Aide d'ACME", "fr"))
        self.assertEqual(fr["nav"][0], {"Accueil": "index.md"})
        menu = [(a["lang"], a["name"], a["link"]) for a in fr["extra"]["alternate"]]
        self.assertEqual(menu, [("en", "English", "/"), ("es", "Español", "/es/"), ("fr", "Français", "/fr/")])
        self.assertEqual([k for k, v in cfgs.items() if v["default"]], ["en"])

    def test_the_languages_are_a_top_level_list_and_no_material_fallback_is_left(self):
        base = siteshape.load_mkdocs(ROOT)
        self.assertEqual([s["locale"] for s in base["languages"]], ["en", "es"])
        for key in ("plugins", "hooks"):
            self.assertNotIn(key, base)
        self.assertNotIn("name", base["theme"])
        self.assertNotIn("custom_dir", base["theme"])
        for gone in ("overrides", "tools/mkdocs_hooks.py", "requirements-material.txt"):
            self.assertFalse((ROOT / gone).exists(), gone)

    def test_the_build_sections_are_the_apps(self):
        extra = build.configs(ROOT)["en"]["config"]["extra"]
        self.assertEqual(set(extra["sections"]), set(siteshape.apps(ROOT)))

    def test_the_leak_check_reads_a_third_language_as_its_own(self):
        with tempfile.TemporaryDirectory(prefix="help-test-shape-") as tmp:
            langs = siteshape.languages(repo_with_french(Path(tmp)))  # the checked tree's, not this checkout's
            self.assertEqual(check_public.section_of("fr/question-editor/x/index.html", langs),
                             ("fr", "question-editor"))
            self.assertEqual(check_public.section_of("es/question-editor/x/index.html", langs),
                             ("es", "question-editor"))
            self.assertEqual(check_public.section_of("question-editor/x/index.html", langs),
                             ("en", "question-editor"))
        # with no languages given, this checkout's own are read: French is not one of them
        self.assertEqual(check_public.section_of("fr/question-editor/x/index.html"), ("en", "fr"))

    def test_the_pairing_check_sees_a_third_language(self):
        pages = {"en": ["index.md", "a.md"], "es": ["index.md", "a.md"], "fr": ["index.md", "b.md"]}
        self.assertEqual(check_labels.missing_pages(pages), [
            "docs/en/a.md: no fr page with the same path",
            "docs/fr/b.md: no en page with the same path",
            "docs/fr/b.md: no es page with the same path"])
        shots = {"en": {"index.md": ["one"]}, "es": {"index.md": ["one"]}, "fr": {"index.md": ["two"]}}
        self.assertEqual(check_labels.shot_differences(shots, "en", "English"), [
            "docs/fr/index.md: screenshot placeholders differ from the English page (en ['one'], fr ['two'])"])

    def test_the_label_check_runs_over_a_docs_folder_of_a_third_language(self):
        with tempfile.TemporaryDirectory(prefix="help-test-shape-") as tmp:
            docs = Path(tmp) / "docs"
            for lang in ("en", "es", "fr"):
                (docs / lang).mkdir(parents=True)
                (docs / lang / "index.md").write_text("# Home\n", encoding="utf-8")
            (docs / "fr" / "extra.md").write_text("# Extra\n", encoding="utf-8")
            out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
            with mock.patch.object(check_labels.siteshape, "languages", return_value=THREE), \
                    mock.patch.object(check_labels.siteshape, "apps", return_value={}), \
                    mock.patch.object(sys, "argv", ["check_labels.py", "--docs", str(docs)]), \
                    mock.patch.object(sys, "stdout", out):
                code = check_labels.main()
            out.flush()
            text = out.buffer.getvalue().decode("utf-8")
        self.assertEqual(code, 1)
        self.assertIn("Pages: en 1, es 1, fr 2.", text)
        self.assertIn("docs/fr/extra.md: no en page with the same path", text)
        self.assertIn("docs/fr/extra.md: no es page with the same path", text)


if __name__ == "__main__":
    unittest.main()
