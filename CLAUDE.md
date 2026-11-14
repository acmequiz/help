# ACME Help: notes for agents

This repo is **public from the go**: every file in every commit can be read by anyone, and the site help.acmequiz.com is built from it. Built with Zensical (modern look) by `tools/build.py`, once per language from the one `mkdocs.yml` (English at the root, Spanish under `/es/`; folder layout `docs/en/...`, `docs/es/...`, same paths; Spanish nav labels in its `nav_translations`; every page must be in the nav), one section per app (`question-editor/`, `swordful/`). Commit and push straight to `main` in small commits; stage by path, never `git add -A`. Until the go, never turn on GitHub Pages, add a CNAME or change the repo's visibility.

## Never here: ACME's own pages

ACME's own pages, and anything about ACME's internal tools, plans or people, go only in the private repo `acmequiz/help-acme`. Nothing in this repo links to it or describes what is in it. The pre-push hook refuses a push that would publish such text, and CI checks again.

## Before you push

1. After cloning: `git config core.hooksPath .githooks` (the hook runs `tools/check_public.py --pre-push`).
2. `.venv/Scripts/python tools/check_labels.py` prints PASS (it reads each app's locale files from its checkout beside this one; see `tools/apps.json`).
3. `.venv/Scripts/python tools/check_public.py` prints PASS (the leak check and the strict build of every language). The only real email address a page may hold is ACME's public contact, support@acmequiz.com.

## How the pages are written

- **Bold is a label from the screen, and only that.** Each bold span must be the exact text of a string in the app's locale file for that language (for the editor: `app/src/locales/<lang>.json` or a command's `strings.<lang>.json` or `queries.<lang>.json`, at the ref in `tools/apps.json`). A menu path is one bold span with ` › ` between steps (`**Settings › General**`), and each step must be a label. Never bold for emphasis or as a lead-in: use a heading instead. Keys use pymdownx.keys: `++ctrl+k++`, `++alt+arrow-down++`.
- Copy labels from the locale file, not from memory; describe what the app does now (read its components when unsure).
- Follow ACME's writing rules (the planning repo's `team/rules/writing.md`): American English; say AI, never a model's name; name no organization; name no command ids, tables or code. `tools/check_public.py` and `tools/check_labels.py` enforce what they can, with the words they look for kept as hashes in `tools/kept-words.txt`.
- Spanish in the editor's section uses usted, like the editor's `es.json`, and the editor's own Spanish terms (Administrador del proyecto, Colecciones, Listas de citas...). Swordful's Spanish uses tú.
- Short pages by task: what it is for, then numbered steps, then what to know. Second person, present tense.
- Links are relative `.md` links.
- Each app's section has a What's New page: by month, newest first, dated when a feature reaches the live app, in users' words, with fixes summed up in one line.
- A new app's section: its folder in both languages, its nav entry in `mkdocs.yml` and its entry in `tools/apps.json` (header name per language, locale files). A new language: its block in `mkdocs.yml` (under the i18n `languages`) and `docs/<lang>/`; the build and both checks read it through `tools/siteshape.py` (not `site.py`: Python has its own `site` module).
- English first, Spanish later: a page listed in `tools/spanish-pending.txt` (one path per line, as written inside a language's folder; `#` lines are notes) may lack its Spanish page or differ from it in screenshot placeholders, a missing one is left out of the Spanish nav, and the labels on an existing Spanish page are not checked until the list is emptied (the writing and leak rules still are). The English page is checked as always, and an entry that is not an English page fails. Empty the list when its Spanish pass is done; with it empty, every check is as strict as before.
- Colors and layout: one look only, no switch between looks (Kevin, 11-14): the NextGEN navy left column (`--acme-nav-*`, NextGEN's Light look) beside a slight gray reading side (#f6f6f6 across the whole side, the 800px column included, no white box; boxes inside pages keep their own fills). The layout is Read the Docs': Lato text 16/24 and Roboto Slab headings (the four font files and their licenses are in `docs/assets/fonts/`, self-hosted, `theme.font` stays false; `ATTRIBUTION.md` lists them), a 300px full-height left column with a band (name, search pill that opens the theme's search, English | Español), the current page and its sections in the tree, no right-hand "On this page" column, no header bar from 960px up (a 50px bar with Menu and Search below), the text at most 800px wide, Previous / Next buttons. `overrides-zensical/` holds the changed copies of the theme's `main.html` and `partials/header.html`, `nav.html`, `nav-item.html` (each comment names the zensical-ui version it copies; a bump of the pin fails a test until they are copied again). Every value is one of the `--acme-*` colors at the top of `docs/assets/extra.css` (copied from MatchMaker's theme tokens); never a literal color elsewhere in the CSS. `LookColors` in `tools/test_build.py` fails when a text pair drops under 4.5:1. The search window is a shadow root: only `search-close.js` can style inside it. The Material fallback build (`overrides/`) keeps its own old layout.
- Screenshot placeholders (filled by the screenshot script, 1280 and 390 px), only from fixture data, never real people or organizations:

  ```
  !!! screenshot "page-what"
      One line: the screen and state the picture shows.
  ```

  Ids are lowercase with hyphens, unique in the language, and the same, in the same order, on the English and Spanish page.
- A picture, once taken, replaces its placeholder in the page: `![what the picture shows](../../assets/en/<id>.png)` (path relative to the page's folder inside `docs/<lang>/`, so two folders deep: `../../assets/...` from `docs/en/question-editor/start/x.md`, one folder deep: `../assets/...`; the file is `docs/assets/<lang>/<id>.png`, the shared `docs/assets/` folder is copied into each language's build, and the preview). The alt text says what the picture shows, in plain words. Every picture opens enlarged on a click, tap or Enter (`docs/assets/zoom.js`, styled by the `.acme-zoom` rules in `extra.css`, English and Spanish words in the script), so nothing extra goes in the page for it. A page with a picture on one language and a box on the other is listed in `tools/spanish-pending.txt` until the Spanish pass.
- The build leaves the unfilled boxes out of the site: `extra.hide_empty_screenshots: true` in `mkdocs.yml` (delete that block when no page has a box left; `tools/build.py --show-screenshots` builds with the boxes). The pages and both checks still hold the placeholders.
