# ACME Help

Written help for ACME's apps, in English (`docs/en`) and Spanish (`docs/es`): a shared start page, then one section per app (the Question Editor now, Swordful soon). Built with [Zensical](https://zensical.org/) (its modern look), once per language: English at the site root, Spanish under `/es/`, with a language menu in the header that goes to the other language's home page.

**Not yet published.** The site goes public at help.acmequiz.com on ACME's go. The build is plain static files with no outside fonts, scripts or trackers.

## Build

```
python -m venv .venv
.venv/Scripts/python -m pip install --require-hashes -r requirements.txt
git config core.hooksPath .githooks          # the leak check runs before every push
.venv/Scripts/python tools/build.py          # site/: strict; a broken link or a page missing from the nav fails
.venv/Scripts/python tools/build.py --serve es   # preview one language at http://127.0.0.1:8000 (own folder .serve/, so site/ stays)
```

`mkdocs.yml` is the one source: the nav, the theme settings and the Spanish nav labels (under the i18n plugin's `nav_translations`). `tools/build.py` writes one Zensical config per language from it (`.zensical-<lang>.yml`, not committed) and builds each. Set `DOCS_SITE_URL` only when a host wants canonical links (the Pages workflow sets https://help.acmequiz.com/).

**Fallback until the switch is final:** the same `mkdocs.yml` still builds with MkDocs and Material in a separate venv (`pip install -r requirements-material.txt`, then `mkdocs build`), with `overrides/` and `tools/mkdocs_hooks.py`.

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
- `docs/<lang>/swordful/`: Swordful's section, coming soon.
- `docs/assets/`: shared files, copied into each language's build.
- `overrides-zensical/partials/header.html`: inside a section, the header names its app (names in `tools/apps.json`).
- `tools/`: the build, the checks and their rules. `tools/siteshape.py` holds the site's shape (the languages from `mkdocs.yml`, the apps from `tools/apps.json`, which section a path is in); every tool reads it there.
- Screenshots come later: each place for one is a `!!! screenshot "id"` placeholder.

## Licenses

`overrides-zensical/partials/header.html` is changed from Zensical UI (MIT License, `overrides-zensical/LICENSE-zensical-ui.txt`); `overrides/partials/header.html` (the fallback) from Material for MkDocs (MIT License, `overrides/LICENSE-mkdocs-material.txt`).
