"""Tests for the rules behind check_public.py and check_labels.py.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_checks.py
The samples that should fail are put together at run time, so this file
itself passes the leak check.
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_labels  # noqa: E402
import rules  # noqa: E402


def kept_with(*pairs: tuple[str, str]) -> rules.KeptWords:
    """A list holding these words, read from a file as the real one is. An
    empty list is refused, so one word no sample uses is always in it."""
    lines = [f"{cat} {rules.term_hash(words)}\n" for cat, words in (*pairs, ("inside", "unused placeholder word"))]
    with tempfile.TemporaryDirectory(prefix="help-kept-") as tmp:
        path = Path(tmp) / "kept-words.txt"
        path.write_text("".join(lines), encoding="utf-8")
        return rules.KeptWords(path)


class LeakRules(unittest.TestCase):
    def whys(self, text: str, kept: rules.KeptWords | None = None, emails: bool = True) -> list[str]:
        return [w for _, w in rules.leak_problems(text, kept or kept_with(), emails)]

    def test_clean_text_passes(self):
        self.assertEqual(self.whys("Choose Save. ACME sets up your organization; see acmequiz/help."), [])

    def test_private_folder(self):
        self.assertTrue(self.whys("see [x](../" + "acme" + "/console.md)"))
        self.assertTrue(self.whys("docs/en/question-editor/" + "acme" + "/levels.md"))
        self.assertEqual(self.whys('A name can\'t include \\"ACME\\".'), [])

    def test_private_headings_and_paths(self):
        self.assertTrue(self.whys("ACME " + "team only"))
        self.assertTrue(self.whys("Solo para el equipo " + "de ACME"))
        self.assertTrue(self.whys("D:" + "\\ACME\\Dev\\Help"))
        self.assertTrue(self.whys("d:/" + "ACME" + "/Planning"))
        self.assertTrue(self.whys("open edit" + "-dev.example"))
        self.assertTrue(self.whys("https://" + "abcdefghijklmnopqrst" + ".supabase.co"))

    def test_secret_shapes(self):
        for s in ["sk-" + "ant-" + "a1" * 12, "gh" + "p_" + "A" * 36, "github_" + "pat_" + "B" * 40,
                  "AK" + "IA" + "ABCDEFGHIJKLMNOP", "ey" + "J" + "a" * 12 + ".ey" + "J" + "b" * 12 + ".c",
                  "sb_" + "secret_" + "x" * 20, "-----BEGIN " + "RSA PRIVATE KEY-----",
                  "api_" + "key = " + "Z" * 24, "AI" + "za" + "C" * 35]:
            self.assertIn("a secret-shaped string", self.whys(s), s)

    def test_emails(self):
        self.assertTrue(self.whys("write to someone" + "@" + "gmail.com"))
        self.assertEqual(self.whys("name" + "@" + "example.org"), [])
        self.assertEqual(self.whys("someone" + "@" + "gmail.com", emails=False), [])

    def test_only_the_public_contact_at_acmequiz(self):
        self.assertEqual(self.whys("[contact ACME](mailto:support" + "@" + "acmequiz.com)"), [])
        self.assertEqual(self.whys("SUPPORT" + "@" + "acmequiz.com"), [])
        for other in ["kevin", "info", "xsupport", "support.team"]:
            self.assertTrue(self.whys(other + "@" + "acmequiz.com"), other)
        self.assertTrue(self.whys("support" + "@" + "acmequiz.com.example2.net"))
        self.assertTrue(self.whys("support" + "@" + "users.noreply.github.com"))

    def test_kept_words_by_hash(self):
        k = kept_with(("org", "Zork Fellowship"), ("inside", "Frobtool"))
        self.assertTrue(self.whys("Ask the zork  fellowship.", k))
        self.assertTrue(self.whys("Run FROBTOOL first.", k))
        self.assertEqual(self.whys("A fellowship of zorks.", k), [])


class PageRules(unittest.TestCase):
    def whys(self, text: str, lang: str = "en", section: str = "question-editor", inside: bool = False,
             kept: rules.KeptWords | None = None) -> list[str]:
        return [w for _, w in rules.page_problems(text, lang, section, kept or kept_with(("tier", "zlevel")), inside)]

    def test_model_names(self):
        self.assertTrue(self.whys("Uses " + "Clau" + "de to check."))
        self.assertTrue(self.whys("the " + "gpt-" + "4o model"))
        self.assertEqual(self.whys("Provider: Anthropic, OpenAI, OpenRouter, Google Gemini or xAI Grok."), [])

    def test_british(self):
        self.assertTrue(self.whys("the " + "colour of a tag"))
        self.assertEqual(self.whys("el " + "colour", lang="es"), [])

    def test_tier_words(self):
        self.assertTrue(self.whys("Pick zlevel 2 questions."))
        self.assertEqual(self.whys("Pick zlevel 2 questions.", section="swordful"), [])
        self.assertTrue(self.whys("Pick zlevel 4 questions.", section="swordful"))
        self.assertEqual(self.whys("Pick zlevel 4 questions.", inside=True), [])

    def test_accents_fold(self):
        k = kept_with(("org", "Ejercito Zeta"))
        self.assertTrue(self.whys("el Ejército Zeta", lang="es", kept=k))


class AllProblems(unittest.TestCase):
    KEPT = kept_with(("org", "zorkfellowship"), ("tier", "zlevel"))

    def whys(self, text: str, lang: str = "en", section: str = "question-editor", visible: str | None = None) -> list[str]:
        return [w for _, w in rules.all_problems(text, lang, section, self.KEPT, visible)]

    def test_a_kept_word_is_one_problem(self):
        self.assertEqual(rules.all_problems("x\nAsk zorkfellowship.", "en", "s", self.KEPT),
                         [(2, 'names an organization ("zorkfellowship")')])

    def test_the_same_word_on_two_lines_is_two_problems(self):
        self.assertEqual([n for n, _ in rules.all_problems("zorkfellowship\nzorkfellowship", "en", "s", self.KEPT)], [1, 2])

    def test_both_rule_sets_run(self):
        whys = self.whys("AK" + "IA" + "A" * 16 + "\nthe " + "colour\nUses " + "Clau" + "de\nPick zlevel 2.")
        self.assertEqual(len(whys), 4, whys)
        self.assertTrue(any("secret" in w for w in whys))
        self.assertTrue(any("British" in w for w in whys))
        self.assertTrue(any("AI model" in w for w in whys))
        self.assertTrue(any("zlevel" in w for w in whys))

    def test_the_tier_exception_holds(self):
        self.assertEqual(self.whys("Pick zlevel 2.", section="swordful"), [])
        self.assertTrue(self.whys("Pick zlevel 4.", section="swordful"))

    def test_spanish_skips_the_spelling_rule_only(self):
        self.assertEqual(self.whys("el " + "colour", lang="es"), [])

    def test_a_word_in_both_the_file_and_its_visible_text_is_one_problem(self):
        raw, visible = "<b>\nAsk zorkfellowship</b>", "\nAsk zorkfellowship\n"
        self.assertEqual(rules.all_problems(raw, "en", "s", self.KEPT, visible),
                         [(2, 'names an organization ("zorkfellowship")')])

    def test_a_word_only_in_the_markup_or_only_in_the_text_is_found(self):
        self.assertTrue(self.whys('<a href="/zorkfellowship">', visible="Open"))
        self.assertTrue(self.whys("<b>x</b>", visible="zorkfellowship"))

    def test_a_tier_word_is_read_from_the_visible_text_only(self):
        self.assertEqual(self.whys('<a href="/zlevel-2">', visible="Open"), [])
        self.assertTrue(self.whys("<b>x</b>", visible="Pick zlevel 2."))

    def test_writing_rules_read_the_visible_text(self):
        self.assertEqual(self.whys('<a class="' + 'colour">', visible="Open"), [])


class SiteText(unittest.TestCase):
    def test_html_text_drops_scripts_keeps_titles(self):
        t = rules.html_text('<script>var colour=1</script><a title="Zz">Hi &amp; bye</a>')
        self.assertNotIn("colour", t)
        self.assertIn("Hi & bye", t)
        self.assertIn("Zz", t)


class RefPerApp(unittest.TestCase):
    APPS = {"a": {"ref": "origin/dev"}, "b": {"ref": "origin/main"}}

    def test_no_ref_uses_each_apps_own(self):
        self.assertEqual(check_labels.pick_ref([], "a", self.APPS), "origin/dev")
        self.assertEqual(check_labels.pick_ref([], "b", self.APPS), "origin/main")

    def test_app_ref_applies_to_that_app_only(self):
        self.assertEqual(check_labels.pick_ref(["a=x1"], "a", self.APPS), "x1")
        self.assertEqual(check_labels.pick_ref(["a=x1"], "b", self.APPS), "origin/main")

    def test_bare_ref_still_applies_to_every_app(self):
        self.assertEqual(check_labels.pick_ref(["zz"], "b", self.APPS), "zz")

    def test_app_ref_beats_bare_ref(self):
        self.assertEqual(check_labels.pick_ref(["zz", "a=x1"], "a", self.APPS), "x1")
        self.assertEqual(check_labels.pick_ref(["a=x1", "zz"], "b", self.APPS), "zz")


if __name__ == "__main__":
    unittest.main()
