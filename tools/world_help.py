"""Emergency numbers and dementia helplines for the guides, per site language.

Single source of truth: the country table `C` in app-src/artifact.html (80 countries,
emergency number + dementia helplines). The guides read it at build time, so a fix in
the app data fixes the site too.
"""
import html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Countries shown in the help box, per page language (where readers of that language mostly live).
REGIONS = {
    "en": ["uk", "ie", "us", "ca", "au", "nz", "za", "in", "be"],
    "nl": ["be", "nl", "sr", "cw", "aw"],
    "fr": ["be", "fr", "ch", "lu", "ca", "ma", "dz", "tn", "sn"],
    "ar": ["ma", "dz", "tn", "eg", "sa", "ae", "qa", "kw", "jo", "lb", "be", "nl", "fr"],
}
ISO = {"uk": "GB"}  # app code -> ISO 3166 region code where they differ
MAX_LINES = 2  # dementia helplines shown per country

TXT = {
    "en": {"intro": "Need help now? Emergency numbers and free dementia helplines:", "em": "emergency",
           "more": "Another country? The free Dear Larbi app has the numbers for 80 countries.",
           "emergency": "the emergency number", "quick112": "call the emergency number"},
    "nl": {"intro": "Nu hulp nodig? Noodnummers en gratis dementielijnen:", "em": "noodnummer",
           "more": "Een ander land? In de gratis Dear Larbi-app staan de nummers voor 80 landen.",
           "emergency": "het noodnummer", "quick112": "bel het noodnummer"},
    "fr": {"intro": "Besoin d'aide maintenant ? Numéros d'urgence et lignes d'écoute gratuites sur la démence :", "em": "urgences",
           "more": "Un autre pays ? L'application gratuite Dear Larbi contient les numéros de 80 pays.",
           "emergency": "le numéro d'urgence", "quick112": "appelez le numéro d'urgence"},
    "ar": {"intro": "هل تحتاج إلى مساعدة الآن؟ أرقام الطوارئ وخطوط المساعدة المجانية الخاصة بالخرف:", "em": "الطوارئ",
           "more": "بلد آخر؟ في تطبيق Dear Larbi المجاني تجد الأرقام لـ80 بلدًا.",
           "emergency": "رقم الطوارئ", "quick112": "اتصل برقم الطوارئ"},
}

# Dutch descriptors in the app data that are not part of an organisation's name.
DROP = [" (senioren)", " (mantelzorgers)", " (Wallonië en Brussel)", " (Alzheimer Schweiz), DE/FR/IT"]


def _country_table():
    src = (ROOT / "app-src" / "artifact.html").read_text(encoding="utf-8")
    start = src.index("const C={")
    block = src[start: src.index("};", start) + 2]
    js = block + "process.stdout.write(JSON.stringify(C))"
    return json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)


def _country_names(lang, codes):
    js = (
        f"const d=new Intl.DisplayNames(['{lang}'],{{type:'region'}});"
        f"process.stdout.write(JSON.stringify({json.dumps(codes)}.map(c=>d.of(c))))"
    )
    return json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)


def _org(label):
    parts = label.split(", ")
    name = parts[0]
    if name.isupper() and len(parts) > 1:  # acronym: keep the full name, e.g. "AMAMA – Association Marocaine Alzheimer"
        name = f"{name} – {parts[1]}"
    for d in DROP:
        name = name.replace(d, "")
    return name.strip()


def _tel(num, rtl):
    shown = html.escape(num).replace(" ", "&nbsp;")
    shown = f"<bdi dir=\"ltr\">{shown}</bdi>" if rtl else shown
    return f'<a href="tel:{re.sub(r"[^0-9+]", "", num)}">{shown}</a>'


def help_boxes():
    """HTML for the help box of every language."""
    table = _country_table()
    boxes = {}
    for lang, codes in REGIONS.items():
        rtl = lang == "ar"
        t = TXT[lang]
        names = _country_names(lang, [ISO.get(c, c.upper()) for c in codes])
        items = []
        for code, name in zip(codes, names):
            em, lines = table[code][1], table[code][2][:MAX_LINES]
            parts = [f"{t['em']} {_tel(em, rtl)}"]
            for label, num in lines:
                org = html.escape(_org(label))
                parts.append(f"{'<bdi>' + org + '</bdi>' if rtl else org} {_tel(num, rtl)}")
            items.append(f"<li><strong>{html.escape(name)}</strong>: {' · '.join(parts)}</li>")
        boxes[lang] = f"<p>{t['intro']}</p><ul class=\"help-list\">{''.join(items)}</ul><p>{t['more']}</p>"
    return boxes


_LINK = r'<a href="tel:112">(?:<bdi[^>]*>)?112(?:</bdi>)?</a>'


def localize_emergency(text, lang):
    """Replace the European 112 with a link to the help box, which lists the right number per country."""
    link = f'<a href="#help-t">{TXT[lang]["emergency"]}</a>'
    text = re.sub(r"(?:le |بـ)?" + _LINK, lambda m: ("ب" if m.group(0).startswith("بـ") else "") + link, text)
    return text


def localize_quick(item, lang):
    """Plain-text quick list items ending in ': 112.'"""
    return re.sub(r"\s*112\.$", " " + TXT[lang]["quick112"] + ".", item)
