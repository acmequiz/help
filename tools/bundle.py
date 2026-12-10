"""The bundle writer: turns one app's built help pages into the files the app ships.

Run from the repo root, after tools/build.py has built site/ (or point --site at another build):

  .venv/Scripts/python tools/bundle.py --app swordful               writes build-bundle/swordful/
  .venv/Scripts/python tools/bundle.py --app swordful --out DIR     writes into DIR
  .venv/Scripts/python tools/bundle.py --app swordful --site DIR    reads the built site in DIR

It writes, for the app's section, one JSON file per language (`<app>.<lang>.json`) and the pictures the pages use
(`pictures/<lang>/<file>`). The app copies them in at build time (Swordful: tools/help-pull.mjs), so its help works
offline and the app reads no outside address (design check help, Planning/products/sword-swallower/design-check-help.md
section 3). The editor and the later desktop apps read the same format; this is the outline's bundle writer (H1).

The file, per language:

  {"app", "lang", "help" (this repo's commit), "news" (the newest What's New month as "YYYY-MM", or null; a month heading's id is "mYYYY-MM", since an id starts with a letter),
   "pages": [{"slug", "title", "intro" (plain text before the first section), "html", "sections": [{"id", "title", "text"}]}]}

A page is the `<article class="md-content__inner">` of its built page, in the section's nav order: slug is the path
inside the section without the trailing slash (`memorize`, `coach/question-pools`; the section's own start page is
`index`), title its heading, `html` the article without that heading, and sections its second-level headings. A page's
links are rewritten to `help:<slug>#<section id>`, its pictures to `/help/<lang>/<file>`; the pictures themselves go
into `pictures/<lang>/`. `https://help.acmequiz.com/...` and `mailto:support@acmequiz.com` stay as outside links.

It FAILS (exit 1, one line per problem naming the page) on:
  - any tag or attribute outside the short lists below, and on any script, style, iframe, form or event attribute;
  - a link to anywhere else, to a section that does not exist, or to a picture that is not in the site;
  - a page that one language lacks, unless tools/spanish-pending.txt lists it (then that language's file is written
    without it), and a section id that one language has and another lacks (a section's id is written `## Title {#id}`, the
    same in every language, so a link from the app keeps working in each).
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import siteshape  # noqa: E402  (the languages and the nav live there)

ROOT = siteshape.ROOT
OUTSIDE_OK = ("https://help.acmequiz.com/", "mailto:support@acmequiz.com")

# What a page may hold: tag -> the attributes it may carry. `class` is limited to plain class words below.
ALLOWED: dict[str, frozenset[str]] = {
    "h2": frozenset({"id"}), "h3": frozenset({"id"}), "h4": frozenset({"id"}),
    "p": frozenset({"class"}), "ul": frozenset(), "ol": frozenset(), "li": frozenset(),
    "a": frozenset({"href", "title"}), "strong": frozenset(), "em": frozenset(), "code": frozenset(),
    "kbd": frozenset({"class"}), "span": frozenset({"class"}), "br": frozenset(), "hr": frozenset(),
    "blockquote": frozenset(), "img": frozenset({"src", "alt", "title"}),
    "table": frozenset(), "thead": frozenset(), "tbody": frozenset(), "tr": frozenset(),
    "th": frozenset({"align"}), "td": frozenset({"align"}),
    "div": frozenset({"class"}), "details": frozenset({"class"}), "summary": frozenset(),
}
VOID = {"br", "hr", "img"}
BLOCK = {"h1", "h2", "h3", "h4", "p", "ul", "ol", "li", "blockquote", "table", "tr", "th", "td", "div", "details", "summary", "br", "hr"}
NEVER = {"script", "style", "iframe", "object", "embed", "form", "input", "button", "link", "meta", "svg", "math", "base", "template"}
CLASS_OK = re.compile(r"^[a-z0-9 _-]{1,80}$")
# Only an admonition's own div and the keys' markup carry a class.
DIV_CLASS_OK = re.compile(r"^admonition( [a-z-]+)?$")
SLUG_OK = re.compile(r"^[a-z]+(-[a-z]+)*(/[a-z]+(-[a-z]+)*)*$")
MONTH_ID = re.compile(r"^m?\d{4}-\d{2}$")  # an app's help allowlist only takes ids that start with a letter, so `m2026-11` is a month too


class Problem(Exception):
    pass


def nav_pages(base: dict, section: str) -> list[str]:
    """Every `<section>/...md` in mkdocs.yml's nav, in order (paths as the nav writes them)."""
    found: list[str] = []

    def walk(node) -> None:
        if isinstance(node, str):
            if node.startswith(section + "/") and node.endswith(".md"):
                found.append(node)
        elif isinstance(node, list):
            for n in node:
                walk(n)
        elif isinstance(node, dict):
            for v in node.values():
                walk(v)

    walk(base.get("nav") or [])
    return found


def slug_of(md_path: str, section: str) -> str:
    rel = md_path[len(section) + 1:-3]
    if rel == "index":
        return "index"
    if rel.endswith("/index"):
        rel = rel[: -len("/index")]
    return rel


def html_path_of(slug: str, section: str) -> str:
    return f"{section}/" if slug == "index" else f"{section}/{slug}/"


class Page:
    def __init__(self, slug: str, title: str, html: str, intro: str, sections: list[dict], pictures: list[str]):
        self.slug, self.title, self.html, self.intro, self.sections, self.pictures = slug, title, html, intro, sections, pictures


class Rewriter(HTMLParser):
    """Checks and rewrites one article. `where` names the page in every problem."""

    def __init__(self, where: str, lang: str, section: str, page_dir: str, slugs: set[str]):
        super().__init__(convert_charrefs=True)
        self.where, self.lang, self.section, self.page_dir, self.slugs = where, lang, section, page_dir, slugs
        self.out: list[str] = []
        self.problems: list[str] = []
        self.title = ""
        self.sections: list[dict] = []
        self.intro: list[str] = []
        self.pictures: list[str] = []
        self.links: list[tuple[str, str]] = []  # (slug, fragment) to check once every page is read
        self._stack: list[str] = []
        self._skip = 0  # inside an anchor that is only a permalink or a skip target
        self._skip_tags: list[str] = []
        self._h: str | None = None  # "h1" or "h2" while a heading's text is read
        self._h_text: list[str] = []
        self._h_id = ""
        self._h_out_index = -1
        self._cur: list[str] | None = None  # the current section's words

    def bad(self, what: str) -> None:
        self.problems.append(f"{self.where}: {what}")

    def _words(self, s: str) -> None:
        if self._h == "h1":
            self._h_text.append(s)
        elif self._h == "h2":
            self._h_text.append(s)
            self.out.append(s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
            return
        if self._cur is not None:
            self._cur.append(s)
        else:
            self.intro.append(s)

    # --- links and pictures -------------------------------------------------
    def _resolve(self, href: str) -> str | None:
        """The site path (no language folder) a relative address points at, or None when it leaves the site."""
        parts = [p for p in self.page_dir.split("/") if p]
        for seg in href.split("/"):
            if seg in ("", "."):
                continue
            if seg == "..":
                if not parts:
                    return None
                parts.pop()
            else:
                parts.append(seg)
        return "/".join(parts)

    def _link(self, href: str) -> str | None:
        if href.startswith(OUTSIDE_OK):
            return href
        u = urlsplit(href)
        if u.scheme or u.netloc:
            self.bad(f"link to an outside address ({href}); only help.acmequiz.com and support@acmequiz.com may be linked")
            return None
        frag = unquote(u.fragment)
        if not u.path:
            slug = self._page_slug
        else:
            target = self._resolve(unquote(u.path))
            if target is None or not (target + "/").startswith(self.section + "/"):
                self.bad(f"link leaves the {self.section} section ({href})")
                return None
            rel = target[len(self.section):].strip("/")
            slug = rel or "index"
            if rel.endswith("/index.html") or rel == "index.html":
                slug = rel[: -len("index.html")].strip("/") or "index"
            if slug not in self.slugs:
                self.bad(f"link to a page that is not in the nav ({href})")
                return None
        self.links.append((slug, frag))
        return f"help:{slug}" + (f"#{frag}" if frag else "")

    def _picture(self, src: str) -> str | None:
        target = self._resolve(unquote(urlsplit(src).path))
        pre = f"assets/{self.lang}/"
        if target is None or not target.startswith(pre) or "/" in target[len(pre):]:
            self.bad(f"picture outside assets/{self.lang}/ ({src})")
            return None
        name = target[len(pre):]
        if name not in self.pictures:
            self.pictures.append(name)
        return f"/help/{self.lang}/{name}"

    _page_slug = ""

    # --- the parser ---------------------------------------------------------
    def handle_starttag(self, tag: str, attrs_list) -> None:
        attrs = {k: (v if v is not None else "") for k, v in attrs_list}
        for k in attrs:
            if k.lower().startswith("on"):
                self.bad(f"event attribute {k} on <{tag}>")
        if tag in NEVER:
            self.bad(f"<{tag}> is not allowed")
            return
        permalink = tag == "a" and ("headerlink" in attrs.get("class", "").split() or (not attrs.get("href") and attrs.get("id", "").startswith("__")))
        if tag == "nav" or permalink:
            # the Previous / Next footer, the permalink and the skip target are the site's, not the page's
            self._skip += 1
            self._skip_tags.append(tag)
            return
        if self._skip:
            if tag not in VOID:
                self._skip += 1
                self._skip_tags.append(tag)
            return
        if tag == "article":
            return
        if tag == "h1":
            self._h, self._h_text = "h1", []
            return
        if tag not in ALLOWED:
            self.bad(f"<{tag}> is not allowed")
            return
        extra = set(attrs) - ALLOWED[tag]
        if extra:
            self.bad(f"attribute {sorted(extra)[0]} on <{tag}> is not allowed")
        out_attrs: list[str] = []
        for k, v in attrs.items():
            if k not in ALLOWED[tag]:
                continue
            if k == "class":
                ok = DIV_CLASS_OK.match(v) if tag in ("div", "details") else CLASS_OK.match(v)
                if not ok:
                    self.bad(f"class {v!r} on <{tag}> is not allowed")
                    continue
            if k == "href":
                v2 = self._link(v)
                if v2 is None:
                    continue
                v = v2
            elif k == "src":
                v2 = self._picture(v)
                if v2 is None:
                    continue
                v = v2
            out_attrs.append(f' {k}="{v.replace("&", "&amp;").replace(chr(34), "&quot;").replace("<", "&lt;")}"')
        if tag == "h2":
            self._h, self._h_text, self._h_id = "h2", [], attrs.get("id", "")
            if not self._h_id:
                self.bad("a second-level heading has no id")
            self._cur = []
            self.out.append(f'<h2 id="{self._h_id}">')
            return
        if tag in BLOCK and self._cur is not None:
            self._cur.append(" ")
        elif tag in BLOCK:
            self.intro.append(" ")
        self.out.append(f"<{tag}{''.join(out_attrs)}>")
        if tag not in VOID:
            self._stack.append(tag)

    def handle_startendtag(self, tag: str, attrs_list) -> None:
        self.handle_starttag(tag, attrs_list)
        if tag not in VOID and tag in ALLOWED:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if self._skip:
            self._skip -= 1
            if self._skip_tags:
                self._skip_tags.pop()
            return
        if tag == "article":
            return
        if tag == "h1":
            self.title = "".join(self._h_text).strip()
            self._h = None
            return
        if tag == "h2":
            title = "".join(self._h_text).strip()
            self.sections.append({"id": self._h_id, "title": title, "_words": self._cur})
            self.out.append("</h2>")
            self._h = None
            return
        if tag in ALLOWED and tag not in VOID:
            self.out.append(f"</{tag}>")
            if self._stack and self._stack[-1] == tag:
                self._stack.pop()

    def handle_data(self, data: str) -> None:
        if self._skip:
            return
        if self._h == "h1":
            self._h_text.append(data)
            return
        if self._h == "h2":
            self._words(data)
            return
        self.out.append(data.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        (self._cur if self._cur is not None else self.intro).append(data)


def plain(words: list[str]) -> str:
    return re.sub(r"\s+", " ", "".join(words)).strip()


def read_article(html: str, where: str) -> str:
    m = re.search(r'<article class="md-content__inner[^"]*">(.*)</article>', html, re.S)
    if not m:
        raise Problem(f"{where}: no <article class=\"md-content__inner\"> in the built page")
    return m.group(0)


def read_page(site: Path, lang: str, default: str, section: str, slug: str, slugs: set[str], problems: list[str]) -> Page | None:
    rel = html_path_of(slug, section)
    base = site if lang == default else site / lang
    f = base / rel / "index.html"
    where = f"{lang}/{section}/{slug}"
    if not f.is_file():
        problems.append(f"{where}: the built page {f} is missing")
        return None
    try:
        article = read_article(f.read_text(encoding="utf-8"), where)
    except Problem as e:
        problems.append(str(e))
        return None
    rw = Rewriter(where, lang, section, rel, slugs)
    rw._page_slug = slug
    rw.feed(article)
    rw.close()
    problems.extend(rw.problems)
    if not rw.title:
        problems.append(f"{where}: the page has no first-level heading")
    sections = [{"id": s["id"], "title": s["title"], "text": plain(s["_words"] or [])} for s in rw.sections]
    ids = [s["id"] for s in sections]
    for i in {i for i in ids if ids.count(i) > 1}:
        problems.append(f"{where}: the section id {i!r} is used twice")
    page = Page(slug, rw.title, "".join(rw.out).strip(), plain(rw.intro), sections, rw.pictures)
    page.links = rw.links  # type: ignore[attr-defined]
    return page


def git_head() -> str:
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--", "docs", "mkdocs.yml"], capture_output=True, text=True).stdout.strip()
        return out + ("+" if dirty else "")
    except Exception:
        return "unknown"


def build_bundles(site: Path, app: str, src: Path = ROOT, head: str | None = None) -> tuple[dict[str, dict], dict[str, list[str]], list[str]]:
    """The bundles by language, the picture names each language uses, and the problems found (empty when good)."""
    base = siteshape.load_mkdocs(src)
    langs = siteshape.languages(src, base)
    default = siteshape.default_language(langs).code
    pages_md = nav_pages(base, app)
    if not pages_md:
        return {}, {}, [f"{app}: no pages of that section in mkdocs.yml's nav"]
    slugs = [slug_of(p, app) for p in pages_md]
    problems: list[str] = []
    for slug in slugs:
        if not SLUG_OK.match(slug):
            problems.append(f"{app}/{slug}: a page's path is lowercase letters and hyphens, with / between folders, no digits (the feedback function refuses a help page address with a digit)")
    bundles: dict[str, dict] = {}
    pictures: dict[str, list[str]] = {}
    by_lang: dict[str, dict[str, Page]] = {}
    pending = siteshape.pending(src)
    for lang in langs:
        pages: dict[str, Page] = {}
        for slug, md in zip(slugs, pages_md):  # md: the nav's path, as spanish-pending.txt writes it
            if lang.code != default and md in pending and not (lang_base(site, lang.code, default) / html_path_of(slug, app) / "index.html").is_file():
                continue  # a page whose Spanish pass is pending, so not built: this language's file is written without it
            p = read_page(site, lang.code, default, app, slug, set(slugs), problems)
            if p:
                pages[slug] = p
        by_lang[lang.code] = pages
    # A link must land on a section the target page has.
    for lang, pages in by_lang.items():
        for p in pages.values():
            for slug, frag in p.links:  # type: ignore[attr-defined]
                if frag and slug in pages and frag not in {s["id"] for s in pages[slug].sections}:
                    problems.append(f"{lang}/{app}/{p.slug}: link to {frag!r} on {slug!r}, which has no section with that id")
    # The same pages and the same section ids in every language.
    first = langs[0].code
    for lang, pages in by_lang.items():
        if lang == first:
            continue
        for slug in slugs:
            a, b = by_lang[first].get(slug), pages.get(slug)
            if a is None or b is None:
                continue
            ia, ib = [s["id"] for s in a.sections], [s["id"] for s in b.sections]
            if ia != ib:
                only_a, only_b = [i for i in ia if i not in ib], [i for i in ib if i not in ia]
                if only_a:
                    problems.append(f"{slug}: section id(s) {', '.join(only_a)} in {first} but not in {lang}")
                if only_b:
                    problems.append(f"{slug}: section id(s) {', '.join(only_b)} in {lang} but not in {first}")
                if not only_a and not only_b:
                    problems.append(f"{slug}: the sections are in a different order in {first} and {lang}")
    for lang in langs:
        pages = by_lang[lang.code]
        pics: list[str] = []
        for p in pages.values():
            for n in p.pictures:
                if not (lang_base(site, lang.code, default) / "assets" / lang.code / n).is_file():
                    problems.append(f"{lang.code}/{app}/{p.slug}: picture {n} is not in the built site's assets/{lang.code}/")
                if n not in pics:
                    pics.append(n)
        pictures[lang.code] = pics
        news = None
        wn = pages.get("whats-new")
        if wn and wn.sections:
            top = wn.sections[0]["id"]
            if MONTH_ID.match(top):
                news = top.lstrip("m")
            else:
                problems.append(f"{lang.code}/{app}/whats-new: the first section's id must be a month like m2026-11 ({top!r}); name each month's heading `## November 2026 {{#m2026-11}}`")
        bundles[lang.code] = {
            "app": app, "lang": lang.code, "help": head if head is not None else git_head(), "news": news,
            "pages": [
                {"slug": p.slug, "title": p.title, "intro": p.intro, "html": p.html, "sections": p.sections}
                for p in pages.values()
            ],
        }
    return bundles, pictures, problems


def lang_base(site: Path, lang: str, default: str) -> Path:
    return site if lang == default else site / lang


def write_bundles(out: Path, app: str, bundles: dict[str, dict], pictures: dict[str, list[str]], site: Path, default: str) -> None:
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for lang, b in bundles.items():
        lines = [json.dumps({k: v for k, v in b.items() if k != "pages"}, ensure_ascii=False)[:-1] + ', "pages": [']
        lines.append(",\n".join(json.dumps(p, ensure_ascii=False) for p in b["pages"]))
        lines.append("]}")
        (out / f"{app}.{lang}.json").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        for n in pictures[lang]:
            dst = out / "pictures" / lang / n
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(lang_base(site, lang, default) / "assets" / lang / n, dst)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--app", required=True, help="the app's section, as in tools/apps.json (swordful)")
    ap.add_argument("--site", default=str(ROOT / "site"), help="the built site (tools/build.py's output)")
    ap.add_argument("--out", default=None, help="where to write (default build-bundle/<app>/)")
    args = ap.parse_args(argv)
    if args.app not in siteshape.apps():
        print(f"bundle: unknown app {args.app!r} (see tools/apps.json)", file=sys.stderr)
        return 2
    site = Path(args.site)
    out = Path(args.out) if args.out else ROOT / "build-bundle" / args.app
    bundles, pictures, problems = build_bundles(site, args.app)
    if problems:
        print(f"bundle FAILED, {len(problems)} problem(s):", file=sys.stderr)
        for p in problems:
            print("  " + p, file=sys.stderr)
        return 1
    write_bundles(out, args.app, bundles, pictures, site, siteshape.default_language(siteshape.languages()).code)
    pages = sum(len(b["pages"]) for b in bundles.values())
    print(f"bundle PASS: {args.app}, {len(bundles)} languages, {pages} pages, {sum(len(v) for v in pictures.values())} pictures -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
