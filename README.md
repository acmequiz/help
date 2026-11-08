# ACME Help

Written help for ACME's apps, in English (`docs/en`) and Spanish (`docs/es`): a shared start page, then one section per app (the Question Editor now, Swordful soon). Built with [MkDocs](https://www.mkdocs.org/) and the Material theme.

**Not yet published.** The site goes public at help.acmequiz.com on ACME's go. The build is plain static files with relative links and no outside fonts, scripts or trackers, so it can be served from any host.

## Build

```
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
git config core.hooksPath .githooks     # the leak check runs before every push
.venv/Scripts/mkdocs build              # strict: any broken link or missing page fails
.venv/Scripts/mkdocs serve              # preview at http://127.0.0.1:8000
```

Set `NO_MKDOCS_2_WARNING=1` to hide MkDocs' notice about version 2. Set `DOCS_SITE_URL` only when a host wants canonical links; the site works without it.

## Checks

```
.venv/Scripts/python tools/check_public.py     # nothing ACME-only, no secrets; strict build
.venv/Scripts/python tools/check_labels.py     # every bold label is the app's own words
```

`check_public.py` runs before every push (`.githooks/pre-push`) and in CI (`.github/workflows/check.yml`, over every commit). `check_labels.py` reads each app's locale files from the app's checkout beside this one (`tools/apps.json`) with `git show`, so the checkout is never changed; it runs locally. See each script's header.

## Layout

- `docs/<lang>/index.md`: the start page, listing each app.
- `docs/<lang>/question-editor/`: the editor's help, by role (`start`, `editors`, `project-managers`, `org-admins`, `tournament-directors`), its overview (`index.md`) and What's New. The same path in both languages.
- `docs/<lang>/swordful/`: Swordful's section, coming soon.
- `overrides/partials/header.html`: inside a section, the header names its app (names in `tools/apps.json`).
- `tools/`: the checks and their rules.
- Screenshots come later: each place for one is a `!!! screenshot "id"` placeholder.

## Licenses

`overrides/partials/header.html` is changed from Material for MkDocs (MIT License, `overrides/LICENSE-mkdocs-material.txt`).
