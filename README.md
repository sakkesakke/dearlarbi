# Dear Larbi — dearlarbi.com

Website for **Dear Larbi**, a free companion app for people living with dementia and the families who care for them. Built by a son, in memory of his father Larbi.

## Structure

```
index.html            Home page (English in the HTML; other languages via JS)
privacy.html          Privacy notice (GDPR)
404.html              Not-found page
assets/css/site.css   All styles. Light + dark, RTL, reduced motion
assets/js/i18n.js     Translations: nl, fr, ar
assets/js/site.js     Language switch, live phone mock, early-access form
assets/fonts/         Self-hosted fonts (no third-party requests)
assets/brand/         Logo set: logo, logo-white, logo-stacked, mark, favicon, icons, og-image
tools/                Logo and icon generators (Python + fontTools + Playwright)
supabase/             Database schema for early-access sign-ups
CNAME                 Custom domain for GitHub Pages
```

No framework. English is the source in `index.html` and `privacy.html`; translations live in `assets/js/i18n.js` and `assets/js/privacy-i18n.js`.

Every text change is made in all four languages (EN, NL, FR, AR); see `CLAUDE.md`. Guides: run `python3 tools/build_articles.py` first (EN `/guides/`, NL `/nl/gids/`, FR `/fr/guide/`, AR `/ar/guides/`).

After changing text, run `python3 tools/build_i18n.py` to regenerate the crawlable language pages (`/nl/`, `/fr/`, `/ar/`), titles, hreflang, structured data and `sitemap.xml`, then push.

## Principles
- WCAG 2.1 AA (axe: 0 violations in light, dark and RTL), body text 18–20px, Atkinson Hyperlegible.
- Strict Content-Security-Policy, no cookies, no trackers, fonts self-hosted.
- Sign-ups go to Supabase (EU, Frankfurt) through one validated, rate-limited RPC; the table cannot be read from the browser.

## Fonts
Atkinson Hyperlegible (Braille Institute), Fraunces (Undercase Type), Noto Naskh Arabic (Google) — all SIL Open Font License.
