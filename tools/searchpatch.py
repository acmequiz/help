"""Puts tools/search-phrase.js into the theme's search worker, so a typed phrase
finds the place where it appears first (see that file for the ranking).

The worker is one minified file of the theme (zensical-ui), copied into each
built language's assets/javascripts/workers/. Two places of it change, found by
their exact text; when the pinned theme moves and the text is not there, patch()
raises and the build fails (the way the changed template copies fail on a bump:
read the new worker, move the two anchors here, run the tests).
"""
from __future__ import annotations

import json
from html.parser import HTMLParser
from pathlib import Path

NL = chr(10)
SCRIPT = Path(__file__).resolve().parent / "search-phrase.js"
MARK = "acmePhrase"

# Texts of the theme's worker where the ranking is put in.
LOAD = "J=yield Zt(t.data.items,"  # the index as it is loaded
SECOND = "we({handler:Me,size:10}),"  # the pagination plugin: the order is set before it cuts the first ten
FIRST = "plugins:[...e?[Re(e)]:[],le(),ce(),"  # the plugin list: ours reads the typed text first
START = '"use strict";(()=>{'


def patched(text: str) -> str:
    """The worker's text with the phrase ranking in it; raises when the worker is not the one this was written for."""
    if MARK in text:
        return text
    for anchor in (START, LOAD, FIRST, SECOND):
        if text.count(anchor) != 1:
            raise RuntimeError(f"search worker: expected {anchor!r} once, found {text.count(anchor)}; "
                               "the theme's worker changed, so tools/searchpatch.py needs its anchors moved")
    code = SCRIPT.read_text(encoding="utf-8")
    text = text.replace(START, START + code.replace("\r\n", "\n"), 1)
    text = text.replace(LOAD, LOAD.replace("t.data.items", "acmePhrase.load(t.data.items)"), 1)
    text = text.replace(FIRST, FIRST.replace("plugins:[", "plugins:[acmePhrase.first,", 1), 1)
    text = text.replace(SECOND, "acmePhrase.second," + SECOND, 1)
    return text


def patch_site(site: Path) -> int:
    """Patch every search worker under a built site folder (one language); returns how many it changed."""
    n = 0
    for f in sorted((site / "assets" / "javascripts" / "workers").glob("search.*.js")):
        old = f.read_text(encoding="utf-8")
        new = patched(old)
        if new != old:
            f.write_text(new, encoding="utf-8", newline="\n")
            n += 1
    return n


class Labels(HTMLParser):
    """The bold spans of a built page, by section: {anchor id ("" before the first sub-heading): [[label, 1 when a colon follows it]]}.
    The search index keeps only the words of a page, so a bold label can no longer be told from the words around it."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.by: dict[str, list[list]] = {}
        self.at = ""
        self.article = 0
        self.bold: list[str] | None = None
        self.last: list | None = None  # the label that just closed, waiting for the next text

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            self.article += 1
        elif self.article and tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.at = dict(attrs).get("id", "") if tag != "h1" else ""
        elif self.article and tag == "strong":
            self.bold = []
        self.last = None if tag != "strong" else self.last

    def handle_endtag(self, tag):
        if tag == "article":
            self.article -= 1
        elif tag == "strong" and self.bold is not None:
            label = " ".join("".join(self.bold).split())
            self.bold = None
            if label:
                self.last = [label, 0]
                self.by.setdefault(self.at, []).append(self.last)

    def handle_data(self, data):
        if self.bold is not None:
            self.bold.append(data)
        elif self.last is not None:
            self.last[1] = 1 if data.startswith(":") else 0
            self.last = None


def add_labels(site: Path) -> int:
    """Gives every item of the built site's search.json its bold labels (`labels`: [[text, colon follows]]); the
    worker ignores a key it does not know, tools/search-phrase.js reads it. Returns how many items got labels."""
    f = site / "search.json"
    index = json.loads(f.read_text(encoding="utf-8"))
    if any("labels" in item for item in index["items"]):
        return 0  # done already (the preview calls this again and again)
    pages: dict[str, dict[str, list]] = {}
    n = 0
    for item in index["items"]:
        page, _, anchor = item["location"].partition("#")
        if page not in pages:
            html = site / page / "index.html" if page else site / "index.html"
            parser = Labels()
            if html.is_file():
                parser.feed(html.read_text(encoding="utf-8"))
            pages[page] = parser.by
        labels = pages[page].get(anchor)
        if labels:
            item["labels"] = labels
            n += 1
    f.write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")), encoding="utf-8", newline=NL)
    return n
