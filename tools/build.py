"""Build ACME Help with Zensical: one build per language, English at the site
root and Spanish under es/, with a language menu to the other language's home.

Run from the repo root:
  .venv/Scripts/python tools/build.py                  build every language into site/
  .venv/Scripts/python tools/build.py --out DIR        build into DIR instead
  .venv/Scripts/python tools/build.py --serve es       preview one language (http://127.0.0.1:8000)
  .venv/Scripts/python tools/build.py --src DIR        build another copy of this repo (the leak
                                                       check builds the tree a push would send)

mkdocs.yml stays the one source for the nav, the theme settings and the Spanish
nav labels (the i18n plugin's nav_translations), so the Material build of
mkdocs.yml keeps working as the fallback. Zensical runs neither that plugin nor
hooks, so this script writes one Zensical config per language,
<src>/.zensical-<lang>.yml (not committed), with docs_dir docs/<lang>, the nav with that language's labels,
theme.language, the section header names from tools/apps.json, the language
menu, and overrides-zensical as the theme's custom_dir. The shared
docs/assets/ folder is copied into each language's build. Every build is strict.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LANG_NAMES = {"en": "English", "es": "Español"}


class Loader(yaml.SafeLoader):
    pass


def _env(loader: Loader, node: yaml.Node):
    """MkDocs' !ENV [NAME, default]: the variable's value, else the default."""
    items = loader.construct_sequence(node) if isinstance(node, yaml.SequenceNode) else [loader.construct_scalar(node)]
    *names, default = items if len(items) > 1 else (items + [None])
    for n in names:
        if os.environ.get(n):
            return os.environ[n]
    return default


Loader.add_constructor("!ENV", _env)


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


def configs(src: Path) -> dict[str, dict]:
    base = yaml.load((src / "mkdocs.yml").read_text(encoding="utf-8"), Loader=Loader)
    apps = json.loads((src / "tools" / "apps.json").read_text(encoding="utf-8"))
    sections = {k: v["header"] for k, v in apps.items() if not k.startswith("_")}
    sections_short = {k: v["header_short"] for k, v in apps.items() if not k.startswith("_") and v.get("header_short")}
    i18n = next(p["i18n"] for p in base["plugins"] if isinstance(p, dict) and "i18n" in p)
    site_url = (base.get("site_url") or "").rstrip("/")
    out: dict[str, dict] = {}
    for spec in i18n["languages"]:
        lang = spec["locale"]
        cfg = {k: v for k, v in base.items() if k not in ("plugins", "hooks", "nav", "docs_dir", "site_dir")}
        cfg["site_name"] = spec.get("site_name", base["site_name"])
        if site_url:
            cfg["site_url"] = f"{site_url}/" if spec.get("default") else f"{site_url}/{lang}/"
        cfg["docs_dir"] = f"docs/{lang}"  # paths relative to the config, at the root of src
        theme = dict(base["theme"])
        theme.pop("name", None)
        theme["variant"] = "modern"
        theme["language"] = lang
        theme["custom_dir"] = "overrides-zensical"
        cfg["theme"] = theme
        extra = dict(base.get("extra") or {})
        extra["sections"] = sections
        extra["sections_short"] = sections_short
        cfg["extra_javascript"] = list(base.get("extra_javascript") or []) + ["assets/search-close.js"]
        extra["alternate"] = [
            {"name": LANG_NAMES.get(s["locale"], s.get("name", s["locale"])),
             "link": "/" if s.get("default") else f"/{s['locale']}/", "lang": s["locale"]}
            for s in i18n["languages"]]
        cfg["extra"] = extra
        cfg["plugins"] = ["search"]
        cfg["nav"] = translate_nav(base["nav"], spec.get("nav_translations", {}))
        out[lang] = {"config": cfg, "default": bool(spec.get("default"))}
    return out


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


def write_config(src: Path, lang: str, cfg: dict, site_dir: Path) -> Path:
    cfg = dict(cfg, site_dir=site_dir.relative_to(src).as_posix())
    # Zensical wants docs_dir and site_dir inside the config file's folder.
    path = src / f".zensical-{lang}.yml"
    path.write_text("# Written by tools/build.py from mkdocs.yml: do not edit.\n"
                    + yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return path


def zensical(*args: str, cwd: Path) -> int:
    exe = Path(sys.executable).with_name("zensical.exe" if os.name == "nt" else "zensical")
    cmd = [str(exe)] if exe.exists() else [sys.executable, "-m", "zensical"]
    return subprocess.run(cmd + list(args), cwd=cwd).returncode


def build(src: Path, out: Path) -> int:
    langs = configs(src)
    final, out = out, src / "site"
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
        cfg = write_config(src, lang, spec["config"], site)
        code = zensical("build", "--clean", "--strict", "-f", str(cfg), cwd=src)
        if code != 0:
            print(f"tools/build.py: the {lang} build failed (exit {code})")
            return code
        assets = src / "docs" / "assets"
        if assets.is_dir():
            shutil.copytree(assets, site / "assets", dirs_exist_ok=True)
    if final != out:
        if final.exists():
            shutil.rmtree(final)
        shutil.copytree(out, final)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(ROOT))
    ap.add_argument("--out")
    ap.add_argument("--serve", metavar="LANG")
    a = ap.parse_args()
    src = Path(a.src).resolve()
    if a.serve:
        spec = configs(src)[a.serve]
        cfg = write_config(src, a.serve, spec["config"], src / "site")
        return zensical("serve", "-f", str(cfg), cwd=src)
    return build(src, Path(a.out).resolve() if a.out else src / "site")


if __name__ == "__main__":
    sys.exit(main())
