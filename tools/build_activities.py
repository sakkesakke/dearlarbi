"""Build the printable activity pack for care homes, in all four languages.

Content: tools/activities_content.py. Page shell (head, header, footer): build_articles.py.
Run from the repo root, before tools/build_i18n.py:
    python3 tools/build_activities.py
"""
from urllib.parse import quote

from activities_content import PACK, SOURCES
from build_articles import LANGS, NAMES, ROOT, SITE, T, esc, footer, head, header, home

UPDATED = "2026-12-15"


def path(lang):
    return f"{home(lang)}{PACK[lang]['path']}/"


ALTERNATES = [(l, SITE + path(l)) for l in LANGS]
ALTERNATES.append(("x-default", ALTERNATES[0][1]))


def items(values):
    return "".join(f"<li>{esc(v)}</li>" for v in values)


def activity(a, p, lang):
    colon = "\u00a0:" if lang == "fr" else ":"
    pairs = "".join(f"<li>{esc(first)} … <strong>{esc(rest)}</strong></li>" for first, rest in a.get("pairs", []))
    return f"""      <section class="activity">
        <h2>{esc(a['t'])}</h2>
        <p class="form-note">{esc(a['m'])}</p>
        <h3>{p['need']}</h3>
        <p>{esc(a['need'])}</p>
        <h3>{p['steps']}</h3>
        <ol>{items(a['steps'])}</ol>
{f'        <ul class="pairs">{pairs}</ul>' if pairs else ''}
        <p><strong>{p['easy']}{colon}</strong> {esc(a['easy'])}</p>
        <p class="safe"><strong>{p['safe']}{colon}</strong> {esc(a['safe'])}</p>
      </section>
"""


def page(lang):
    p, t = PACK[lang], T[lang]
    canonical = SITE + path(lang)
    ld = {"@context": "https://schema.org", "@type": "CreativeWork", "name": p["title"], "description": p["desc"],
          "inLanguage": lang, "url": canonical, "dateModified": UPDATED, "isAccessibleForFree": True,
          "author": {"@type": "Organization", "name": "Dear Larbi", "url": SITE + "/"}}
    sources = "".join(f'<li><a href="{u}" rel="noopener">{esc(n)}</a></li>' for n, u in SOURCES)
    body = f"""  <main id="main" class="wrap guide">
    <header class="guide-head">
      <h1>{esc(p['title'])}</h1>
      <p class="lead">{esc(p['lead'])}</p>
      <p class="cta-row no-print"><button class="btn btn-primary" type="button" data-print>{p['print']}</button> <a class="btn btn-ghost" href="#offer">{p['offer_t']}</a></p>
    </header>
    <section class="quick">
      <h2>{p['before_t']}</h2>
      <ul>{items(p['before'])}</ul>
      <p>{esc(p['evidence'])}</p>
    </section>
    <div class="guide-body">
{"".join(activity(a, p, lang) for a in p['acts'])}    </div>
    <section class="box box-app no-print" id="offer">
      <h2>{p['offer_t']}</h2>
      <p>{esc(p['offer'])}</p>
      <p><a class="btn btn-primary" href="mailto:hello@dearlarbi.com?subject={quote(p['subject'])}">{p['offer_cta']}</a></p>
      <p class="form-note">{p['offer_note']}</p>
    </section>
    <section class="sources">
      <h2>{t['sources']}</h2>
      <ul>{sources}</ul>
      <p class="form-note">{t['disclaimer']}</p>
    </section>
  </main>
"""
    links = [(l, NAMES[l], path(l)) for l in LANGS]
    return head(lang, p["seo"], p["desc"], canonical, ALTERNATES, ld) + header(lang, links) + body + footer(lang)


def build():
    for lang in LANGS:
        out = ROOT / path(lang).strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang), encoding="utf-8")
    print("activity packs built:", [path(l) for l in LANGS])


if __name__ == "__main__":
    build()
