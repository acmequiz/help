"""Tests for tools/build.py and the leak check over a real Zensical build.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_build.py
Each test builds a copy of this repo's pages (a few seconds). The bad samples
are put together at run time, so this file itself passes the leak check.
"""
from __future__ import annotations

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
        # The Spanish nav is the English nav less the pending pages that have no Spanish page yet.
        left_out = {p for p in siteshape.pending(ROOT) if not (ROOT / "docs" / "es" / p).is_file()}
        self.assertEqual(build.nav_files(es_nav), [f for f in build.nav_files(build.configs(ROOT)["en"]["config"]["nav"])
                                                   if f not in left_out])

    def test_navy_is_the_default_look_and_the_switch_names_follow_the_language(self):
        cfgs = build.configs(ROOT)
        for lang in ("en", "es"):
            palette = cfgs[lang]["config"]["theme"]["palette"]
            self.assertEqual([o["scheme"] for o in palette], ["slate", "default"])  # Navy first, then Light
            self.assertTrue(all("media" not in o for o in palette))  # the visitor's system setting does not pick the look
        self.assertEqual([o["toggle"]["name"] for o in cfgs["en"]["config"]["theme"]["palette"]],
                         ["Switch to Light", "Switch to Navy"])
        self.assertEqual([o["toggle"]["name"] for o in cfgs["es"]["config"]["theme"]["palette"]],
                         ["Cambiar a claro", "Cambiar a azul marino"])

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
    """docs/assets/extra.css holds the NextGEN colors, Navy and Light, as --acme-* values;
    every text pair on the site comes from them and must be readable (4.5:1, 3:1 for the
    thin edge around a screenshot) in both looks."""

    css = (ROOT / "docs" / "assets" / "extra.css").read_text(encoding="utf-8")

    def tokens(self, scheme: str) -> dict[str, str]:
        block = re.search(r'body\[data-md-color-scheme="%s"\]\s*\{(.*?)\n\}' % scheme, self.css, re.S)
        self.assertIsNotNone(block, f"no {scheme} block in extra.css")
        return dict(re.findall(r"(--acme-[a-z-]+):\s*(#[0-9a-fA-F]{6})\s*;", block.group(1)))

    def test_both_looks_define_the_same_values(self):
        navy, light = self.tokens("slate"), self.tokens("default")
        self.assertEqual(set(navy), set(light))
        self.assertTrue({"--acme-bg", "--acme-panel", "--acme-fg", "--acme-muted", "--acme-accent",
                         "--acme-accent-bg", "--acme-edge"} <= set(navy))

    def test_text_pairs_are_readable_in_both_looks(self):
        for scheme in ("slate", "default"):
            t = self.tokens(scheme)
            for fg, bg in [("fg", "bg"), ("fg", "panel"), ("muted", "bg"), ("muted", "chip"), ("accent", "bg"),
                           ("accent", "panel"), ("accent", "accent-bg"), ("fg", "accent-bg"), ("fg", "chip"),
                           ("bad", "panel"), ("ok", "panel")]:
                ratio = contrast(t["--acme-" + fg], t["--acme-" + bg])
                if (fg, bg) in (("bad", "panel"), ("ok", "panel")):
                    self.assertGreaterEqual(ratio, 3, f"{scheme}: {fg} on {bg} is {ratio:.2f}")  # icons, not text
                else:
                    self.assertGreaterEqual(ratio, 4.5, f"{scheme}: {fg} on {bg} is {ratio:.2f}")
            edge = contrast(t["--acme-edge"], t["--acme-bg"])
            self.assertGreaterEqual(edge, 3, f"{scheme}: the screenshot edge on the page is {edge:.2f}")

    def test_the_left_panel_is_readable_and_stands_apart_in_both_looks(self):
        for scheme in ("slate", "default"):
            t = self.tokens(scheme)
            n = {k: t["--acme-nav-" + k] for k in ("bg", "fg", "muted", "line", "hover", "current", "current-bg")}
            for fg, bg in [("fg", "bg"), ("muted", "bg"), ("fg", "hover"), ("muted", "hover"),
                           ("current", "current-bg"), ("fg", "current-bg")]:
                ratio = contrast(n[fg], n[bg])
                self.assertGreaterEqual(ratio, 4.5, f"{scheme}: nav {fg} on nav {bg} is {ratio:.2f}")
            # the non-text marks: the panel's edge on the page, the current page's bar on the panel
            self.assertGreaterEqual(contrast(n["line"], t["--acme-bg"]), 3, f"{scheme}: the panel's edge on the page")
            self.assertGreaterEqual(contrast(n["current"], n["bg"]), 3, f"{scheme}: the current-page bar on the panel")
            # and the panel is a different color from the reading area
            self.assertGreaterEqual(contrast(n["bg"], t["--acme-bg"]), 1.3, f"{scheme}: the panel is too close to the page")
            self.assertNotEqual(n["bg"].lower(), t["--acme-panel"].lower())

    def test_light_is_on_the_evidence_page_gray(self):
        t = self.tokens("default")
        self.assertEqual(t["--acme-bg"].lower(), "#f6f6f6")  # the gray of ACME's evidence pages
        self.assertEqual(t["--acme-fg"].lower(), "#161616")
        self.assertEqual(t["--acme-panel"].lower(), "#ffffff")
        self.assertEqual(t["--acme-line"].lower(), "#dcdcdc")

    def test_navy_panel_is_light_gray_and_light_panel_is_navy(self):
        navy, light = self.tokens("slate"), self.tokens("default")
        self.assertEqual(navy["--acme-nav-bg"].lower(), light["--acme-bg"].lower())  # Navy's panel is Light's page
        self.assertEqual(navy["--acme-nav-fg"].lower(), light["--acme-fg"].lower())
        self.assertEqual(light["--acme-nav-bg"].lower(), "#1d2743")
        # on the gray panel the current page is dark gold, and bold as well, so color is not the only mark
        self.assertEqual(navy["--acme-nav-current"].lower(), light["--acme-accent"].lower())
        self.assertRegex(self.css, r'body\[data-md-color-scheme="slate"\] \.md-sidebar--primary[^{]*__link--active\s*\{[^}]*font-weight:\s*700')

    def test_no_cream_is_left_in_light(self):
        block = re.search(r'body\[data-md-color-scheme="default"\]\s*\{(.*?)\n\}', self.css, re.S).group(1)
        for cream in ("f3ecd9", "fbf8ee", "d8ceb0", "e8dfc4", "efe1b0", "8a6510", "251 248 238", "232 223 196", "243 236 217"):
            self.assertNotIn(cream, block.lower(), f"cream value {cream} is still in the Light look")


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
    """Contract 2: the header names the site on the home page and the app on its
    section pages, per language, with the phone's shorter name beside it."""
    problems = []
    for lang, spec in build.configs(src).items():
        cfg = spec["config"]
        root = site if spec["default"] else site / lang
        home = topic_html(root / "index.html")
        if home != cfg["site_name"]:
            problems.append(f"{lang}/index.html: header says {home!r}, expected the site name {cfg['site_name']!r}")
        for section, names in cfg["extra"]["sections"].items():
            name = names.get(lang, names["en"])
            short = cfg["extra"]["sections_short"].get(section, {}).get(lang)
            expected = (f'<span class="acme-header-long">{name}</span>'
                        f'<span class="acme-header-short">{short}</span>') if short else name
            pages = [root / section / "index.html"] + sorted((root / section).glob("*/*/index.html"))[:1]
            for page in pages:
                got = topic_html(page)
                if got != expected:
                    problems.append(f"{lang}/{page.relative_to(root).as_posix()}: header says {got!r}, expected {expected!r}")
    return problems


def pin_problems(src: Path) -> list[str]:
    """Contract 2, the vendored partial: the version its comment names must be the
    zensical-ui pin, so a bump fails until the partial is copied again."""
    partial = (src / "overrides-zensical" / "partials" / "header.html").read_text(encoding="utf-8")
    named = re.search(r"Zensical UI (\d+(?:\.\d+)*)'s partials/header\.html", partial)
    pinned = re.search(r"^zensical-ui==([0-9][^\s\\]*)", (src / "requirements.txt").read_text(encoding="utf-8"), re.M)
    if not named:
        return ["overrides-zensical/partials/header.html: its comment no longer names \"Zensical UI <version>'s partials/header.html\""]
    if not pinned:
        return ["requirements.txt: no zensical-ui== pin"]
    if named.group(1) != pinned.group(1):
        return [f"zensical-ui is pinned at {pinned.group(1)} but overrides-zensical/partials/header.html "
                f"is a copy of {named.group(1)}: copy the new header.html in again (keeping the section-name change)"]
    return []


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

    def test_the_partial_is_a_copy_of_the_pinned_version(self):
        self.assertEqual(pin_problems(self.src), [])

    def test_a_bumped_pin_fails_until_the_partial_is_copied_again(self):
        with tempfile.TemporaryDirectory(prefix="help-test-pin-") as tmp:
            src = copy_repo(Path(tmp) / "src")
            req = src / "requirements.txt"
            text = req.read_text(encoding="utf-8")
            bumped = re.sub(r"^zensical-ui==\S+", "zensical-ui==0.0.99", text, flags=re.M)
            self.assertNotEqual(bumped, text)
            req.write_text(bumped, encoding="utf-8")
            problems = pin_problems(src)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("0.0.99", problems[0])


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
        # Every English picture is placed now, so put one box on an English page of the copy.
        page = self.src / "docs" / "en" / "question-editor" / "index.md"
        page.write_text(page.read_text(encoding="utf-8")
                        + '\n!!! screenshot "test-box"\n    The editor on a chapter.\n', encoding="utf-8")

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
        import check_labels
        self.assertEqual(build.build(self.src, self.out), 0)
        text = (self.src / "docs" / "en" / "question-editor" / "index.md").read_text(encoding="utf-8")
        self.assertTrue(check_labels.SHOT.search(text))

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
        with tempfile.TemporaryDirectory(prefix="help-test-notice-") as tmp:
            self.assertEqual(build.build(ROOT, Path(tmp)), 0)
            html = (Path(tmp) / "es" / "question-editor" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Las páginas en inglés están más actualizadas", html)
            self.assertIn('href="../../question-editor/"', html)
            self.assertTrue((Path(tmp) / "question-editor" / "index.html").is_file())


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
        with tempfile.TemporaryDirectory(prefix="help-test-zoom-") as tmp:
            self.assertEqual(build.build(ROOT, Path(tmp)), 0)
            for rel, root in (("index.html", "./"), ("es/index.html", "./")):
                html = (Path(tmp) / rel).read_text(encoding="utf-8")
                self.assertIn(f'src="{root}assets/zoom.js"', html, rel)
            self.assertTrue((Path(tmp) / "assets" / "zoom.js").is_file())
            self.assertTrue((Path(tmp) / "es" / "assets" / "zoom.js").is_file())
            pages = [p for p in (Path(tmp) / "question-editor").rglob("index.html") if "<img" in p.read_text(encoding="utf-8")]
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


if __name__ == "__main__":
    unittest.main()
