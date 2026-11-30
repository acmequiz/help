"""Build ACME Help with Zensical: one build per language, English at the site
root and Spanish under es/, with a language menu at the bottom of the left column.

Run from the repo root:
  .venv/Scripts/python tools/build.py                  build every language into site/
  .venv/Scripts/python tools/build.py --out DIR        build into DIR instead
  .venv/Scripts/python tools/build.py --show-screenshots  keep the unfilled screenshot boxes (see below)
  .venv/Scripts/python tools/build.py --serve es       preview one language (http://127.0.0.1:8000),
                                                       with the shared assets; site/ is left alone
  .venv/Scripts/python tools/build.py --src DIR        build another copy of this repo (the leak
                                                       check builds the tree a push would send)

Unfilled screenshot boxes: while mkdocs.yml says extra.hide_empty_screenshots:
true, a build leaves every `!!! screenshot "id"` placeholder out of the pages it
builds, so the public site never shows a dashed box (nor puts its text into the
search). Only the build's staged copy of the pages is changed: the sources keep
the placeholders, and the screenshot script and both checks still read them.
Remove the line from mkdocs.yml when the pictures are placed (plan job H6), or
build once with --show-screenshots to see the boxes. The preview (--serve)
always shows them.

Every built language's search worker gets the phrase ranking of tools/search-phrase.js
(tools/searchpatch.py): the theme's search ranks scattered words like a phrase.

A page listed in tools/spanish-pending.txt that has no page in a language other
than the default is left out of that language's nav (see siteshape.pending).

mkdocs.yml stays the one source for the nav, the theme settings and the
languages (its top-level `languages` list, with each one's nav_translations for
the nav labels; tools/siteshape.py reads it). This script writes one Zensical
config per language, leaving `languages` out,
<src>/.zensical-<lang>.yml (not committed), with docs_dir docs/<lang>, the nav with that language's labels,
theme.language, the product chooser's list and the section names from tools/apps.json, the language
menu (each language's address and built pages), and overrides-zensical as the theme's custom_dir. The shared
docs/assets/ folder is copied into each language's build. Every build is strict.

A build happens in <src>/.build-site/ and is then copied to --out (site/ when
--out is not given), so --out DIR never touches a local site/. Zensical wants
the docs and site folders inside the config's folder, and its serve empties the
site folder at start, so a preview works in <src>/.serve/<lang>/: docs/ there
is docs/<lang> plus the shared assets (kept in step with the pages while the
preview runs) and site/ is the preview's own output.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shots  # noqa: E402  (the screenshot syntax lives there)
import siteshape  # noqa: E402  (the languages and apps live there)
import searchpatch  # noqa: E402  (the search ranking is put into the theme's worker)

ROOT = siteshape.ROOT
BUILD_DIR = ".build-site"  # where a build happens, inside the source folder (not committed)
STAGE_DIR = ".build-docs"  # the pages as a build reads them, when it changes them (not committed)
SERVE_DIR = ".serve"  # one folder per language for the preview (not committed)


def translate_nav(nav, names: dict[str, str]):
    out = []
    for item in nav:
        if isinstance(item, dict):
            (title, value), = item.items()
            new = names.get(title, title)
            out.append({new: translate_nav(value, names) if isinstance(value, list) else value})
        else:
            out.append(item)
    return out


def prune_nav(nav, drop: set[str]):
    """The nav without the entries whose file is in drop, and without a
    section left with none."""
    out = []
    for item in nav:
        if isinstance(item, dict):
            (title, value), = item.items()
            if isinstance(value, list):
                kept = prune_nav(value, drop)
                if kept:
                    out.append({title: kept})
            elif value not in drop:
                out.append(item)
        elif item not in drop:
            out.append(item)
    return out


def products(src: Path, lang: str, apps: dict[str, dict]) -> list[dict]:
    """The product chooser's list for a language, in tools/apps.json's order: each
    app whose section holds a first page (docs/<lang>/<section>/index.md) in that
    language, with its name there (English where it has none). Adding a product
    is its apps.json entry and its folder."""
    return [{"section": section, "name": spec["name"].get(lang) or spec["name"]["en"]}
            for section, spec in apps.items()
            if (src / "docs" / lang / section / "index.md").is_file()]


def page_url(file: str) -> str:
    """The address (page.url) of a page file, as the built site writes it:
    index.md is its folder's address ("" at the root), another page its own
    folder."""
    stem = file[:-3] if file.endswith(".md") else file
    if stem == "index":
        return ""
    if stem.endswith("/index"):
        return stem[: -len("index")]
    return stem + "/"


def configs(src: Path) -> dict[str, dict]:
    base = siteshape.load_mkdocs(src)
    apps = siteshape.apps(src)
    langs = siteshape.languages(src, base)
    pending = siteshape.pending(src)
    site_url = (base.get("site_url") or "").rstrip("/")
    out: dict[str, dict] = {}
    navs: dict[str, list] = {}
    for spec in langs:
        nav = translate_nav(base["nav"], spec.nav_translations)
        if not spec.default and pending:
            # A page pending in this language, with no file here yet, is left out of its nav.
            nav = prune_nav(nav, {p for p in pending if not (src / "docs" / spec.code / p).is_file()})
        navs[spec.code] = nav
    for spec in langs:
        lang = spec.code
        cfg = {k: v for k, v in base.items() if k not in ("languages", "nav", "docs_dir", "site_dir")}
        cfg["site_name"] = spec.site_name or base["site_name"]
        if site_url:
            cfg["site_url"] = f"{site_url}/" if spec.default else f"{site_url}/{lang}/"
        cfg["docs_dir"] = f"docs/{lang}"  # paths relative to the config, at the root of src
        theme = dict(base["theme"])
        theme.pop("name", None)
        theme["variant"] = "modern"
        theme["language"] = lang
        theme["custom_dir"] = "overrides-zensical"
        cfg["theme"] = theme
        extra = dict(base.get("extra") or {})
        extra["products"] = products(src, lang, apps)
        extra["sections"] = {p["section"]: p["name"] for p in extra["products"]}
        cfg["extra_javascript"] = list(base.get("extra_javascript") or []) + [
            "assets/search-close.js", "assets/zoom.js", "assets/product-chooser.js", "assets/language.js"]
        # The language menu: each language's name, its address, and the pages built in it,
        # so an option can open the page you are on in that language when it is there.
        extra["alternate"] = [
            {"name": s.name, "link": "/" if s.default else f"/{s.code}/", "lang": s.code,
             "pages": [page_url(f) for f in nav_files(navs[s.code])]}
            for s in langs]
        cfg["extra"] = extra
        cfg["plugins"] = ["search"]
        cfg["nav"] = navs[lang]
        out[lang] = {"config": cfg, "default": spec.default}
    return out


def without_placeholders(text: str) -> str:
    """The page text without its screenshot placeholders: each `!!! screenshot
    "id"` line, its indented lines and the blank lines after them."""
    out: list[str] = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        if shots.placeholder_id(lines[i]) is not None:
            i += 1
            while i < len(lines) and (not lines[i].strip() or lines[i].startswith(("    ", "\t"))):
                i += 1
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


def hide_screenshots(base: dict) -> bool:
    """True when the build leaves the unfilled screenshot boxes out."""
    return bool((base.get("extra") or {}).get("hide_empty_screenshots"))


def stage_docs(src: Path, lang: str) -> Path:
    """A copy of docs/<lang> without the screenshot placeholders, inside the
    source folder (Zensical wants the docs there)."""
    dest = src / STAGE_DIR / lang
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(src / "docs" / lang, dest)
    for page in dest.rglob("*.md"):
        text = page.read_text(encoding="utf-8")
        new = without_placeholders(text)
        if new != text:
            page.write_text(new, encoding="utf-8", newline="")
    return dest


def nav_files(nav) -> list[str]:
    out: list[str] = []
    for item in nav:
        value = next(iter(item.values())) if isinstance(item, dict) else item
        if isinstance(value, list):
            out += nav_files(value)
        elif isinstance(value, str) and value.endswith(".md"):
            out.append(value)
    return out


def nav_problems(src: Path, lang: str, nav) -> list[str]:
    """Zensical's strict build fails on broken links but not on a page left out
    of the nav, or a nav entry with no page: those are checked here."""
    listed = nav_files(nav)
    pages = {p.relative_to(src / "docs" / lang).as_posix() for p in (src / "docs" / lang).rglob("*.md")}
    out = [f"docs/{lang}/{p}: not in the nav (mkdocs.yml)" for p in sorted(pages - set(listed))]
    out += [f"mkdocs.yml nav: {p} has no page in docs/{lang}" for p in sorted(set(listed) - pages)]
    out += [f"mkdocs.yml nav: {p} is listed twice" for p in sorted({p for p in listed if listed.count(p) > 1})]
    return out


def write_config(src: Path, lang: str, cfg: dict, site_dir: Path, docs_dir: Path | None = None) -> Path:
    cfg = dict(cfg, site_dir=site_dir.relative_to(src).as_posix())
    if docs_dir is not None:
        cfg["docs_dir"] = docs_dir.relative_to(src).as_posix()
    # Zensical wants docs_dir and site_dir inside the config file's folder.
    path = src / f".zensical-{lang}.yml"
    path.write_text("# Written by tools/build.py from mkdocs.yml: do not edit.\n"
                    + yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return path


def zensical_cmd() -> list[str]:
    """The command that runs Zensical: its executable beside this Python, else the module."""
    exe = Path(sys.executable).with_name("zensical.exe" if os.name == "nt" else "zensical")
    return [str(exe)] if exe.exists() else [sys.executable, "-m", "zensical"]


def zensical(*args: str, cwd: Path) -> int:
    return subprocess.run(zensical_cmd() + list(args), cwd=cwd).returncode


def build(src: Path, out: Path, show_screenshots: bool = False) -> int:
    langs = configs(src)
    hide = not show_screenshots and hide_screenshots(siteshape.load_mkdocs(src))
    final, out = out, src / BUILD_DIR
    if out.exists():
        shutil.rmtree(out)
    # The default language first: its site is the root the others sit under.
    for lang, spec in sorted(langs.items(), key=lambda kv: not kv[1]["default"]):
        site = out if spec["default"] else out / lang
        problems = nav_problems(src, lang, spec["config"]["nav"])
        if problems:
            print("\n".join(problems))
            print(f"tools/build.py: the {lang} build failed (the nav)")
            return 1
        cfg = write_config(src, lang, spec["config"], site, stage_docs(src, lang) if hide else None)
        code = zensical("build", "--clean", "--strict", "-f", str(cfg), cwd=src)
        if hide:
            shutil.rmtree(src / STAGE_DIR, ignore_errors=True)
        if code != 0:
            print(f"tools/build.py: the {lang} build failed (exit {code})")
            return code
        assets = src / "docs" / "assets"
        if assets.is_dir():
            shutil.copytree(assets, site / "assets", dirs_exist_ok=True)
        if searchpatch.patch_site(site) == 0:
            print(f"tools/build.py: the {lang} build has no search worker to patch")
            return 1
        searchpatch.add_labels(site)
    if final.exists():
        shutil.rmtree(final)
    shutil.copytree(out, final)
    return 0


def sync_dir(dest: Path, *sources: tuple[Path, str]) -> None:
    """Make dest hold the files of the sources, each given as (folder, the
    folder inside dest it fills; "" for dest itself): copy what is new or
    changed (size or modified time), remove what is gone. A later source wins
    when two hold the same path."""
    dest.mkdir(parents=True, exist_ok=True)
    wanted: dict[Path, Path] = {}
    for folder, inside in sources:
        for p in folder.rglob("*"):
            if p.is_file():
                wanted[Path(inside) / p.relative_to(folder)] = p
    for rel, a in wanted.items():
        b = dest / rel
        if not b.is_file() or (a.stat().st_size, a.stat().st_mtime_ns) != (b.stat().st_size, b.stat().st_mtime_ns):
            b.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(a, b)
    for p in sorted(dest.rglob("*"), reverse=True):
        rel = p.relative_to(dest)
        if p.is_file() and rel not in wanted:
            p.unlink()
        elif p.is_dir() and not any(p.iterdir()):
            p.rmdir()


def serve_docs_dir(src: Path, lang: str) -> Path:
    """The preview's docs folder: docs/<lang> and the shared docs/assets/, as
    in the built site. Called again, it brings the folder up to date."""
    docs = src / SERVE_DIR / lang / "docs"
    sources = [(src / "docs" / lang, "")]
    if (src / "docs" / "assets").is_dir():
        sources.append((src / "docs" / "assets", "assets"))
    sync_dir(docs, *sources)
    return docs


def serve_config(src: Path, lang: str) -> Path:
    """Write the preview's config for one language and return its path. The
    preview serves that one language at the root, so its language menu lists
    only it: the other options would open addresses the preview does not serve,
    and the home page would redirect to one of them."""
    spec = configs(src)[lang]
    cfg = dict(spec["config"])
    extra = dict(cfg["extra"])
    extra["alternate"] = [dict(a, link="/") for a in extra["alternate"] if a["lang"] == lang]
    cfg["extra"] = extra
    docs = serve_docs_dir(src, lang)
    return write_config(src, lang, cfg, src / SERVE_DIR / lang / "site", docs)


def serve(src: Path, lang: str) -> int:
    cfg = serve_config(src, lang)
    proc = subprocess.Popen(zensical_cmd() + ["serve", "-f", str(cfg)], cwd=src)
    try:
        while proc.poll() is None:
            time.sleep(1)
            serve_docs_dir(src, lang)  # an edited page reaches the preview
            try:
                searchpatch.patch_site(src / SERVE_DIR / lang / "site")  # the search ranking, once the build has written the worker
                searchpatch.add_labels(src / SERVE_DIR / lang / "site")
            except (OSError, RuntimeError, ValueError):
                pass
    except KeyboardInterrupt:
        proc.terminate()
    return proc.wait()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(ROOT))
    ap.add_argument("--out")
    ap.add_argument("--serve", metavar="LANG")
    ap.add_argument("--show-screenshots", action="store_true",
                    help="keep the unfilled screenshot boxes in the build")
    a = ap.parse_args()
    src = Path(a.src).resolve()
    if a.serve:
        return serve(src, a.serve)
    return build(src, Path(a.out).resolve() if a.out else src / "site", a.show_screenshots)


if __name__ == "__main__":
    sys.exit(main())
