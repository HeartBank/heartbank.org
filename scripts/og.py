#!/usr/bin/env python3
"""Render the Open Graph link-preview cards to PNG.

    python3 scripts/og.py     ->  og-en.png · og-km.png

Both are 1200x630, the size every platform crops from: the front page's own kitchen by day (src/art/hero.svg, drawn by
art/kitchen.py) under its own headline. The drawing is code that AI wrote, so stamp each card `composite`, never "no AI".

Chrome needs the network on the first run (Google Fonts). If it is offline the
cards still render, in the fallback stack, and look wrong: check before shipping.
"""
import io, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

EMBLEM = ("M3.9743 20.0257L3.8824 18.0670C3.5430 11.1232 3.3167 6.5411 5.9896 3.8683C8.1675 "
          "1.6904 11.5899 1.6904 13.7678 3.8683C14.9981 5.0986 15.6062 6.8523 15.4719 8.5281C17.1477 "
          "8.3938 18.9014 9.0019 20.1317 10.2322C22.3096 12.4101 22.3096 15.8325 20.1317 18.0104C17.4589 "
          "20.6833 12.8768 20.4570 5.9260 20.1247L3.9743 20.0257Z")

KITCHEN = io.open(os.path.join(HERE, "src", "art", "hero.svg"), encoding="utf-8").read()
WIDE = re.search(r'<svg[^>]*class="[^"]*\bwide\b.*?</svg>', KITCHEN, re.S).group(0)   # the front page's own drawing, never a copy
DAY = re.search(r":root \{.*?\}", io.open(os.path.join(HERE, "src", "kitchen.css"), encoding="utf-8").read(), re.S).group(0)

SHELL = """<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,600&family=IBM+Plex+Sans:wght@500&family=Noto+Sans+Khmer:wght@600&display=swap">
<style>
  """ + DAY + """
  *{box-sizing:border-box;margin:0;animation:none!important}
  html,body{width:1200px;height:630px;overflow:hidden}
  body{background:var(--wall);color:#2a1a18;position:relative;-webkit-font-smoothing:antialiased}
  .scene .star{opacity:0} .scene .lamplight{opacity:0} .scene .beam{opacity:.8} .steam{opacity:.7} .mote{opacity:.75}
  .scene{position:absolute;inset:0;width:100%;height:100%;display:block}
  .inner{position:absolute;left:64px;top:56px;width:470px}
  h1{font-family:"Newsreader",Georgia,serif;font-weight:600;letter-spacing:-.018em;line-height:1.08;font-size:62px}
  h1.km{font-family:"Noto Sans Khmer",sans-serif;letter-spacing:0;line-height:1.5;font-size:42px}
  .name{font-family:"Newsreader",Georgia,serif;font-weight:600;font-size:34px;margin-bottom:20px;color:#2a1a18}
  .em{display:inline-block;vertical-align:-.141em;color:#9a6f0b;margin-left:-.09em;margin-right:-.04em}
  .reg{font-size:.55em;vertical-align:.5em;margin-left:.04em;line-height:0}
</style></head><body>""" + WIDE + """{BODY}</body></html>"""


def emblem(size_em=".92em"):
    return ('<svg class="em" viewBox="0 0 24 24" style="width:%s;height:%s">'
            '<path fill="currentColor" d="%s"/></svg>' % (size_em, size_em, EMBLEM))


NAME = '<div class="name">Heart' + emblem() + 'ank<span class="reg">&#174;</span> Treasury</div>'
CARDS = {
    "og-en.png": '<div class="inner">' + NAME + '<h1>Say thank you with money. Keep the thanks.</h1></div>',
    "og-km.png": '<div class="inner">' + NAME + '<h1 class="km">និយាយអរគុណដោយប្រាក់ ហើយរក្សាទុកការអរគុណ</h1></div>',
}


def main():
    if not os.path.exists(CHROME):
        sys.exit("Chrome not found at %s — render the cards elsewhere." % CHROME)
    only = set(sys.argv[1:])
    for name, body in CARDS.items():
        if only and name not in only:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "card.html")
            io.open(src, "w", encoding="utf-8").write(SHELL.replace("{BODY}", body))
            out = os.path.join(HERE, "static", "assets", name)
            subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
                            "--force-device-scale-factor=1", "--window-size=1200,630",
                            "--virtual-time-budget=4000",
                            "--screenshot=" + out, "file://" + src],
                           check=True, capture_output=True)
            print("%-22s %6d bytes" % (name, os.path.getsize(out)))


if __name__ == "__main__":
    main()
