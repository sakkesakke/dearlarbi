"""Build the Dear Larbi guides: /nl/gids/ and /fr/guide/ (article pages + index pages).

Content lives in tools/articles_content.py. Run from the repo root:
    python3 tools/build_articles.py
Then run tools/build_i18n.py (it adds these pages to sitemap.xml).
"""
import html
import json
from pathlib import Path

from activities_content import PACK
from articles_content import ARTICLES, SEO, SRC
from articles_content_en_ar import EN_AR

# Every guide exists in all four site languages.
for _a in ARTICLES:
    _a.update(EN_AR[_a["id"]])

# Help box and emergency numbers per country, from the app's country table (see world_help.py).
from world_help import help_boxes, localize_emergency, localize_quick

HELP = help_boxes()
LOCAL_ONLY = {"belgium"}  # guides about one country keep that country's emergency number

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://dearlarbi.com"
DATE = "2026-12-09"
MONTHS = {
    "nl": "januari februari maart april mei juni juli augustus september oktober november december".split(),
    "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
    "en": "January February March April May June July August September October November December".split(),
    "ar": "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر".split(),
}


def long_date(lang):
    y, m, d = (int(x) for x in DATE.split("-"))
    return f"{'1er' if lang == 'fr' and d == 1 else d} {MONTHS[lang][m - 1]} {y}"
LANGS = ("en", "nl", "fr", "ar")
DIR = {"en": "guides", "nl": "gids", "fr": "guide", "ar": "guides"}
RTL = {"ar"}
NAMES = {"en": "English", "nl": "Nederlands", "fr": "Français", "ar": "العربية"}

T = {
    "nl": {
        "guides": "Gidsen", "guides_title": "Praktische gidsen bij dementie",
        "guides_lead": "Korte, duidelijke antwoorden op vragen die families elke dag stellen. Gebaseerd op betrouwbare bronnen, in gewone taal.",
        "guides_desc": "Gratis gidsen in gewone taal voor families met dementie: Lewy body, onrust, slaap, dwalen, eten, wassen, delier en steun voor mantelzorgers.",
        "home": "Home", "quick": "Kort antwoord", "doctor": "Wanneer bel je de arts?", "app": "Zo helpt Dear Larbi",
        "open": "Open de gratis app", "sources": "Bronnen", "updated": "Bijgewerkt op {date}",
        "related": "Lees ook", "help": "Hulp en een luisterend oor", "read": "Lees de gids",
        "disclaimer": "Deze informatie vervangt geen advies van een arts, apotheker of verpleegkundige. Start, stop of wijzig nooit zelf een medicijn.",
        "story": "Larbi's verhaal", "appnav": "De app", "helpnav": "Hulp nu", "openShort": "Open de app",
        "owner": "Dear Larbi is gemaakt door en eigendom van", "owner_name": "Said Amghar", "owner_end": ".",
        "fine": "Dear Larbi biedt informatie en steun, geen medisch advies. Raadpleeg altijd een arts of apotheker over gezondheid en medicijnen. © 2026 Said Amghar.",
        "privacy": "Privacy", "skip": "Naar de inhoud", "lang": "Taal", "memory": "In liefdevolle herinnering aan Larbi, en voor elke familie die deze weg gaat.",
        "also": "Ook in",
    },
    "fr": {
        "guides": "Guides", "guides_title": "Guides pratiques sur la démence",
        "guides_lead": "Des réponses courtes et claires aux questions que les familles se posent chaque jour. Fondées sur des sources fiables, en mots simples.",
        "guides_desc": "Guides gratuits et clairs pour les familles face à la démence : Lewy body, agitation, sommeil, errance, repas, toilette, delirium et aidants.",
        "home": "Accueil", "quick": "En bref", "doctor": "Quand appeler le médecin ?", "app": "Comment Dear Larbi vous aide",
        "open": "Ouvrir l'application gratuite", "sources": "Sources", "updated": "Mis à jour le {date}",
        "related": "À lire aussi", "help": "Aide et écoute", "read": "Lire le guide",
        "disclaimer": "Ces informations ne remplacent pas l'avis d'un médecin, d'un pharmacien ou d'un infirmier. Ne commencez, n'arrêtez et ne modifiez jamais un médicament vous-même.",
        "story": "L'histoire de Larbi", "appnav": "L'application", "helpnav": "Aide immédiate", "openShort": "Ouvrir l'app",
        "owner": "Dear Larbi a été créé par", "owner_name": "Said Amghar", "owner_end": ", qui en est le propriétaire.",
        "fine": "Dear Larbi offre information et soutien, pas d'avis médical. Consultez toujours un médecin ou un pharmacien pour la santé et les médicaments. © 2026 Said Amghar.",
        "privacy": "Confidentialité", "skip": "Aller au contenu", "lang": "Langue", "memory": "À la douce mémoire de Larbi, et pour chaque famille qui vit la même épreuve.",
        "also": "Aussi en",
    },
}
T["en"] = {
    "guides": "Guides", "guides_title": "Practical dementia guides",
    "guides_lead": "Short, clear answers to questions families ask every day. Based on reliable sources, in plain language.",
        "guides_desc": "Free, plain-language guides for families living with dementia: Lewy body, agitation, sleep, wandering, eating, washing, delirium and carers.",
    "home": "Home", "quick": "In short", "doctor": "When should you call the doctor?", "app": "How Dear Larbi helps",
    "open": "Open the free app", "sources": "Sources", "updated": "Updated {date}",
    "related": "Read also", "help": "Help and someone to listen", "read": "Read the guide",
    "disclaimer": "This information does not replace advice from a doctor, pharmacist or nurse. Never start, stop or change a medicine yourself.",
    "story": "Larbi's story", "appnav": "The app", "helpnav": "Help now", "openShort": "Open the app",
    "owner": "Dear Larbi is made and owned by", "owner_name": "Said Amghar", "owner_end": ".",
    "fine": "Dear Larbi offers information and support, not medical advice. Always ask a doctor or pharmacist about health and medicines. © 2026 Said Amghar.",
    "privacy": "Privacy", "skip": "Skip to content", "lang": "Language", "memory": "In loving memory of Larbi, and for every family on this road.",
    "also": "Also in",
}
T["ar"] = {
    "guides": "الأدلة", "guides_title": "أدلة عملية حول الخرف",
    "guides_lead": "إجابات قصيرة وواضحة عن الأسئلة التي تطرحها العائلات كل يوم. مبنية على مصادر موثوقة، وبلغة بسيطة.",
        "guides_desc": "أدلة مجانية بلغة بسيطة لعائلات مرضى الخرف: خرف أجسام ليوي، والهياج، والنوم، والتجوّل، والأكل، والاستحمام، والهذيان، ودعم مقدّمي الرعاية.",
    "home": "الرئيسية", "quick": "باختصار", "doctor": "متى تتصل بالطبيب؟", "app": "كيف يساعدك Dear Larbi",
    "open": "افتح التطبيق المجاني", "sources": "المصادر", "updated": "آخر تحديث: {date}",
    "related": "اقرأ أيضًا", "help": "المساعدة ومن يستمع إليك", "read": "اقرأ الدليل",
    "disclaimer": "لا تغني هذه المعلومات عن نصيحة الطبيب أو الصيدلي أو الممرض. لا تبدأ دواءً ولا توقفه ولا تغيّره بنفسك أبدًا.",
    "story": "قصة العربي", "appnav": "التطبيق", "helpnav": "مساعدة فورية", "openShort": "افتح التطبيق",
    "owner": "Dear Larbi من إنشاء", "owner_name": "سعيد أمغار", "owner_end": " وملكه.",
    "fine": "يقدّم Dear Larbi معلومات ودعمًا، لا نصيحة طبية. استشر دائمًا طبيبًا أو صيدليًا في ما يخص الصحة والأدوية. © 2026 Said Amghar.",
    "privacy": "الخصوصية", "skip": "انتقل إلى المحتوى", "lang": "اللغة", "memory": "في ذكرى العربي بكل محبة، ولكل عائلة تسير في هذا الطريق.",
    "also": "متوفر أيضًا بـ",
}
OG = {"en": "en_GB", "nl": "nl_BE", "fr": "fr_BE", "ar": "ar_MA"}


AR_PRELOAD = "".join(
    f'  <link rel="preload" href="/assets/fonts/noto-naskh-arabic-arabic-{w}-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
    for w in ("400", "700")
)


def home(lang):
    return "/" if lang == "en" else f"/{lang}/"


def url(lang, slug=None):
    base = f"{SITE}{home(lang)}{DIR[lang]}/"
    return base + (f"{slug}.html" if slug else "")


def esc(s):
    return html.escape(s, quote=True)


def head(lang, title, desc, canonical, alternates, ld):
    alt = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{u}">' for l, u in alternates)
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang in RTL else 'ltr'}">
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
{AR_PRELOAD if lang in RTL else ""}  <link rel="preload" href="/assets/fonts/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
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
      <a class="brand" href="{home(lang)}" aria-label="Dear Larbi, {t['home']}">
        <picture><source media="(prefers-color-scheme: dark)" srcset="/assets/brand/logo-white.svg"><img src="/assets/brand/logo.svg" alt="Dear Larbi" width="226" height="40"></picture>
      </a>
      <nav class="nav" aria-label="Main">
        <a href="{home(lang)}#story">{t['story']}</a>
        <a href="{home(lang)}#app">{t['appnav']}</a>
        <a href="{home(lang)}{DIR[lang]}/">{t['guides']}</a>
        <a href="{home(lang)}#help">{t['helpnav']}</a>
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
          <span class="brand"><picture><source media="(prefers-color-scheme: dark)" srcset="/assets/brand/logo-white.svg"><img src="/assets/brand/logo.svg" alt="Dear Larbi" width="203" height="36"></picture></span>
          <p class="memory">{t['memory']}</p>
        </div>
        <ul>
          <li><a href="{home(lang)}#story">{t['story']}</a></li>
          <li><a href="{home(lang)}{DIR[lang]}/">{t['guides']}</a></li>
          <li><a href="{home(lang)}{PACK[lang]['path']}/">{PACK[lang]['nav']}</a></li>
          <li><a href="/app/">{t['appnav']}</a></li>
        </ul>
        <ul>
          <li><a href="mailto:hello@dearlarbi.com">hello@dearlarbi.com</a></li>
          <li><a href="{home(lang)}privacy.html">{t['privacy']}</a></li>
        </ul>
      </div>
      <p class="owner">{t['owner']} <a href="https://www.linkedin.com/in/amghar-said-67a95a22/" rel="author noopener">{t['owner_name']}</a>{t['owner_end']}</p>
      <p class="fine">{t['fine']}</p>
    </div>
  </footer>
</body>
</html>
"""


def lang_links_for(article=None):
    """Language switcher targets: the matching guide (or guides index) in every language."""
    return [(l, NAMES[l], home(l) + DIR[l] + "/" + (f"{article[l]['slug']}.html" if article else "")) for l in LANGS]


def alternates_for(article=None):
    alts = [(l, url(l, article[l]["slug"] if article else None)) for l in LANGS]
    return alts + [("x-default", alts[0][1])]


def article_page(a, lang):
    c = a[lang]
    t = T[lang]
    canonical = url(lang, c["slug"])
    alternates = alternates_for(a)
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
                    {"@type": "ListItem", "position": 1, "name": "Dear Larbi", "item": f"{SITE}{home(lang)}"},
                    {"@type": "ListItem", "position": 2, "name": t["guides"], "item": url(lang)},
                    {"@type": "ListItem", "position": 3, "name": c["short"], "item": canonical},
                ],
            },
        ],
    }
    also = ", ".join(
        f'<a href="{url(l, a[l]["slug"])}" hreflang="{l}" lang="{l}">{NAMES[l]}</a>' for l in LANGS if l != lang
    )
    world = a["id"] not in LOCAL_ONLY
    if world:
        c = {**c, "body": localize_emergency(c["body"], lang), "doctor": localize_emergency(c["doctor"], lang),
             "quick": [localize_quick(q, lang) for q in c["quick"]]}
    quick = "".join(f"<li>{esc(q)}</li>" for q in c["quick"])
    sources = "".join(f'<li><a href="{s[1]}" rel="noopener">{esc(s[0])}</a></li>' for s in (SRC[k] for k in a["sources"]))
    related = "".join(
        f'<li><a href="{b[lang]["slug"]}.html">{esc(b[lang]["title"])}</a></li>' for b in ARTICLES if b is not a
    )
    body = f"""  <main id="main" class="wrap guide">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{home(lang)}">Dear Larbi</a> <span aria-hidden="true">›</span> <a href="./">{t['guides']}</a></nav>
    <article>
      <header class="guide-head">
        <h1>{esc(c['title'])}</h1>
        <p class="lead">{esc(c['lead'])}</p>
        <p class="meta">{t['updated'].format(date=long_date(lang))} · {t['also']}: {also}</p>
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
    seo_title, seo_desc = SEO.get(c["slug"], (c.get("seo_title", f"{c['title']} | Dear Larbi"), c.get("seo_desc", c["desc"])))
    return head(lang, seo_title, seo_desc, canonical, alternates, ld) + header(lang, lang_links_for(a)) + body + footer(lang)


def index_page(lang):
    t = T[lang]
    canonical = url(lang)
    alternates = alternates_for()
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
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{home(lang)}">Dear Larbi</a> <span aria-hidden="true">›</span> {t['guides']}</nav>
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
    return head(lang, f"{t['guides_title']} | Dear Larbi", t["guides_desc"], canonical, alternates, ld) + header(lang, lang_links_for()) + body + footer(lang)


def sitemap_entries():
    """(loc, [(hreflang, href), ...]) for build_i18n.py's sitemap."""
    out = []
    for a in [None] + ARTICLES:
        alts = alternates_for(a)
        out += [(href, alts) for l, href in alts if l != "x-default"]
    return out


HOME_LABELS = {
    "en": ("In English", "All English guides"), "nl": ("In Dutch", "All Dutch guides"),
    "fr": ("In French", "All French guides"), "ar": ("In Arabic", "All Arabic guides"),
}


def home_guides_block():
    """Guide lists for the home page (index.html, between the guides:start/end markers)."""
    cols = []
    for l in LANGS:
        rtl = ' dir="rtl"' if l in RTL else ""
        items = "".join(
            f'<li><a href="{home(l)}{DIR[l]}/{a[l]["slug"]}.html" hreflang="{l}" lang="{l}"{rtl}>{esc(a[l]["title"])}</a></li>' for a in ARTICLES
        )
        h, all_ = HOME_LABELS[l]
        cols.append(f'<div><h3 data-i18n="guides.{l}">{h}</h3><ul class="guides-home">{items}</ul><p><a data-i18n="guides.all{l}" href="{home(l)}{DIR[l]}/">{all_}</a></p></div>')
    return "<!-- guides:start -->\n" + "\n".join(cols) + "\n<!-- guides:end -->"


def write_home_block():
    import re
    p = ROOT / "index.html"
    s = p.read_text(encoding="utf-8")
    s2 = re.sub(r"<!-- guides:start -->.*?<!-- guides:end -->", lambda m: home_guides_block(), s, flags=re.S)
    assert s2 != s or home_guides_block() in s, "guides markers missing in index.html"
    p.write_text(s2, encoding="utf-8")


def write_llms_txt():
    """/llms.txt: a plain summary with links, for AI assistants and answer engines."""
    lines = [
        "# Dear Larbi",
        "",
        "> Free companion app and plain-language guides for people living with dementia and the families who care for them. "
        "In English, Dutch, French and Arabic. Made by Said Amghar in memory of his father Larbi. "
        "Information and support, not medical advice.",
        "",
        "- App: https://dearlarbi.com/app/",
        "- Free activity pack for care homes: https://dearlarbi.com/activities/",
        "- Privacy: https://dearlarbi.com/privacy.html (no cookies, no trackers)",
        "- Contact: hello@dearlarbi.com",
        "",
        "## Guides (English)",
        "",
    ]
    lines += [f"- [{a['en']['title']}]({url('en', a['en']['slug'])}): {a['en']['desc']}" for a in ARTICLES]
    lines += ["", "## Other languages", ""]
    lines += [f"- {NAMES[l]}: {url(l)}" for l in LANGS if l != "en"]
    (ROOT / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build():
    write_llms_txt()
    for lang in LANGS:
        d = ROOT / home(lang).strip("/") / DIR[lang]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(index_page(lang), encoding="utf-8")
        for a in ARTICLES:
            (d / f"{a[lang]['slug']}.html").write_text(article_page(a, lang), encoding="utf-8")
    write_home_block()
    print("guides built:", sorted(str(p.relative_to(ROOT)) for p in [*ROOT.glob("*/g*/*.html"), *ROOT.glob("guides/*.html")]))


if __name__ == "__main__":
    build()
