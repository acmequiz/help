"""The reader of the screenshot syntax (tools/shots.py) and what check_labels
and the build do with it."""
from __future__ import annotations

import io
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

TWO = [siteshape.Language("en", True, "English"), siteshape.Language("es", False, "Español")]


def placeholder(sid: str) -> str:
    return f'!!! screenshot "{sid}"\n    What it shows.\n'


def picture(sid: str, lang: str = "en", depth: int = 0) -> str:
    return f"![What it shows]({'../' * depth}assets/{lang}/{sid}.png)\n"


class Reader(unittest.TestCase):
    def test_a_placeholder_and_a_picture_with_the_same_id_read_the_same(self):
        a = shots.shots("# T\n\n" + placeholder("page-what"), "en")
        b = shots.shots("# T\n\n" + picture("page-what"), "en")
        self.assertEqual([(s.id, s.kind) for s in a], [("page-what", "placeholder")])
        self.assertEqual([(s.id, s.kind) for s in b], [("page-what", "picture")])
        self.assertEqual(a[0].line, 3)
        self.assertEqual(a[0].folder, b[0].folder)

    def test_a_picture_knows_its_folder_and_its_address(self):
        (s,) = shots.shots(picture("x", "es", 2), "en")
        self.assertEqual((s.folder, s.href), ("es", "../../assets/es/x.png"))

    def test_the_order_of_a_page_is_kept_and_crlf_is_read(self):
        text = (placeholder("b") + "\n" + picture("a") + "\n" + placeholder("c")).replace("\n", "\r\n")
        self.assertEqual([s.id for s in shots.shots(text, "en")], ["b", "a", "c"])

    def test_other_admonitions_and_images_are_not_shots(self):
        text = '!!! note "screenshot"\n    A note.\n\n![logo](logo.png)\n'
        self.assertEqual(shots.shots(text, "en"), [])
        self.assertEqual(shots.malformed_lines(text), [])

    def test_the_two_malformed_forms_are_found(self):
        text = '!!!  screenshot "x"\n    One.\n\n!!! screenshot "x" "title"\n    Two.\n'
        self.assertEqual([n for n, _ in shots.malformed_lines(text)], [1, 4])
        self.assertEqual(shots.shots(text, "en"), [])

    def test_a_placeholder_inside_a_list_and_a_bad_picture_are_malformed(self):
        text = '1. Step\n\n    !!! screenshot "x"\n        One.\n\n![alt](assets/en/x.jpg)\n'
        self.assertEqual([n for n, _ in shots.malformed_lines(text)], [3, 6])

    def test_a_well_formed_page_has_no_malformed_lines(self):
        self.assertEqual(shots.malformed_lines(placeholder("a") + "\n" + picture("b")), [])


class WithoutPlaceholders(unittest.TestCase):
    def test_other_admonitions_stay_and_a_picture_stays(self):
        text = f'!!! note ""\n    A notice.\n\n{placeholder("a")}\n{picture("b")}\n!!! tip\n    Tip.\n'
        self.assertEqual(build.without_placeholders(text),
                         f'!!! note ""\n    A notice.\n\n{picture("b")}\n!!! tip\n    Tip.\n')

    def test_a_malformed_line_is_left_for_the_check_to_refuse(self):
        text = '!!!  screenshot "x"\n    One.\n'
        self.assertEqual(build.without_placeholders(text), text)


class Site:
    """A docs folder in a temp dir, checked through check_labels.main."""

    def __init__(self, pages: dict[str, str], files: list[str]):
        self.tmp = tempfile.TemporaryDirectory(prefix="help-test-shots-")
        self.docs = Path(self.tmp.name) / "docs"
        for rel, text in pages.items():
            f = self.docs / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text, encoding="utf-8")
        for rel in files:
            f = self.docs / "assets" / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(b"png")

    def run(self) -> tuple[int, str]:
        out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with mock.patch.object(check_labels.siteshape, "languages", return_value=TWO), \
                mock.patch.object(check_labels.siteshape, "apps", return_value={}), \
                mock.patch.object(check_labels.siteshape, "pending", return_value=frozenset()), \
                mock.patch.object(check_labels.siteshape, "pending_problems", return_value=[]), \
                mock.patch.object(sys, "argv", ["check_labels.py", "--docs", str(self.docs)]), \
                mock.patch.object(sys, "stdout", out):
            code = check_labels.main()
        out.flush()
        return code, out.buffer.getvalue().decode("utf-8")

    def close(self):
        self.tmp.cleanup()


class SiteChecks(unittest.TestCase):
    def check(self, pages, files):
        site = Site(pages, files)
        self.addCleanup(site.close)
        return site.run()

    GOOD = {
        "en/a.md": "# A\n\n" + placeholder("one") + "\n" + picture("two") + "\n",
        "es/a.md": "# A\n\n" + picture("one", "es") + "\n" + placeholder("two") + "\n",
    }
    FILES = ["en/two.png", "es/one.png"]

    def test_a_placeholder_and_its_picture_pair_and_the_shots_are_counted(self):
        code, text = self.check(self.GOOD, self.FILES)
        self.assertEqual(code, 0, text)
        self.assertIn("Screenshots: 2 (1 placeholders, 1 pictures)", text)

    def test_a_reordered_pair_fails(self):
        pages = dict(self.GOOD)
        pages["es/a.md"] = "# A\n\n" + placeholder("two") + "\n" + picture("one", "es") + "\n"
        code, text = self.check(pages, self.FILES)
        self.assertEqual(code, 1)
        self.assertIn("docs/es/a.md: screenshot placeholders differ", text)

    def test_one_id_on_two_pages_of_a_language_fails(self):
        pages = {"en/a.md": picture("one"), "en/b.md": picture("one"),
                 "es/a.md": picture("one", "es"), "es/b.md": picture("two", "es")}
        code, text = self.check(pages, ["en/one.png", "es/one.png", "es/two.png"])
        self.assertEqual(code, 1)
        self.assertIn("docs/en/b.md:1: screenshot id used twice in en: one (also on docs/en/a.md)", text)

    def test_one_id_twice_on_one_page_fails(self):
        pages = {"en/a.md": picture("one") + "\n" + placeholder("one"), "es/a.md": picture("one", "es") * 2}
        code, text = self.check(pages, ["en/one.png", "es/one.png"])
        self.assertEqual(code, 1)
        self.assertIn("docs/en/a.md:3: screenshot id used twice in en: one", text)

    def test_a_spanish_page_using_the_english_folder_fails(self):
        pages = {"en/a.md": picture("one"), "es/a.md": picture("one", "en")}
        code, text = self.check(pages, ["en/one.png", "es/one.png"])
        self.assertEqual(code, 1)
        self.assertIn("docs/es/a.md:1: picture one is from assets/en/, a es page uses assets/es/", text)

    def test_a_missing_file_fails(self):
        code, text = self.check(self.GOOD, ["en/two.png"])
        self.assertEqual(code, 1)
        self.assertIn("docs/es/a.md:3: picture file missing: docs/assets/es/one.png", text)

    def test_an_unused_file_fails(self):
        code, text = self.check(self.GOOD, self.FILES + ["en/old.png", "es/old.png"])
        self.assertEqual(code, 1)
        self.assertIn("docs/assets/en/old.png: no page uses this picture file", text)
        self.assertIn("docs/assets/es/old.png: no page uses this picture file", text)

    def test_the_two_malformed_forms_fail(self):
        for bad in ('!!!  screenshot "one"\n    What.\n', '!!! screenshot "one" "title"\n    What.\n'):
            pages = {"en/a.md": bad, "es/a.md": placeholder("one")}
            code, text = self.check(pages, [])
            self.assertEqual(code, 1, bad)
            self.assertIn("docs/en/a.md:1: malformed screenshot placeholder", text)

    def test_a_page_in_a_folder_climbs_once_per_folder(self):
        pages = {"en/q/a.md": picture("one", depth=1), "es/q/a.md": picture("one", "es", depth=1)}
        self.assertEqual(self.check(pages, ["en/one.png", "es/one.png"])[0], 0)
        pages = {"en/q/r/a.md": picture("one", depth=2), "es/q/r/a.md": picture("one", "es", depth=1)}
        code, text = self.check(pages, ["en/one.png", "es/one.png"])
        self.assertEqual(code, 1)
        self.assertIn("docs/es/q/r/a.md:1: picture address ../assets/es/one.png should be ../../assets/es/one.png",
                      text)


if __name__ == "__main__":
    unittest.main()
