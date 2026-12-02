"""Check the help pages against each app's own words and ACME's writing rules.

Run from the repo root:  .venv/Scripts/python tools/check_labels.py
Options:
  --ref REF|APP=REF  the git ref to read locale files at: a bare REF is used for
                     every app, APP=REF for that app only and may be repeated
                     (default: each app's ref in tools/apps.json); the files are read with
                     `git show`, so the app's checkout is never changed
  --repo APP=PATH    an app's checkout (default: its repo in tools/apps.json,
                     relative to this repo's folder)
  --docs DIR         the pages folder (default docs/)
  --inside FOLDER    a folder (under each language, e.g. "<app>/<folder>") whose
                     pages may use the words the public pages keep out; used by a
                     private full build, never by this repo
  --files A B        check only these pages (paths under the pages folder); the
                     en/es pairing check still covers the whole site
  -v                 list every label checked

The apps and their locale files are in tools/apps.json. What it checks, in
every page of an app's section (docs/<lang>/<app>/):
1. Labels. Bold text (**...**) is a label from the screen. Each one, split at
   " › " into menu steps, must equal a string of that language's locale files
   (an app with repo null has none yet: any bold there fails). {{placeholders}}
   in a string match any text; <b>-style tags are ignored; curly and straight
   quotes count as the same; a trailing "…", "..." or ":" on either side is
   ignored. Keys go in ++ctrl+k++ or <kbd>, not bold. Exceptions:
   tools/label-exceptions.txt ("lang|text|reason").
2. Writing rules, on every page (tools/rules.py): say AI, never an AI model's
   name; American spelling in English; no word from tools/kept-words.txt
   outside the --inside folders; no link from another page into them.
3. Pairs: every English page has its Spanish page and the reverse, with the
   same screenshots (placeholders and pictures alike: the ids, in the same
   order). tools/shots.py reads the syntax.
4. Screenshots, over the whole site: an id is used once in a language; a
   picture is a file of its page's language (docs/assets/<lang>/<id>.png) that
   exists; every file there is used by a page; a line that looks like a
   placeholder or a picture but is not in the strict form fails.
A page listed in tools/spanish-pending.txt (English-only work until the Spanish
pass) may lack its Spanish page, or differ from it in screenshots,
and its existing Spanish page's labels are not checked (the writing rules still
are). A list entry that is not an English page fails. An empty list changes
nothing.
Exits 1 when anything fails.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rules  # noqa: E402
import shots  # noqa: E402
import siteshape  # noqa: E402

ROOT = siteshape.ROOT


def git_show(repo: Path, ref: str, path: str) -> str:
    out = subprocess.run(["git", "-C", str(repo), "show", f"{ref}:{path}"],
                         capture_output=True, check=True)
    return out.stdout.decode("utf-8")


def flatten(node, out: list[str]) -> None:
    if isinstance(node, dict):
        for v in node.values():
            flatten(v, out)
    elif isinstance(node, list):
        for v in node:
            flatten(v, out)
    elif isinstance(node, str):
        out.append(node)


def norm(s: str) -> str:
    s = re.sub(r"</?(\d+|b|i|u|strong|em)>", "", s)
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00a0", " ").replace("\u202f", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def trim_end(s: str) -> str:
    return re.sub(r"(\u2026|\.\.\.|:)$", "", s).strip()


class Words:
    def __init__(self, strings: list[str]):
        self.exact: set[str] = set()
        self.patterns: list[re.Pattern] = []
        for raw in strings:
            n = norm(raw)
            if not n:
                continue
            if "{{" in n:
                parts = re.split(r"\{\{[^}]*\}\}", n)
                # A string that is little but placeholders ("{{name}}", "{{a}} · {{b}}")
                # would match any label: it can't vouch for one.
                if len(re.sub(r"[\W_]", "", "".join(parts))) < 3:
                    continue
                rx = ".+?".join(re.escape(trim_end(p) if i == len(parts) - 1 else p)
                                for i, p in enumerate(parts))
                self.patterns.append(re.compile("^" + rx + "$"))
            else:
                self.exact.add(n)
                self.exact.add(trim_end(n))

    def has(self, label: str) -> bool:
        n = norm(label)
        for cand in {n, trim_end(n)}:
            if cand in self.exact:
                return True
            if any(p.match(cand) for p in self.patterns):
                return True
        return False


def load_words(app: dict, repo: Path, ref: str, langs: list[str]) -> tuple[dict[str, Words], str, int]:
    commit = subprocess.run(["git", "-C", str(repo), "rev-parse", "--short", ref],
                            capture_output=True, text=True, check=True).stdout.strip()
    files = subprocess.run(["git", "-C", str(repo), "ls-tree", "-r", "--name-only", ref],
                           capture_output=True, text=True, check=True).stdout.split()
    words, total = {}, 0
    for lang in langs:
        paths = [p.format(lang=lang) for p in app.get("locales", [])]
        if app.get("locale_pattern"):
            rx = re.compile(app["locale_pattern"].replace("{lang}", re.escape(lang)))
            paths += [f for f in files if rx.search(f)]
        strings: list[str] = []
        for p in paths:
            flatten(json.loads(git_show(repo, ref, p)), strings)
        total += len(strings)
        words[lang] = Words(strings)
    return words, commit, total


def load_exceptions() -> set[tuple[str, str]]:
    f = ROOT / "tools" / "label-exceptions.txt"
    out = set()
    if f.exists():
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                lang, text, *_ = line.split("|")
                out.add((lang.strip(), norm(text)))
    return out


def prose(md: str) -> str:
    """The page without code, HTML comments and link targets, line numbers kept."""
    md = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), md, flags=re.S)
    md = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), md, flags=re.S)
    md = re.sub(r"`[^`\n]*`", "", md)
    md = re.sub(r"\]\([^)]*\)", "]", md)
    return md


def missing_pages(pages: dict[str, list[str]], pending: frozenset[str] = frozenset(),
                  default: str = "en") -> list[str]:
    """A page in one language with no page at the same path in another. A
    pending page that exists in the default language may lack one in the
    others."""
    out = []
    for rel in sorted({r for rels in pages.values() for r in rels}):
        have = next(lang for lang, rels in pages.items() if rel in rels)
        late = rel in pending and rel in pages.get(default, [])
        out += [f"docs/{have}/{rel}: no {lang} page with the same path"
                for lang, rels in pages.items() if rel not in rels and not late]
    return out


def shot_differences(shots: dict[str, dict[str, list[str]]], default: str, default_name: str,
                     pending: frozenset[str] = frozenset()) -> list[str]:
    """Screenshot placeholders that differ from the default language's page
    (a pending page excepted)."""
    out = []
    for lang, by_page in shots.items():
        if lang == default:
            continue
        for rel in sorted(set(shots[default]) & set(by_page) - pending):
            if shots[default][rel] != by_page[rel]:
                out.append(f"docs/{lang}/{rel}: screenshot placeholders differ from the {default_name} page "
                           f"({default} {shots[default][rel]}, {lang} {by_page[rel]})")
    return out


def pick_ref(refs: list[str], name: str, apps: dict) -> str:
    """The ref to read an app's locale files at: its own `APP=REF` from --ref, else a bare
    --ref, else the app's ref in apps.json."""
    bare = None
    for r in refs:
        key, sep, val = r.partition("=")
        if sep and key in apps:
            if key == name:
                return val
        elif not sep:
            bare = r
    return bare or apps[name].get("ref", "origin/main")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", action="append", default=[], metavar="REF|APP=REF")
    ap.add_argument("--repo", action="append", default=[], metavar="APP=PATH")
    ap.add_argument("--docs", default=str(ROOT / "docs"))
    ap.add_argument("--inside", action="append", default=[])
    ap.add_argument("--files", nargs="*")
    ap.add_argument("-v", action="store_true")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        kept = rules.KeptWords()
    except rules.KeptWordsError as e:
        print(e)
        print("FAIL (the list of kept words is not usable, so nothing was checked)")
        return 1
    docs = Path(a.docs).resolve()

    site_langs = siteshape.languages(ROOT)
    langs = siteshape.codes(site_langs)
    default = siteshape.default_language(site_langs)
    apps = siteshape.apps(ROOT)
    repos = {k: (ROOT / v["repo"]).resolve() for k, v in apps.items() if v.get("repo")}
    for item in a.repo:
        name, path = item.split("=", 1)
        repos[name] = Path(path)
    words: dict[str, dict[str, Words]] = {}
    summary: list[str] = []
    for name, repo in repos.items():
        ref = pick_ref(a.ref, name, apps)
        words[name], commit, total = load_words(apps[name], repo, ref, langs)
        summary.append(f"{name} {total} strings at {ref} ({commit})")
    exceptions = load_exceptions()
    pending = siteshape.pending(ROOT)
    inside = [f.strip("/") + "/" for f in a.inside]
    errors: list[str] = []
    labels = 0

    pages = {lang: sorted(p.relative_to(docs / lang).as_posix()
                          for p in (docs / lang).rglob("*.md")) for lang in langs}
    errors += siteshape.pending_problems(ROOT, site_langs)
    errors += missing_pages(pages, pending, default.code)

    selected = None
    if a.files:
        selected = {Path(f).as_posix().removeprefix("docs/") for f in a.files}

    found: dict[str, dict[str, list[shots.Shot]]] = {lang: {} for lang in langs}
    texts: dict[str, dict[str, str]] = {lang: {} for lang in langs}
    for lang in langs:
        for rel in pages[lang]:
            path = docs / lang / rel
            md = path.read_text(encoding="utf-8")
            found[lang][rel] = shots.shots(md, lang)
            texts[lang][rel] = md
            if selected is not None and f"{lang}/{rel}" not in selected:
                continue
            show = f"docs/{lang}/{rel}"
            section = siteshape.page_section(rel)
            is_inside = any(rel.startswith(f) for f in inside)
            text = prose(md)
            lines = text.split("\n")

            def err(i: int, msg: str) -> None:
                errors.append(f"{show}:{i + 1}: {msg}")

            for n, why in rules.page_problems(text, lang, section, kept, inside=is_inside):
                err(n - 1, why)
            # A pending page in another language is behind its English page: its labels wait for the pass.
            behind = lang != default.code and rel in pending
            if section in apps and not behind:
                for i, line in enumerate(lines):
                    for m in re.finditer(r"\*\*(.+?)\*\*", line):
                        for step in m.group(1).split(" › "):
                            labels += 1
                            have = section in words and words[section][lang].has(step)
                            ok = have or (lang, norm(step)) in exceptions
                            if a.v:
                                print(f"{'ok ' if ok else 'BAD'} {show}:{i + 1}: {step}")
                            if not ok:
                                where = (f"the {section} {lang} locale" if section in words else
                                         f"any locale ({section} has none in tools/apps.json)")
                                err(i, f'label not in {where}: "{step}"')
            if not is_inside and inside:
                for i, line in enumerate(md.split("\n")):
                    for m in re.finditer(r"\]\(([^)\s]+)", line):
                        target = (path.parent / m.group(1).split("#")[0]).resolve()
                        if any((docs / lang / f) in target.parents for f in inside):
                            err(i, f"links into an --inside folder: {m.group(1)}")

    # Screenshots are checked over the whole site, like the pairing.
    ids = {lang: {rel: [s.id for s in by_page] for rel, by_page in pages_.items()}
           for lang, pages_ in found.items()}
    errors += shot_differences(ids, default.code, default.name, pending)
    errors += shots.problems(docs, found, texts, langs)

    every = [s for by_page in found[default.code].values() for s in by_page]
    placeholders = sum(s.kind == "placeholder" for s in every)
    pictures = len(every) - placeholders
    counts = ", ".join(f"{lang} {len(pages[lang])}" for lang in langs)
    print(f"Locale strings: {'; '.join(summary)}. Pages: {counts}. "
          f"Labels checked: {labels}. Screenshots: {len(every)} ({placeholders} placeholders, {pictures} pictures)."
          + (f" Pending in {', '.join(c for c in langs if c != default.code)}: {len(pending)} pages." if pending else ""))
    for e in errors:
        print(e)
    print("FAIL" if errors else "PASS", f"({len(errors)} problems)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
