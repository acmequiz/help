"""The shape of the help site, in one place: its languages, its apps (one
section each) and which section a path belongs to.

Everything in tools/ that needs one of these reads it here, so adding a
language is one edit to mkdocs.yml and adding an app is one edit to
tools/apps.json:

  languages(src)           the languages, default first as written in mkdocs.yml
  apps(src)                the app sections from tools/apps.json
  section_of(rel, langs)   (language, section) of a path in the built site
  page_section(rel)        the section of a path inside a language's docs folder

This file is not called site.py on purpose: Python's own `site` module is
already loaded at startup, so `import site` would never reach it.
"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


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


@dataclass(frozen=True)
class Language:
    code: str
    default: bool = False
    name: str = ""
    site_name: str | None = None  # None: the site's own name
    nav_translations: dict[str, str] = field(default_factory=dict)


def load_mkdocs(src: Path = ROOT) -> dict:
    return yaml.load((src / "mkdocs.yml").read_text(encoding="utf-8"), Loader=Loader)


def i18n_block(base: dict) -> dict:
    """The i18n plugin's settings in a loaded mkdocs.yml (where the languages are written)."""
    return next(p["i18n"] for p in base["plugins"] if isinstance(p, dict) and "i18n" in p)


def languages(src: Path = ROOT, base: dict | None = None) -> list[Language]:
    """The languages of mkdocs.yml, in the order written there."""
    base = base or load_mkdocs(src)
    return [Language(code=s["locale"], default=bool(s.get("default")), name=s.get("name", s["locale"]),
                     site_name=s.get("site_name"), nav_translations=dict(s.get("nav_translations") or {}))
            for s in i18n_block(base)["languages"]]


def codes(langs: list[Language]) -> list[str]:
    return [lang.code for lang in langs]


def default_language(langs: list[Language]) -> Language:
    return next((lang for lang in langs if lang.default), langs[0])


def apps(src: Path = ROOT) -> dict[str, dict]:
    """The app sections of tools/apps.json (entries starting with _ are notes)."""
    data = json.loads((src / "tools" / "apps.json").read_text(encoding="utf-8"))
    return {k: v for k, v in data.items() if not k.startswith("_")}


def page_section(rel: str) -> str:
    """The section of a path inside a language's folder: its first folder, or
    "" for a file at the top."""
    parts = rel.split("/")
    return parts[0] if len(parts) > 1 else ""


def section_of(rel: str, langs: list[Language]) -> tuple[str, str]:
    """(language, section) of a path in the built site: the default language
    sits at the root, each other language in its own folder."""
    parts = rel.split("/")
    default = default_language(langs).code
    for lang in langs:
        if not lang.default and parts and parts[0] == lang.code:
            return lang.code, page_section("/".join(parts[1:]))
    return default, page_section(rel)
