"""Build static, crawlable language versions of the site (SEO).

English lives in /index.html and /privacy.html (the source of truth).
This script writes /nl/, /fr/ and /ar/ copies with every [data-i18n] text,
<html lang/dir>, titles, descriptions, canonical, hreflang and JSON-LD filled in,
and refreshes the head of the English pages and sitemap.xml.

Run from the repo root:  python3 tools/build_i18n.py
"""
import json
import subprocess
from pathlib import Path
from bs4 import BeautifulSoup

from build_activities import ALTERNATES, UPDATED, path as activities_path
from build_articles import sitemap_entries

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://dearlarbi.com"
LANGS = ["en", "nl", "fr", "ar"]
RTL = {"ar"}
OG_LOCALE = {"en": "en_GB", "nl": "nl_BE", "fr": "fr_BE", "ar": "ar_MA"}
TODAY = "2026-12-09"

# Titles and descriptions written for search (kept under ~60 / ~160 characters where possible).
META = {
    "index": {
        "en": ("Dear Larbi — free dementia care app for families",
               "Free app for people with dementia and their families: day clock, medication tracker, care diary and clear steps for hard moments. For every form of dementia."),
        "nl": ("Dear Larbi — gratis dementie-app voor mantelzorgers",
               "Gratis app bij dementie: dagklok, medicatie, zorgdagboek en duidelijke stappen bij onrust of hallucinaties. Voor alzheimer, Lewy body en elke vorm."),
        "fr": ("Dear Larbi — appli gratuite pour la démence et les aidants",
               "Application gratuite pour la démence et les aidants : horloge du jour, médicaments, journal de soins et conseils face à l'agitation. Toutes les formes."),
        "ar": ("Dear Larbi — تطبيق مجاني لرعاية مرضى الخرف وعائلاتهم",
               "تطبيق مجاني للمصابين بالخرف ومقدّمي الرعاية: ساعة اليوم، ومتابعة الأدوية، ومذكرات الرعاية، وخطوات واضحة عند القلق أو الهلوسة. لكل أنواع الخرف."),
    },
    "privacy": {
        "en": ("Privacy policy — Dear Larbi", "How Dear Larbi handles your data: no cookies, no trackers, your email stored in the EU and only with your consent."),
        "nl": ("Privacyverklaring — Dear Larbi", "Hoe Dear Larbi met je gegevens omgaat: geen cookies, geen trackers, je e-mailadres in de EU en alleen met je toestemming."),
        "fr": ("Confidentialité — Dear Larbi", "Comment Dear Larbi traite vos données : pas de cookies, pas de traceurs, votre e-mail conservé dans l'UE et uniquement avec votre accord."),
        "ar": ("الخصوصية — Dear Larbi", "كيف يتعامل Dear Larbi مع بياناتك: لا ملفات تعريف ارتباط، ولا تتبع، وبريدك محفوظ في الاتحاد الأوروبي وبموافقتك فقط."),
    },
}

PAGES = {"index": "index.html", "privacy": "privacy.html"}


def url_for(page, lang):
    base = "/" if lang == "en" else f"/{lang}/"
    return SITE + base + ("" if page == "index" else PAGES[page])


def load_dicts():
    js = (
        "global.window={};"
        "require(process.argv[1]+'/assets/js/i18n.js');"
        "require(process.argv[1]+'/assets/js/privacy-i18n.js');"
        "process.stdout.write(JSON.stringify(window.DL_I18N));"
    )
    out = subprocess.run(["node", "-e", js, str(ROOT)], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def json_ld(soup, page, lang, dicts):
    """Organization + WebSite (+ FAQPage on the home page) in the page's language."""
    d = dicts.get(lang, {}) if lang != "en" else {}
    def tx(key):
        el = soup.find(attrs={"data-i18n": key})
        return d.get(key) or (el.get_text() if el else "")
    graph = [
        {
            "@type": "Organization", "@id": SITE + "/#org", "name": "Dear Larbi", "url": SITE + "/",
            "logo": SITE + "/assets/brand/icon-512.png", "email": "hello@dearlarbi.com",
            "founder": {"@type": "Person", "name": "Said Amghar"},
            "description": META["index"]["en"][1],
        },
        {
            "@type": "WebSite", "@id": SITE + "/#website", "name": "Dear Larbi", "url": SITE + "/",
            "publisher": {"@id": SITE + "/#org"}, "inLanguage": LANGS,
        },
        {
            "@type": "WebPage", "url": url_for(page, lang), "name": META[page][lang][0],
            "description": META[page][lang][1], "inLanguage": lang,
            "isPartOf": {"@id": SITE + "/#website"}, "dateModified": TODAY,
        },
    ]
    if page == "index":
        graph.append({
            "@type": "FAQPage", "inLanguage": lang,
            "mainEntity": [
                {"@type": "Question", "name": tx(f"faq.{i}.q"),
                 "acceptedAnswer": {"@type": "Answer", "text": tx(f"faq.{i}.a")}}
                for i in range(1, 6)
            ],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def set_head(soup, page, lang, dicts, depth):
    head = soup.head
    for el in head.find_all(attrs={"data-gen": True}):
        el.decompose()
    for el in head.find_all("script", type="application/ld+json"):
        el.decompose()
    title, desc = META[page][lang]
    head.title.string = title
    head.find("meta", attrs={"name": "description"})["content"] = desc
    can = head.find("link", rel="canonical")
    can["href"] = url_for(page, lang)
    for prop, val in (("og:title", title), ("og:description", desc), ("og:url", url_for(page, lang))):
        tag = head.find("meta", property=prop)
        if tag:
            tag["content"] = val

    def add(tag, **attrs):
        t = soup.new_tag(tag, attrs={**attrs, "data-gen": ""})
        can.insert_after(t)
        return t

    # Insert in reverse so they end up in reading order after <link rel=canonical>.
    ld = soup.new_tag("script", attrs={"type": "application/ld+json", "data-gen": ""})
    ld.string = json_ld(soup, page, lang, dicts)
    head.append(ld)
    for other in reversed(LANGS):
        if other != lang:
            add("meta", property="og:locale:alternate", content=OG_LOCALE[other])
    add("meta", property="og:locale", content=OG_LOCALE[lang])
    add("link", rel="alternate", hreflang="x-default", href=url_for(page, "en"))
    for l in reversed(LANGS):
        add("link", rel="alternate", hreflang=l, href=url_for(page, l))
    if lang in RTL:
        # Arabic text uses Noto Naskh: load it early so the page does not shift when it arrives.
        pre = head.find("link", rel="preload")
        for w in ("700", "400"):
            t = soup.new_tag("link", attrs={"rel": "preload", "href": f"{'../' * depth}assets/fonts/noto-naskh-arabic-arabic-{w}-normal.woff2",
                                            "as": "font", "type": "font/woff2", "crossorigin": "", "data-gen": ""})
            pre.insert_before(t) if pre else can.insert_after(t)


def set_switcher(soup, page):
    sel = soup.find("select", id="lang")
    if not sel:
        return
    for opt in sel.find_all("option"):
        path = url_for(page, opt["value"]).replace(SITE, "")
        opt["data-href"] = path


def translate(soup, lang, dicts):
    d = dicts[lang]
    for el in soup.find_all(attrs={"data-i18n": True}):
        key = el["data-i18n"]
        if key in d:
            el.string = d[key]
    for el in soup.find_all(attrs={"data-i18n-alt": True}):
        key = el["data-i18n-alt"]
        if key in d:
            el["alt"] = d[key]
    for el in soup.find_all(attrs={"data-i18n-aria": True}):
        key = el["data-i18n-aria"]
        if key in d:
            el["aria-label"] = d[key]


def rebase_paths(soup, prefix):
    for tag, attr in (("link", "href"), ("script", "src"), ("img", "src"), ("source", "srcset"), ("a", "href")):
        for el in soup.find_all(tag):
            v = el.get(attr)
            if not v:
                continue
            if v.startswith("assets/") or v == "site.webmanifest":
                el[attr] = prefix + v


def build():
    dicts = load_dicts()
    for page, file in PAGES.items():
        src = (ROOT / file).read_text(encoding="utf-8")
        # English (root): refresh head only.
        en = BeautifulSoup(src, "html.parser")
        set_head(en, page, "en", dicts, 0)
        set_switcher(en, page)
        (ROOT / file).write_text(str(en), encoding="utf-8")
        for lang in LANGS[1:]:
            soup = BeautifulSoup(str(en), "html.parser")
            soup.html["lang"] = lang
            soup.html["dir"] = "rtl" if lang in RTL else "ltr"
            translate(soup, lang, dicts)
            for a in soup.select('a[data-i18n="for.c.4"]'):
                a["href"] = activities_path(lang)
            set_head(soup, page, lang, dicts, 1)
            set_switcher(soup, page)
            rebase_paths(soup, "../")
            out = ROOT / lang / file
            out.parent.mkdir(exist_ok=True)
            out.write_text(str(soup), encoding="utf-8")

    # Sitemap with hreflang alternates.
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in PAGES:
        for lang in LANGS:
            lines.append("  <url>")
            lines.append(f"    <loc>{url_for(page, lang)}</loc>")
            lines.append(f"    <lastmod>{TODAY}</lastmod>")
            for l in LANGS:
                lines.append(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{url_for(page, l)}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url_for(page, "en")}"/>')
            lines.append("  </url>")
    activities = [(href, ALTERNATES) for _, href in ALTERNATES[:-1]]
    for entries, updated in ((sitemap_entries(), TODAY), (activities, UPDATED)):
        for loc, alts in entries:
            lines.append("  <url>")
            lines.append(f"    <loc>{loc}</loc>")
            lines.append(f"    <lastmod>{updated}</lastmod>")
            for l, h in alts:
                lines.append(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{h}"/>')
            lines.append("  </url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("built:", [str(p.relative_to(ROOT)) for p in sorted(ROOT.glob("*/*.html")) if p.parent.name in LANGS])


if __name__ == "__main__":
    build()
