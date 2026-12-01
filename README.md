# Amazioo Limited website

Static site deployed to Hostinger from the `main` branch.

## Editing
- Services: `src/services.json` (each service has its own card and quote option)
- Pages: `src/pages/*.html`; shared header/footer/head: `src/partials/`
- Styles: `css/style.css`; scripts: `js/main.js`

After editing anything in `src/`, run `python3 build.py` and commit the generated `*.html` files.
