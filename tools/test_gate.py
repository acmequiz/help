"""Tests for the git path of check_public.py: what a push or the history check reads.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_gate.py
Each test makes its own temporary git repo. The samples that should fail are
put together at run time, so this file itself passes the leak check. Reports
set quiet themselves: CI turns it on by default.
"""
from __future__ import annotations

import contextlib
import inspect
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_public  # noqa: E402
import rules  # noqa: E402
from test_checks import kept_with  # noqa: E402

ZERO = check_public.ZERO
ORG = "Zork " + "Fellowship"
TOOL = "Frob" + "tool"
PRIVATE = "acme"
GMAIL = "someone" + "@" + "gmail.com"
NOREPLY_DOMAIN = "users.noreply." + "github.com"
NOREPLY = "12345+help-test" + "@" + NOREPLY_DOMAIN
WEB_FLOW = "noreply" + "@" + "github.com"
AI_ADDRESS = "noreply" + "@" + "anthropic.com"
AI_LINE = f"Co-Authored-By: Claude Opus 5.5 <{AI_ADDRESS}>"
PUBLIC_CONTACT = "support" + "@" + "acmequiz.com"
BAD_PAGE = f"Ask the {ORG} first.\n"
CLEAN_PAGE = "Choose Save.\n"
BINARY = b"\x89PNG\r\n\x1a\n\0\n" + BAD_PAGE.encode() + b"\n\0tail\n"


def kept_words() -> rules.KeptWords:
    return kept_with(("org", ORG), ("inside", TOOL))


class GateCase(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(prefix="help-gate-")
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.sh("init", "-q", "-b", "main")
        for key, value in [("user.name", "Help Test"), ("user.email", NOREPLY),
                           ("commit.gpgsign", "false"), ("core.autocrlf", "false"), ("core.hooksPath", "no-hooks")]:
            self.sh("config", key, value)
        self.n = 0

    def sh(self, *args: str, env: dict[str, str] | None = None) -> str:
        return subprocess.run(["git", "-C", str(self.repo), *args], capture_output=True, text=True,
                              encoding="utf-8", check=True, env={**os.environ, **(env or {})}).stdout.strip()

    def commit(self, files: dict[str, bytes | str | None] | None = None, message: str = "",
               author: str | None = None, committer: str | None = None) -> str:
        """Commit these files (None removes one) and return the commit's sha.
        author and committer replace that address on this commit only."""
        self.n += 1
        env = {}
        if author is not None:
            env["GIT_AUTHOR_EMAIL"] = author
        if committer is not None:
            env["GIT_COMMITTER_EMAIL"] = committer
        for path, data in (files or {}).items():
            p = self.repo / path
            if data is None:
                p.unlink()
                continue
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data.encode() if isinstance(data, str) else data)
        self.sh("add", "-A")
        self.sh("commit", "-q", "--allow-empty", "-m", message or f"Change {self.n}", env=env)
        return self.sh("rev-parse", "HEAD")

    def on_remote(self, sha: str, name: str = "origin/main") -> None:
        self.sh("update-ref", f"refs/remotes/{name}", sha)

    def report(self, quiet: bool = False) -> check_public.Report:
        rep = check_public.Report()
        rep.quiet = quiet
        return rep

    def push(self, *lines: str, quiet: bool = False) -> list[str]:
        """The problems check_push finds for these ref lines, without the build."""
        rep = self.report(quiet)
        with contextlib.redirect_stdout(io.StringIO()):
            check_public.check_push(self.repo, "".join(f"{x}\n" for x in lines), kept_words(), rep, build=False)
        return rep.problems

    def history(self) -> list[str]:
        rep = self.report()
        with contextlib.redirect_stdout(io.StringIO()):
            check_public.check_history(self.repo, kept_words(), rep, build=False)
        return rep.problems

    def pushed(self, *lines: str) -> tuple[list[str], list[str]]:
        return check_public.pushed_commits("".join(f"{x}\n" for x in lines), self.repo)


def new_branch(sha: str, name: str = "main") -> str:
    return f"refs/heads/{name} {sha} refs/heads/{name} {ZERO}"


def update(old: str, new: str, name: str = "main") -> str:
    return f"refs/heads/{name} {new} refs/heads/{name} {old}"


class WhatIsRead(GateCase):
    def test_clean_commits_pass(self):
        tip = self.commit({"docs/en/a.md": CLEAN_PAGE})
        self.assertEqual(self.push(new_branch(tip)), [])
        self.assertEqual(self.history(), [])

    def test_a_file_planted_in_a_middle_commit_and_removed_later_fails(self):
        self.commit({"docs/en/a.md": CLEAN_PAGE})
        self.commit({"notes.txt": BAD_PAGE})
        tip = self.commit({"notes.txt": None})
        self.assertNotIn("notes.txt", self.sh("ls-tree", "-r", "--name-only", tip))
        self.assertEqual(self.push(new_branch(tip)), [f'notes.txt:1: names an organization ("{ORG.lower()}")'])
        self.assertEqual(self.history(), [f'notes.txt:1: names an organization ("{ORG.lower()}")'])

    def test_a_bad_commit_message_fails(self):
        tip = self.commit({"docs/en/a.md": CLEAN_PAGE}, message=f"Change\n\nFrom the {TOOL} run.")
        self.assertEqual(self.push(new_branch(tip)),
                         [f'commit {tip[:9]} message:3: uses a word kept inside ACME ("{TOOL.lower()}")'])
        self.assertEqual(len(self.history()), 1)

    def test_a_bad_commit_message_in_a_middle_commit_fails(self):
        self.commit({"a.md": CLEAN_PAGE})
        middle = self.commit({"b.md": CLEAN_PAGE}, message=f"See {PRIVATE}" + "/console")
        tip = self.commit({"c.md": CLEAN_PAGE})
        self.assertEqual([p.split(":")[0] for p in self.push(new_branch(tip))], [f"commit {middle[:9]} message"])

    def test_a_bad_file_name_fails(self):
        tip = self.commit({f"docs/en/{TOOL}.md": CLEAN_PAGE})
        self.assertEqual(self.push(new_branch(tip)),
                         [f'docs/en/{TOOL}.md:0: file name: uses a word kept inside ACME ("{TOOL.lower()}")'])

    def test_a_private_folder_in_a_path_fails(self):
        why = "an ACME-only folder (the private pages)"
        for top, folder in (("one", PRIVATE), ("two", PRIVATE.upper())):
            with self.subTest(folder):
                path = f"{top}/{folder}/a.md"
                tip = self.commit({path: CLEAN_PAGE})
                self.assertIn(f"{path}:0: {why}", self.push(new_branch(tip)))

    def test_a_folder_that_only_starts_with_the_word_passes(self):
        tip = self.commit({f"docs/en/{PRIVATE}-guide/a.md": CLEAN_PAGE})
        self.assertEqual(self.push(new_branch(tip)), [])

    def test_a_known_binary_type_is_skipped(self):
        for name in ("docs/en/picture.png", "docs/en/photo.JPG", "docs/assets/icon.ico", "docs/assets/font.woff2"):
            with self.subTest(name):
                tip = self.commit({name: BINARY})
                self.assertEqual(self.push(new_branch(tip)), [])
                self.commit({name: None})

    def test_a_file_of_an_unknown_type_with_a_kept_word_fails(self):
        for name in ("roster.csv", "extra.tsv", "notes.log", "ROSTER.CSV"):
            with self.subTest(name):
                path = f"docs/assets/{name}"
                tip = self.commit({path: BAD_PAGE})
                self.assertEqual(self.push(new_branch(tip)), [f"{path}:0: {check_public.REFUSED}"])
                self.assertIn(f"{path}:0: {check_public.REFUSED}", self.history())
                self.on_remote(self.commit({path: None}))

    def test_a_file_of_an_unknown_type_fails_even_with_no_kept_word(self):
        path = "docs/assets/names.csv"
        tip = self.commit({path: "Ann,12\nBen,13\n"})
        self.assertEqual(self.push(new_branch(tip)), [f"{path}:0: {check_public.REFUSED}"])

    def test_a_document_or_archive_fails(self):
        for name in ("form.pdf", "list.docx", "export.zip", "data.xlsx"):
            with self.subTest(name):
                path = f"docs/assets/{name}"
                tip = self.commit({path: BINARY})
                self.assertEqual(self.push(new_branch(tip)), [f"{path}:0: {check_public.REFUSED}"])
                self.on_remote(self.commit({path: None}))

    def test_a_text_file_that_cannot_be_read_as_utf8_fails(self):
        for label, data in (("utf-16", BAD_PAGE.encode("utf-16")), ("latin-1", "Se\u00f1or\n".encode("latin-1")),
                            ("binary", BINARY)):
            with self.subTest(label):
                tip = self.commit({"docs/en/page.md": data})
                self.assertEqual(self.push(new_branch(tip)), [f"docs/en/page.md:0: {check_public.REFUSED}"])
                self.on_remote(self.commit({"docs/en/page.md": None}))

    def test_text_under_a_binary_type_is_read(self):
        tip = self.commit({"docs/assets/photo.png": BAD_PAGE})
        self.assertEqual(self.push(new_branch(tip)), [f'docs/assets/photo.png:1: names an organization ("{ORG.lower()}")'])

    def test_a_kept_word_on_a_page_is_one_problem(self):
        tip = self.commit({"docs/en/a.md": BAD_PAGE})
        self.assertEqual(self.push(new_branch(tip)), [f'docs/en/a.md:1: names an organization ("{ORG.lower()}")'])

    def test_a_binary_file_with_a_bad_name_still_fails(self):
        path = f"docs/en/{TOOL}.png"
        tip = self.commit({path: BINARY})
        self.assertEqual([p.split(":")[0] for p in self.push(new_branch(tip))], [path])

    def test_a_page_gets_the_writing_rules_and_another_file_does_not(self):
        model = "Clau" + "de"
        tip = self.commit({"docs/en/a.md": f"Ask {model}.\n", "tools/note.txt": f"Ask {model}.\n"})
        problems = self.push(new_branch(tip))
        self.assertEqual(len(problems), 1, problems)
        self.assertTrue(problems[0].startswith("docs/en/a.md:1: names an AI model"), problems)

    def test_the_history_check_reads_every_ref(self):
        first = self.commit({"a.md": CLEAN_PAGE})
        self.sh("switch", "-q", "-c", "side")
        self.commit({"side.txt": BAD_PAGE})
        self.sh("switch", "-q", "main")
        self.assertEqual(self.sh("rev-parse", "HEAD"), first)
        self.assertEqual([p.split(":")[0] for p in self.history()], ["side.txt"])


class WhichCommits(GateCase):
    def three_after_a_planted_one(self) -> tuple[str, str, str, str]:
        """a holds a planted file and b removes it; c and d are clean."""
        a = self.commit({"notes.txt": BAD_PAGE})
        b = self.commit({"notes.txt": None, "docs/en/a.md": CLEAN_PAGE})
        c = self.commit({"docs/en/b.md": CLEAN_PAGE})
        d = self.commit({"docs/en/c.md": CLEAN_PAGE})
        return a, b, c, d

    def test_a_new_branch_checks_only_commits_not_on_a_remote(self):
        _a, b, c, d = self.three_after_a_planted_one()
        self.on_remote(b)
        self.assertEqual(self.pushed(new_branch(d, "topic")), ([c, d], [d]))
        self.assertEqual(self.push(new_branch(d, "topic")), [])

    def test_a_new_branch_with_nothing_on_a_remote_checks_every_commit(self):
        a, b, c, d = self.three_after_a_planted_one()
        self.assertEqual(self.pushed(new_branch(d)), ([a, b, c, d], [d]))
        self.assertEqual(len(self.push(new_branch(d))), 1)

    def test_a_new_branch_of_a_commit_already_on_a_remote_checks_nothing(self):
        _a, _b, _c, d = self.three_after_a_planted_one()
        self.on_remote(d)
        self.assertEqual(self.pushed(new_branch(d, "topic")), ([], [d]))

    def test_an_update_checks_only_old_to_new(self):
        _a, b, c, d = self.three_after_a_planted_one()
        self.assertEqual(self.pushed(update(b, d)), ([c, d], [d]))
        self.assertEqual(self.push(update(b, d)), [])

    def test_an_update_ignores_what_a_remote_already_has(self):
        _a, b, c, d = self.three_after_a_planted_one()
        self.on_remote(d)
        self.assertEqual(self.pushed(update(b, d)), ([c, d], [d]))

    def test_an_update_that_adds_a_planted_file_fails(self):
        old = self.commit({"a.md": CLEAN_PAGE})
        self.commit({"notes.txt": BAD_PAGE})
        tip = self.commit({"notes.txt": None})
        self.assertEqual([p.split(":")[0] for p in self.push(update(old, tip))], ["notes.txt"])

    def test_a_branch_deletion_checks_nothing(self):
        a = self.commit({"notes.txt": BAD_PAGE})
        line = f"(delete) {ZERO} refs/heads/old {a}"
        self.assertEqual(self.pushed(line), ([], []))
        self.assertEqual(self.push(line), [])

    def test_several_refs_are_each_checked_and_a_shared_commit_once(self):
        a = self.commit({"a.md": CLEAN_PAGE})
        b = self.commit({"b.md": CLEAN_PAGE})
        self.sh("switch", "-q", "-c", "side", a)
        c = self.commit({"notes.txt": BAD_PAGE})
        lines = [new_branch(b), new_branch(c, "side"), new_branch(b, "copy")]
        commits, tips = self.pushed(*lines)
        self.assertEqual(commits, [a, b, c])
        self.assertEqual(tips, [b, c, b])
        self.assertEqual([p.split(":")[0] for p in self.push(*lines)], ["notes.txt"])

    def test_a_line_that_is_not_a_ref_is_ignored(self):
        a = self.commit({"a.md": CLEAN_PAGE})
        self.assertEqual(self.pushed("", "not a ref", new_branch(a)), ([a], [a]))

    def test_an_unchanged_file_is_read_once_but_the_same_text_under_a_new_name_is_read(self):
        a = self.commit({"one.txt": BAD_PAGE})
        b = self.commit({"docs/en/a.md": CLEAN_PAGE})
        c = self.commit({"two.txt": BAD_PAGE})
        self.assertEqual([p.split(":")[0] for p in self.push(new_branch(c))], ["one.txt", "two.txt"])
        self.assertEqual(self.pushed(new_branch(c)), ([a, b, c], [c]))


class BlobsAndTrees(GateCase):
    def test_every_blob_comes_back_whole(self):
        tip = self.commit({"b.png": BINARY, "c.md": CLEAN_PAGE, "e.txt": b"", "folder/d ee.md": "Second\nfile\n"})
        files = dict((path, sha) for sha, path in check_public.tree_files(tip, self.repo))
        self.assertEqual(sorted(files), ["b.png", "c.md", "e.txt", "folder/d ee.md"])
        blobs = check_public.read_blobs(sorted(set(files.values())), self.repo)
        self.assertEqual(blobs[files["b.png"]], BINARY)
        self.assertEqual(blobs[files["c.md"]], CLEAN_PAGE.encode())
        self.assertEqual(blobs[files["e.txt"]], b"")
        self.assertEqual(blobs[files["folder/d ee.md"]], b"Second\nfile\n")

    def test_no_shas_reads_nothing(self):
        self.assertEqual(check_public.read_blobs([], self.repo), {})

    def test_export_writes_the_commit_not_the_working_tree(self):
        tip = self.commit({"a.md": CLEAN_PAGE, "docs/b.png": BINARY})
        (self.repo / "a.md").write_text("Changed after the commit.\n", encoding="utf-8")
        with tempfile.TemporaryDirectory(prefix="help-gate-out-") as out:
            check_public.export_tree(tip, Path(out), self.repo)
            self.assertEqual((Path(out) / "a.md").read_bytes(), CLEAN_PAGE.encode())
            self.assertEqual((Path(out) / "docs/b.png").read_bytes(), BINARY)

    def test_the_repo_parameter_defaults_to_this_repo(self):
        for fn in (check_public.git, check_public.tree_files, check_public.read_blobs, check_public.export_tree,
                   check_public.check_commits, check_public.pushed_commits):
            with self.subTest(fn.__name__):
                self.assertEqual(inspect.signature(fn).parameters["repo"].default, check_public.ROOT)


class CommitAddresses(GateCase):
    def test_a_commit_with_another_author_address_fails(self):
        tip = self.commit({"a.md": CLEAN_PAGE}, author=GMAIL)
        expected = [f"commit {tip[:9]} author:0: not GitHub's no-reply address ({GMAIL})"]
        self.assertEqual(self.push(new_branch(tip)), expected)
        self.assertEqual(self.history(), expected)

    def test_a_commit_with_another_committer_address_fails(self):
        tip = self.commit({"a.md": CLEAN_PAGE}, committer=GMAIL)
        expected = [f"commit {tip[:9]} committer:0: not GitHub's no-reply address ({GMAIL})"]
        self.assertEqual(self.push(new_branch(tip)), expected)
        self.assertEqual(self.history(), expected)

    def test_both_addresses_are_read(self):
        tip = self.commit({"a.md": CLEAN_PAGE}, author=GMAIL, committer=GMAIL)
        self.assertEqual([p.split(":")[0] for p in self.push(new_branch(tip))],
                         [f"commit {tip[:9]} author", f"commit {tip[:9]} committer"])

    def test_a_bad_address_in_a_middle_commit_fails(self):
        self.commit({"a.md": CLEAN_PAGE})
        middle = self.commit({"b.md": CLEAN_PAGE}, author=GMAIL)
        tip = self.commit({"c.md": CLEAN_PAGE})
        self.assertEqual([p.split(":")[0] for p in self.push(new_branch(tip))], [f"commit {middle[:9]} author"])

    def test_the_history_check_reads_addresses_on_every_ref(self):
        tip = self.commit({"a.md": CLEAN_PAGE})
        self.sh("checkout", "-q", "-b", "other")
        side = self.commit({"b.md": CLEAN_PAGE}, committer=GMAIL)
        self.sh("checkout", "-q", "main")
        self.assertNotEqual(tip, side)
        self.assertEqual([p.split(":")[0] for p in self.history()], [f"commit {side[:9]} committer"])

    def test_github_commits_made_on_the_site_pass(self):
        tip = self.commit({"a.md": CLEAN_PAGE}, committer=WEB_FLOW)
        self.assertEqual(self.push(new_branch(tip)), [])

    def test_ci_does_not_print_the_address(self):
        tip = self.commit({"a.md": CLEAN_PAGE}, author=GMAIL)
        self.assertEqual(self.push(new_branch(tip), quiet=True),
                         [f"commit {tip[:9]} author:0: not GitHub's no-reply address"])


class MessageAddresses(GateCase):
    def problems(self, message: str) -> tuple[str, list[str], list[str]]:
        """The commit, then what the push and the history checks find in a commit with this message."""
        tip = self.commit({"a.md": CLEAN_PAGE}, message=message)
        return tip, self.push(new_branch(tip)), self.history()

    def assert_refused(self, message: str, line: int, address: str = GMAIL):
        tip, push, history = self.problems(message)
        expected = [f"commit {tip[:9]} message:{line}: an email address ({address})"]
        self.assertEqual(push, expected)
        self.assertEqual(history, expected)

    def assert_passes(self, message: str):
        _, push, history = self.problems(message)
        self.assertEqual(push, [])
        self.assertEqual(history, [])

    def test_a_personal_address_in_the_subject_fails(self):
        self.assert_refused(f"Ask {GMAIL} first", 1)

    def test_a_personal_address_in_the_body_fails(self):
        self.assert_refused(f"Change\n\nAsk {GMAIL} first.", 3)

    def test_a_co_author_line_with_a_personal_address_fails(self):
        self.assert_refused(f"Change\n\nCo-authored-by: Someone <{GMAIL}>", 3)

    def test_a_sign_off_with_a_personal_address_fails(self):
        self.assert_refused(f"Change\n\nSigned-off-by: Someone <{GMAIL}>", 3)

    def assert_unreadable_co_author(self, line: str):
        tip, push, history = self.problems(f"Change\n\n{line}")
        expected = [f"commit {tip[:9]} message:3: a co-author line with no address that can be read"]
        self.assertEqual(push, expected)
        self.assertEqual(history, expected)

    def test_a_co_author_line_with_a_dotless_address_fails(self):
        self.assert_unreadable_co_author("Co-authored-by: Someone <someone" + "@" + "home>")

    def test_a_co_author_line_with_no_address_fails(self):
        self.assert_unreadable_co_author("Co-authored-by: Someone")

    def test_the_no_reply_forms_pass(self):
        for address in (NOREPLY, WEB_FLOW):
            with self.subTest(address):
                self.assert_passes(f"Change, thanks to {address}\n\nCo-authored-by: Someone <{address}>")

    def test_the_ai_co_author_line_passes(self):
        for line in (AI_LINE, AI_LINE.lower(), f"Co-Authored-By: Claude Sonnet 5.5 <{AI_ADDRESS}>\r", f"  {AI_LINE}  "):
            with self.subTest(line):
                self.assert_passes(f"Change\n\n{line}")

    def test_the_public_contact_passes(self):
        self.assert_passes(f"Pages may name {PUBLIC_CONTACT}")

    def test_the_ai_address_outside_the_co_author_line_fails(self):
        self.assert_refused(f"Change\n\nSee {AI_ADDRESS}.", 3, AI_ADDRESS)

    def test_a_person_under_the_ai_address_fails(self):
        self.assert_refused(f"Change\n\nCo-authored-by: Someone <{AI_ADDRESS}>", 3, AI_ADDRESS)

    def test_the_ai_line_with_a_second_address_fails(self):
        tip, push, _ = self.problems(f"Change\n\n{AI_LINE} {GMAIL}")
        self.assertEqual(push, [f"commit {tip[:9]} message:3: an email address ({AI_ADDRESS})",
                                f"commit {tip[:9]} message:3: an email address ({GMAIL})"])

    def test_an_example_domain_a_page_may_hold_fails_in_a_message(self):
        address = "help-test" + "@" + "example.com"
        self.assert_refused(f"Change for {address}", 1, address)

    def test_the_license_address_a_file_may_hold_fails_in_a_message(self):
        address = "martin.donath" + "@" + "squidfunk.com"
        self.assert_refused(f"Change for {address}", 1, address)

    def test_a_bad_address_in_a_middle_commit_fails(self):
        self.commit({"a.md": CLEAN_PAGE})
        middle = self.commit({"b.md": CLEAN_PAGE}, message=f"Ask {GMAIL}")
        tip = self.commit({"c.md": CLEAN_PAGE})
        self.assertEqual(self.push(new_branch(tip)), [f"commit {middle[:9]} message:1: an email address ({GMAIL})"])

    def test_ci_does_not_print_the_address(self):
        tip = self.commit({"a.md": CLEAN_PAGE}, message=f"Ask {GMAIL}")
        self.assertEqual(self.push(new_branch(tip), quiet=True), [f"commit {tip[:9]} message:1: an email address"])


class RefsThatAreNotCommits(GateCase):
    def annotated(self, name: str = "v1", message: str = "Release", tagger: str = NOREPLY) -> str:
        self.sh("tag", "-a", name, "-m", message, "HEAD", env={"GIT_COMMITTER_EMAIL": tagger})
        return self.sh("rev-parse", f"refs/tags/{name}")

    def tag_line(self, sha: str, name: str = "v1") -> str:
        return f"refs/tags/{name} {sha} refs/tags/{name} {ZERO}"

    def assert_refused(self, name: str, sha: str, kind: str):
        expected = [f"refs/tags/{name}:0: {check_public.not_a_commit(kind)}"]
        self.assertEqual(self.history(), expected)
        self.assertEqual(self.push(self.tag_line(sha, name)), expected)

    def test_an_annotated_tag_with_a_personal_address_in_its_message_fails(self):
        self.commit({"a.md": CLEAN_PAGE})
        self.assert_refused("v1", self.annotated(message=f"Release by {GMAIL}"), "tag")

    def test_an_annotated_tag_with_a_personal_tagger_fails(self):
        self.commit({"a.md": CLEAN_PAGE})
        sha = self.annotated(tagger=GMAIL)
        self.assertIn(GMAIL, self.sh("cat-file", "-p", sha))
        self.assert_refused("v1", sha, "tag")

    def test_a_clean_annotated_tag_is_refused_too(self):
        self.commit({"a.md": CLEAN_PAGE})
        self.assert_refused("v1", self.annotated(), "tag")

    def test_a_tag_of_a_tag_is_refused(self):
        self.commit({"a.md": CLEAN_PAGE})
        inner = self.annotated("inner")
        self.sh("tag", "-a", "outer", "-m", "Again", inner)
        self.assertEqual(self.push(self.tag_line(self.sh("rev-parse", "refs/tags/outer"), "outer")),
                         [f"refs/tags/outer:0: {check_public.not_a_commit('tag')}"])

    def test_a_tag_pushed_beside_a_clean_branch_refuses_the_push(self):
        tip = self.commit({"a.md": CLEAN_PAGE})
        problems = self.push(new_branch(tip), self.tag_line(self.annotated()))
        self.assertEqual(problems, [f"refs/tags/v1:0: {check_public.not_a_commit('tag')}"])

    def test_a_lightweight_tag_on_a_commit_passes_and_its_commit_is_read(self):
        tip = self.commit({"a.md": CLEAN_PAGE})
        self.sh("tag", "v1", tip)
        self.assertEqual(self.history(), [])
        self.assertEqual(self.push(self.tag_line(tip)), [])
        bad = self.commit({"a.md": CLEAN_PAGE}, message=f"Ask {GMAIL}", author=NOREPLY)
        self.sh("tag", "v2", bad)
        self.sh("reset", "-q", "--hard", tip)
        self.assertEqual(self.history(), [f"commit {bad[:9]} message:1: an email address ({GMAIL})"])

    def test_a_ref_on_a_tree_or_a_blob_is_refused(self):
        tip = self.commit({"a.md": CLEAN_PAGE})
        for kind, sha in (("tree", self.sh("rev-parse", f"{tip}^{{tree}}")), ("blob", self.sh("rev-parse", f"{tip}:a.md"))):
            with self.subTest(kind):
                self.sh("tag", "-f", "raw", sha)
                self.assert_refused("raw", sha, kind)

    def test_a_deleted_tag_passes(self):
        tip = self.commit({"a.md": CLEAN_PAGE})
        self.assertEqual(self.push(f"(delete) {ZERO} refs/tags/v1 {tip}"), [])

    def test_ci_hides_a_tag_name_that_holds_a_kept_word(self):
        self.commit({"a.md": CLEAN_PAGE})
        sha = self.annotated(name=TOOL)
        problems = self.push(self.tag_line(sha, TOOL), quiet=True)
        self.assertEqual(len(problems), 2, problems)
        for p in problems:
            self.assertNotIn(TOOL.lower(), p.lower())

    def test_a_ref_name_with_a_kept_word_fails_in_both_checks(self):
        tip = self.commit({"a.md": CLEAN_PAGE})
        self.sh("tag", TOOL, tip)
        expected = [f'refs/tags/{TOOL}:0: ref name: uses a word kept inside ACME ("{TOOL.lower()}")']
        self.assertEqual(self.history(), expected)
        self.assertEqual(self.push(self.tag_line(tip, TOOL)), expected)

    def test_a_branch_name_with_an_email_address_fails_in_both_checks(self):
        tip = self.commit({"a.md": CLEAN_PAGE})
        name = "fix-" + GMAIL
        self.sh("branch", name, tip)
        expected = [f"refs/heads/{name}:0: ref name: an email address ({name})"]
        self.assertEqual(self.history(), expected)
        self.assertEqual(self.push(f"refs/heads/{name} {tip} refs/heads/{name} {ZERO}"), expected)

    def test_a_clean_local_branch_pushed_to_a_bad_remote_name_fails(self):
        tip = self.commit({"a.md": CLEAN_PAGE})
        name = "fix-" + GMAIL
        expected = [f"refs/heads/{name}:0: ref name: an email address ({name})"]
        self.assertEqual(self.push(f"refs/heads/main {tip} refs/heads/{name} {ZERO}"), expected)
        self.assertEqual(self.push(f"refs/heads/main {tip} refs/heads/main {ZERO}"), [])


class KeptWordsFile(unittest.TestCase):
    HASH = rules.term_hash("some words")

    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(prefix="help-kept-")
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def write(self, text: str, to: Path | None = None) -> Path:
        path = to or self.dir / "kept-words.txt"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_a_good_file_loads(self):
        kept = rules.KeptWords(self.write(f"# head\n\norg {self.HASH}\n"))
        self.assertEqual(kept.by_hash, {self.HASH: "org"})

    def test_each_category_is_accepted(self):
        for cat in ("org", "inside", "tier"):
            with self.subTest(cat):
                self.assertEqual(rules.KeptWords(self.write(f"{cat} {self.HASH}\n")).by_hash, {self.HASH: cat})

    def test_the_repos_own_file_loads_and_holds_words(self):
        self.assertGreater(len(rules.KeptWords().by_hash), 0)

    def test_a_missing_file_fails(self):
        with self.assertRaisesRegex(rules.KeptWordsError, "cannot be read"):
            rules.KeptWords(self.dir / "kept-words.txt")

    def test_a_folder_or_a_file_that_is_not_utf8_fails(self):
        path = self.dir / "kept-words.txt"
        path.mkdir()
        with self.assertRaisesRegex(rules.KeptWordsError, "cannot be read"):
            rules.KeptWords(path)
        other = self.dir / "other.txt"
        other.write_bytes(b"org \xff\xfe\n")
        with self.assertRaisesRegex(rules.KeptWordsError, "cannot be read"):
            rules.KeptWords(other)

    def test_a_file_with_no_entries_fails(self):
        for text in ("", "\n\n", "# only a comment\n\n# and another\n"):
            with self.subTest(text):
                with self.assertRaisesRegex(rules.KeptWordsError, "no entries"):
                    rules.KeptWords(self.write(text))

    def test_a_category_outside_the_three_fails(self):
        for cat in ("orgs", "ORG", "person"):
            with self.subTest(cat):
                with self.assertRaisesRegex(rules.KeptWordsError, "line 2: the category"):
                    rules.KeptWords(self.write(f"org {self.HASH}\n{cat} {self.HASH}\n"))

    def test_a_line_that_could_never_match_fails(self):
        for line in ("org", f"org {self.HASH} extra", "org not-a-hash", f"org {self.HASH[:-1]}"):
            with self.subTest(line):
                with self.assertRaisesRegex(rules.KeptWordsError, 'line 1: not "category hash"'):
                    rules.KeptWords(self.write(f"{line}\n"))

    def test_the_error_quotes_nothing_from_the_file(self):
        with self.assertRaises(rules.KeptWordsError) as caught:
            rules.KeptWords(self.write(f"Plumquat {self.HASH}\n"))
        self.assertNotIn("Plumquat", str(caught.exception))
        self.assertNotIn(self.HASH, str(caught.exception))

    def scratch(self, kept_text: str | None) -> Path:
        """A copy of the tools, as a scratch clone is, with this kept-words file (None: no file)."""
        root = self.dir / "clone"
        for name in ("rules.py", "check_public.py", "check_labels.py", "shots.py", "siteshape.py"):
            self.write((check_public.ROOT / "tools" / name).read_text(encoding="utf-8"), root / "tools" / name)
        self.write((check_public.ROOT / "mkdocs.yml").read_text(encoding="utf-8"), root / "mkdocs.yml")
        self.write("<p>Choose Save.</p>\n", root / "built" / "index.html")
        if kept_text is not None:
            self.write(kept_text, root / "tools" / "kept-words.txt")
        return root

    def run_tool(self, root: Path, *args: str) -> tuple[int, str]:
        env = {k: v for k, v in os.environ.items() if k != "CI"}
        r = subprocess.run([sys.executable, *args], cwd=root, capture_output=True, text=True, encoding="utf-8", env=env)
        return r.returncode, r.stdout + r.stderr

    def test_the_leak_check_passes_with_a_good_file(self):
        code, text = self.run_tool(self.scratch(f"org {self.HASH}\n"), "tools/check_public.py", "--site", "built")
        self.assertEqual(code, 0, text)
        self.assertIn("PASS", text)

    def test_the_leak_check_fails_on_a_bad_file_with_no_traceback(self):
        for label, content, why in (("missing", None, "cannot be read"), ("empty", "# head\n", "no entries"),
                                    ("category", f"person {self.HASH}\n", "line 1: the category")):
            with self.subTest(label):
                code, text = self.run_tool(self.scratch(content), "tools/check_public.py", "--site", "built")
                self.assertEqual(code, 1, text)
                self.assertIn(why, text)
                self.assertIn("FAIL", text)
                self.assertNotIn("Traceback", text)

    def test_the_label_check_fails_on_a_missing_file_before_it_reads_anything_else(self):
        code, text = self.run_tool(self.scratch(None), "tools/check_labels.py")
        self.assertEqual(code, 1, text)
        self.assertIn("cannot be read", text)
        self.assertNotIn("Traceback", text)


class NoReplyAddress(unittest.TestCase):
    def test_github_no_reply_addresses(self):
        for address in (NOREPLY, "help-test" + "@" + NOREPLY_DOMAIN, WEB_FLOW,
                        "41898282+github-actions[bot]" + "@" + NOREPLY_DOMAIN):
            with self.subTest(address):
                self.assertTrue(check_public.is_noreply(address))

    def test_anything_else_is_not(self):
        at = "@"
        for address in ("", GMAIL, "help-test" + at + "example.com", NOREPLY + ".example.com", at + NOREPLY_DOMAIN,
                        "someone" + at + "noreply.github.com", "someone" + at + "github.com", WEB_FLOW + ".example.com",
                        "a b" + at + NOREPLY_DOMAIN, GMAIL + "\n" + NOREPLY, "x" + WEB_FLOW):
            with self.subTest(address):
                self.assertFalse(check_public.is_noreply(address))


class FileKind(unittest.TestCase):
    def test_each_kind(self):
        utf8 = "Se\u00f1or\n".encode()
        cases = [
            ("docs/en/a.md", utf8, "text"), ("docs/en/a.MD", b"x", "text"), ("site/sitemap.xml", b"<a/>", "text"),
            ("tools/kept-words.txt", b"", "text"), (".gitignore", b"/site\n", "text"), (".githooks/pre-push", b"#!/bin/sh\n", "text"),
            ("a.png", BINARY, "binary"), ("a.jpeg", BINARY, "binary"), ("a.gif", b"GIF89a\xff\xfe", "binary"),
            ("a.webp", BINARY, "binary"), ("a.woff", BINARY, "binary"),
            ("a.png", b"plain text\n", "text"),
            ("a.md", BINARY, "refused"), ("a.txt", "x".encode("utf-16"), "refused"), ("a.txt", b"caf\xe9\n", "refused"),
            ("a.csv", b"x\n", "refused"), ("a.tsv", b"x\n", "refused"), ("a.log", b"x\n", "refused"),
            ("a.pdf", BINARY, "refused"), ("a.csv.png.bak", b"x\n", "refused"), (".env.local", b"x\n", "refused"),
        ]
        for path, data, kind in cases:
            with self.subTest(path, data=data[:8]):
                self.assertEqual(check_public.file_kind(path, data), kind)

    def test_the_dead_entries_are_gone(self):
        self.assertFalse({".gitignore", ".gitattributes"} & check_public.TEXT_EXT)
        self.assertFalse(check_public.TEXT_EXT & check_public.BINARY_EXT)

    def test_both_callers_ask_file_kind(self):
        with tempfile.TemporaryDirectory(prefix="help-gate-site-") as tmp, \
                mock.patch.object(check_public, "file_kind", return_value="refused") as asked:
            (Path(tmp) / "index.html").write_text("<p>Hello</p>", encoding="utf-8")
            rep = check_public.Report()
            rep.quiet = False
            check_public.check_file(rep, kept_words(), "docs/en/a.md", CLEAN_PAGE.encode())
            check_public.check_site(rep, kept_words(), Path(tmp))
        self.assertEqual([c.args[0] for c in asked.call_args_list], ["docs/en/a.md", "index.html"])
        self.assertEqual(rep.problems[:2], [f"docs/en/a.md:0: {check_public.REFUSED}", f"site/index.html:0: {check_public.REFUSED}"])


class BuiltSite(unittest.TestCase):
    def check(self, files: dict[str, bytes | str], quiet: bool = False) -> list[str]:
        with tempfile.TemporaryDirectory(prefix="help-gate-site-") as tmp:
            site = Path(tmp)
            for rel, data in {"index.html": "<p>Hello</p>", **files}.items():
                p = site / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(data.encode() if isinstance(data, str) else data)
            rep = check_public.Report()
            rep.quiet = quiet
            check_public.check_site(rep, kept_words(), site)
            return rep.problems

    def test_a_planted_file_of_an_unknown_type_fails(self):
        for rel in ("assets/roster.csv", "assets/extra.tsv", "es/assets/notes.log"):
            with self.subTest(rel):
                self.assertEqual(self.check({rel: BAD_PAGE}), [f"site/{rel}:0: {check_public.REFUSED}"])

    def test_a_picture_is_skipped(self):
        self.assertEqual(self.check({"assets/images/favicon.png": BINARY}), [])

    def test_the_theme_files_are_still_left_out(self):
        self.assertEqual(self.check({"assets/javascripts/bundle.js.map": BAD_PAGE}), [])

    def test_a_kept_word_on_a_built_page_is_one_problem(self):
        problems = self.check({"a/index.html": f"<html>\n<p>{BAD_PAGE}</p>\n</html>\n"})
        self.assertEqual(problems, [f'site/a/index.html:2: names an organization ("{ORG.lower()}")'])

    def test_a_kept_word_in_another_text_file_is_one_problem(self):
        problems = self.check({"sitemap.xml": f"<loc>\n{BAD_PAGE}</loc>\n"})
        self.assertEqual(problems, [f'site/sitemap.xml:2: names an organization ("{ORG.lower()}")'])

    def test_a_word_only_in_the_markup_is_still_found(self):
        problems = self.check({"a/index.html": f'<a href="/{TOOL}">Open</a>\n'})
        self.assertEqual(problems, [f'site/a/index.html:1: uses a word kept inside ACME ("{TOOL.lower()}")'])

    def test_a_word_split_by_tags_is_still_found(self):
        first, second = ORG.split()
        problems = self.check({"a/index.html": f"<p><b>{first}</b> <i>{second}</i></p>\n"})
        self.assertEqual(problems, [f'site/a/index.html:1: names an organization ("{ORG.lower()}")'])


class TheBuildStep(GateCase):
    def exports(self, run) -> list[tuple[str, list[str]]]:
        """(label, files of the tree it was given) for each build, leaving out the build itself."""
        calls = []

        def fake(rep, kept, src, label):
            calls.append((label, sorted(p.relative_to(src).as_posix() for p in src.rglob("*") if p.is_file())))
        with mock.patch.object(check_public, "build_and_check", fake), contextlib.redirect_stdout(io.StringIO()):
            run(self.report())
        return calls

    def test_each_distinct_tip_is_built_once_from_its_own_files(self):
        a = self.commit({"a.md": CLEAN_PAGE})
        self.sh("switch", "-q", "-c", "side")
        b = self.commit({"b.md": CLEAN_PAGE})
        ref_lines = "".join(f"{x}\n" for x in [new_branch(a), new_branch(b, "side"), new_branch(a, "copy")])
        calls = self.exports(lambda rep: check_public.check_push(self.repo, ref_lines, kept_words(), rep))
        self.assertEqual(calls, [(f"site@{a[:9]}", ["a.md"]), (f"site@{b[:9]}", ["a.md", "b.md"])])

    def test_a_branch_deletion_builds_nothing(self):
        a = self.commit({"a.md": CLEAN_PAGE})
        ref_lines = f"(delete) {ZERO} refs/heads/old {a}\n"
        self.assertEqual(self.exports(lambda rep: check_public.check_push(self.repo, ref_lines, kept_words(), rep)), [])

    def test_the_history_check_builds_head(self):
        self.commit({"a.md": CLEAN_PAGE})
        calls = self.exports(lambda rep: check_public.check_history(self.repo, kept_words(), rep))
        self.assertEqual(calls, [("site@HEAD", ["a.md"])])

    def test_build_false_builds_nothing(self):
        a = self.commit({"a.md": CLEAN_PAGE})
        ref_lines = new_branch(a) + "\n"
        calls = self.exports(lambda rep: (check_public.check_push(self.repo, ref_lines, kept_words(), rep, build=False),
                                          check_public.check_history(self.repo, kept_words(), rep, build=False),
                                          check_public.check_working_tree(self.repo, kept_words(), rep, build=False)))
        self.assertEqual(calls, [])


class WorkingTree(GateCase):
    def test_new_files_are_read_and_ignored_files_are_not(self):
        self.commit({".gitignore": "/ignored.txt\n", "a.md": CLEAN_PAGE})
        (self.repo / "new.txt").write_text(BAD_PAGE, encoding="utf-8")
        (self.repo / "ignored.txt").write_text(BAD_PAGE, encoding="utf-8")
        rep = self.report()
        with contextlib.redirect_stdout(io.StringIO()) as out:
            check_public.check_working_tree(self.repo, kept_words(), rep, build=False)
        self.assertEqual([p.split(":")[0] for p in rep.problems], ["new.txt"])
        self.assertIn("Working tree: 3 files checked.", out.getvalue())


class QuietMode(GateCase):
    def planted(self) -> str:
        return self.commit({
            "notes.txt": BAD_PAGE + f"write to {GMAIL}\n",
            f"docs/en/{TOOL}.md": f"Ask {ORG.upper()}.\n",
        }, message=f"From the {TOOL} run")

    def test_quiet_mode_prints_no_matched_word(self):
        tip = self.planted()
        problems = self.push(new_branch(tip), quiet=True)
        self.assertGreaterEqual(len(problems), 4, problems)
        for word in (ORG.lower(), TOOL.lower(), GMAIL):
            self.assertNotIn(word, "\n".join(problems).lower())

    def test_quiet_mode_keeps_a_clean_path(self):
        tip = self.commit({"notes.txt": BAD_PAGE})
        self.assertEqual(self.push(new_branch(tip), quiet=True), ["notes.txt:1: names an organization"])

    def test_quiet_mode_hides_a_bad_path_the_same_way_each_time(self):
        path = f"docs/en/{TOOL}.md"
        tip = self.commit({path: f"Ask {ORG}.\n"})
        problems = self.push(new_branch(tip), quiet=True)
        self.assertEqual(len(problems), 2, problems)
        where = {p.split(":")[0] for p in problems}
        self.assertEqual(len(where), 1, problems)
        self.assertNotIn(TOOL.lower(), where.pop().lower())

    def test_quiet_mode_hides_a_folder_or_a_two_folder_word(self):
        first, second = ORG.split()
        for path in (f"{PRIVATE}/a.md", f"{first}/{second}/a.md"):
            with self.subTest(path):
                tip = self.commit({path: BAD_PAGE})
                text = "\n".join(self.push(new_branch(tip), quiet=True)).lower()
                self.assertNotIn(path.lower(), text)
                self.commit({path: None})

    def test_quiet_mode_hides_a_built_page_and_its_search_entry(self):
        with tempfile.TemporaryDirectory(prefix="help-gate-site-") as tmp:
            site = Path(tmp)
            (site / "index.html").write_text("<p>Hello</p>", encoding="utf-8")
            page = site / TOOL / "index.html"
            page.parent.mkdir()
            page.write_text(BAD_PAGE, encoding="utf-8")
            entry = {"location": f"{TOOL}/", "title": "T", "text": BAD_PAGE}
            (site / "search.json").write_text(json.dumps({"items": [entry]}), encoding="utf-8")
            rep = self.report(quiet=True)
            check_public.check_site(rep, kept_words(), site)
        self.assertGreaterEqual(len(rep.problems), 3, rep.problems)
        self.assertNotIn(TOOL.lower(), "\n".join(rep.problems).lower())

    def test_quiet_mode_hides_a_failed_builds_lines_that_hold_a_word(self):
        output = f"ERROR docs/en/{TOOL}.md is not in the nav\nBuild stopped\n"
        failed = subprocess.CompletedProcess([], 1, stdout=output, stderr="")
        for quiet, shown in ((True, False), (False, True)):
            with self.subTest(quiet=quiet), mock.patch.object(check_public.subprocess, "run", return_value=failed):
                rep = self.report(quiet=quiet)
                self.assertFalse(check_public.build(rep, kept_words(), self.repo, self.repo / "site"))
                self.assertIn("Build stopped", rep.problems[0])
                self.assertEqual(TOOL in rep.problems[0], shown)

    def test_without_quiet_the_matched_words_are_shown(self):
        problems = "\n".join(self.push(new_branch(self.planted()))).lower()
        for word in (ORG.lower(), TOOL.lower(), GMAIL):
            self.assertIn(word, problems)

    def test_ci_turns_quiet_on(self):
        with mock.patch.dict(os.environ, {"CI": "true"}):
            self.assertTrue(check_public.Report().quiet)
        env = {k: v for k, v in os.environ.items() if k != "CI"}
        with mock.patch.dict(os.environ, env, clear=True):
            self.assertFalse(check_public.Report().quiet)


class Dispatch(unittest.TestCase):
    def run_main(self, args: list[str], stdin: str = "", add_problem: bool = False) -> tuple[int, str, dict[str, mock.Mock]]:
        def fill(*a, **k):
            if add_problem:
                next(x for x in a if isinstance(x, check_public.Report)).problems.append("x:1: a problem")
        names = ["check_push", "check_history", "check_working_tree"]
        patches = {n: mock.patch.object(check_public, n, side_effect=fill) for n in names}
        raw = io.BytesIO()
        out = io.TextIOWrapper(raw, encoding="utf-8")
        mocks = {n: p.start() for n, p in patches.items()}
        for p in patches.values():
            self.addCleanup(p.stop)
        with mock.patch.object(sys, "argv", ["check_public.py", *args]), mock.patch.object(sys, "stdin", io.StringIO(stdin)), \
                mock.patch.object(sys, "stdout", out):
            code = check_public.main()
            out.flush()
        return code, raw.getvalue().decode("utf-8"), mocks

    def test_pre_push_passes_the_refs_and_this_repo(self):
        code, text, mocks = self.run_main(["--pre-push", "origin", "url"], stdin="the refs\n")
        self.assertEqual(code, 0)
        self.assertIn("PASS (0 problems)", text)
        self.assertEqual(mocks["check_push"].call_args.args[:2], (check_public.ROOT, "the refs\n"))
        mocks["check_history"].assert_not_called()

    def test_a_problem_on_pre_push_refuses_the_push(self):
        code, text, _ = self.run_main(["--pre-push"], add_problem=True)
        self.assertEqual(code, 1)
        self.assertIn("x:1: a problem", text)
        self.assertIn("FAIL (1 problems)", text)
        self.assertIn("Push refused", text)

    def test_history_runs_only_the_history_check(self):
        code, _, mocks = self.run_main(["--history"], add_problem=True)
        self.assertEqual(code, 1)
        self.assertEqual(mocks["check_history"].call_args.args[0], check_public.ROOT)
        mocks["check_push"].assert_not_called()
        mocks["check_working_tree"].assert_not_called()

    def test_no_mode_runs_the_working_tree_check(self):
        code, text, mocks = self.run_main([])
        self.assertEqual(code, 0)
        self.assertEqual(mocks["check_working_tree"].call_args.args[0], check_public.ROOT)
        self.assertNotIn("Push refused", text)


if __name__ == "__main__":
    unittest.main()
