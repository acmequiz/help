"""The writing rules and leak rules shared by check_labels.py and check_public.py.

Words kept inside ACME (internal tools, organization names and the like) are
listed only as salted hashes in tools/kept-words.txt, so this public repo
never spells them out. Each line is "category hash". That file is written
from ACME's private list, so a new term is added there and synced: a line
added here by hand is lost at the next sync. To print one term's line:
    .venv/Scripts/python tools/check_public.py --hash-term "category|the words"
Categories: "org" (an organization's name), "inside" (an internal tool or
term), "tier" (a word every app but one keeps inside ACME: allowed in the
sections listed in TIER_NUMBERS_OK only when a number from 1 to 3 follows).
"""
from __future__ import annotations

import hashlib
import html
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SALT = "acme-help-kept-words:"
MAX_WORDS = 5
HASH_LINE = re.compile(r"[0-9a-f]{20}")
# Sections whose app shows quizzers and coaches the tier names with a number
# ("... 1" to "... 3"), so those exact names are allowed there.
TIER_NUMBERS_OK = {"swordful"}

BRITISH = [
    r"\bcolour", r"\bgrey", r"\bcentre", r"\bcentred", r"\blabelled", r"\bcancelled",
    r"\bcancelling", r"\bmodelled", r"\borganis", r"\brecognis", r"\bprioritis",
    r"\bcustomis", r"\bfavourite", r"\bbehaviour", r"\bcatalogue", r"\btick (the|a|it)",
    r"\buntick",
]

# An AI model's own name: pages say "AI". The providers' names a screen lists
# (for an AI key) are allowed; their model names and model ids are not.
MODEL_NAMES = re.compile(
    r"\b(Claude|Sonnet|Opus|Haiku|ChatGPT|GPT-?\d[\w.-]*|o[134]-mini|"
    r"Gemini[ -]\d[\w.-]*|Grok[ -]\d[\w.-]*|Llama[ -]?\d[\w.-]*|Mistral|Mixtral|DeepSeek)\b",
    re.I)

# Marks of ACME's private pages and machines. Written so this file does not
# match itself.
ACME_MARKS = [
    (re.compile(r"(?:^|[\s/\\\"'(`])acme/", re.I | re.M), "an ACME-only folder (the private pages)"),
    (re.compile(r"\bACME\s+team\s+only\b", re.I), "an ACME-only heading"),
    (re.compile(r"\bSolo\s+para\s+el\s+equipo\s+de\s+ACME\b", re.I), "an ACME-only heading"),
    (re.compile(r"\b[A-Z]:[\\/]+ACME\b", re.I), "a path on ACME's machines"),
    (re.compile(r"\bedit-dev\b", re.I), "the editor's test site"),
    (re.compile(r"\b[a-z]{20}\.supabase\.(?:co|in)\b"), "a database project address"),
]

SECRETS = [
    r"sk-ant-[A-Za-z0-9_-]{10,}",
    r"\bsk-(?:proj-|or-v1-)?[A-Za-z0-9_-]{20,}",
    r"\bxai-[A-Za-z0-9]{20,}",
    r"\bAIza[0-9A-Za-z_-]{30,}",
    r"\bgh[pousr]_[A-Za-z0-9]{30,}",
    r"\bgithub_pat_[A-Za-z0-9_]{30,}",
    r"\bAKIA[0-9A-Z]{16}\b",
    r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.",
    r"\bsb_(?:secret|publishable)_[A-Za-z0-9_-]{10,}",
    r"\bxox[abprs]-[A-Za-z0-9-]{10,}",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    r"(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|access[_-]?key)[\"']?\s*[:=]\s*[\"']?[A-Za-z0-9_+/=-]{16,}",
]
SECRETS = [re.compile(s) for s in SECRETS]
EMAIL = re.compile(r"\b[\w.+-]+@([\w-]+(?:\.[\w-]+)+)\b")
# The only real addresses a public file may hold: ACME's public contact
# (Kevin, 2026-11-08) and the author line of the Material theme's license. The
# license file is gone from the tree, but it stays in history and `--history`
# reads every old commit. Addresses at the reserved example domains are allowed
# too: they can't reach anyone.
PUBLIC_CONTACT = "support@acmequiz.com"
EMAIL_OK_ADDRESSES = {PUBLIC_CONTACT, "martin.donath@squidfunk.com"}
EMAIL_OK_DOMAINS = re.compile(r"(?i)^example\.(?:com|org|net)$")


def email_ok(address: str, domain: str) -> bool:
    return address.lower() in EMAIL_OK_ADDRESSES or bool(EMAIL_OK_DOMAINS.match(domain))


def norm_words(text: str) -> list[str]:
    t = unicodedata.normalize("NFKD", text)
    t = "".join(c for c in t if not unicodedata.combining(c)).casefold()
    return re.findall(r"[a-z0-9]+(?:&[a-z0-9]+)*", t)


def term_hash(words: str) -> str:
    return hashlib.sha256((SALT + " ".join(norm_words(words))).encode("utf-8")).hexdigest()[:20]


@dataclass
class Hit:
    category: str
    text: str
    line: int


class KeptWordsError(Exception):
    """The kept-words file can't protect anything as it stands. The message
    gives line numbers only: it reaches CI's log, so it never quotes a line."""


class KeptWords:
    def __init__(self, path: Path = ROOT / "tools" / "kept-words.txt"):
        """Load the list. A check that has no words to look for finds nothing
        and would pass, so a file that is missing or unreadable, holds no
        entries, or has a line the check could never match raises."""
        self.by_hash: dict[str, str] = {}
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            raise KeptWordsError(f"{path.name} cannot be read ({type(e).__name__}).") from None
        for n, line in enumerate(text.splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) != 2 or not HASH_LINE.fullmatch(parts[1]):
                raise KeptWordsError(f'{path.name} line {n}: not "category hash".')
            if parts[0] not in WHY:
                raise KeptWordsError(f"{path.name} line {n}: the category is not one of {', '.join(WHY)}.")
            self.by_hash[parts[1]] = parts[0]
        if not self.by_hash:
            raise KeptWordsError(f"{path.name} holds no entries.")

    def find(self, text: str, categories: set[str], tier_numbers_ok: bool = False) -> list[Hit]:
        hits: list[Hit] = []
        for n, line in enumerate(text.split("\n"), 1):
            words = norm_words(line)
            for i in range(len(words)):
                for k in range(1, MAX_WORDS + 1):
                    if i + k > len(words):
                        break
                    phrase = " ".join(words[i:i + k])
                    cat = self.by_hash.get(term_hash(phrase))
                    if cat not in categories:
                        continue
                    if cat == "tier" and tier_numbers_ok and i + k < len(words) and words[i + k] in {"1", "2", "3"}:
                        continue
                    hits.append(Hit(cat, phrase, n))
        return hits


WHY = {"org": "names an organization", "inside": "uses a word kept inside ACME",
       "tier": "uses a word kept inside ACME (writing rules)"}


def kept_problems(hits: list[Hit]) -> list[tuple[int, str]]:
    return [(h.line, f'{WHY[h.category]} ("{h.text}")') for h in hits]


def mark_problems(text: str, emails: bool = True) -> list[tuple[int, str]]:
    """The secrets, ACME marks and email addresses in a text."""
    out: list[tuple[int, str]] = []
    lines = text.split("\n")
    for n, line in enumerate(lines, 1):
        for rx in SECRETS:
            if rx.search(line):
                out.append((n, "a secret-shaped string"))
        for rx, why in ACME_MARKS:
            if rx.search(line):
                out.append((n, why))
        for m in EMAIL.finditer(line) if emails else ():
            if not email_ok(m.group(0), m.group(1)):
                out.append((n, f"an email address ({m.group(0)})"))
    return out


def leak_problems(text: str, kept: KeptWords, emails: bool = True) -> list[tuple[int, str]]:
    """Rules for every file in the public repo and its commit messages.
    emails=False leaves out the address rule: a file name holds none, and a
    commit message has its own (check_public.message_address_problems)."""
    return mark_problems(text, emails) + kept_problems(kept.find(text, {"org", "inside"}))


def writing_problems(text: str, lang: str) -> list[tuple[int, str]]:
    """The AI-model and spelling rules for a page's text."""
    out: list[tuple[int, str]] = []
    for n, line in enumerate(text.split("\n"), 1):
        m = MODEL_NAMES.search(line)
        if m:
            out.append((n, f'names an AI model ("{m.group(0)}"): say AI'))
        if lang == "en":
            for rx in BRITISH:
                if re.search(rx, line, re.I):
                    out.append((n, f"British spelling ({rx})"))
    return out


def page_problems(text: str, lang: str, section: str, kept: KeptWords, inside: bool = False) -> list[tuple[int, str]]:
    """Writing rules for a page's text (a help page, or a built page's text)."""
    out = writing_problems(text, lang)
    if not inside:
        out += kept_problems(kept.find(text, {"org", "inside", "tier"}, tier_numbers_ok=section in TIER_NUMBERS_OK))
    return out


def all_problems(text: str, lang: str, section: str, kept: KeptWords, visible: str | None = None) -> list[tuple[int, str]]:
    """Both rule sets for a page, each once, so a kept word is one problem.

    visible: a built page's text (html_text), for when the file itself is
    markup. The writing rules read it; the kept words are looked for in both,
    since a word can show only in the markup (a link's address) or only in the
    text (split by tags), and each word is reported from the file when it is
    there, whose line numbers are exact.
    """
    tier_ok = section in TIER_NUMBERS_OK
    everything = {"org", "inside", "tier"}
    if visible is None:
        return mark_problems(text) + writing_problems(text, lang) + kept_problems(kept.find(text, everything, tier_ok))
    in_file = kept.find(text, {"org", "inside"})
    words = {h.text for h in in_file}
    in_text = [h for h in kept.find(visible, everything, tier_ok) if h.text not in words]
    return mark_problems(text) + writing_problems(visible, lang) + kept_problems(in_file + in_text)


def html_text(raw: str) -> str:
    """A built page's visible text and attribute values, lines kept."""
    raw = re.sub(r"<(script|style)\b.*?</\1>", lambda m: "\n" * m.group(0).count("\n"), raw, flags=re.S | re.I)
    attrs = " ".join(re.findall(r'\b(?:title|alt|aria-label|content|placeholder)="([^"]*)"', raw))
    text = re.sub(r"<[^>]+>", " ", raw)
    return html.unescape(text + "\n" + attrs)
