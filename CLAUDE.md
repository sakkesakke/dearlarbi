# Dear Larbi: working rules

## Always all four languages: English, Dutch, French, Arabic
Every task that adds or changes visible text must deliver it in **EN, NL, FR and AR**, in the same change. This applies to:
- the site (`index.html` English source, translations in `assets/js/i18n.js` and `assets/js/privacy-i18n.js`),
- the guides (NL/FR in `tools/articles_content.py`, EN/AR in `tools/articles_content_en_ar.py`): a new guide gets all four versions, with `slug`, `title`, `short`, `desc`, `lead`, `quick`, `body`, `doctor`, `app`, and for EN/AR `seo_title`/`seo_desc`,
- titles and meta descriptions (`META` in `tools/build_i18n.py`, `SEO` in `tools/articles_content.py`).

Never ship a language "later". Arabic is right-to-left: wrap phone numbers in `<bdi>` (HTML) or U+2066…U+2069 (plain text) so digit groups keep their order.

## Search snippets
Keep `<title>` at or under ~60 characters and meta descriptions at or under ~155.

## Build and check
1. `python3 tools/build_articles.py` (guides in `/guides/`, `/nl/gids/`, `/fr/guide/`, `/ar/guides/`, plus the guide lists on the home page)
2. `python3 tools/build_activities.py` (activity pack for care homes, text in `tools/activities_content.py`)
3. `python3 tools/build_i18n.py` (language home pages, hreflang, JSON-LD, `sitemap.xml`)
4. `npx html-validate index.html privacy.html 404.html nl fr ar guides activities` must give 0 errors.
5. Look at at least one Arabic page in a browser (RTL, numbers).

## Next ideas

Planned ideas for after the Mindveto launch: read `docs/NEXT-IDEAS.md` before starting new features.
