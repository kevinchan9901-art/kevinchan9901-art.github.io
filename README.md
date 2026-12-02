# hipigomall.com

Official website of HIPI GOMALL SDN. BHD. (202301025435 (1519358-V)), Kuala Lumpur.
Static site served by GitHub Pages at https://hipigomall.com (custom domain via `CNAME`).

- `index.html`, `privacy.html`, `terms.html`: bilingual pages (zh / en). `?lang=en` opens the English version.
- `css/styles.css`, `js/main.js`: bump the `?v=` query in the HTML when these change.
- `assets/`: HG mark (`hg-mark.svg`), favicons, og image, partner logo.
- Binary files are committed as base64 text under `_b64/`, mirroring the repo path (`_b64/assets/og-image.png.b64` -> `assets/og-image.png`).
  The `Materialize binary assets` workflow decodes them, deletes the `.b64` files and commits the real files.
