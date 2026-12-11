"""Tests for tools/build.py and the leak check over a real Zensical build.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_build.py
Each test builds a copy of this repo's pages (a few seconds). The bad samples
are put together at run time, so this file itself passes the leak check.
"""
from __future__ import annotations

import atexit
import functools
import json
import posixpath
import re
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
import siteshape  # noqa: E402

ROOT = build.ROOT
COPY = ["mkdocs.yml", "requirements.txt", "docs", "overrides-zensical", "tools"]


def copy_repo(dest: Path) -> Path:
    dest.mkdir(parents=True, exist_ok=True)
    for name in COPY:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, dest / name, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copy2(src, dest / name)
    return dest


@functools.lru_cache(maxsize=None)
def nav_pages(lang: str, section: str) -> tuple[str, ...]:
    """The page files (as written in the nav) of one product in one language's built nav."""
    nav = build.configs(ROOT)[lang]["config"]["nav"]
    return tuple(f for f in build.nav_files(nav) if f.startswith(section + "/"))


def last_page(section: str) -> str:
    """The product's last page in the English nav (the one with no Next)."""
    return nav_pages("en", section)[-1]


def inner_page(section: str) -> str:
    """A page of the product that is not its start page and is built in every language."""
    built = set.intersection(*(set(nav_pages(lang, section)) for lang in build.configs(ROOT)))
    return next(f for f in nav_pages("en", section) if f in built and f != f"{section}/index.md")


def site_file(page: str) -> str:
    """Where a built page is, from its language's site root."""
    return build.page_url(page) + "index.html"


_REAL_SITE: Path | None = None


def real_site() -> Path:
    """The real pages built once per run, from a copy of the repo, so a test run writes
    nothing into the checkout. Read it; never change it."""
    global _REAL_SITE
    if _REAL_SITE is None:
        tmp = tempfile.mkdtemp(prefix="help-test-real-")
        atexit.register(shutil.rmtree, tmp, ignore_errors=True)
        src = copy_repo(Path(tmp) / "src")
        if build.build(src, Path(tmp) / "site") != 0:
            raise RuntimeError("the build failed")
        _REAL_SITE = Path(tmp) / "site"
    return _REAL_SITE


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
    page = src / "docs" / lang / inner_page("question-editor")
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
        self.assertEqual(es["extra"]["sections"]["question-editor"], "Editor de Preguntas")
        self.assertEqual(en["extra"]["sections"]["question-editor"], "Question Editor")
        self.assertNotIn("sections_short", es["extra"])
        self.assertIn("assets/search-close.js", es["extra_javascript"])
        self.assertIn("assets/product-chooser.js", es["extra_javascript"])
        self.assertNotIn("hooks", en)
        self.assertNotIn("languages", en)  # the site's own list, not Zensical's setting
        self.assertEqual(en["plugins"], ["search"])

    def test_spanish_nav_labels(self):
        es_nav = build.configs(ROOT)["es"]["config"]["nav"]
        titles = [next(iter(i)) for i in es_nav if isinstance(i, dict)]
        self.assertIn("Inicio", titles)
        self.assertIn("Editor de Preguntas", titles)
        # The Spanish nav is the English nav less the pending pages that have no Spanish page yet.
        left_out = {p for p in siteshape.pending(ROOT) if not (ROOT / "docs" / "es" / p).is_file()}
        self.assertEqual(build.nav_files(es_nav), [f for f in build.nav_files(build.configs(ROOT)["en"]["config"]["nav"])
                                                   if f not in left_out])

    def test_there_is_one_look_and_no_switch(self):
        cfgs = build.configs(ROOT)
        for lang in ("en", "es"):
            palette = cfgs[lang]["config"]["theme"]["palette"]
            self.assertEqual(len(palette), 1, palette)  # one look: no Navy, no switch between looks
            self.assertEqual(palette[0]["scheme"], "default")
            self.assertNotIn("toggle", palette[0])
            self.assertNotIn("media", palette[0])  # the visitor's system setting does not pick a look
            self.assertFalse(cfgs[lang]["config"]["theme"].get("font", True))  # the fonts are ours, no outside request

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


def _luminance(hex_color: str) -> float:
    r, g, b = (int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a: str, b: str) -> float:
    hi, lo = sorted((_luminance(a), _luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class LookColors(unittest.TestCase):
    """docs/assets/extra.css holds the NextGEN colors, one look (a navy left column on the
    evidence-page gray), as --acme-* values; every text pair on the site comes from them and
    must be readable (4.5:1, 3:1 for the thin edge around a screenshot, a key, a button)."""

    css = (ROOT / "docs" / "assets" / "extra.css").read_text(encoding="utf-8")

    def tokens(self, scheme: str = "default") -> dict[str, str]:
        block = re.search(r'body\[data-md-color-scheme="%s"\]\s*\{(.*?)\n\}' % scheme, self.css, re.S)
        self.assertIsNotNone(block, f"no {scheme} block in extra.css")
        return dict(re.findall(r"(--acme-[a-z-]+):\s*(#[0-9a-fA-F]{6})\s*;", block.group(1)))

    def test_there_is_one_look_only(self):
        self.assertEqual(re.findall(r'body\[data-md-color-scheme="([^"]+)"\]', self.css), ["default"])
        self.assertNotRegex(self.css, r"\bslate\b")  # (not "translate")
        t = self.tokens()
        self.assertTrue({"--acme-bg", "--acme-panel", "--acme-fg", "--acme-muted", "--acme-accent",
                         "--acme-accent-bg", "--acme-edge", "--acme-nav-bg", "--acme-nav-band",
                         "--acme-nav-search-bg"} <= set(t))

    def test_no_switch_or_toggle_script_is_left(self):
        for f in (ROOT / "docs" / "assets").glob("*.js"):
            self.assertNotIn("data-md-color-scheme", f.read_text(encoding="utf-8"), f.name)
            self.assertNotIn("__palette", f.read_text(encoding="utf-8"), f.name)
        for f in (ROOT / "overrides-zensical").rglob("*.html"):
            text = f.read_text(encoding="utf-8")
            self.assertNotIn("palette", text, f.name)
            self.assertNotIn("__palette", text, f.name)

    def test_text_pairs_are_readable(self):
        t = self.tokens()
        for fg, bg in [("fg", "bg"), ("fg", "panel"), ("muted", "bg"), ("muted", "chip"), ("accent", "bg"),
                       ("accent", "panel"), ("accent", "accent-bg"), ("fg", "accent-bg"), ("fg", "chip"),
                       ("bad", "panel"), ("ok", "panel")]:
            ratio = contrast(t["--acme-" + fg], t["--acme-" + bg])
            if (fg, bg) in (("bad", "panel"), ("ok", "panel")):
                self.assertGreaterEqual(ratio, 3, f"{fg} on {bg} is {ratio:.2f}")  # icons, not text
            else:
                self.assertGreaterEqual(ratio, 4.5, f"{fg} on {bg} is {ratio:.2f}")
        for what in ("bg", "panel"):
            edge = contrast(t["--acme-edge"], t["--acme-" + what])
            self.assertGreaterEqual(edge, 3, f"the edge on {what} is {edge:.2f}")

    def test_the_left_column_is_readable_and_stands_apart(self):
        t = self.tokens()
        n = {k: t["--acme-nav-" + k] for k in ("bg", "fg", "muted", "line", "hover", "current", "current-bg", "band",
                                               "current-fg", "current-mark", "current-hover", "quiet-line")}
        for fg, bg in [("fg", "bg"), ("muted", "bg"), ("fg", "hover"), ("muted", "hover"), ("fg", "band"), ("current", "band"),
                       ("current", "bg"),
                       # the current page's light gray block: its text, the section in view, and both on its hover
                       ("current-fg", "current-bg"), ("current-mark", "current-bg"),
                       ("current-fg", "current-hover"), ("current-mark", "current-hover")]:
            ratio = contrast(n[fg], n[bg])
            self.assertGreaterEqual(ratio, 4.5, f"nav {fg} on nav {bg} is {ratio:.2f}")
        # the language menu: its outline on the column (a control's edge, 3:1)
        self.assertGreaterEqual(contrast(n["quiet-line"], n["bg"]), 3, "the language menu's outline on the column")
        # no blue fill is left in the column: the current block is a neutral gray
        r, g, b = (int(n["current-bg"][i:i + 2], 16) for i in (1, 3, 5))
        self.assertLessEqual(max(r, g, b) - min(r, g, b), 8, "the current page's block must be gray, not blue")
        # the search pill: its text on its white, its edge on the band
        self.assertGreaterEqual(contrast(t["--acme-nav-search-fg"], t["--acme-nav-search-bg"]), 4.5)
        self.assertGreaterEqual(contrast(n["line"], n["band"]), 3, "the pill and switch edges on the band")
        # the non-text marks: the current page's bar and the column against the gray page
        self.assertGreaterEqual(contrast(n["current-mark"], n["current-bg"]), 3, "the current-page bar on its block")
        self.assertGreaterEqual(contrast(n["bg"], t["--acme-bg"]), 1.3, "the column is too close to the page")
        self.assertNotEqual(n["bg"].lower(), t["--acme-panel"].lower())

    def test_the_look_is_navy_on_the_evidence_page_gray(self):
        t = self.tokens()
        self.assertEqual(t["--acme-bg"].lower(), "#f6f6f6")  # the gray of ACME's evidence pages: the whole reading side
        self.assertEqual(t["--acme-fg"].lower(), "#161616")
        self.assertEqual(t["--acme-panel"].lower(), "#ffffff")
        self.assertEqual(t["--acme-line"].lower(), "#dcdcdc")
        self.assertEqual(t["--acme-nav-bg"].lower(), "#1d2743")  # NextGEN's Light look: its navy panel
        self.assertEqual(t["--acme-nav-current"].lower(), "#e6bc45")

    def test_no_cream_is_left(self):
        block = re.search(r'body\[data-md-color-scheme="default"\]\s*\{(.*?)\n\}', self.css, re.S).group(1)
        for cream in ("f3ecd9", "fbf8ee", "d8ceb0", "e8dfc4", "efe1b0", "8a6510", "251 248 238", "232 223 196", "243 236 217"):
            self.assertNotIn(cream, block.lower(), f"cream value {cream} is still in the look")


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

    def test_the_preview_menu_lists_only_the_language_it_serves(self):
        for lang in ("en", "es"):
            cfg = yaml.safe_load(build.serve_config(self.src, lang).read_text(encoding="utf-8"))
            alternate = cfg["extra"]["alternate"]
            self.assertEqual([(a["lang"], a["link"]) for a in alternate], [(lang, "/")], lang)
        # the full build keeps every language, and is not changed by a preview config
        self.assertEqual([a["lang"] for a in build.configs(self.src)["en"]["config"]["extra"]["alternate"]], ["en", "es"])

    def test_a_preview_page_has_no_language_menu_and_the_home_page_no_redirect(self):
        for lang in ("en", "es"):
            cfg = build.serve_config(self.src, lang)
            site = self.src / build.SERVE_DIR / lang / "site"
            self.assertEqual(build.zensical("build", "--clean", "--strict", "-f", str(cfg), cwd=self.src), 0)
            for rel in ("index.html", "question-editor/index.html"):
                html = (site / rel).read_text(encoding="utf-8")
                self.assertNotIn("data-acme-lang", html, f"{lang}/{rel}: a menu to a language the preview does not serve")
                self.assertNotIn("acme-help-lang", html, f"{lang}/{rel}: a redirect to a remembered language")

    def test_the_preview_docs_come_from_the_sources_with_no_stage_copy(self):
        docs = build.serve_docs_dir(self.src, "es")
        self.assertEqual(sorted(p.name for p in (self.src / build.SERVE_DIR / "es").iterdir()), ["docs"])
        self.assertEqual((docs / "index.md").read_bytes(), (self.src / "docs" / "es" / "index.md").read_bytes())
        self.assertEqual((docs / "assets" / "extra.css").read_bytes(), (self.src / "docs" / "assets" / "extra.css").read_bytes())

    def test_sync_dir_fills_one_folder_from_several_and_leaves_unchanged_files_alone(self):
        a, b, dest = (Path(self.tmp.name) / n for n in ("a", "b", "dest"))
        (a / "sub").mkdir(parents=True)
        (b).mkdir()
        (a / "one.txt").write_text("one", encoding="utf-8")
        (a / "sub" / "two.txt").write_text("two", encoding="utf-8")
        (b / "three.txt").write_text("three", encoding="utf-8")
        (dest).mkdir()
        (dest / "stale.txt").write_text("gone", encoding="utf-8")
        build.sync_dir(dest, (a, ""), (b, "extra"))
        self.assertEqual(sorted(p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file()),
                         ["extra/three.txt", "one.txt", "sub/two.txt"])
        first = (dest / "one.txt").stat().st_mtime_ns
        build.sync_dir(dest, (a, ""), (b, "extra"))
        self.assertEqual((dest / "one.txt").stat().st_mtime_ns, first)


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
        self.assertTrue(any(p.startswith("site/" + site_file(inner_page("question-editor"))) for p in problems), problems)
        self.assertTrue(any("search.json" in p and not p.startswith("site/es/") for p in problems), problems)
        self.assertFalse(any(p.startswith("site/es/") for p in problems), problems)

    def test_a_bad_spanish_page_fails(self):
        plant(self.src, "es", "Solo para el equipo " + "de ACME. sk-" + "ant-" + "x9" * 12)
        problems = run_check(self.src)
        self.assertTrue(any(p.startswith("site/es/" + site_file(inner_page("question-editor"))) for p in problems), problems)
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


# The two contracts with the 0.x theme (zensical, zensical-ui), each as a function
# that returns problems, so a test can run it on the real build and on a broken copy.

def close_label(src: Path) -> str:
    """The aria-label that docs/assets/search-close.js selects its button by."""
    js = (src / "docs" / "assets" / "search-close.js").read_text(encoding="utf-8")
    found = set(re.findall(r"button\[aria-label='([^']+)'\]", js))
    return found.pop() if len(found) == 1 else ""


def bundle_problems(src: Path, site: Path) -> list[str]:
    """Contract 1: the theme's own script, in each language's site, still names the
    search dialog's close button by the label search-close.js selects it by.
    Zensical 0.x does not translate that label (the Spanish bundle holds the English
    one). When a release does, this fails: switch search-close.js to the new label."""
    label = close_label(src)
    if not label:
        return ["docs/assets/search-close.js: no single button[aria-label='...'] selector found"]
    problems = []
    for where in (site, site / "es"):
        bundles = sorted((where / "assets" / "javascripts").glob("bundle.*.min.js"))
        if not bundles:
            problems.append(f"{where.name}: no theme bundle (assets/javascripts/bundle.*.min.js)")
        for bundle in bundles:
            if f'"aria-label":"{label}"' not in bundle.read_text(encoding="utf-8"):
                problems.append(f"{where.name}: {bundle.name} no longer labels a button \"{label}\" "
                                f"(search-close.js would match nothing)")
    return problems


def topic_html(page: Path) -> str:
    """The inner HTML of the header's first topic (the name shown in the header)."""
    html = page.read_text(encoding="utf-8")
    m = re.search(r'<div class="md-header__topic">\s*<span class="md-ellipsis">(.*?)</span>\s*</div>', html, re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def header_problems(src: Path, site: Path) -> list[str]:
    """Contract 2: the header (the phone's bar) names the site on the home page and the
    product on its section pages, per language."""
    problems = []
    for lang, spec in build.configs(src).items():
        cfg = spec["config"]
        root = site if spec["default"] else site / lang
        home = topic_html(root / "index.html")
        if home != cfg["site_name"]:
            problems.append(f"{lang}/index.html: header says {home!r}, expected the site name {cfg['site_name']!r}")
        for section, expected in cfg["extra"]["sections"].items():  # section -> its name in this language
            pages = [root / section / "index.html"] + sorted((root / section).glob("*/*/index.html"))[:1]
            for page in pages:
                got = topic_html(page)
                if got != expected:
                    problems.append(f"{lang}/{page.relative_to(root).as_posix()}: header says {got!r}, expected {expected!r}")
    return problems


# The vendored theme files: each one's comment names the zensical-ui version it is a copy of.
VENDORED = ["partials/header.html", "partials/nav.html", "partials/nav-item.html", "main.html"]


def pin_problems(src: Path) -> list[str]:
    """Contract 2, the vendored files: the version each comment names must be the
    zensical-ui pin, so a bump fails until the files are copied again."""
    pinned = re.search(r"^zensical-ui==([0-9][^\s\\]*)", (src / "requirements.txt").read_text(encoding="utf-8"), re.M)
    if not pinned:
        return ["requirements.txt: no zensical-ui== pin"]
    problems = []
    for name in VENDORED:
        text = (src / "overrides-zensical" / name).read_text(encoding="utf-8")
        named = re.search(r"Zensical UI (\d+(?:\.\d+)*)'s " + re.escape(name), text)
        if not named:
            problems.append(f"overrides-zensical/{name}: its comment no longer names \"Zensical UI <version>'s {name}\"")
        elif named.group(1) != pinned.group(1):
            problems.append(f"zensical-ui is pinned at {pinned.group(1)} but overrides-zensical/{name} "
                            f"is a copy of {named.group(1)}: copy the new {name} in again (keeping this repo's changes, listed in its comment)")
    return problems


class ThemeContracts(unittest.TestCase):
    """What the pages rely on from the 0.x theme. Built once; the 'broken' tests
    change a scratch copy of the build or of the repo, never the real files."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="help-test-theme-")
        cls.src = copy_repo(Path(cls.tmp.name) / "src")
        cls.site = Path(cls.tmp.name) / "site"
        if build.build(cls.src, cls.site) != 0:
            raise RuntimeError("the build failed")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_bundle_labels_the_close_button_in_both_languages(self):
        self.assertEqual(bundle_problems(self.src, self.site), [])

    def test_a_bundle_without_the_label_fails(self):
        site = Path(self.tmp.name) / "no-label"
        shutil.copytree(self.site, site)
        for bundle in (site / "es" / "assets" / "javascripts").glob("bundle.*.min.js"):
            text = bundle.read_text(encoding="utf-8")
            self.assertIn('"aria-label":"Close search"', text)
            bundle.write_text(text.replace('"aria-label":"Close search"', '"aria-label":"Cerrar busqueda"'), encoding="utf-8")
        problems = bundle_problems(self.src, site)
        self.assertEqual(len(problems), 1, problems)
        self.assertTrue(problems[0].startswith("es:"), problems)

    def test_a_selector_the_bundle_does_not_have_fails(self):
        with tempfile.TemporaryDirectory(prefix="help-test-selector-") as tmp:
            src = copy_repo(Path(tmp) / "src")
            js = src / "docs" / "assets" / "search-close.js"
            js.write_text(js.read_text(encoding="utf-8").replace("Close search", "Close the search"), encoding="utf-8")
            self.assertEqual(len(bundle_problems(src, self.site)), 2)

    def test_the_header_names_the_site_and_the_app_in_both_languages(self):
        self.assertEqual(header_problems(self.src, self.site), [])

    def test_a_header_that_lost_the_section_name_fails(self):
        with tempfile.TemporaryDirectory(prefix="help-test-header-") as tmp:
            src = copy_repo(Path(tmp) / "src")
            partial = src / "overrides-zensical" / "partials" / "header.html"
            text = partial.read_text(encoding="utf-8")
            # What a re-copy of the stock partial does: the site name everywhere.
            broken = re.sub(r"\{% set header_name = .*? %\}", "{% set header_name = config.site_name %}", text, count=1)
            self.assertNotEqual(broken, text)
            partial.write_text(broken, encoding="utf-8")
            self.assertEqual(build.build(src, Path(tmp) / "site"), 0)
            problems = header_problems(src, Path(tmp) / "site")
        self.assertTrue(any(p.startswith("en/question-editor/") for p in problems), problems)
        self.assertTrue(any(p.startswith("es/swordful/") for p in problems), problems)

    def test_the_vendored_files_are_copies_of_the_pinned_version(self):
        self.assertEqual(pin_problems(self.src), [])

    def test_a_bumped_pin_fails_until_the_files_are_copied_again(self):
        with tempfile.TemporaryDirectory(prefix="help-test-pin-") as tmp:
            src = copy_repo(Path(tmp) / "src")
            req = src / "requirements.txt"
            text = req.read_text(encoding="utf-8")
            bumped = re.sub(r"^zensical-ui==\S+", "zensical-ui==0.0.99", text, flags=re.M)
            self.assertNotEqual(bumped, text)
            req.write_text(bumped, encoding="utf-8")
            problems = pin_problems(src)
        self.assertEqual(len(problems), len(VENDORED), problems)  # every copied file fails, each by name
        self.assertTrue(all("0.0.99" in p for p in problems), problems)
        for name in VENDORED:
            self.assertTrue(any(name in p for p in problems), (name, problems))


BOX = 'admonition screenshot'


def pages_with_boxes(site: Path) -> list[str]:
    return sorted(p.relative_to(site).as_posix() for p in site.rglob("*.html")
                  if BOX in p.read_text(encoding="utf-8"))


def placeholder_lines(src: Path, lang: str) -> int:
    return sum(len(re.findall(r'^!!! screenshot "', p.read_text(encoding="utf-8"), re.M))
               for p in (src / "docs" / lang).rglob("*.md"))


class WithoutPlaceholders(unittest.TestCase):
    def test_a_placeholder_block_goes_and_the_text_around_it_stays(self):
        text = ('# Title\n\nBefore.\n\n!!! screenshot "a-b"\n    One line.\n\n'
                '    Second paragraph of the box.\n\nAfter.\n')
        self.assertEqual(build.without_placeholders(text), "# Title\n\nBefore.\n\nAfter.\n")

    def test_other_admonitions_stay(self):
        text = '!!! note ""\n    A notice.\n\n!!! screenshot "x"\n    Box.\n\n!!! tip\n    Tip.\n'
        self.assertEqual(build.without_placeholders(text), '!!! note ""\n    A notice.\n\n!!! tip\n    Tip.\n')

    def test_a_page_without_placeholders_is_unchanged(self):
        text = "# Title\n\nText with !!! screenshot inside a line.\n"
        self.assertEqual(build.without_placeholders(text), text)

    def test_windows_line_ends(self):
        text = '# T\r\n\r\n!!! screenshot "a"\r\n    Box.\r\n\r\nAfter.\r\n'
        self.assertEqual(build.without_placeholders(text), "# T\r\n\r\nAfter.\r\n")


class ScreenshotSwitch(unittest.TestCase):
    """The public build hides the unfilled screenshot boxes while mkdocs.yml
    says extra.hide_empty_screenshots: true; the sources keep them."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="help-test-shots-")
        self.src = copy_repo(Path(self.tmp.name) / "src")
        self.out = Path(self.tmp.name) / "site"
        # Every picture is placed now, so put one box on an English page and one on a Spanish page of the copy.
        page = self.src / "docs" / "en" / "question-editor" / "index.md"
        page.write_text(page.read_text(encoding="utf-8")
                        + '\n!!! screenshot "test-box"\n    The editor on a chapter.\n', encoding="utf-8")
        page_es = self.src / "docs" / "es" / "question-editor" / "index.md"
        page_es.write_text(page_es.read_text(encoding="utf-8")
                           + '\n!!! screenshot "test-box"\n    El editor en un capitulo.\n', encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_the_switch_is_on_by_default(self):
        cfg = build.siteshape.load_mkdocs(ROOT)
        self.assertIs(cfg["extra"]["hide_empty_screenshots"], True)

    def test_the_default_build_shows_no_box_in_either_language(self):
        self.assertGreater(placeholder_lines(self.src, "en"), 0)
        self.assertEqual(build.build(self.src, self.out), 0)
        self.assertEqual(pages_with_boxes(self.out), [])
        # nor does the search index carry a box's text
        search = (self.out / "search.json").read_text(encoding="utf-8")
        self.assertNotIn("The editor on a chapter", search)

    def test_the_sources_and_the_staging_folder_are_left_clean(self):
        before = placeholder_lines(self.src, "es")
        self.assertEqual(build.build(self.src, self.out), 0)
        self.assertEqual(placeholder_lines(self.src, "es"), before)
        self.assertFalse((self.src / build.STAGE_DIR).exists())

    def test_the_checks_still_see_the_placeholders(self):
        import shots
        self.assertEqual(build.build(self.src, self.out), 0)
        text = (self.src / "docs" / "en" / "question-editor" / "index.md").read_text(encoding="utf-8")
        self.assertTrue(shots.shots(text, "en"))

    def test_show_screenshots_brings_the_boxes_back(self):
        self.assertEqual(build.build(self.src, self.out, show_screenshots=True), 0)
        boxes = pages_with_boxes(self.out)
        self.assertTrue(any(not p.startswith("es/") for p in boxes), boxes)
        self.assertTrue(any(p.startswith("es/") for p in boxes), boxes)

    def test_a_build_with_the_switch_removed_shows_the_boxes_again(self):
        yml = self.src / "mkdocs.yml"
        text = yml.read_text(encoding="utf-8")
        off = text.replace("extra:\n  hide_empty_screenshots: true\n", "")
        self.assertNotEqual(off, text)
        yml.write_text(off, encoding="utf-8")
        self.assertEqual(build.build(self.src, self.out), 0)
        boxes = pages_with_boxes(self.out)
        self.assertTrue(any(not p.startswith("es/") for p in boxes), boxes)
        self.assertTrue(any(p.startswith("es/") for p in boxes), boxes)

    def test_the_command_line_flag(self):
        import subprocess
        run = subprocess.run([sys.executable, str(self.src / "tools" / "build.py"), "--src", str(self.src),
                              "--out", str(self.out), "--show-screenshots"], capture_output=True)
        self.assertEqual(run.returncode, 0, run.stdout[-400:])
        self.assertTrue(pages_with_boxes(self.out))


class SpanishNotice(unittest.TestCase):
    def test_the_spanish_overview_says_the_english_pages_are_newer(self):
        page = (ROOT / "docs" / "es" / "question-editor" / "index.md").read_text(encoding="utf-8")
        head = page.split("\n## ", 1)[0]
        self.assertIn("Las páginas en inglés están más actualizadas", head)
        self.assertIn("(../../question-editor/)", head)

    def test_the_notice_is_on_the_built_page_and_links_to_the_english_overview(self):
        site = real_site()
        html = (site / "es" / "question-editor" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Las páginas en inglés están más actualizadas", html)
        self.assertIn('href="../../question-editor/"', html)
        self.assertTrue((site / "question-editor" / "index.html").is_file())


class EnlargedPictures(unittest.TestCase):
    """A click on a screenshot opens it enlarged (docs/assets/zoom.js, the .acme-zoom
    rules in extra.css). The script finds the pictures by `.md-content img`, so the
    build must load it on every page, in both languages, and put the pictures there."""

    js = (ROOT / "docs" / "assets" / "zoom.js").read_text(encoding="utf-8")
    css = (ROOT / "docs" / "assets" / "extra.css").read_text(encoding="utf-8")

    def test_every_language_loads_the_script(self):
        for lang, spec in build.configs(ROOT).items():
            self.assertIn("assets/zoom.js", spec["config"]["extra_javascript"], lang)

    def test_the_built_pages_load_it_and_hold_their_pictures_in_the_content(self):
        site = real_site()
        for rel, root in (("index.html", "./"), ("es/index.html", "./")):
            html = (site / rel).read_text(encoding="utf-8")
            self.assertIn(f'src="{root}assets/zoom.js"', html, rel)
        self.assertTrue((site / "assets" / "zoom.js").is_file())
        self.assertTrue((site / "es" / "assets" / "zoom.js").is_file())
        pages = [p for p in (site / "question-editor").rglob("index.html") if "<img" in p.read_text(encoding="utf-8")]
        self.assertTrue(pages, "no English page has a picture")
        for page in pages:
            html = page.read_text(encoding="utf-8")
            content = html.split('class="md-content"', 1)[1]  # the script's own selector
            before = html.split('class="md-content"', 1)[0]
            self.assertIn("<img", content, page)
            self.assertNotRegex(before, r'<img[^>]+assets/en/', page)  # none outside the content

    def test_the_script_covers_the_ways_to_open_and_close_in_both_languages(self):
        for need in ("showModal", "aria-label", "Click to enlarge", "Tap to enlarge", "Close",
                     "Haga clic para ampliar", "Toque para ampliar", "Cerrar"):
            self.assertIn(need, self.js)
        self.assertIn('type = "button"', self.js)  # a button, so Enter and Space open it

    def test_the_enlarged_view_scrolls_and_pinch_zooms(self):
        self.assertRegex(self.css, r"\.acme-zoom-scroll\s*\{[^}]*overflow:\s*auto")
        self.assertRegex(self.css, r"\.acme-zoom-scroll\s*\{[^}]*touch-action:\s*pan-x pan-y pinch-zoom")
        self.assertRegex(self.css, r"img\.acme-zoom-img\s*\{[^}]*max-width:\s*none")  # full size, not fitted

    def test_the_new_rules_use_only_the_look_colors(self):
        rules_css = self.css.split("/* Click a screenshot to enlarge it", 1)[1]
        rules_css = re.sub(r"url\('data:[^']*'\)", "", rules_css)  # the icon's drawing
        self.assertNotRegex(rules_css, r"#[0-9a-fA-F]{3,8}")
        self.assertNotRegex(rules_css, r"rgba?\(")
        self.assertIn("var(--acme-muted)", rules_css)


FONT_FILES = {"lato-normal.woff2": ("Lato", "400", "normal"),
              "lato-bold.woff2": ("Lato", "700", "normal"),
              "lato-normal-italic.woff2": ("Lato", "400", "italic"),
              "Roboto-Slab-Bold.woff2": ("Roboto Slab", "700", "normal")}


def rule_body(css: str, selector: str, media: str | None = None) -> str:
    """The declarations of the first rule whose selector list ends with `selector`
    (inside the @media block that starts with `media`, when given)."""
    if media:
        start = css.index(media)
        depth, end = 0, start
        for end in range(css.index("{", start), len(css)):
            depth += {"{": 1, "}": -1}.get(css[end], 0)
            if depth == 0:
                break
        css = css[start:end]
    m = re.search(r"(?:^|\})\s*(?:[^{}]*,\s*)?" + re.escape(selector) + r"\s*(?:,[^{}]*)?\{([^}]*)\}", css, re.M)
    return m.group(1) if m else ""


class ReadTheDocsLayout(unittest.TestCase):
    """The Read the Docs layout in ACME's colors, one look (Kevin, 11-14): Lato and Roboto Slab,
    a 300px navy left column with a band (name, search pill, language), the text at most 800px on
    the gray, no header bar on a desktop and no right-hand column. The look itself is judged by
    Test in a browser; these tests hold the files, the markup and the numbers the CSS states."""

    css = (ROOT / "docs" / "assets" / "extra.css").read_text(encoding="utf-8")

    @classmethod
    def setUpClass(cls):
        cls.site = real_site()

    def page(self, lang: str, rel: str | None = None) -> str:
        rel = rel or site_file(inner_page("question-editor"))
        root = self.site / "es" if lang == "es" else self.site
        return (root / rel).read_text(encoding="utf-8")

    # fonts

    def test_the_fonts_are_in_the_repo_with_their_licenses(self):
        fonts = ROOT / "docs" / "assets" / "fonts"
        for name in FONT_FILES:
            data = (fonts / name).read_bytes()
            self.assertEqual(data[:4], b"wOF2", name)  # a real woff2 file
            self.assertGreater(len(data), 10_000, name)
        self.assertIn("Open Font License", (fonts / "LICENSE-lato-OFL.txt").read_text(encoding="utf-8"))
        self.assertIn("Apache License", (fonts / "LICENSE-roboto-slab-apache-2.0.txt").read_text(encoding="utf-8"))
        attribution = (ROOT / "ATTRIBUTION.md").read_text(encoding="utf-8")
        for word in ("Lato", "Roboto Slab", "docs/assets/fonts"):
            self.assertIn(word, attribution)

    def test_each_font_is_declared_from_a_file_on_this_site(self):
        faces = re.findall(r"@font-face\s*\{([^}]*)\}", self.css)
        self.assertEqual(len(faces), len(FONT_FILES), faces)
        declared = {}
        for body in faces:
            src = re.search(r'url\("([^"]+)"\)', body).group(1)
            self.assertTrue(src.startswith("fonts/"), src)  # relative to the stylesheet: this site, no other server
            family = re.search(r'font-family:\s*"([^"]+)"', body).group(1)
            weight = re.search(r"font-weight:\s*(\d+)", body).group(1)
            style = re.search(r"font-style:\s*(\w+)", body).group(1)
            declared[src.split("/")[-1]] = (family, weight, style)
        self.assertEqual(declared, FONT_FILES)

    def test_every_language_ships_the_fonts_and_asks_no_other_server(self):
        for root in (self.site, self.site / "es"):
            for name in list(FONT_FILES) + ["LICENSE-lato-OFL.txt", "LICENSE-roboto-slab-apache-2.0.txt"]:
                self.assertTrue((root / "assets" / "fonts" / name).is_file(), (root.name, name))
        for lang in ("en", "es"):
            html = self.page(lang)
            self.assertNotRegex(html, r"fonts\.(googleapis|gstatic)")
            self.assertNotRegex(html, r'(?:src|href)="https?://')  # no outside script, style or font
        self.assertNotIn("@import", self.css)
        self.assertNotRegex(re.sub(r"url\('data:[^']*'\)", "", self.css), r"https?://")
        for cfg in build.configs(ROOT).values():
            self.assertFalse(cfg["config"]["theme"].get("font", True))  # theme.font stays false

    def test_the_text_and_headings_use_the_read_the_docs_sizes(self):
        self.assertRegex(rule_body(self.css, ".md-typeset"), r"font-size:\s*16px[^}]*line-height:\s*24px")
        self.assertIn('--md-text-font-family: "Lato"', self.css)
        heads = rule_body(self.css, "body[data-md-color-scheme] .md-typeset :is(h1, h2, h3, h4, h5, h6)")
        self.assertIn('"Roboto Slab"', heads)
        self.assertRegex(heads, r"font-weight:\s*700")
        for tag, size in (("h1", "28px"), ("h2", "24px"), ("h3", "20px"), ("h4", "18.4px")):
            self.assertRegex(rule_body(self.css, f"body[data-md-color-scheme] .md-typeset {tag}"),
                             r"font-size:\s*" + re.escape(size), tag)

    # the page

    def test_the_numbers_of_the_layout(self):
        self.assertRegex(rule_body(self.css, ".md-content__inner"), r"max-width:\s*800px")
        desktop = "@media screen and (min-width: 60em)"
        self.assertRegex(rule_body(self.css, "body[dir] .md-sidebar--primary", desktop), r"width:\s*300px")
        self.assertRegex(rule_body(self.css, ".md-container", desktop), r"margin-left:\s*300px")
        bar = re.search(r"@media screen and \(min-width: 60em\)\s*\{\s*\.md-header,\s*\.md-overlay\s*\{([^}]*)\}", self.css)
        self.assertIsNotNone(bar, "no desktop rule for the header")
        self.assertRegex(bar.group(1), r"display:\s*none")  # no header bar from 960px up
        self.assertRegex(rule_body(self.css, ".md-header__inner"), r"height:\s*50px")  # the bar below 960px
        self.assertRegex(rule_body(self.css, "body[dir] .md-sidebar--primary .md-sidebar__scrollwrap"), r"height:\s*100%\s*!important")
        self.assertRegex(rule_body(self.css, "body[dir] .md-sidebar--primary"), r"background-color:\s*var\(--acme-nav-bg\)")

    def test_the_reading_side_is_the_gray_with_no_white_box(self):
        self.assertIn("--md-default-bg-color: var(--acme-bg)", self.css)
        self.assertNotRegex(rule_body(self.css, ".md-content__inner"), r"background")
        self.assertNotRegex(rule_body(self.css, ".md-main__inner"), r"background")

    def test_no_right_hand_column_and_no_look_switch_in_the_built_pages(self):
        for lang in ("en", "es"):
            for rel in ("index.html", site_file(inner_page("question-editor")), "swordful/index.html"):
                html = self.page(lang, rel)
                where = f"{lang}/{rel}"
                self.assertNotIn("md-sidebar--secondary", html, where)
                self.assertNotIn('data-md-component="palette"', html, where)
                self.assertNotIn("md-header__option", html, where)
                self.assertNotRegex(html, r"Switch to|Cambiar a (claro|azul)", where)
                self.assertNotIn("data-md-color-scheme=\"slate\"", html, where)
                self.assertIn('data-md-color-scheme="default"', html, where)

    def test_the_left_column_holds_the_chooser_and_the_search_and_the_band_has_no_language_switch(self):
        for lang, hello in (("en", "Question Editor"), ("es", "Editor de Preguntas")):
            html = self.page(lang)
            side = html.split('md-sidebar--primary', 1)[1].split("</nav>", 1)[0]
            self.assertNotIn("acme-band__lang", side)  # the English | Español switch is gone from the band
            band = side.split('class="md-nav__list"', 1)[0]
            self.assertIn("acme-chooser", band)
            self.assertIn(hello, band)
            self.assertNotIn("acme-band__title", band)  # no help name with a home mark any more
            self.assertLess(band.index("acme-chooser"), band.index('class="md-search"'))  # the chooser above the search
            self.assertIn('class="md-search"', band)  # the pill, the theme's own search element
            self.assertIn('class="md-search__button"', band)
            self.assertLess(side.index("acme-band"), side.index('class="md-nav__list"'))  # the band before the tree

    def test_the_search_is_only_in_the_column_and_the_phone_bar_opens_it(self):
        for lang in ("en", "es"):
            html = self.page(lang)
            header = html.split("<header", 1)[1].split("</header>", 1)[0]
            self.assertNotIn("md-search", header)  # one search element, in the column
            self.assertEqual(html.count('data-md-component="search"'), 1)
            self.assertIn('for="__search"', header)  # the Search button of the phone bar
            self.assertIn('for="__drawer"', header)  # its Menu button
            self.assertEqual(len(re.findall(r'<label class="md-header__button md-icon"', header)), 2)

    def test_the_tree_shows_the_current_page_and_its_sections(self):
        for lang in ("en", "es"):
            html = self.page(lang)
            self.assertEqual(html.count("acme-current"), 1, lang)  # the one fill, on the page you are on
            current = re.search(r'acme-current">(.*?)</nav>', html, re.S).group(1)
            self.assertIn("md-nav__link--active", current)
            self.assertIn('data-md-component="toc"', current)  # its sections, from its headings
            toggles = re.findall(r'<input class="md-nav__toggle[^>]*>', html)
            self.assertGreater(len(toggles), 3)
            self.assertTrue(all(" checked" in t for t in toggles), toggles)  # every group is open

    def test_previous_and_next_buttons_in_both_languages(self):
        for lang, words in (("en", ("Previous", "Next")), ("es", ("Anterior", "Siguiente"))):
            html = self.page(lang)
            pn = re.search(r'<nav class="acme-pn".*?</nav>', html, re.S).group(0)
            self.assertIn('rel="prev"', pn)
            self.assertIn('rel="next"', pn)
            for word in words:
                self.assertIn(f"<small>{word}</small>", pn)
            self.assertLess(html.index("md-content__inner"), html.index('class="acme-pn"'))  # inside the reading column

    def test_previous_and_next_stay_inside_the_product(self):
        for lang in ("en", "es"):
            root = self.site / "es" if lang == "es" else self.site
            self.assertNotIn('class="acme-pn"', self.page(lang, "index.html"), lang)  # the home page has neither
            for sec in ("question-editor", "swordful"):
                for p in sorted((root / sec).rglob("*.html")):
                    html = p.read_text(encoding="utf-8")
                    for rel in re.findall(r'<a href="([^"]+)" class="acme-pn__link', html):
                        target = resolve(p.relative_to(root).as_posix(), rel)
                        self.assertTrue(target == sec or target.startswith(sec + "/"), (lang, p.name, rel))
                pn = lambda h: (re.search(r'<nav class="acme-pn".*?</nav>', h, re.S) or [""])[0]
                first = pn(self.page(lang, f"{sec}/index.html"))
                self.assertNotIn('rel="prev"', first, (lang, sec))  # a product's first page: no Previous
                self.assertIn('rel="next"', first, (lang, sec))
                pages = [pn(p.read_text(encoding="utf-8")) for p in (root / sec).rglob("*.html")]
                self.assertEqual(sum('rel="next"' not in h for h in pages), 1, (lang, sec))  # one last page
                self.assertEqual(sum('rel="prev"' not in h for h in pages), 1, (lang, sec))
        for sec in ("question-editor", "swordful"):
            last = re.search(r'<nav class="acme-pn".*?</nav>', self.page("en", site_file(last_page(sec))), re.S).group(0)
            self.assertNotIn('rel="next"', last, sec)  # a product's last page: no Next
            self.assertIn('rel="prev"', last, sec)

    def test_the_picture_enlarge_files_are_still_loaded(self):
        for lang in ("en", "es"):
            self.assertIn("assets/zoom.js", self.page(lang))
        self.assertIn("/* Click a screenshot to enlarge it", self.css)

    def test_the_stylesheet_has_no_second_look(self):
        self.assertNotRegex(self.css, r"\bslate\b")
        self.assertNotRegex(self.css, r"prefers-color-scheme")



def page_links(html: str) -> list[str]:
    """The hrefs of the tree (the left column's list), not the band above it."""
    side = html.split("md-sidebar--primary", 1)[1].split('class="md-content', 1)[0]
    side = side.split('class="md-nav__list" data-md-scrollfix', 1)
    return re.findall(r'<a href="([^"]+)"', side[1]) if len(side) > 1 else []


def resolve(page_rel: str, href: str) -> str:
    """The built path (from the language's site root, no #fragment, no trailing slash) a
    relative href on a page points at; "" is the site root."""
    here = posixpath.dirname(page_rel)  # the page is <dir>/index.html
    path = posixpath.normpath(posixpath.join(here, href.split("#", 1)[0]))
    return "" if path == "." else path


class ProductChooser(unittest.TestCase):
    """The product chooser at the top of the left column (Kevin, 11-14): a native select
    listing the products that have help, in tools/apps.json's order, showing the page's own
    product; the tree below lists only that product's pages. The look is judged by Test in a
    browser; these tests hold the list, the markup, the tree and the stylesheet."""

    css = (ROOT / "docs" / "assets" / "extra.css").read_text(encoding="utf-8")
    NAMES = {"en": {"question-editor": "Question Editor", "swordful": "Swordful", "matchmaker-nextgen": "MatchMaker NextGEN", "matchmaker-director": "MatchMaker Director"},
             "es": {"question-editor": "Editor de Preguntas", "swordful": "Swordful"}}

    @classmethod
    def setUpClass(cls):
        cls.site = real_site()

    @staticmethod
    def options(html: str) -> list[tuple[str, str, bool, bool]]:
        """(value, text, selected, disabled) of the chooser's options."""
        select = re.search(r'<select id="acme-product"[^>]*data-acme-chooser>(.*?)</select>', html, re.S).group(1)
        return [(m.group(1), m.group(3).strip(), " selected" in m.group(2), " disabled" in m.group(2))
                for m in re.finditer(r'<option value="([^"]*)"([^>]*)>(.*?)</option>', select, re.S)]

    def pages(self, lang: str, root: Path | None = None) -> list[tuple[str, str]]:
        """(path from the language's root, html) of every page of a language, but the 404."""
        base = (root or self.site) / ("es" if lang == "es" else "")
        out = []
        for p in sorted(base.rglob("index.html")):
            rel = p.relative_to(base).as_posix()
            if rel.startswith(("assets/", "es/")):
                continue
            out.append((rel, p.read_text(encoding="utf-8")))
        return out

    def test_the_list_is_the_apps_with_a_first_page_in_apps_json_order(self):
        cfgs = build.configs(ROOT)
        self.assertEqual([p["name"] for p in cfgs["en"]["config"]["extra"]["products"]], ["Question Editor", "Swordful", "MatchMaker NextGEN", "MatchMaker Director"])
        # MatchMaker NextGEN and Director have no Spanish start page yet (tools/spanish-pending.txt), so Spanish does not list it
        self.assertEqual([p["name"] for p in cfgs["es"]["config"]["extra"]["products"]], ["Editor de Preguntas", "Swordful"])
        self.assertEqual([p["section"] for p in cfgs["en"]["config"]["extra"]["products"]], list(siteshape.apps(ROOT)))
        self.assertEqual([p["section"] for p in cfgs["es"]["config"]["extra"]["products"]], ["question-editor", "swordful"])

    def test_a_product_with_no_first_page_is_not_listed_and_a_new_one_is_one_entry_and_a_folder(self):
        with tempfile.TemporaryDirectory(prefix="help-test-newproduct-") as tmp:
            src = copy_repo(Path(tmp) / "src")
            apps_file = src / "tools" / "apps.json"
            data = json.loads(apps_file.read_text(encoding="utf-8"))
            data["nextgen"] = {"name": {"en": "NextGEN", "es": "NextGEN"}, "repo": None}
            apps_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
            for lang in ("en", "es"):  # not listed while its folder is empty
                names = [p["name"] for p in build.configs(src)[lang]["config"]["extra"]["products"]]
                self.assertNotIn("NextGEN", names)
            for lang in ("en", "es"):
                (src / "docs" / lang / "nextgen").mkdir()
                (src / "docs" / lang / "nextgen" / "index.md").write_text("# NextGEN\n\nHelp for NextGEN.\n", encoding="utf-8")
            mk = src / "mkdocs.yml"
            text = mk.read_text(encoding="utf-8")
            self.assertIn("  - Swordful:\n", text)
            mk.write_text(text + "  - NextGEN:\n    - nextgen/index.md\n", encoding="utf-8")  # the nav ends with the last product
            self.assertEqual(build.build(src, Path(tmp) / "site"), 0)
            for lang, first in (("en", "Question Editor"), ("es", "Editor de Preguntas")):
                root = Path(tmp) / "site" / ("es" if lang == "es" else "")
                got = self.options((root / "nextgen" / "index.html").read_text(encoding="utf-8"))
                self.assertEqual([o[1] for o in got if not o[3]], [first, "Swordful", *(["MatchMaker NextGEN", "MatchMaker Director"] if lang == "en" else []), "NextGEN"], lang)  # apps.json order
                self.assertEqual([o[1] for o in got if o[2]], ["NextGEN"], lang)
                other = (root / "swordful" / "index.html").read_text(encoding="utf-8")
                self.assertNotIn("nextgen", " ".join(page_links(other)), lang)  # its pages are only in its own tree
                links = [resolve("nextgen/index.html", h) for h in page_links((root / "nextgen" / "index.html").read_text(encoding="utf-8"))]
                self.assertEqual(links, ["nextgen"], lang)

    def test_every_page_has_the_chooser_above_the_search_showing_its_own_product(self):
        for lang, names in self.NAMES.items():
            for rel, html in self.pages(lang):
                where = f"{lang}/{rel}"
                side = html.split("md-sidebar--primary", 1)[1]
                self.assertLess(side.index("acme-chooser"), side.index('class="md-search"'), where)  # above the search
                self.assertNotIn("acme-band__lang", side, where)
                self.assertNotIn("acme-band__title", html, where)  # the help's name with the home mark is gone
                label = "Producto" if lang == "es" else "Product"
                self.assertIn(f'<label class="md-visually-hidden" for="acme-product">{label}</label>', html, where)
                opts = self.options(html)
                real = [o for o in opts if not o[3]]
                self.assertEqual([o[1] for o in real], list(names.values()), where)
                for value, text, _, _ in real:  # each choice opens its product's first page
                    section = next(k for k, v in names.items() if v == text)
                    self.assertEqual(resolve(rel, value), section, f"{where}: {text}")
                section = rel.split("/")[0] if "/" in rel else ""
                if section in names:
                    self.assertEqual([o[1] for o in opts if o[2]], [names[section]], where)
                    self.assertFalse([o for o in opts if o[3]], where)
                else:  # the home page: the placeholder is the chosen option
                    placeholder = [o for o in opts if o[3]]
                    self.assertEqual(len(placeholder), 1, where)
                    self.assertEqual([o for o in opts if o[2]], placeholder, where)

    def test_the_tree_lists_only_the_current_products_pages(self):
        for lang in ("en", "es"):
            for rel, html in self.pages(lang):
                where = f"{lang}/{rel}"
                links = [resolve(rel, h) for h in page_links(html)]
                section = rel.split("/")[0] if "/" in rel else ""
                if not section:
                    self.assertEqual(links, [], where)  # the home page is a chooser page: no tree
                    continue
                self.assertIn(section, links, where)  # the product's first page is in it
                self.assertTrue(all(l == section or l.startswith(section + "/") for l in links), (where, links))

    def test_the_question_editor_tree_keeps_its_groups_and_swordful_has_no_editor_pages(self):
        html = (self.site / site_file(inner_page("question-editor"))).read_text(encoding="utf-8")
        for group in ("Getting started", "For editors", "For project managers"):
            self.assertIn(group, html)
        self.assertNotIn("swordful", " ".join(page_links(html)))
        self.assertEqual(html.count("acme-current"), 1)  # the one fill, as before
        sw = (self.site / site_file(inner_page("swordful"))).read_text(encoding="utf-8")
        self.assertNotIn("question-editor", " ".join(page_links(sw)))
        self.assertNotIn("For editors", sw)

    def menu(self, html: str) -> tuple[str, list[tuple[str, str, str, bool]]]:
        """The language menu of a built page: its markup, and its options as (value, lang, name, selected)."""
        self.assertEqual(html.count("data-acme-lang"), 1)  # one language menu on the page
        markup = html.split('class="acme-lang"', 1)[1].split("</nav>", 1)[0]
        opts = re.findall(r'<option value="([^"]*)" lang="([^"]+)" data-lang="[^"]+"( selected)?>([^<]*)</option>', markup)
        return markup, [(v, lang, name, bool(sel)) for v, lang, sel, name in opts]

    def test_every_page_has_one_language_menu_at_the_columns_bottom_with_an_option_per_language(self):
        for lang, label in (("en", "Language"), ("es", "Idioma")):
            for rel, html in self.pages(lang):
                where = f"{lang}/{rel}"
                side = html.split("md-sidebar--primary", 1)[1]
                self.assertLess(side.index('class="md-nav__list"'), side.index('class="acme-lang"'), where)  # after the tree
                markup, opts = self.menu(html)
                self.assertIn(f'<label class="md-visually-hidden" for="acme-lang">{label}</label>', markup, where)
                self.assertEqual([(o[1], o[2]) for o in opts], [("en", "English"), ("es", "Español")], where)  # each in its own name
                self.assertEqual([o[1] for o in opts if o[3]], [lang], where)  # the page's own language is selected

    def test_a_language_option_opens_the_same_page_when_it_is_built_else_the_products_start_page(self):
        built = {"en": {p.relative_to(self.site).as_posix() for p in self.site.rglob("index.html")
                        if not p.relative_to(self.site).as_posix().startswith(("es/", "assets/"))},
                 "es": {p.relative_to(self.site / "es").as_posix() for p in (self.site / "es").rglob("index.html")
                        if "assets" not in p.relative_to(self.site / "es").parts}}
        for lang in ("en", "es"):
            for rel, html in self.pages(lang):
                where = f"{lang}/{rel}"
                section = rel.split("/")[0] if "/" in rel else ""
                for value, code, _, _ in self.menu(html)[1]:
                    path = value[len("/es"):] if code == "es" else value  # the address inside that language's site
                    target = path.lstrip("/") + "index.html"
                    self.assertIn(target, built[code], f"{where}: the {code} option opens a page that is not built")
                    if code == lang:
                        self.assertEqual(target, rel, where)  # your own language: this page
                    elif rel in built[code]:
                        self.assertEqual(target, rel, f"{where}: the page exists in {code}, the option must open it")
                    else:  # not built there yet: the product's start page in that language, or the home page
                        start = section + "/index.html" if section else "index.html"
                        self.assertEqual(target, start if start in built[code] else "index.html", where)

    def test_a_page_with_no_spanish_twin_opens_the_spanish_start_page_of_its_product(self):
        cfgs = build.configs(ROOT)
        spanish = set(build.nav_files(cfgs["es"]["config"]["nav"]))
        missing = [p for p in build.nav_files(cfgs["en"]["config"]["nav"]) if p not in spanish and "/" in p]
        if not missing:
            self.skipTest("every English page has a Spanish page")
        for p in missing[:3]:
            page = self.site / site_file(p)
            es = next(o for o in self.menu(page.read_text(encoding="utf-8"))[1] if o[1] == "es")
            # a product with no Spanish start page yet (a new product) opens the Spanish home page
            start = "/es/" + p.split("/")[0] + "/" if p.split("/")[0] + "/index.md" in spanish else "/es/"
            self.assertEqual(es[0], start, p)

    def test_the_language_menu_is_a_select_not_a_row_of_links(self):
        html = (self.site / site_file(inner_page("question-editor"))).read_text(encoding="utf-8")
        self.assertNotIn("<a ", self.menu(html)[0].split("</nav>", 1)[0])  # the menu holds no links
        self.assertEqual(html.count("<select"), 2)  # the product chooser and the language menu

    def test_the_language_script_remembers_the_choice_and_every_storage_call_is_guarded(self):
        js = (ROOT / "docs" / "assets" / "language.js").read_text(encoding="utf-8")
        self.assertIn('"acme-help-lang"', js)
        self.assertIn("data-acme-lang", js)
        self.assertIn('"change"', js)
        self.assertIn("window.location.assign(option.value)", js)
        self.assertEqual(js.count("localStorage"), 2)  # the comment and the one call
        self.assertRegex(js, r"try \{\s*if \(code\) window\.localStorage\.setItem\(KEY, code\);\s*\} catch")
        for banned in ("document.cookie", "fetch(", "XMLHttpRequest", "sendBeacon"):
            self.assertNotIn(banned, js)  # the choice stays in the browser
        for base in (self.site, self.site / "es"):
            self.assertIn("assets/language.js", (base / "question-editor" / "index.html").read_text(encoding="utf-8"))
            self.assertTrue((base / "assets" / "language.js").is_file())

    def test_only_the_english_home_page_follows_the_remembered_language(self):
        home = (self.site / "index.html").read_text(encoding="utf-8")
        self.assertIn('try { want = localStorage.getItem("acme-help-lang") || ""; } catch (e) {}', home)
        self.assertIn('var homes = { "en": "/","es": "/es/" };', home)
        self.assertIn("navigator.languages", home)
        self.assertIn("location.replace(homes[want])", home)
        self.assertLess(home.index("acme-help-lang"), home.index("</head>"))  # in the head: no English flash
        for rel in ("es/index.html", "question-editor/index.html", "es/question-editor/index.html", "swordful/index.html"):
            self.assertNotIn("acme-help-lang", (self.site / rel).read_text(encoding="utf-8"), rel)  # a link that names a language wins

    def test_group_names_are_capitals_under_a_line_and_their_topics_are_indented_12px_more(self):
        name = rule_body(self.css, ".md-sidebar--primary .md-nav__item--nested .md-nav__item--nested > .md-nav__link")
        for want in (r"font-size:\s*14px", r"letter-spacing:\s*0\.06em", r"text-transform:\s*uppercase", r"font-weight:\s*700",
                     r"border-top:\s*1px solid var\(--acme-nav-line\)", r"color:\s*var\(--acme-nav-fg\)", r"padding:\s*12px 23px 6px"):
            self.assertRegex(name, want)
        topic = rule_body(self.css, ".md-sidebar--primary .md-nav__item--nested .md-nav__item--nested > .md-nav > .md-nav__list > .md-nav__item > .md-nav__link")
        self.assertRegex(topic, r"padding-left:\s*35px")  # 23px + 12px
        self.assertRegex(rule_body(self.css, ".md-sidebar--primary .md-nav__item--nested .md-nav__item--nested .md-nav--secondary .md-nav__link"), r"padding-left:\s*47px")
        self.assertRegex(rule_body(self.css, ".md-sidebar--primary .md-nav__item--nested .md-nav__item--nested .md-nav--secondary .md-nav .md-nav__link"), r"padding-left:\s*59px")
        html = (self.site / site_file(inner_page("question-editor"))).read_text(encoding="utf-8")
        for group in ("Getting started", "For editors", "For project managers", "For organization admins", "For tournament directors"):
            self.assertIn(group, html)  # the names stay as written; the capitals come from the CSS

    def test_the_current_block_is_light_gray_with_dark_text_and_no_blue_is_left(self):
        t = LookColors.tokens(LookColors)
        self.assertEqual(t["--acme-nav-current-bg"].lower(), "#e3e3e3")
        block = rule_body(self.css, ".md-sidebar--primary .acme-current")
        self.assertRegex(block, r"background-color:\s*var\(--acme-nav-current-bg\)")
        self.assertRegex(rule_body(self.css, ".md-sidebar--primary .md-nav--primary .acme-current > a.md-nav__link--active"),
                         r"box-shadow:\s*inset 3px 0 0 var\(--acme-nav-current-mark\)")
        self.assertRegex(rule_body(self.css, ".md-sidebar--primary .md-nav--secondary .md-nav__link.md-nav__link--active"),
                         r"color:\s*var\(--acme-nav-current-mark\)")  # the section in view
        self.assertNotIn("3a4878", self.css.lower())

    def test_no_row_in_the_column_keeps_the_themes_navy_fill_while_a_section_is_active(self):
        # the theme paints an active link with --md-accent-fg-color--transparent, which the column sets to the
        # navy hover color, so each active row has to clear it itself (a browser showed the section in view navy)
        self.assertEqual(LookColors.tokens(LookColors)["--acme-nav-hover"].lower(), "#2b3658")
        self.assertRegex(self.css, r"--md-accent-fg-color--transparent:\s*var\(--acme-nav-hover\)")
        for selector in (".md-sidebar--primary .md-nav--secondary .md-nav__link.md-nav__link--active",  # the section in view
                         ".md-sidebar--primary .md-nav--primary .acme-current > a.md-nav__link--active"):  # the page
            self.assertRegex(rule_body(self.css, selector), r"background-color:\s*transparent", selector)
        # and no rule for an active row in the column puts any other fill on it
        for selectors, body in re.findall(r"(?:^|\})\s*([^{}@]+)\{([^}]*)\}", self.css):
            for sel in selectors.split(","):
                if ".md-sidebar--primary" in sel and "md-nav__link--active" in sel and ":not(.md-nav__link--active)" not in sel:
                    for fill in re.findall(r"background(?:-color)?:\s*([^;]+);", body):
                        self.assertEqual(fill.strip().split(" ")[0], "transparent", sel.strip())

    def test_the_language_menu_is_pinned_at_the_bottom_and_shows_focus_and_a_phone_press(self):
        box = rule_body(self.css, ".acme-lang")
        for want in (r"position:\s*sticky", r"bottom:\s*0", r"border-top:\s*1px solid var\(--acme-nav-line\)", r"background-color:\s*var\(--acme-nav-bg\)"):
            self.assertRegex(box, want)
        select = rule_body(self.css, ".acme-lang__select")
        for want in (r"height:\s*30px", r"font-size:\s*13px", r"border:\s*1px solid var\(--acme-nav-quiet-line\)", r"appearance:\s*none"):
            self.assertRegex(select, want)
        self.assertNotRegex(re.sub(r"url\(.*?\)", "", select), r"#[0-9a-fA-F]{3,6}\b|rgb\(")  # tokens only
        self.assertIn(".acme-lang__select:focus-visible", self.css)
        self.assertRegex(self.css, r"@media \(hover: none\) \{\s*\.acme-lang__select:active \{\s*transform: scale\(0\.96\)")
        self.assertRegex(self.css, r"prefers-reduced-motion: reduce\) \{\s*\.acme-lang__select:active \{\s*transform: none")

    def test_the_script_opens_the_chosen_product_and_is_loaded_in_both_languages(self):
        js = (ROOT / "docs" / "assets" / "product-chooser.js").read_text(encoding="utf-8")
        self.assertIn("data-acme-chooser", js)
        self.assertIn('"change"', js)
        self.assertIn("window.location.assign(select.value)", js)
        self.assertIn("pageshow", js)  # a page restored from history shows its own product
        for base in (self.site, self.site / "es"):
            self.assertIn("assets/product-chooser.js", (base / "question-editor" / "index.html").read_text(encoding="utf-8"))
            self.assertTrue((base / "assets" / "product-chooser.js").is_file())

    def test_the_chooser_uses_tokens_only_and_shows_keyboard_focus(self):
        select = rule_body(self.css, ".acme-chooser__select")
        self.assertRegex(select, r"background:\s*var\(--acme-nav-search-bg\)")
        self.assertRegex(select, r"color:\s*var\(--acme-nav-search-fg\)")  # 4.5:1 is held by the search pill's pair
        self.assertRegex(select, r"border:\s*1px solid var\(--acme-nav-line\)")
        self.assertRegex(select, r"width:\s*100%")
        self.assertRegex(select, r"height:\s*38px")
        for rule in (select, rule_body(self.css, ".acme-chooser::after")):
            self.assertNotRegex(re.sub(r"url\(.*?\)", "", rule), r"#[0-9a-fA-F]{3,6}\b|rgb\(")  # no fixed colors
        self.assertIn(".acme-chooser__select:focus-visible", self.css)
        self.assertNotIn("acme-band__title", self.css)
        self.assertNotIn("acme-header-short", self.css)  # the phone bar shows the product's name as it is


if __name__ == "__main__":
    unittest.main()
