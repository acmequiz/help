"""Tests for tools/bundle.py, the writer of the files an app ships its help in.

A small made-up site (a mkdocs.yml, built pages for two languages and the pictures) is written into a temporary
folder for each test, so the writer is tried on its own: the good case, then one fault at a time.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_bundle.py
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bundle  # noqa: E402
import siteshape  # noqa: E402

MKDOCS = """languages:
  - locale: en
    default: true
    name: English
  - locale: es
    name: Español
nav:
  - Home: index.md
  - Question Editor:
    - question-editor/index.md
  - Swordful:
    - swordful/index.md
    - swordful/today.md
    - swordful/coach/pools.md
"""
APPS = {"swordful": {"name": {"en": "Swordful", "es": "Swordful"}, "repo": None}}


def article(body: str, title: str = "Title") -> str:
    return (
        '<html><body><div><article class="md-content__inner md-typeset">\n<a id="__skip" tabindex="-1"></a>\n'
        f'<h1 id="t">{title}<a class="headerlink" href="#t" title="Permanent link">&para;</a></h1>\n{body}\n'
        '<nav class="acme-pn" aria-label="Footer"><a href="../x/" class="acme-pn__link" rel="prev"><small>Previous</small>'
        '<span>X</span></a></nav>\n</article></div></body></html>'
    )


def h2(id_: str, text: str) -> str:
    return f'<h2 id="{id_}">{text}<a class="headerlink" href="#{id_}" title="Permanent link">&para;</a></h2>'


GOOD = {
    "en": {
        "swordful": article('<p>Welcome.</p>\n' + h2("pages", "Pages") + '\n<ul><li><a href="today/">Today</a></li></ul>', "Swordful"),
        "swordful/today": article(
            '<p>Your <strong>Start</strong> day, see <a href="../coach/pools/#build">pools</a>.</p>\n' + h2("list", "The list")
            + '\n<p><img alt="The list" src="../../assets/en/today-list.png" /></p>\n<p>More: <a href="https://help.acmequiz.com/">site</a> '
            '<a href="mailto:support@acmequiz.com">mail</a> <span class="keys"><kbd class="key-control">Ctrl</kbd></span></p>', "Today"),
        "swordful/coach/pools": article(h2("build", "Build") + '\n<p>Pick chapters &amp; save.</p>', "Question pools"),
    },
    "es": {
        "swordful": article('<p>Bienvenido.</p>\n' + h2("pages", "Páginas") + '\n<ul><li><a href="today/">Hoy</a></li></ul>', "Swordful"),
        "swordful/today": article(
            '<p>Tu día, mira <a href="../coach/pools/#build">bancos</a>.</p>\n' + h2("list", "La lista")
            + '\n<p><img alt="La lista" src="../../assets/es/today-list.png" /></p>', "Hoy"),
        "swordful/coach/pools": article(h2("build", "Crear") + '\n<p>Elige capítulos.</p>', "Bancos de preguntas"),
    },
}


class Site:
    """A made-up built site in a temporary folder."""

    def __init__(self, pages=None, mkdocs=MKDOCS, pictures=("today-list.png",)):
        self.tmp = tempfile.TemporaryDirectory()
        self.src = Path(self.tmp.name) / "repo"
        self.site = Path(self.tmp.name) / "site"
        (self.src / "tools").mkdir(parents=True)
        (self.src / "mkdocs.yml").write_text(mkdocs, encoding="utf-8")
        (self.src / "tools" / "apps.json").write_text(json.dumps(APPS), encoding="utf-8")
        pages = pages or GOOD
        for lang, by_path in pages.items():
            base = self.site if lang == "en" else self.site / lang
            for path, html in by_path.items():
                f = base / path / "index.html"
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(html, encoding="utf-8")
            for n in pictures:
                p = base / "assets" / lang / n
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(b"\x89PNG " + lang.encode())

    def run(self):
        return bundle.build_bundles(self.site, "swordful", self.src, head="abc123")

    def close(self):
        self.tmp.cleanup()


def with_page(lang: str, path: str, html: str) -> dict:
    pages = {k: dict(v) for k, v in GOOD.items()}
    pages[lang][path] = html
    return pages


class GoodBundle(unittest.TestCase):
    def setUp(self):
        self.site = Site()
        self.bundles, self.pictures, self.problems = self.site.run()

    def tearDown(self):
        self.site.close()

    def test_no_problems_and_both_languages(self):
        self.assertEqual(self.problems, [])
        self.assertEqual(sorted(self.bundles), ["en", "es"])

    def test_pages_in_nav_order_with_slugs(self):
        self.assertEqual([p["slug"] for p in self.bundles["en"]["pages"]], ["index", "today", "coach/pools"])

    def test_header_carries_app_language_help_commit(self):
        b = self.bundles["es"]
        self.assertEqual((b["app"], b["lang"], b["help"], b["news"]), ("swordful", "es", "abc123", None))

    def test_title_sections_and_plain_text(self):
        today = self.bundles["en"]["pages"][1]
        self.assertEqual(today["title"], "Today")
        self.assertEqual(today["sections"][0]["id"], "list")
        self.assertEqual(today["sections"][0]["title"], "The list")
        self.assertIn("Start day", today["intro"])
        self.assertNotIn("&para;", today["html"])  # the permalink mark is not page text
        self.assertNotIn("Previous", today["html"])  # the Previous / Next footer is not page text

    def test_links_become_help_links_and_outside_links_stay(self):
        html = self.bundles["en"]["pages"][1]["html"]
        self.assertIn('href="help:coach/pools#build"', html)
        self.assertIn('href="https://help.acmequiz.com/"', html)
        self.assertIn('href="mailto:support@acmequiz.com"', html)
        self.assertIn('href="help:today"', self.bundles["en"]["pages"][0]["html"])

    def test_pictures_become_app_addresses_and_are_listed(self):
        self.assertIn('src="/help/en/today-list.png"', self.bundles["en"]["pages"][1]["html"])
        self.assertIn('src="/help/es/today-list.png"', self.bundles["es"]["pages"][1]["html"])
        self.assertEqual(self.pictures, {"en": ["today-list.png"], "es": ["today-list.png"]})

    def test_headings_keep_their_explicit_id_and_no_permalink(self):
        html = self.bundles["es"]["pages"][1]["html"]
        self.assertIn('<h2 id="list">La lista</h2>', html)

    def test_written_files(self):
        out = Path(self.site.tmp.name) / "out"
        bundle.write_bundles(out, "swordful", self.bundles, self.pictures, self.site.site, "en")
        data = json.loads((out / "swordful.es.json").read_text(encoding="utf-8"))
        self.assertEqual(data["pages"][1]["title"], "Hoy")
        self.assertEqual((out / "pictures" / "es" / "today-list.png").read_bytes(), b"\x89PNG es")


class Faults(unittest.TestCase):
    def problems_of(self, pages=None, **kw) -> list[str]:
        s = Site(pages, **kw)
        try:
            return s.run()[2]
        finally:
            s.close()

    def assertFails(self, problems: list[str], *words: str) -> None:
        text = "\n".join(problems)
        self.assertTrue(problems, "the writer found nothing wrong")
        for w in words:
            self.assertIn(w, text)

    def page(self, body: str) -> dict:
        return with_page("en", "swordful/coach/pools", article(h2("build", "Build") + body, "Question pools"))

    def test_script_fails_and_names_the_page(self):
        self.assertFails(self.problems_of(self.page("<script>alert(1)</script>")), "en/swordful/coach/pools", "<script>")

    def test_style_iframe_form_fail(self):
        for tag in ("style", "iframe", "form", "object", "svg"):
            with self.subTest(tag):
                self.assertFails(self.problems_of(self.page(f"<{tag}></{tag}>")), f"<{tag}>")

    def test_event_attribute_fails(self):
        self.assertFails(self.problems_of(self.page('<p onclick="x()">hi</p>')), "onclick")

    def test_unlisted_tag_and_attribute_fail(self):
        self.assertFails(self.problems_of(self.page("<marquee>hi</marquee>")), "<marquee>")
        self.assertFails(self.problems_of(self.page('<p style="color:red">hi</p>')), "style")
        self.assertFails(self.problems_of(self.page('<a href="../../today/" target="_blank">hi</a>')), "target")

    def test_javascript_and_outside_links_fail(self):
        self.assertFails(self.problems_of(self.page('<a href="javascript:alert(1)">x</a>')), "outside address")
        self.assertFails(self.problems_of(self.page('<a href="https://example.com/">x</a>')), "outside address")
        self.assertFails(self.problems_of(self.page('<a href="https://help.acmequiz.com.evil.com/">x</a>')), "outside address")

    def test_link_out_of_the_section_fails(self):
        self.assertFails(self.problems_of(self.page('<a href="../../../question-editor/">x</a>')), "leaves the swordful section")

    def test_link_to_a_page_not_in_the_nav_fails(self):
        self.assertFails(self.problems_of(self.page('<a href="../../nope/">x</a>')), "not in the nav")

    def test_link_to_a_section_the_page_lacks_fails_and_names_it(self):
        self.assertFails(self.problems_of(self.page('<a href="../../today/#nowhere">x</a>')), "nowhere", "today")

    def test_section_the_other_language_lacks_fails_and_names_it(self):
        # The Spanish page has an extra section: a link from the app would work in one language only.
        es = article(h2("build", "Crear") + "\n<p>x</p>\n" + h2("extra", "Más"), "Bancos de preguntas")
        self.assertFails(self.problems_of(with_page("es", "swordful/coach/pools", es)), "extra", "es but not in en")

    def test_section_the_english_page_has_alone_fails(self):
        en = article(h2("build", "Build") + "\n<p>x</p>\n" + h2("more", "More"), "Question pools")
        self.assertFails(self.problems_of(with_page("en", "swordful/coach/pools", en)), "more", "en but not in es")

    def test_heading_without_an_id_fails(self):
        self.assertFails(self.problems_of(self.page("<h2>No id</h2>")), "no id")

    def test_page_missing_in_one_language_fails(self):
        pages = {k: dict(v) for k, v in GOOD.items()}
        del pages["es"]["swordful/coach/pools"]
        self.assertFails(self.problems_of(pages), "es/swordful/coach/pools", "missing")

    def test_missing_picture_fails(self):
        self.assertFails(self.problems_of(pictures=()), "today-list.png")

    def test_picture_from_another_language_fails(self):
        body = '<p><img alt="x" src="../../../assets/es/today-list.png" /></p>'
        self.assertFails(self.problems_of(self.page(body)), "outside assets/en/")

    def test_slug_with_a_digit_fails(self):
        mk = MKDOCS.replace("swordful/coach/pools.md", "swordful/coach/pools2.md")
        pages = {
            lang: {(p + "2" if p.endswith("pools") else p): h for p, h in by_path.items()} for lang, by_path in GOOD.items()
        }
        self.assertFails(self.problems_of(pages, mkdocs=mk), "no digits")

    def test_whats_new_needs_a_month_id(self):
        mk = MKDOCS + "    - swordful/whats-new.md\n"
        pages = {k: dict(v) for k, v in GOOD.items()}
        pages["en"]["swordful/whats-new"] = article(h2("november", "November 2026"), "What's New")
        pages["es"]["swordful/whats-new"] = article(h2("november", "Noviembre de 2026"), "Novedades")
        self.assertFails(self.problems_of(pages, mkdocs=mk), "month like 2026-11")

    def test_whats_new_newest_month_is_read(self):
        mk = MKDOCS + "    - swordful/whats-new.md\n"
        pages = {k: dict(v) for k, v in GOOD.items()}
        pages["en"]["swordful/whats-new"] = article(h2("2026-12", "December 2026") + h2("2026-11", "November 2026"), "What's New")
        pages["es"]["swordful/whats-new"] = article(h2("2026-12", "Diciembre de 2026") + h2("2026-11", "Noviembre de 2026"), "Novedades")
        s = Site(pages, mkdocs=mk)
        try:
            bundles, _, problems = s.run()
        finally:
            s.close()
        self.assertEqual(problems, [])
        self.assertEqual(bundles["en"]["news"], "2026-12")


class TheRealPages(unittest.TestCase):
    """The repo's own Swordful pages go through the same writer: built once, both languages."""

    def test_swordful_pages_bundle_clean(self):
        import build

        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(build.build(siteshape.ROOT, Path(tmp) / "site"), 0)
            bundles, pictures, problems = bundle.build_bundles(Path(tmp) / "site", "swordful")
        self.assertEqual(problems, [])
        slugs = [p["slug"] for p in bundles["en"]["pages"]]
        self.assertEqual(slugs, [p["slug"] for p in bundles["es"]["pages"]])
        self.assertIn("index", slugs)
        for lang, b in bundles.items():
            for p in b["pages"]:
                self.assertTrue(p["title"], f"{lang}/{p['slug']} has no title")
                self.assertTrue(p["intro"] or p["sections"], f"{lang}/{p['slug']} is empty")


if __name__ == "__main__":
    unittest.main()
