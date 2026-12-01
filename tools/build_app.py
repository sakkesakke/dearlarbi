"""Build the web/PWA version of the app at /app/index.html.

Source: app-src/artifact.html (the exact code of the Claude version of the app).
The web version gets self-hosted fonts and QR library, PWA head tags and app/web.js.
The app's own code is not changed, so both versions stay in step.

Run from the repo root:  python3 tools/build_app.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "app-src" / "artifact.html").read_text(encoding="utf-8")


def swap(text, old, new, count=1):
    assert old in text, f"not found: {old[:60]}"
    return text.replace(old, new, count)


s = src

# Accessibility fixes for the web build (WCAG AA contrast, heading order). Layout and behaviour unchanged.
A11Y_CSS = (
    "<style>header p,.clock .time{opacity:1}"
    ".chip{background:rgba(0,0,0,.2)}"
    # Blue a touch darker in light mode (4.4 -> 4.9:1 on the soft cards); dark text on light-blue buttons in dark mode.
    ":root{--blue:light-dark(#3a68b9,#7ea3ec)}"
    "button:not(.ghost),.btn:not(.ghost),.scale label:has(input:checked){color:light-dark(#fff,#0f1626)}</style>\n"
)
s = swap(s, "</head>", A11Y_CSS + "</head>")
s = swap(s, '<h3 id="hDay" data-notr>', '<h3 id="hDay" data-notr aria-level="2">')
s = swap(s, "<h4>Wel doen</h4>", '<h4 aria-level="3">Wel doen</h4>')
s = swap(s, "<h4>Niet doen</h4>", '<h4 aria-level="3">Niet doen</h4>')
# The QR library adds an <img> without alt; the QR repeats the card text shown next to it.
s = swap(s, "correctLevel:QRCode.CorrectLevel.L})}", "correctLevel:QRCode.CorrectLevel.L});el.querySelectorAll('img').forEach(i=>i.alt='')}")
s = swap(s, '<link rel="artifact-thumbnail" href="thumb.png">\n', "")
s = swap(s, '<link rel="preconnect" href="https://fonts.googleapis.com">\n', "")
s = swap(
    s,
    '<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel="stylesheet">\n',
    "",
)

HEAD = """<meta name="description" content="Dear Larbi: gratis app bij dementie. Dagklok, medicijnen, dagboek en hulp op moeilijke momenten. Werkt op elke telefoon, tablet en computer.">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; media-src 'self' blob:; base-uri 'self'; object-src 'none'">
<meta name="theme-color" content="#22407a">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Dear Larbi">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="robots" content="noindex">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="/assets/brand/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{font-family:"Atkinson Hyperlegible";src:url("/assets/fonts/atkinson-hyperlegible-latin-400-normal.woff2") format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Atkinson Hyperlegible";src:url("/assets/fonts/atkinson-hyperlegible-latin-700-normal.woff2") format("woff2");font-weight:700;font-display:swap}
</style>
"""
s = swap(s, "<title>Dear Larbi</title>\n", "<title>Dear Larbi</title>\n" + HEAD)
s = swap(
    s,
    '<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>',
    '<script src="qrcode.min.js"></script>',
)
s = swap(s, "</body>", '<script src="web.js"></script>\n</body>')

assert "googleapis" not in s and "cdnjs" not in s
(ROOT / "app" / "index.html").write_text(s, encoding="utf-8")
print("app/index.html written,", len(s), "bytes")
