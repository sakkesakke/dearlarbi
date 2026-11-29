import asyncio, sys
from pathlib import Path
from playwright.async_api import async_playwright
B = Path(sys.argv[1])
FONTS = B.parent / "fonts"
def svg(name): return (B / name).read_text()
async def shot(b, html, w, h, out):
    pg = await b.new_page(viewport={"width": w, "height": h})
    await pg.set_content(html)
    await pg.wait_for_timeout(300)
    await pg.screenshot(path=str(B / out), omit_background=False)
    await pg.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        tile = lambda s, bg, pad: f'<body style="margin:0;background:{bg};width:{s}px;height:{s}px;display:grid;place-items:center"><div style="width:{s-2*pad}px;height:{s-2*pad}px">{svg("mark.svg").replace("<svg ", "<svg style=\'width:100%;height:100%\' ")}</div></body>'
        await shot(b, tile(180, "#eef3fc", 22), 180, 180, "apple-touch-icon.png")
        await shot(b, tile(192, "#eef3fc", 22), 192, 192, "icon-192.png")
        await shot(b, tile(512, "#eef3fc", 60), 512, 512, "icon-512.png")
        await shot(b, tile(512, "#eef3fc", 110), 512, 512, "icon-512-maskable.png")
        fav = svg("favicon.svg").replace("<svg ", "<svg style='width:100%;height:100%' ")
        await shot(b, f'<body style="margin:0;width:32px;height:32px;background:transparent">{fav}</body>', 32, 32, "favicon-32.png")
        logo = svg("logo.svg").replace("<svg ", "<svg style='width:620px;height:auto' ")
        og = f'''<html><head><style>
@font-face{{font-family:A;src:url(file://{FONTS}/atkinson-hyperlegible-latin-400-normal.woff2)}}
body{{margin:0;width:1200px;height:630px;background:#f7f4ee;font-family:A,sans-serif;display:flex;flex-direction:column;justify-content:center;padding:0 90px;box-sizing:border-box;position:relative;overflow:hidden}}
p{{font-size:38px;color:#44506a;margin:34px 0 0;max-width:820px;line-height:1.35}}
.glow{{position:absolute;right:-160px;bottom:-200px;width:620px;height:620px;border-radius:50%;background:#e6eefb}}
.m{{position:absolute;right:70px;bottom:60px;width:260px;opacity:.95}}
</style></head><body><div class="glow"></div>{logo}<p>Dementia care, together. A free app for people living with dementia and their families.</p>
<div class="m">{svg("mark.svg").replace("<svg ", "<svg style='width:100%;height:auto' ")}</div></body></html>'''
        await shot(b, og, 1200, 630, "og-image.png")
        await b.close()
asyncio.run(main())
print("ok")
