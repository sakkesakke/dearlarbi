"""Build the Dear Larbi guides: /nl/gids/ and /fr/guide/ (article pages + index pages).

Content lives in tools/articles_content.py. Run from the repo root:
    python3 tools/build_articles.py
Then run tools/build_i18n.py (it adds these pages to sitemap.xml).
"""
import html
import json
from pathlib import Path

from articles_content import ARTICLES, HELP, SEO, SRC

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://dearlarbi.com"
DATE = "2026-11-29"
LANGS = ("nl", "fr")
DIR = {"nl": "gids", "fr": "guide"}

T = {
    "nl": {
        "guides": "Gidsen", "guides_title": "Praktische gidsen bij dementie",
        "guides_lead": "Korte, duidelijke antwoorden op vragen die families elke dag stellen. Gebaseerd op betrouwbare bronnen, in gewone taal.",
        "home": "Home", "quick": "Kort antwoord", "doctor": "Wanneer bel je de arts?", "app": "Zo helpt Dear Larbi",
        "open": "Open de gratis app", "sources": "Bronnen", "updated": "Bijgewerkt op 29 november 2026",
        "related": "Lees ook", "help": "Hulp en een luisterend oor", "read": "Lees de gids",
        "disclaimer": "Deze informatie vervangt geen advies van een arts, apotheker of verpleegkundige. Start, stop of wijzig nooit zelf een medicijn.",
        "story": "Larbi's verhaal", "appnav": "De app", "helpnav": "Hulp nu", "openShort": "Open de app",
        "owner": "Dear Larbi is gemaakt door en eigendom van Said Amghar.",
        "fine": "Dear Larbi biedt informatie en steun, geen medisch advies. Raadpleeg altijd een arts of apotheker over gezondheid en medicijnen. © 2026 Said Amghar.",
        "privacy": "Privacy", "skip": "Naar de inhoud", "lang": "Taal", "memory": "In liefdevolle herinnering aan Larbi, en voor elke familie die deze weg gaat.",
        "other": "Ook in het Frans",
    },
    "fr": {
        "guides": "Guides", "guides_title": "Guides pratiques sur la démence",
        "guides_lead": "Des réponses courtes et claires aux questions que les familles se posent chaque jour. Fondées sur des sources fiables, en mots simples.",
        "home": "Accueil", "quick": "En bref", "doctor": "Quand appeler le médecin ?", "app": "Comment Dear Larbi vous aide",
        "open": "Ouvrir l'application gratuite", "sources": "Sources", "updated": "Mis à jour le 29 novembre 2026",
        "related": "À lire aussi", "help": "Aide et écoute", "read": "Lire le guide",
        "disclaimer": "Ces informations ne remplacent pas l'avis d'un médecin, d'un pharmacien ou d'un infirmier. Ne commencez, n'arrêtez et ne modifiez jamais un médicament vous-même.",
        "story": "L'histoire de Larbi", "appnav": "L'application", "helpnav": "Aide immédiate", "openShort": "Ouvrir l'app",
        "owner": "Dear Larbi est créé et détenu par Said Amghar.",
        "fine": "Dear Larbi offre information et soutien, pas d'avis médical. Consultez toujours un médecin ou un pharmacien pour la santé et les médicaments. © 2026 Said Amghar.",
        "privacy": "Confidentialité", "skip": "Aller au contenu", "lang": "Langue", "memory": "En mémoire affectueuse de Larbi, et pour chaque famille qui suit ce chemin.",
        "other": "Aussi en néerlandais",
    },
}
OG = {"nl": "nl_BE", "fr": "fr_BE"}


def url(lang, slug=None):
    base = f"{SITE}/{lang}/{DIR[lang]}/"
    return base + (f"{slug}.html" if slug else "")


def esc(s):
    return html.escape(s, quote=True)


def head(lang, title, desc, canonical, alternates, ld):
    alt = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{u}">' for l, u in alternates)
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="ltr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; base-uri 'self'; object-src 'none'">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="theme-color" content="#f7f4ee" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#10151f" media="(prefers-color-scheme: dark)">
  <link rel="canonical" href="{canonical}">
{alt}
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Dear Larbi">
  <meta property="og:locale" content="{OG[lang]}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE}/assets/brand/og-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/assets/brand/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/assets/brand/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="preload" href="/assets/fonts/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/site.css">
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
  <script src="/assets/js/i18n.js" defer></script>
  <script src="/assets/js/site.js" defer></script>
</head>
<body>
"""


def header(lang, lang_links):
    t = T[lang]
    opts = "".join(
        f'<option value="{l}" data-href="{href}"{" selected" if l == lang else ""}>{name}</option>'
        for l, name, href in lang_links
    )
    return f"""  <a class="skip" href="#main">{t['skip']}</a>
  <header class="site-header">
    <div class="wrap bar">
      <a class="brand" href="/{lang}/" aria-label="Dear Larbi, {t['home']}">
        <img class="logo-light" src="/assets/brand/logo.svg" alt="Dear Larbi" width="226" height="40">
        <img class="logo-dark" src="/assets/brand/logo-white.svg" alt="" width="226" height="40">
      </a>
      <nav class="nav" aria-label="Main">
        <a href="/{lang}/#story">{t['story']}</a>
        <a href="/{lang}/#app">{t['appnav']}</a>
        <a href="/{lang}/{DIR[lang]}/">{t['guides']}</a>
        <a href="/{lang}/#help">{t['helpnav']}</a>
      </nav>
      <div class="bar-end">
        <div class="lang">
          <label class="sr-only" for="lang">{t['lang']}</label>
          <select id="lang" name="lang">{opts}</select>
        </div>
        <a class="btn btn-primary" href="/app/">{t['openShort']}</a>
      </div>
    </div>
  </header>
"""


def footer(lang):
    t = T[lang]
    return f"""  <footer class="site-footer">
    <div class="wrap">
      <div class="foot">
        <div>
          <span class="brand"><img class="logo-light" src="/assets/brand/logo.svg" alt="Dear Larbi" width="203" height="36"><img class="logo-dark" src="/assets/brand/logo-white.svg" alt="" width="203" height="36"></span>
          <p class="memory">{t['memory']}</p>
        </div>
        <ul>
          <li><a href="/{lang}/#story">{t['story']}</a></li>
          <li><a href="/{lang}/{DIR[lang]}/">{t['guides']}</a></li>
          <li><a href="/app/">{t['appnav']}</a></li>
        </ul>
        <ul>
          <li><a href="mailto:hello@dearlarbi.com">hello@dearlarbi.com</a></li>
          <li><a href="/{lang}/privacy.html">{t['privacy']}</a></li>
        </ul>
      </div>
      <p class="owner">{t['owner']}</p>
      <p class="fine">{t['fine']}</p>
    </div>
  </footer>
</body>
</html>
"""


def lang_links_for(article=None):
    """Language switcher targets: the matching guide in nl/fr, the home page in en/ar."""
    nl = f"/nl/{DIR['nl']}/" + (f"{article['nl']['slug']}.html" if article else "")
    fr = f"/fr/{DIR['fr']}/" + (f"{article['fr']['slug']}.html" if article else "")
    return [("en", "English", "/"), ("nl", "Nederlands", nl), ("fr", "Français", fr), ("ar", "العربية", "/ar/")]


def article_page(a, lang):
    c = a[lang]
    t = T[lang]
    other = "fr" if lang == "nl" else "nl"
    canonical = url(lang, c["slug"])
    alternates = [("nl", url("nl", a["nl"]["slug"])), ("fr", url("fr", a["fr"]["slug"])), ("x-default", url("nl", a["nl"]["slug"]))]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article", "headline": c["title"], "description": c["desc"], "inLanguage": lang,
                "datePublished": DATE, "dateModified": DATE, "mainEntityOfPage": canonical,
                "image": f"{SITE}/assets/brand/og-image.png",
                "author": {"@type": "Organization", "name": "Dear Larbi", "url": SITE + "/"},
                "publisher": {"@type": "Organization", "name": "Dear Larbi", "url": SITE + "/",
                              "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/brand/icon-512.png"},
                              "founder": {"@type": "Person", "name": "Said Amghar"}},
                "citation": [SRC[k][1] for k in a["sources"]],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Dear Larbi", "item": f"{SITE}/{lang}/"},
                    {"@type": "ListItem", "position": 2, "name": t["guides"], "item": url(lang)},
                    {"@type": "ListItem", "position": 3, "name": c["short"], "item": canonical},
                ],
            },
        ],
    }
    quick = "".join(f"<li>{esc(q)}</li>" for q in c["quick"])
    sources = "".join(f'<li><a href="{s[1]}" rel="noopener">{esc(s[0])}</a></li>' for s in (SRC[k] for k in a["sources"]))
    related = "".join(
        f'<li><a href="{b[lang]["slug"]}.html">{esc(b[lang]["title"])}</a></li>' for b in ARTICLES if b is not a
    )
    body = f"""  <main id="main" class="wrap guide">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/{lang}/">Dear Larbi</a> <span aria-hidden="true">›</span> <a href="./">{t['guides']}</a></nav>
    <article>
      <header class="guide-head">
        <h1>{esc(c['title'])}</h1>
        <p class="lead">{esc(c['lead'])}</p>
        <p class="meta">{t['updated']} · <a href="{url(other, a[other]['slug'])}" hreflang="{other}" lang="{other}">{T[lang]['other']}</a></p>
      </header>
      <section class="quick" aria-labelledby="quick-t">
        <h2 id="quick-t">{t['quick']}</h2>
        <ul>{quick}</ul>
      </section>
      <div class="guide-body">{c['body']}</div>
      <aside class="box box-doctor" aria-labelledby="doc-t">
        <h2 id="doc-t">{t['doctor']}</h2>
        {c['doctor']}
      </aside>
      <aside class="box box-app" aria-labelledby="app-t">
        <h2 id="app-t">{t['app']}</h2>
        {c['app']}
        <p><a class="btn btn-primary" href="/app/">{t['open']}</a></p>
      </aside>
      <section class="box box-help" aria-labelledby="help-t">
        <h2 id="help-t">{t['help']}</h2>
        {HELP[lang]}
      </section>
      <section class="sources" aria-labelledby="src-t">
        <h2 id="src-t">{t['sources']}</h2>
        <ul>{sources}</ul>
        <p class="form-note">{t['disclaimer']}</p>
      </section>
      <nav class="related" aria-labelledby="rel-t">
        <h2 id="rel-t">{t['related']}</h2>
        <ul>{related}</ul>
      </nav>
    </article>
  </main>
"""
    seo_title, seo_desc = SEO.get(c["slug"], (f"{c['title']} | Dear Larbi", c["desc"]))
    return head(lang, seo_title, seo_desc, canonical, alternates, ld) + header(lang, lang_links_for(a)) + body + footer(lang)


def index_page(lang):
    t = T[lang]
    canonical = url(lang)
    alternates = [("nl", url("nl")), ("fr", url("fr")), ("x-default", url("nl"))]
    ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage", "name": t["guides_title"], "description": t["guides_lead"], "inLanguage": lang, "url": canonical,
        "hasPart": [{"@type": "Article", "headline": a[lang]["title"], "url": url(lang, a[lang]["slug"])} for a in ARTICLES],
    }
    cards = "".join(
        f"""<li class="guide-card"><h2><a href="{a[lang]['slug']}.html">{esc(a[lang]['title'])}</a></h2><p>{esc(a[lang]['desc'])}</p><span class="more" aria-hidden="true">{t['read']} →</span></li>"""
        for a in ARTICLES
    )
    body = f"""  <main id="main" class="wrap guide">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/{lang}/">Dear Larbi</a> <span aria-hidden="true">›</span> {t['guides']}</nav>
    <header class="guide-head">
      <h1>{t['guides_title']}</h1>
      <p class="lead">{t['guides_lead']}</p>
    </header>
    <ul class="guide-list">{cards}</ul>
    <aside class="box box-app">
      <h2>{t['app']}</h2>
      <p><a class="btn btn-primary" href="/app/">{t['open']}</a></p>
    </aside>
  </main>
"""
    return head(lang, f"{t['guides_title']} | Dear Larbi", t["guides_lead"], canonical, alternates, ld) + header(lang, lang_links_for()) + body + footer(lang)


def sitemap_entries():
    """(loc, [(hreflang, href), ...]) for build_i18n.py's sitemap."""
    out = []
    pairs = [(url("nl"), url("fr"))] + [(url("nl", a["nl"]["slug"]), url("fr", a["fr"]["slug"])) for a in ARTICLES]
    for nl, fr in pairs:
        alts = [("nl", nl), ("fr", fr), ("x-default", nl)]
        out += [(nl, alts), (fr, alts)]
    return out


def build():
    for lang in LANGS:
        d = ROOT / lang / DIR[lang]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(index_page(lang), encoding="utf-8")
        for a in ARTICLES:
            (d / f"{a[lang]['slug']}.html").write_text(article_page(a, lang), encoding="utf-8")
    print("guides built:", sorted(str(p.relative_to(ROOT)) for p in ROOT.glob("*/g*/*.html")))


if __name__ == "__main__":
    build()
