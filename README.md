# ACME Help

Written help for ACME's apps, in English (`docs/en`) and Spanish (`docs/es`): a shared start page, then one section per app (the Question Editor, and Swordful, whose pages are coming one by one). Built with [Zensical](https://zensical.org/) (its modern look), once per language: English at the site root, Spanish under `/es/`, with a language menu at the bottom of the left column that opens the same page in the other language (its start page or the home page when that page is not built there).

**Not yet published.** The site goes public at help.acmequiz.com on ACME's go. The build is plain static files with no outside fonts, scripts or trackers.

## Build

```
python -m venv .venv
.venv/Scripts/python -m pip install --require-hashes -r requirements.txt
git config core.hooksPath .githooks          # the leak check runs before every push
.venv/Scripts/python tools/build.py          # site/: strict; a broken link or a page missing from the nav fails
.venv/Scripts/python tools/build.py --serve es   # preview one language at http://127.0.0.1:8000 (own folder .serve/, so site/ stays)
```

`mkdocs.yml` is the one source: the nav, the theme settings and the languages (the top-level `languages` list, with each one's `nav_translations` for the nav labels). `tools/build.py` writes one Zensical config per language from it (`.zensical-<lang>.yml`, not committed) and builds each. Set `DOCS_SITE_URL` only when a host wants canonical links (the Pages workflow sets https://help.acmequiz.com/).

## Checks

```
.venv/Scripts/python tools/check_public.py     # nothing ACME-only, no secrets; strict build of every language
.venv/Scripts/python tools/check_labels.py     # every bold label is the app's own words
.venv/Scripts/python -m unittest discover -s tools -p "test_*.py"
```

`check_public.py` runs before every push (`.githooks/pre-push`) and in CI (`.github/workflows/check.yml`, over every commit). `check_labels.py` reads each app's locale files from the app's checkout beside this one (`tools/apps.json`) with `git show`, so the checkout is never changed; it runs locally. See each script's header.

## Publish

`.github/workflows/pages.yml` builds on every push to `main`, checks the exact files, and uploads them for GitHub Pages. It waits for `check.yml` first. Its deploy job runs only from `main` and only when the repo variable `HELP_PAGES` is `on`, set at the go.

## Layout

- `docs/<lang>/index.md`: the start page, listing each app.
- `docs/<lang>/question-editor/`: the editor's help, by role (`start`, `editors`, `project-managers`, `org-admins`, `tournament-directors`), its overview (`index.md`), terms and What's New. The same path in both languages.
- `docs/<lang>/swordful/`: Swordful's section: a start page and the pages written so far (see its nav in `mkdocs.yml`).
- `docs/assets/`: shared files, copied into each language's build.
- `overrides-zensical/`: the theme's changed templates (`main.html` and the header, nav and nav-item partials; inside a section the header names its app, names in `tools/apps.json`) and ACME's own `acme-pagination.html`.
- `tools/`: the build, the checks and their rules. The search ranking is `tools/search-phrase.js`, put into each language's search worker by `tools/searchpatch.py` at build time (a typed phrase, or a label from the app's screen, finds its explanation first; the build also adds each section's bold labels to `search.json`); `tools/test_search.py` runs the real worker in node. `tools/siteshape.py` holds the site's shape (the languages from `mkdocs.yml`, the apps from `tools/apps.json`, which section a path is in); every tool reads it there.
- Screenshots: each place for one is a `!!! screenshot "id"` placeholder until the picture is filled in; the build leaves the unfilled boxes out (`--show-screenshots` shows them).

## Licenses

`overrides-zensical/main.html` and `overrides-zensical/partials/header.html`, `nav.html` and `nav-item.html` are changed copies of Zensical UI's own files (MIT License, `overrides-zensical/LICENSE-zensical-ui.txt`); each file's top comment names the version it copies. `overrides-zensical/partials/acme-pagination.html` is ACME's own.
