"""Tests for tools/spanish-pending.txt: the pages whose Spanish page is pending
(English-only work until the Spanish pass) and the checks that honor it.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_pending.py
The label-check and build tests work in a scratch copy of this repo, never in
the real one. With the list empty, every check is as strict as it ever was.
"""
from __future__ import annotations

import contextlib
import io
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import check_labels  # noqa: E402
import shots  # noqa: E402
import siteshape  # noqa: E402

ROOT = siteshape.ROOT
COPY = ["mkdocs.yml", "requirements.txt", "docs", "overrides-zensical", "tools"]
NEW = "question-editor/start/english-only.md"  # a page written in English only
NOTE = "# English-only list for the tests\n"


def neutralize_real_pending(dest: Path) -> None:
    """The repo's own list names pages that are English-first right now, so their Spanish pages differ (or are
    missing). These tests start from a pair that agrees: each such English page is made the same as its Spanish page
    in the copy, and one with no Spanish page leaves the copy (and its nav line)."""
    for page in sorted(siteshape.pending(ROOT)):
        en, es = dest / "docs" / "en" / page, dest / "docs" / "es" / page
        if en.exists():  # the English pictures go with the English page (an unused picture file fails the check)
            for s in shots.shots(en.read_text(encoding="utf-8"), "en"):
                if s.kind == "picture":
                    (dest / "docs" / "assets" / s.folder / f"{s.id}.png").unlink(missing_ok=True)
        if es.exists():
            text = es.read_text(encoding="utf-8")
            # A Spanish page that holds pictures: its English copy links the English folder, with the same files.
            for pic in sorted(set(re.findall(r"assets/es/([a-z0-9-]+\.png)", text))):
                shutil.copyfile(dest / "docs" / "assets" / "es" / pic, dest / "docs" / "assets" / "en" / pic)
            en.write_text(text.replace("assets/es/", "assets/en/"), encoding="utf-8")
        elif en.exists():
            en.unlink()
            # the English start page links each product's first page: a link to a page that left the copy is plain text
            home = dest / "docs" / "en" / "index.md"
            home.write_text(re.sub(r"\[([^\]]+)\]\(" + re.escape(page) + r"\)", r"\1", home.read_text(encoding="utf-8")), encoding="utf-8")
            text = (dest / "mkdocs.yml").read_text(encoding="utf-8")
            keep = [ln for ln in text.splitlines() if not ln.strip().endswith(page)]
            # a nav section left with no page (a new product whose only page is pending) goes too
            def indent(ln: str) -> int:
                return len(ln) - len(ln.lstrip())

            keep = [ln for i, ln in enumerate(keep)
                    if not (re.match(r"^\s*- [^:#]+:$", ln) and not (i + 1 < len(keep) and indent(keep[i + 1]) > indent(ln)))]
            (dest / "mkdocs.yml").write_text("\n".join(keep) + "\n", encoding="utf-8")


def copy_repo(dest: Path, pending: list[str]) -> Path:
    """A copy of this repo with a new English-only page in the nav, and these
    pending entries (the repo's own list is replaced)."""
    dest.mkdir(parents=True)
    for name in COPY:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, dest / name, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copy2(src, dest / name)
    neutralize_real_pending(dest)
    (dest / "docs" / "en" / NEW).write_text("# English only\n\nA page with no Spanish page yet.\n", encoding="utf-8")
    text = (dest / "mkdocs.yml").read_text(encoding="utf-8")
    anchor = next(ln for ln in text.splitlines() if ln.strip().endswith("question-editor/start/feedback.md"))
    indent = anchor[: len(anchor) - len(anchor.lstrip())]
    text = text.replace(anchor, f"{anchor}\n{indent}- English only: {NEW}", 1)
    (dest / "mkdocs.yml").write_text(text, encoding="utf-8")
    (dest / "tools" / "spanish-pending.txt").write_text(NOTE + "".join(f"{p}\n" for p in pending), encoding="utf-8")
    return dest


def run_labels(root: Path, apps: dict | None = None, files: list[str] | None = None) -> tuple[int, str]:
    """tools/check_labels.py over a copy: its exit code and its output. With no
    apps, no labels are read (no app checkout is needed); files limits the
    label and writing checks to those pages (the pairing check covers all)."""
    out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
    with mock.patch.object(check_labels, "ROOT", root), \
            mock.patch.object(check_labels.siteshape, "apps", return_value=apps or {}), \
            mock.patch.object(sys, "argv", ["check_labels.py", "--docs", str(root / "docs")] + (["--files", *files] if files else [])), \
            mock.patch.object(sys, "stdout", out):
        code = check_labels.main()
    out.flush()
    return code, out.buffer.getvalue().decode("utf-8")


class ReadTheList(unittest.TestCase):
    def read(self, text: str | None) -> frozenset[str]:
        with tempfile.TemporaryDirectory(prefix="help-test-pending-") as tmp:
            (Path(tmp) / "tools").mkdir()
            if text is not None:
                (Path(tmp) / "tools" / "spanish-pending.txt").write_text(text, encoding="utf-8")
            return siteshape.pending(Path(tmp))

    def test_paths_without_notes_and_blank_lines(self):
        self.assertEqual(self.read("# note\n\n  a/b.md  \nc.md\n# d.md\n"), {"a/b.md", "c.md"})

    def test_an_empty_or_missing_list_lists_nothing(self):
        self.assertEqual(self.read(""), frozenset())
        self.assertEqual(self.read("# only notes\n"), frozenset())
        self.assertEqual(self.read(None), frozenset())

    def test_the_repos_own_list_is_a_list_of_english_pages(self):
        self.assertEqual(siteshape.pending_problems(ROOT, siteshape.languages(ROOT)), [])

    def test_an_entry_that_is_not_an_english_page_is_a_problem(self):
        with tempfile.TemporaryDirectory(prefix="help-test-pending-") as tmp:
            root = Path(tmp)
            (root / "tools").mkdir()
            (root / "docs" / "en").mkdir(parents=True)
            (root / "docs" / "en" / "real.md").write_text("# Real\n", encoding="utf-8")
            (root / "tools" / "spanish-pending.txt").write_text("real.md\ntypo.md\nreal\n", encoding="utf-8")
            problems = siteshape.pending_problems(root, siteshape.languages(ROOT))
        self.assertEqual(problems, ["tools/spanish-pending.txt: real is not a page in docs/en",
                                    "tools/spanish-pending.txt: typo.md is not a page in docs/en"])


class PairingAndPictures(unittest.TestCase):
    PAGES = {"en": ["index.md", "a.md"], "es": ["index.md"]}

    def test_a_listed_page_may_lack_its_spanish_page(self):
        self.assertEqual(check_labels.missing_pages(self.PAGES, frozenset({"a.md"})), [])

    def test_an_unlisted_page_still_fails(self):
        self.assertEqual(check_labels.missing_pages(self.PAGES), ["docs/en/a.md: no es page with the same path"])
        self.assertEqual(check_labels.missing_pages(self.PAGES, frozenset({"other.md"})),
                         ["docs/en/a.md: no es page with the same path"])

    def test_the_list_never_excuses_a_spanish_page_with_no_english_page(self):
        pages = {"en": ["index.md"], "es": ["index.md", "only-es.md"]}
        self.assertEqual(check_labels.missing_pages(pages, frozenset({"only-es.md"})),
                         ["docs/es/only-es.md: no en page with the same path"])

    def test_listed_pictures_may_differ_and_unlisted_still_fail(self):
        shots = {"en": {"a.md": ["one", "two"], "b.md": ["x"]}, "es": {"a.md": ["one"], "b.md": ["y"]}}
        got = check_labels.shot_differences(shots, "en", "English", frozenset({"a.md"}))
        self.assertEqual(len(got), 1, got)
        self.assertIn("docs/es/b.md", got[0])
        self.assertEqual(len(check_labels.shot_differences(shots, "en", "English")), 2)


class PrunedNav(unittest.TestCase):
    NAV = [{"Home": "index.md"},
           {"App": ["app/index.md", {"Start": ["app/a.md", "app/b.md"]}, {"Later": ["app/c.md"]}]}]

    def test_a_dropped_page_and_a_section_left_empty_are_gone(self):
        got = build.prune_nav(self.NAV, {"app/c.md", "app/a.md"})
        self.assertEqual(build.nav_files(got), ["index.md", "app/index.md", "app/b.md"])
        self.assertEqual([next(iter(i)) for i in got[1]["App"] if isinstance(i, dict)], ["Start"])

    def test_nothing_dropped_changes_nothing(self):
        self.assertEqual(build.prune_nav(self.NAV, set()), self.NAV)

    def test_the_real_spanish_nav_is_the_english_nav_when_the_list_is_empty(self):
        cfgs = build.configs(ROOT)
        left_out = {p for p in siteshape.pending(ROOT) if not (ROOT / "docs" / "es" / p).is_file()}
        self.assertEqual(build.nav_files(cfgs["es"]["config"]["nav"]),
                         [f for f in build.nav_files(cfgs["en"]["config"]["nav"]) if f not in left_out])


class LabelCheckOverACopy(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="help-test-pending-")
        self.addCleanup(self.tmp.cleanup)

    def copy(self, pending: list[str]) -> Path:
        return copy_repo(Path(self.tmp.name) / "src", pending)

    def test_an_english_only_page_that_is_listed_passes_pairing_and_pictures(self):
        root = self.copy([NEW])
        (root / "docs" / "en" / NEW).write_text('# E\n\n!!! screenshot "english-only-shot"\n    A picture.\n', encoding="utf-8")
        code, text = run_labels(root)
        self.assertEqual(code, 0, text)
        self.assertIn("PASS (0 problems)", text)
        self.assertIn("Pending in es: 1 pages.", text)

    def test_the_same_page_not_listed_fails_the_pairing(self):
        code, text = run_labels(self.copy([]))
        self.assertEqual(code, 1, text)
        self.assertIn(f"docs/en/{NEW}: no es page with the same path", text)
        self.assertNotIn("Pending in", text)  # an empty list leaves the summary as it was

    def test_a_listed_page_whose_pictures_changed_passes_and_an_unlisted_one_fails(self):
        # A page with no picture box in either language (the English pages have none left).
        page = "question-editor/terms.md"
        for pending, code in (([page], 0), ([], 1)):
            with self.subTest(listed=bool(pending)):
                with tempfile.TemporaryDirectory(prefix="help-test-pending-") as tmp:
                    root = copy_repo(Path(tmp) / "src", pending + [NEW])
                    f = root / "docs" / "en" / page
                    f.write_text(f.read_text(encoding="utf-8") + '\n!!! screenshot "added-picture"\n    New.\n', encoding="utf-8")
                    got, text = run_labels(root)
                    # NEW is listed in both runs, so only the changed page decides.
                    self.assertEqual(got, code, text)
                    if code:
                        self.assertIn(f"docs/es/{page}: screenshot placeholders differ", text)

    def test_a_listed_spanish_page_keeps_its_old_labels_and_an_unlisted_one_does_not(self):
        # An app with no locale strings: any bold on a page of its section is a bad label.
        apps = {"question-editor": {"name": {"en": "x"}, "repo": None}}
        page = "question-editor/start/feedback.md"
        for pending, code in (([page], 0), ([], 1)):
            with self.subTest(listed=bool(pending)):
                with tempfile.TemporaryDirectory(prefix="help-test-pending-") as tmp:
                    root = copy_repo(Path(tmp) / "src", pending + [NEW])
                    # Only the Spanish page has an old label; the English page has none.
                    for lang in ("en", "es"):
                        f = root / "docs" / lang / page
                        f.write_text(re_unbold(f.read_text(encoding="utf-8")), encoding="utf-8")
                    f = root / "docs" / "es" / page
                    f.write_text(f.read_text(encoding="utf-8") + "\nPulse **Una etiqueta antigua**.\n", encoding="utf-8")
                    got, text = run_labels(root, apps, [f"en/{page}", f"es/{page}"])
                    self.assertEqual(got, code, text)
                    if code:
                        self.assertIn(f"docs/es/{page}", text)

    def test_the_english_page_of_a_listed_page_is_still_checked(self):
        apps = {"question-editor": {"name": {"en": "x"}, "repo": None}}
        page = "question-editor/start/feedback.md"
        root = self.copy([page, NEW])
        for lang in ("en", "es"):
            f = root / "docs" / lang / page
            f.write_text(re_unbold(f.read_text(encoding="utf-8")), encoding="utf-8")
        f = root / "docs" / "en" / page
        f.write_text(f.read_text(encoding="utf-8") + "\nPress **An old label**.\n", encoding="utf-8")
        got, text = run_labels(root, apps, [f"en/{page}", f"es/{page}"])
        self.assertEqual(got, 1, text)
        self.assertIn(f"docs/en/{page}", text)

    def test_a_list_entry_for_a_page_that_does_not_exist_fails(self):
        code, text = run_labels(self.copy([NEW, "question-editor/start/typo.md"]))
        self.assertEqual(code, 1, text)
        self.assertIn("spanish-pending.txt: question-editor/start/typo.md is not a page in docs/en", text)


def re_unbold(md: str) -> str:
    return re.sub(r"\*\*(.+?)\*\*", r"\1", md)


class BuildOverACopy(unittest.TestCase):
    """The strict build of both languages, with a new English-only page in the nav."""

    def build(self, pending: list[str]) -> tuple[int, str, Path | None]:
        tmp = tempfile.TemporaryDirectory(prefix="help-test-pending-")
        self.addCleanup(tmp.cleanup)
        src = copy_repo(Path(tmp.name) / "src", pending)
        out = Path(tmp.name) / "site"
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = build.build(src, out)
        return code, buf.getvalue(), out

    def test_a_listed_english_only_page_builds_in_both_languages_without_a_spanish_nav_entry(self):
        code, text, out = self.build([NEW])
        self.assertEqual(code, 0, text)
        en = (out / "question-editor" / "start" / "english-only" / "index.html")
        self.assertTrue(en.is_file())
        self.assertFalse((out / "es" / "question-editor" / "start" / "english-only").exists())
        # the product's tree is on its own pages (the home page lists none)
        self.assertNotIn("english-only", (out / "es" / "question-editor" / "index.html").read_text(encoding="utf-8"))
        self.assertIn("english-only", (out / "question-editor" / "index.html").read_text(encoding="utf-8"))

    def test_the_same_page_not_listed_fails_the_nav_check(self):
        code, text, _ = self.build([])
        self.assertEqual(code, 1, text)
        self.assertIn(f"mkdocs.yml nav: {NEW} has no page in docs/es", text)

    def test_a_listed_page_that_has_its_spanish_page_stays_in_the_spanish_nav(self):
        with tempfile.TemporaryDirectory(prefix="help-test-pending-") as tmp:
            src = copy_repo(Path(tmp) / "src", [NEW])
            (src / "docs" / "es" / NEW).write_text("# Solo en ingles\n\nUna pagina vieja.\n", encoding="utf-8")
            files = build.nav_files(build.configs(src)["es"]["config"]["nav"])
        self.assertIn(NEW, files)


if __name__ == "__main__":
    unittest.main()
