"""Tests for the rules behind check_public.py and check_labels.py.

Run from the repo root:  .venv/Scripts/python -m unittest tools/test_checks.py
The samples that should fail are put together at run time, so this file
itself passes the leak check.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rules  # noqa: E402


def kept_with(*pairs: tuple[str, str]) -> rules.KeptWords:
    k = rules.KeptWords(Path("no-such-file"))
    for cat, words in pairs:
        k.by_hash[rules.term_hash(words)] = cat
    return k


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


class SiteText(unittest.TestCase):
    def test_html_text_drops_scripts_keeps_titles(self):
        t = rules.html_text('<script>var colour=1</script><a title="Zz">Hi &amp; bye</a>')
        self.assertNotIn("colour", t)
        self.assertIn("Hi & bye", t)
        self.assertIn("Zz", t)


if __name__ == "__main__":
    unittest.main()
