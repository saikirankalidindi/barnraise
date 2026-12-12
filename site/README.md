# Barnraise landing page

A single static page: `index.html` with its CSS and a few lines of JavaScript inline, plus the
icons and the social card. No build step and no dependencies. Fonts load from Google Fonts.

- **Preview:** open `index.html` in a browser, or run `python3 -m http.server -d site` from the
  repo root and visit http://localhost:8000.
- **Deploy:** `.github/workflows/pages.yml` publishes this folder to GitHub Pages on every push to
  `main` that changes it, once Pages is turned on (Settings > Pages > Source: GitHub Actions). The
  page's canonical and social-card URLs assume https://saikirankalidindi.github.io/barnraise/.
- **Images:** `icon.png`, `favicon.png`, `apple-touch-icon.png` and `og.png` come from
  `assets/make_site_images.py`, which resizes the listing icon and draws the social card from the
  run in `docs/evaluation.md`.

Every claim on the page comes from the README, `docs/USER_GUIDE.md`, `docs/evaluation.md` or the
code. Update the page when those change.
