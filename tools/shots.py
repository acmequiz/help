"""The one reader of the screenshot syntax in the help pages.

A screenshot is either a placeholder, until the picture is taken:

    !!! screenshot "page-what"
        One line: the screen and state the picture shows.

or the picture that replaced it, a line of its own:

    ![what the picture shows](../../assets/en/page-what.png)

The build (tools/build.py: which placeholders the public site leaves out) and
the label check (tools/check_labels.py: pairing, ids, files) both read the
syntax here and nowhere else, so what one accepts the other accepts.

  placeholder_id(line)     the id when the line is a well-formed placeholder
  shots(md, lang)          every placeholder and picture of a page, in order
  malformed_lines(md)      lines that look like a screenshot but are not
  problems(docs, ...)      what is wrong with the screenshots of a docs folder

The placeholder grammar is strict on purpose: `!!!`, one space, `screenshot`,
one space, the id in double quotes, nothing after it. A line such as
`!!!  screenshot "x"` or `!!! screenshot "x" "title"` is not hidden by the
build, so it is a problem here, not a second spelling.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

PLACEHOLDER = re.compile(r'^!!! screenshot "([a-z0-9-]+)"[ \t]*$')
PICTURE = re.compile(r'^!\[[^\]]*\]\(((?:\.\./)*assets/([a-z0-9-]+)/([a-z0-9-]+)\.png)\)[ \t]*$')
# Anything that claims to be a screenshot placeholder, whatever its spelling.
LOOKS_LIKE_PLACEHOLDER = re.compile(r"^\s*!!!\s*screenshot\b", re.I)
# Any image whose address goes into the shared assets folder.
LOOKS_LIKE_PICTURE = re.compile(r"!\[[^\]]*\]\([^)]*\bassets/")


@dataclass(frozen=True)
class Shot:
    id: str
    kind: str      # "placeholder" or "picture"
    line: int      # 1-based
    folder: str    # the language folder under docs/assets/ the picture is (or will be) in
    href: str = ""  # a picture's address as written in the page


def placeholder_id(line: str) -> str | None:
    """The id of a well-formed placeholder line, else None."""
    m = PLACEHOLDER.match(line.rstrip("\r"))
    return m.group(1) if m else None


def shots(md: str, lang: str) -> list[Shot]:
    """The placeholders and pictures of a page written in `lang`, in order.
    A placeholder's folder is the page's language: that is where its picture
    will be put. A picture's id is its file name's stem."""
    out: list[Shot] = []
    for n, line in enumerate(md.split("\n"), 1):
        line = line.rstrip("\r")
        pid = placeholder_id(line)
        if pid is not None:
            out.append(Shot(pid, "placeholder", n, lang))
            continue
        m = PICTURE.match(line)
        if m:
            out.append(Shot(m.group(3), "picture", n, m.group(2), m.group(1)))
    return out


def malformed_lines(md: str) -> list[tuple[int, str]]:
    """(line number, why) for each line that names a screenshot or a picture
    in the shared assets folder but is not in the strict form."""
    out = []
    for n, line in enumerate(md.split("\n"), 1):
        line = line.rstrip("\r")
        if LOOKS_LIKE_PLACEHOLDER.match(line) and placeholder_id(line) is None:
            out.append((n, 'malformed screenshot placeholder (write exactly: !!! screenshot "id")'))
        elif LOOKS_LIKE_PICTURE.search(line) and not PICTURE.match(line):
            out.append((n, "malformed picture (write a line of its own: "
                           "![what it shows](../../assets/<lang>/<id>.png))"))
    return out


def problems(docs: Path, pages: dict[str, dict[str, list[Shot]]], texts: dict[str, dict[str, str]],
             langs: list[str]) -> list[str]:
    """What is wrong with the screenshots of a docs folder, across the whole
    site (a pending page excuses differences between languages, not these):
    - an id used twice in a language (one id is one picture file);
    - a picture of another language's folder, or whose address climbs the wrong
      number of folders from its page, or whose file is missing;
    - a file under docs/assets/<lang>/ that no page uses;
    - a malformed line.
    `pages[lang][rel]` are the page's shots, `texts[lang][rel]` its text."""
    out: list[str] = []
    used: set[Path] = set()
    for lang in langs:
        first: dict[str, str] = {}
        for rel in sorted(pages[lang]):
            show = f"docs/{lang}/{rel}"
            for n, why in malformed_lines(texts[lang][rel]):
                out.append(f"{show}:{n}: {why}")
            for s in pages[lang][rel]:
                if s.id in first:
                    where = "" if first[s.id] == rel else f" (also on docs/{lang}/{first[s.id]})"
                    out.append(f"{show}:{s.line}: screenshot id used twice in {lang}: {s.id}{where}")
                else:
                    first[s.id] = rel
                if s.kind != "picture":
                    continue
                if s.folder != lang:
                    out.append(f"{show}:{s.line}: picture {s.id} is from assets/{s.folder}/, "
                               f"a {lang} page uses assets/{lang}/")
                want = docs / "assets" / s.folder / f"{s.id}.png"
                # The shared assets folder is copied to the root of each language's build, so
                # the address climbs once per folder the page is inside docs/<lang>/.
                right = "../" * rel.count("/") + f"assets/{s.folder}/{s.id}.png"
                if s.href != right:
                    out.append(f"{show}:{s.line}: picture address {s.href} should be {right}")
                if not want.is_file():
                    out.append(f"{show}:{s.line}: picture file missing: docs/assets/{s.folder}/{s.id}.png")
                else:
                    used.add(want.resolve())
    for lang in langs:
        folder = docs / "assets" / lang
        for f in sorted(folder.glob("*")) if folder.is_dir() else []:
            if f.is_file() and f.resolve() not in used:
                out.append(f"docs/assets/{lang}/{f.name}: no page uses this picture file")
    return out
