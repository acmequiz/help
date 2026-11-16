"""Refuse anything that would publish ACME-only text from this public repo.

This repo is public: every file in every commit can be read, and the site is
built from it. ACME's own pages live only in the private repo
acmequiz/help-acme. This check runs before every push (the pre-push hook in
.githooks/) and again in CI (.github/workflows/check.yml).

Run from the repo root:
  .venv/Scripts/python tools/check_public.py              the working tree, then a strict build of it
  .venv/Scripts/python tools/check_public.py --history    every commit on every ref, then a strict build
                                                          of HEAD (CI runs this)
  .venv/Scripts/python tools/check_public.py --pre-push   the commits a push would send (git passes the
                                                          refs on stdin), then a strict build of each tip
  .venv/Scripts/python tools/check_public.py --site DIR   an already built site
  .venv/Scripts/python tools/check_public.py --hash-term "category|words"
                                                          print the line a term has in tools/kept-words.txt
                                                          (to add a term, use ACME's private list: see rules.py)

What it checks (rules in tools/rules.py):
1. Every file, in every commit checked, and each commit message: no ACME-only
   folder in a path or in the text, no ACME-only heading, no path on ACME's
   machines or the editor's test site, no secret-shaped string, no email
   address but ACME's public contact (and example.com/.org/.net), and no
   word from tools/kept-words.txt (organizations' names, internal tools).
2. Every page (docs/<lang>/...): the writing rules too: no AI model's name,
   American spelling in English, and the kept words of every category.
3. Every commit checked: its author and committer addresses are GitHub's
   no-reply ones, so no one's own address is published with the history. Its
   message may name only those, ACME's public contact and the AI co-author
   line. Every other address fails, and so does a co-author line with no
   address that can be read.
4. The built site (tools/build.py: Zensical, one build per language, English
   at the root and each other language in its folder), its sitemaps and
   search indexes included: the same as 1 and 2, so nothing reaches the site
   through the theme, the nav or the config. The build is strict: a broken
   link or anchor, a page missing from the nav or a nav entry with no page
   fails.
5. Every ref the history holds or a push sends points at a commit. An annotated
   tag (its message and tagger are not in any commit) and a ref on a tree or a
   blob are refused, because this check does not read them. A lightweight tag
   on a commit is fine: the commit is read.
A file is read only if file_kind() says it is text. A known binary type (a
picture or a font) is left out; anything else is refused, because a check that
did not read a file must not pass it. A new text type joins TEXT_EXT only if
it belongs in this public repo.
Exits 1 when anything fails. In CI the matched words are not printed, in a
reason or in a path: a path that holds one is replaced by a short hash.
"""
from __future__ import annotations

import argparse
import functools
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rules  # noqa: E402
import siteshape  # noqa: E402

ROOT = rules.ROOT
ZERO = "0" * 40
PAGE = re.compile(r"^docs/([a-z]{2})/(.+\.md)$")
# The theme's own scripts and styles, in each language's build. Files from
# docs/ are still checked as repo files (1 above).
SKIP_SITE = re.compile(r"^(?:[a-z]{2}/)?assets/(?:javascripts|stylesheets)/")
TEXT_EXT = {".md", ".yml", ".yaml", ".txt", ".py", ".css", ".html", ".js", ".json", ".xml",
            ".toml", ".cfg", ".ini", ".sh", ".svg", ""}
BINARY_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".woff", ".woff2"}
REFUSED = "a file this check cannot read (an unknown file type, or not UTF-8 text)"
# GitHub's no-reply addresses: a person's or a bot's, and the one GitHub signs
# the commits it makes itself with (a merge, an edit on the site).
NOREPLY = re.compile(r"[^@\s]+@users\.noreply\.github\.com|noreply@github\.com")
# The only line that may name the AI's address, and only as the whole line.
AI_COAUTHOR = re.compile(r"\s*co-authored-by:\s*claude\b[^<>@]*<noreply@anthropic\.com>\s*", re.I)
COAUTHOR = re.compile(r"\s*co-authored-by:", re.I)


def is_utf8_text(data: bytes) -> bool:
    if b"\0" in data:
        return False
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return False
    return True


def file_kind(path: str, data: bytes) -> str:
    """How the check treats a file: "text" (read it), "binary" (a picture or
    font: leave it out) or "refused" (a problem). The one place that decides;
    it fails closed. A file under a binary type that is really text is read."""
    suffix = Path(path).suffix.lower()
    if suffix not in TEXT_EXT and suffix not in BINARY_EXT:
        return "refused"
    if is_utf8_text(data):
        return "text"
    return "binary" if suffix in BINARY_EXT else "refused"


class Report:
    def __init__(self) -> None:
        self.problems: list[str] = []
        self.quiet = bool(os.environ.get("CI"))

    def add(self, kept: rules.KeptWords, where: str, line: int, why: str) -> None:
        if self.quiet:
            why = re.sub(r' \("[^"]*"\)', "", why)
            why = re.sub(r" \([^)]*@[^)]*\)", "", why)
            if rules.leak_problems(where, kept):
                where = "hidden-path-" + hashlib.sha256(where.encode("utf-8")).hexdigest()[:12]
        self.problems.append(f"{where}:{line}: {why}")


def git(*args: str, input: bytes | None = None, repo: Path = ROOT) -> bytes:
    return subprocess.run(["git", "-C", str(repo), *args], input=input,
                          capture_output=True, check=True).stdout


@functools.lru_cache(maxsize=None)
def site_languages(root: Path) -> list[siteshape.Language]:
    return siteshape.languages(root)


def section_of(rel: str, langs: list[siteshape.Language] | None = None) -> tuple[str, str]:
    """(language, section) of a path in the built site; the languages are
    those of mkdocs.yml (tools/siteshape.py), of the tree being checked when
    langs is given, else of this checkout."""
    return siteshape.section_of(rel, langs or site_languages(ROOT))


def read_text(rep: Report, kept: rules.KeptWords, where: str, path: str, data: bytes) -> str | None:
    """The file's text, or None when there is none to check (a refused file is a problem)."""
    kind = file_kind(path, data)
    if kind == "refused":
        rep.add(kept, where, 0, REFUSED)
    return data.decode("utf-8") if kind == "text" else None


def check_file(rep: Report, kept: rules.KeptWords, path: str, data: bytes) -> None:
    if any(seg.lower() == "acme" for seg in path.split("/")[:-1]):
        rep.add(kept, path, 0, "an ACME-only folder (the private pages)")
    for n, why in rules.leak_problems(path, kept, emails=False):
        rep.add(kept, path, 0, f"file name: {why}")
    text = read_text(rep, kept, path, path, data)
    if text is None:
        return
    m = PAGE.match(path)
    if m:
        lang, rel = m.groups()
        problems = rules.all_problems(text, lang, siteshape.page_section(rel), kept)
    else:
        problems = rules.leak_problems(text, kept)
    for n, why in problems:
        rep.add(kept, path, n, why)


def is_noreply(address: str) -> bool:
    return bool(NOREPLY.fullmatch(address))


def message_address_problems(msg: str) -> list[tuple[int, str]]:
    """The addresses a commit message may not name. A message goes out with
    the history, so it is held to the no-reply forms, ACME's public contact
    and the AI co-author line; not to the wider list a file may use."""
    out: list[tuple[int, str]] = []
    for n, line in enumerate(msg.split("\n"), 1):
        if AI_COAUTHOR.fullmatch(line):
            continue
        found = [m.group(0) for m in rules.EMAIL.finditer(line)]
        if COAUTHOR.match(line) and not found:
            out.append((n, "a co-author line with no address that can be read"))
        for address in found:
            if not is_noreply(address) and address.lower() != rules.PUBLIC_CONTACT:
                out.append((n, f"an email address ({address})"))
    return out


def check_message(rep: Report, kept: rules.KeptWords, sha: str, msg: str) -> None:
    for n, why in rules.leak_problems(msg, kept, emails=False) + message_address_problems(msg):
        rep.add(kept, f"commit {sha[:9]} message", n, why)


def check_addresses(rep: Report, kept: rules.KeptWords, sha: str, author: str, committer: str) -> None:
    for who, address in (("author", author), ("committer", committer)):
        if not is_noreply(address):
            rep.add(kept, f"commit {sha[:9]} {who}", 0, f"not GitHub's no-reply address ({address})")


def read_blobs(shas: list[str], repo: Path = ROOT) -> dict[str, bytes]:
    out: dict[str, bytes] = {}
    if not shas:
        return out
    raw = git("cat-file", "--batch", input=("\n".join(shas) + "\n").encode(), repo=repo)
    i = 0
    while i < len(raw):
        nl = raw.index(b"\n", i)
        sha, _type, size = raw[i:nl].decode().split()
        start = nl + 1
        out[sha] = raw[start:start + int(size)]
        i = start + int(size) + 1
    return out


def tree_files(commit: str, repo: Path = ROOT) -> list[tuple[str, str]]:
    """(blob sha, path) of every file in a commit."""
    files = []
    for entry in git("ls-tree", "-r", "-z", "--full-tree", commit, repo=repo).split(b"\0"):
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        _mode, kind, sha = meta.decode().split()
        if kind == "blob":
            files.append((sha, path.decode("utf-8")))
    return files


def check_commits(rep: Report, kept: rules.KeptWords, commits: list[str], repo: Path = ROOT) -> None:
    seen: set[tuple[str, str]] = set()
    for c in commits:
        files = [f for f in tree_files(c, repo) if f not in seen]
        blobs = read_blobs(sorted({sha for sha, _ in files}), repo)
        for sha, path in files:
            seen.add((sha, path))
            check_file(rep, kept, path, blobs[sha])
        fields = git("log", "-1", "--format=%ae%x00%ce%x00%B", c, repo=repo).decode("utf-8", errors="replace")
        author, committer, message = fields.split("\0", 2)
        check_addresses(rep, kept, c, author, committer)
        check_message(rep, kept, c, message)


def export_tree(commit: str, dest: Path, repo: Path = ROOT) -> None:
    files = tree_files(commit, repo)
    blobs = read_blobs(sorted({sha for sha, _ in files}), repo)
    for sha, path in files:
        p = dest / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(blobs[sha])


def build(rep: Report, kept: rules.KeptWords, src: Path, out: Path) -> bool:
    """The tree's own tools/build.py: Zensical, strict, every language."""
    r = subprocess.run([sys.executable, str(src / "tools" / "build.py"), "--src", str(src), "--out", str(out)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=src)
    if r.returncode != 0:
        lines = (r.stdout + r.stderr).strip().splitlines()[-15:]
        if rep.quiet:  # a build error can name the page or quote the word
            lines = ["(a line hidden in quiet mode)" if rules.leak_problems(x, kept) else x for x in lines]
        tail = "\n".join(lines)
        rep.problems.append(f"the strict build failed:\n{tail}")
        return False
    return True


def check_site(rep: Report, kept: rules.KeptWords, site: Path, label: str = "site",
               langs: list[siteshape.Language] | None = None) -> int:
    """Check every file of a built site. A missing or empty folder, or one
    without a home page, fails: a check that saw nothing must not pass. langs
    are the languages of the tree the site was built from (default: this checkout's)."""
    count = 0
    if not site.is_dir():
        rep.problems.append(f"{label}: no built site at {site}")
        return 0
    if not (site / "index.html").is_file():
        rep.problems.append(f"{label}: no index.html at the site's root")
    for f in sorted(site.rglob("*")):
        rel = f.relative_to(site).as_posix()
        if not f.is_file() or SKIP_SITE.search(rel):
            continue
        where = f"{label}/{rel}"
        text = read_text(rep, kept, where, rel, f.read_bytes())
        if text is None:
            continue
        count += 1
        lang, section = section_of(rel, langs)
        if f.suffix == ".html":
            for n, why in rules.all_problems(text, lang, section, kept, visible=rules.html_text(text)):
                rep.add(kept, where, n, why)
        elif f.name in ("search.json", "search_index.json"):
            for n, why in rules.leak_problems(text, kept):
                rep.add(kept, where, n, why)
            # Zensical: {"items": [...]}, locations relative to that language's build.
            index = json.loads(text)
            for d in index.get("items", []):
                dsec = section_of(d.get("location", ""), langs)[1]
                dlang = lang
                body = rules.html_text(f"{d.get('title', '')}\n{d.get('text', '')}")
                for n, why in rules.page_problems(body, dlang, dsec, kept):
                    rep.add(kept, f"{where} ({d.get('location', '')})", n, why)
        else:
            for n, why in rules.all_problems(text, lang, section, kept):
                rep.add(kept, where, n, why)
    if count == 0:
        rep.problems.append(f"{label}: no files to check in {site}")
    return count


def build_and_check(rep: Report, kept: rules.KeptWords, src: Path, label: str) -> None:
    with tempfile.TemporaryDirectory(prefix="help-site-") as tmp:
        out = Path(tmp) / "site"
        if build(rep, kept, src, out):
            n = check_site(rep, kept, out, label, siteshape.languages(src))
            print(f"Built {label}: {n} files checked.")


def not_a_commit(kind: str) -> str:
    return (f"this ref points at a {kind}, not a commit: annotated tags and refs on a tree or a blob "
            "are refused, because this check does not read them")


def ref_name_problems(rep: Report, kept: rules.KeptWords, ref: str) -> None:
    """A branch or tag name is public too: it gets the leak rules, like a path."""
    for _n, why in rules.leak_problems(ref, kept):
        rep.add(kept, ref, 0, f"ref name: {why}")


def refused_refs(rep: Report, kept: rules.KeptWords, repo: Path = ROOT) -> None:
    """Every ref in the repo must point at a commit."""
    for line in git("for-each-ref", "--format=%(objecttype) %(refname)", repo=repo).decode().splitlines():
        kind, ref = line.split(" ", 1)
        ref_name_problems(rep, kept, ref)
        if kind != "commit":
            rep.add(kept, ref, 0, not_a_commit(kind))


def refused_pushed_refs(rep: Report, kept: rules.KeptWords, stdin: str, repo: Path = ROOT) -> None:
    """Every ref a push would send must point at a commit."""
    for line in stdin.splitlines():
        parts = line.split()
        if len(parts) != 4 or parts[1] == ZERO:
            continue
        ref_name_problems(rep, kept, parts[2])  # the name that reaches GitHub, not the local one
        kind = git("cat-file", "-t", parts[1], repo=repo).decode().strip()
        if kind != "commit":
            rep.add(kept, parts[0], 0, not_a_commit(kind))


def pushed_commits(stdin: str, repo: Path = ROOT) -> tuple[list[str], list[str]]:
    commits: list[str] = []
    tips: list[str] = []
    for line in stdin.splitlines():
        parts = line.split()
        if len(parts) != 4:
            continue
        _lref, lsha, _rref, rsha = parts
        if lsha == ZERO:
            continue  # a branch deletion sends nothing
        rng = [lsha, "--not", "--remotes"] if rsha == ZERO else [f"{rsha}..{lsha}"]
        for c in git("rev-list", "--reverse", *rng, repo=repo).decode().split():
            if c not in commits:
                commits.append(c)
        tips.append(lsha)
    return commits, tips


def check_push(repo: Path, ref_lines: str, kept: rules.KeptWords, rep: Report, build: bool = True) -> None:
    """What a push would send (ref_lines: the refs git passes the hook on
    stdin). build=False leaves out the strict build of each tip. A ref that
    is not a commit stops here: the push is refused and its tree can't be built."""
    refused_pushed_refs(rep, kept, ref_lines, repo)
    if rep.problems:
        return
    commits, tips = pushed_commits(ref_lines, repo)
    check_commits(rep, kept, commits, repo)
    print(f"Pushed commits checked: {len(commits)}.")
    if not build:
        return
    for tip in dict.fromkeys(tips):
        with tempfile.TemporaryDirectory(prefix="help-tree-") as tmp:
            export_tree(tip, Path(tmp), repo)
            build_and_check(rep, kept, Path(tmp), f"site@{tip[:9]}")


def check_history(repo: Path, kept: rules.KeptWords, rep: Report, build: bool = True) -> None:
    """Every commit on every ref, then (build=True) a strict build of HEAD."""
    refused_refs(rep, kept, repo)
    commits = git("rev-list", "--all", repo=repo).decode().split()
    check_commits(rep, kept, commits, repo)
    print(f"Commits checked: {len(commits)} (every ref).")
    if not build:
        return
    with tempfile.TemporaryDirectory(prefix="help-tree-") as tmp:
        export_tree("HEAD", Path(tmp), repo)
        build_and_check(rep, kept, Path(tmp), "site@HEAD")


def check_working_tree(repo: Path, kept: rules.KeptWords, rep: Report, build: bool = True) -> None:
    """The working tree's tracked and new files, then (build=True) a strict build of it."""
    files = git("ls-files", "-co", "--exclude-standard", "-z", repo=repo).decode("utf-8").split("\0")
    files = [f for f in files if f and (repo / f).is_file()]
    for f in files:
        check_file(rep, kept, f, (repo / f).read_bytes())
    print(f"Working tree: {len(files)} files checked.")
    if build:
        build_and_check(rep, kept, repo, "site")


def main() -> int:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--history", action="store_true")
    mode.add_argument("--pre-push", nargs="*", metavar="ARG")
    mode.add_argument("--site")
    mode.add_argument("--hash-term")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    if a.hash_term:
        cat, words = a.hash_term.split("|", 1)
        print(f"{cat.strip()} {rules.term_hash(words)}")
        return 0

    try:
        kept = rules.KeptWords()
    except rules.KeptWordsError as e:
        print(e)
        print("FAIL (the list of kept words is not usable, so nothing was checked)")
        return 1
    rep = Report()
    if a.site:
        n = check_site(rep, kept, Path(a.site))
        print(f"Site: {n} files checked.")
    elif a.pre_push is not None:
        check_push(ROOT, sys.stdin.read(), kept, rep)
    elif a.history:
        check_history(ROOT, kept, rep)
    else:
        check_working_tree(ROOT, kept, rep)

    for p in rep.problems:
        print(p)
    print("FAIL" if rep.problems else "PASS", f"({len(rep.problems)} problems)")
    if rep.problems and a.pre_push is not None:
        print("Push refused: ACME-only text would be published. ACME's pages belong in acmequiz/help-acme.")
    return 1 if rep.problems else 0


if __name__ == "__main__":
    sys.exit(main())
