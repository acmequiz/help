# Attribution

Files in this repo that ACME did not write, and the terms they come with.

## Fonts (`docs/assets/fonts/`)

The site's text and headings use the fonts of the Read the Docs theme. The four
files are copied unchanged from the `mkdocs` package's `readthedocs` theme and are
served from the site itself (no request goes to another server). Each license is
beside the files and is copied to the built site with them.

| File | Font | Used for | License |
| --- | --- | --- | --- |
| `lato-normal.woff2`, `lato-bold.woff2`, `lato-normal-italic.woff2` | Lato 400, 700 and 400 italic, by Lukasz Dziedzic (tyPoland) | the text | SIL Open Font License 1.1: `LICENSE-lato-OFL.txt` |
| `Roboto-Slab-Bold.woff2` | Roboto Slab 700, by Christian Robertson, copyright Google Inc. | the headings | Apache License 2.0: `LICENSE-roboto-slab-apache-2.0.txt` |

## Theme

The pages are built with Zensical and its modern look (zensical-ui). The files in
`overrides-zensical/` (`main.html` and the `partials/` that begin as copies of the
theme's own) are changed copies of zensical-ui's templates; the theme's license is
`LICENSE-zensical-ui.txt` in the built site. The layout they give the page is
modeled on the Read the Docs theme's (a navigation column at the left, the text
beside it); the CSS that draws it is ACME's own, in `docs/assets/extra.css`.
