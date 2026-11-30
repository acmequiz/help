"""Tests for the search ranking (tools/search-phrase.js, tools/searchpatch.py): a typed phrase, or a label from the
app's screen, finds the place where it is explained first.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_search.py
The queries run in the built site's own search worker through node (tools/search_probe.js); without node the
ranking tests are skipped (CI has it).
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import searchpatch  # noqa: E402
import test_build  # noqa: E402

PROBE = Path(__file__).resolve().parent / "search_probe.js"
NODE = shutil.which("node")
PM = "question-editor/project-managers/"

# (language, what a person types, where the explanation is: the first result's address)
LABELS = [
    ("en", "Words in its questions", PM + "question-style/#what-a-type-has"),
    ("en", '"Words in its questions"', PM + "question-style/#what-a-type-has"),
    ("en", "words in its quest", PM + "question-style/#what-a-type-has"),
    ("en", "Available from", PM + "create-a-project/#create-the-project"),
    ("en", "Archive on", PM + "create-a-project/#create-the-project"),
    ("en", "Sign-offs needed", PM + "general-settings/#sign-offs"),
    ("en", "Fixed wording", PM + "question-style/#what-a-type-has"),
    ("es", "Palabras de sus preguntas", PM + "question-style/#que-tiene-un-tipo"),
    ("es", '"Palabras de sus preguntas"', PM + "question-style/#que-tiene-un-tipo"),
    ("es", "Disponible desde", PM + "create-a-project/#crear-el-proyecto"),
    ("es", "Archivar el", PM + "create-a-project/#crear-el-proyecto"),
    ("es", "Aprobaciones necesarias", PM + "general-settings/#sign-offs"),
    ("es", "Texto fijo", PM + "question-style/#que-tiene-un-tipo"),
]


def site_of(lang: str) -> Path:
    site = test_build.real_site()
    return site if lang == "en" else site / lang


def worker_of(site: Path) -> Path:
    (w,) = (site / "assets" / "javascripts" / "workers").glob("search.*.js")
    return w


@lru_cache(maxsize=None)
def found(lang: str, queries: tuple[str, ...]) -> dict[str, list[str]]:
    site = site_of(lang)
    done = subprocess.run([NODE, str(PROBE), str(worker_of(site)), str(site / "search.json"), *queries],
                          capture_output=True, text=True, encoding="utf-8", timeout=120)
    if done.returncode != 0:
        raise RuntimeError(done.stderr)
    return json.loads(done.stdout)


@unittest.skipUnless(NODE, "node is not installed")
class PhraseRanking(unittest.TestCase):
    def test_a_screen_label_finds_its_explanation_first(self):
        for lang in ("en", "es"):
            queries = tuple(q for l, q, _ in LABELS if l == lang)
            results = found(lang, queries)
            for l, q, want in LABELS:
                if l == lang:
                    with self.subTest(lang=lang, query=q):
                        self.assertTrue(results[q], "no result")
                        self.assertEqual(results[q][0], want)

    def test_every_result_the_theme_found_is_still_listed(self):
        # the ranking only puts results in another order; a phrase typed apart still finds its words
        r = found("en", ("questions words",))["questions words"]
        self.assertTrue(r)
        self.assertEqual(len(r), len(set(r)))

    def test_an_empty_search_does_not_break(self):
        self.assertEqual(found("en", ("",))[""], [])


class Patch(unittest.TestCase):
    def theme_worker(self) -> str:
        import zensical_ui
        (w,) = (Path(zensical_ui.__file__).parent / "templates" / "assets" / "javascripts" / "workers").glob("search.*.js")
        return w.read_text(encoding="utf-8")

    def test_the_built_workers_hold_the_ranking_at_four_places(self):
        for lang in ("en", "es"):
            text = worker_of(site_of(lang)).read_text(encoding="utf-8")
            for part in ("acmePhrase.load(t.data.items)", "plugins:[acmePhrase.first,", "acmePhrase.second,we(", "var acmePhrase"):
                with self.subTest(lang=lang, part=part):
                    self.assertEqual(text.count(part), 1)

    def test_patching_twice_changes_nothing(self):
        once = searchpatch.patched(self.theme_worker())
        self.assertEqual(searchpatch.patched(once), once)

    def test_a_worker_it_was_not_written_for_fails_the_build(self):
        with self.assertRaises(RuntimeError):
            searchpatch.patched(self.theme_worker().replace("we({handler:Me,size:10}),", "we({handler:Me,size:20}),"))

    def test_the_index_carries_each_sections_bold_labels(self):
        index = json.loads((test_build.real_site() / "search.json").read_text(encoding="utf-8"))
        item = next(i for i in index["items"] if i["location"] == PM + "question-style/#what-a-type-has")
        self.assertIn(["Words in its questions", 1], item["labels"])


if __name__ == "__main__":
    unittest.main()
