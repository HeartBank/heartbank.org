#!/bin/sh
# a quick look at the drawing alone: art/look.sh <out-dir>
D=$(cd "$(dirname "$0")/.." && pwd); O=$1; mkdir -p "$O"; C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for t in light dark; do
  python3 - "$D" "$O/$t.html" $t <<'P'
import sys,pathlib
d,o,t=sys.argv[1:]; css=pathlib.Path(d,'src/kitchen.css').read_text(); s=pathlib.Path(d,'src/art/hero.svg').read_text(); w,n=s.split('<svg class="scene narrow"')
page=lambda b:f'<!doctype html><html data-theme="{t}"><meta charset=utf-8><style>{css} body{{margin:0}} .hero{{background:var(--wall)}} svg{{display:block}}</style><body><div class=hero style="display:flex;gap:20px;align-items:flex-end"><div style="width:1100px;flex:none">{w}</div><div style="width:390px;flex:none"><svg class="scene narrow"{n}</div></div>'
pathlib.Path(o).write_text(page(''))
P
  ( perl -e 'alarm 25;exec @ARGV' "$C" --headless=new --user-data-dir="$O/p$t" --no-first-run --hide-scrollbars --force-device-scale-factor=1 --window-size=1520,700 --screenshot="$O/$t.png" "file://$O/$t.html" >/dev/null 2>&1 ) &
done; wait
