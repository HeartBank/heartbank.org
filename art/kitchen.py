#!/usr/bin/env python3
"""The front page's drawing: a family kitchen in the morning (lamp-lit in the dark theme). Two compositions, wide and
narrow, from one set of parts.   python3 art/kitchen.py  -> src/art/*.svg, put into the pages by vite.config.ts.
Colors that change between day and evening are CSS variables (src/kitchen.css). Each shape's own attributes are the
finished still picture; the motion is CSS. The wall is the panel's own background, so longer words only add wall."""
import math, random, pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
EM=(ROOT/'src/brand/emblem.path.txt').read_text().strip()
n=lambda v:f"{v:.1f}".rstrip('0').rstrip('.')
def g(x,y,body,s=1,cls='',flip=False,rot=0,k=None):
    t=f"translate({n(x)} {n(y)})"+(f" rotate({rot})" if rot else '')+(f" scale({'-' if flip else ''}{s} {s})" if s!=1 or flip else '')
    if cls: body=f'<g class="{cls}"'+(f' style="--k:{k}"' if k is not None else '')+f'>{body}</g>'
    return f'<g transform="{t}">{body}</g>'
def P(d,fill='none',**k): return f'<path d="{d}" fill="{fill}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def L(d,c,w,**k): return P(d,'none',stroke=c,stroke_width=w,stroke_linecap='round',stroke_linejoin='round',**k)
def C(x,y,r,f,**k): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{f}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def R(x,y,w,h,f,rx=0,**k): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"'+(f' rx="{rx}"' if rx else '')+f' fill="{f}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def heart(x,y,w,f='var(--gold)',**k):
    "the B-Emblem, centered on x,y, w wide; never inside a flipped group"
    s=w/18.1; return f'<g transform="translate({n(x)} {n(y)}) scale({s:.3f}) translate(-12.7 -11.1)">{P(EM,f,**k)}</g>'
def coin(x,y,r): return C(x,y,r,'var(--gold)')+C(x,y,r*.66,'none',stroke='var(--goldd)',stroke_width=n(r*.2))+L(f"M{n(x-r*.5)} {n(y-r*.62)}A{n(r*.8)} {n(r*.8)} 0 0 1 {n(x+r*.1)} {n(y-r*.8)}",'#fff',n(r*.16),opacity='.8')

SK,SK2='#b87346','#94552f'
def head(kind,skin=SK,sk2=SK2):
    "profile facing right, neck at 0,0, about 84 high"
    h=P("M-12 8L-10 -20H16L15 10C6 16 -6 15 -12 8Z",sk2)
    h+=P("M-24 -44C-26 -72 -8 -84 10 -82C30 -80 36 -66 35 -52C36 -47 41 -42 42 -38C42 -35 37 -35 36 -33C37 -29 36 -27 35 -25C36 -17 30 -11 20 -11C2 -10 -20 -20 -24 -44Z",skin)
    h+=L("M36 -58C35 -52 41 -44 42 -38",'var(--rim)',2.2,opacity='.75')
    ink='#2b1410'
    if kind=='mother':
        h+=C(-33,-62,17,'#2a1722')+L("M-42 -70Q-34 -78 -25 -73",'#7b4a63',2.2,opacity='.8')
        h+=P("M-27 -30C-40 -70 -14 -94 14 -89C31 -86 37 -74 35 -61C24 -72 12 -71 4 -63C2 -52 -3 -46 -6 -38C-11 -26 -20 -20 -27 -30Z",'#2a1722')+L("M-18 -64C-12 -78 2 -84 15 -82",'#7b4a63',2.4,opacity='.8')
        h+=C(-6,-29,3,'var(--gold)')
    elif kind=='girl':
        h+=P("M-24 -44C-40 -46 -50 -34 -46 -14C-34 -14 -26 -22 -22 -34Z",'#2a1722')+C(-24,-42,5.5,'#e4572e')
        h+=P("M-26 -36C-36 -70 -14 -94 14 -89C31 -86 38 -72 36 -57C28 -62 18 -64 6 -61C2 -52 -4 -48 -6 -42C-12 -34 -20 -30 -26 -36Z",'#2a1722')+L("M-16 -66C-10 -78 2 -83 15 -81",'#7b4a63',2.4,opacity='.8')
    elif kind=='boy':
        h+=P("M-24 -34C-36 -70 -14 -93 14 -89C31 -86 38 -74 36 -62C28 -68 16 -70 6 -65C3 -56 -3 -52 -6 -46C-9 -38 -16 -34 -24 -34Z",'#2a1722')+L("M-16 -66C-10 -78 2 -83 15 -81",'#7b4a63',2.4,opacity='.8')
    else:
        h+=P("M-26 -34C-34 -68 -12 -92 14 -87C28 -84 34 -76 34 -67C24 -74 12 -72 4 -66C2 -56 -4 -52 -6 -44C-10 -34 -18 -30 -26 -34Z",'#f1ece6')+L("M-20 -62C-14 -74 -2 -80 12 -80",'#fff',2,opacity='.9')+L("M-22 -44C-18 -40 -12 -40 -8 -44",'#cfc4ba',1.6)
        h+=L("M26 -36C29 -34 31 -33 34 -34",sk2,1.3,opacity='.7')
    h+=L("M20 -47Q25.5 -42.5 31 -47",ink,2.4)+L("M18 -56Q25 -60 31.5 -56.5",'#cfc4ba' if kind=='elder' else ink,2.4)
    h+=L("M35 -27C31 -21.5 26 -21.5 21 -26",'#7a2f1c',2.4)+C(22,-34,5.5,'#e4572e',opacity='.22')
    return h+P("M-7 -48C-13 -50 -14 -36 -6 -34Z",skin)+L("M-8 -45C-11 -44 -10 -39 -7 -38",sk2,1.6)

TOR="M-50 -34C-58 -84 -52 -128 -24 -148C-6 -158 22 -154 34 -134C46 -112 44 -72 40 -40C14 -30 -24 -28 -50 -34Z"
def torso(c,sh): return P(TOR,c)+P("M-50 -34C-58 -84 -52 -128 -24 -148C-34 -118 -34 -70 -18 -31C-30 -30 -42 -31 -50 -34Z",sh,opacity='.5')+L("M30 -139C44 -116 44 -76 40 -44",'var(--rim)',3,opacity='.8')

def mother():
    "kneeling, facing right; the giving hand is at 104,-118"
    o=P("M-58 0C-80 0 -96 -6 -92 -13C-84 -18 -66 -16 -50 -14V0Z",SK2)
    o+=P("M-62 0C-78 -20 -72 -56 -44 -64C-8 -74 46 -62 78 -34C96 -18 92 0 76 0Z",'#3d2b63')+P("M-10 0C24 -8 58 -22 78 -34C96 -18 92 0 76 0Z",'#2d1f4c')
    o+=L("M-52 -16C-22 -30 14 -36 52 -34",'#fff',1.6,opacity='.16')+L("M-60 -6C-26 -12 34 -8 86 -8",'var(--gold)',2.6,opacity='.9')
    o+=g(0,-22,torso('#cf5a3c','#a13f2b'))+g(6,-170,head('mother'),rot=7)
    o+=L("M-8 -140C-6 -118 6 -102 26 -92",'#cf5a3c',30)+L("M-22 -128C-18 -110 -4 -92 14 -82",'#a13f2b',3,opacity='.5')
    o+=L("M32 -92C54 -92 74 -100 92 -112",SK,15)+P("M86 -120C94 -126 108 -126 114 -122C117 -118 114 -114 106 -112C100 -106 90 -104 84 -108Z",SK)
    return o
def girl():
    "standing, facing right (flip her to face her mother); the open hand is at 70,-120; a broom in the other"
    b=L("M-20 -168L-50 -34",'#a9713c',6)+P("M-46 -48C-60 -40 -78 -14 -82 2L-34 6C-34 -12 -36 -34 -40 -46Z",'#e0b05a')+L("M-52 -36C-62 -22 -68 -10 -70 0M-46 -34C-52 -20 -55 -8 -56 2M-41 -34C-43 -20 -44 -8 -43 3",'#b98336',1.8)+L("M-58 -34L-37 -29",'#cf5a3c',5)
    o=b+L("M-9 -58V-6",SK,14)+L("M11 -58V-6",SK2,14)+P("M-17 0C-17 -9 -8 -10 -2 -9C6 -7 10 -4 10 0Z",SK)+P("M4 0C4 -9 13 -10 19 -9C27 -7 31 -4 31 0Z",SK2)
    o+=P("M-28 -46C-28 -78 -22 -96 0 -96S26 -80 30 -46C12 -40 -10 -40 -28 -46Z",'#1f7a80')+P("M-28 -46C-28 -78 -22 -96 -10 -96C-16 -78 -16 -58 -14 -43Z",'#155a60',opacity='.6')
    o+=P("M-25 -82C-30 -118 -24 -146 -3 -149C19 -150 28 -126 26 -82C10 -76 -10 -76 -25 -82Z",'#f2b22c')+P("M-25 -82C-30 -118 -24 -146 -8 -149C-14 -128 -16 -100 -12 -78Z",'#cd8a14',opacity='.5')
    o+=L("M-12 -134C-26 -124 -34 -112 -34 -100",'#e09d1c',18)+L("M-35 -98L-33 -92",SK,11)+C(-34,-91,7.5,SK)
    o+=g(2,-146,head('girl'),s=.86)
    o+=L("M4 -132C10 -120 20 -112 30 -110",'#f2b22c',19)+L("M33 -110C44 -110 54 -112 62 -115",SK,11)+P("M57 -122C62 -114 74 -113 84 -119C85 -112 78 -106 68 -106C60 -106 55 -110 57 -122Z",SK)
    return o
def elder(kr):
    "seated cross-legged, facing right, a basket of long beans in the lap"
    o=P("M-62 0C-74 -26 -48 -52 -14 -54C22 -56 74 -44 90 -20C96 -9 90 0 78 0Z",'#5d3350')+P("M-20 0C14 -8 44 -24 90 -20C96 -9 90 0 78 0Z",'#46253c')+L("M-60 -8C-30 -14 20 -8 80 -5",'var(--gold)',2.4,opacity='.9')
    o+=P("M66 -8C80 -14 98 -10 102 -3C102 0 98 0 92 0H64Z",SK)+torso('#4c8a68','#2f6549')+g(4,-150,head('elder'),rot=10)
    o+=P("M-26 -150C-10 -138 14 -138 28 -146C34 -140 32 -130 24 -126C4 -118 -18 -124 -30 -136C-33 -142 -31 -147 -26 -150Z",f'url(#{kr})')+P("M-24 -132C-34 -110 -38 -92 -36 -76L-18 -78C-18 -98 -14 -112 -8 -124Z",f'url(#{kr})')
    o+=P("M22 -62C24 -30 84 -30 88 -62Z",'#c88a4a')+L("M26 -52H84M32 -43H78",'#8f5a2a',2)+L("M30 -64C38 -74 50 -66 58 -76M44 -64C54 -72 66 -66 78 -74M36 -66C48 -70 60 -72 72 -66",'#4f9a4c',5)+R(18,-66,74,7,'#dda768',3)
    o+=L("M-10 -120C-10 -98 2 -82 18 -76",'#4c8a68',28)+L("M22 -76C32 -74 42 -72 50 -70",SK,14)+C(54,-70,9,SK)
    return o

def cat():
    "asleep on the sill"
    return f'<g class="tail">{L("M26 -4C42 -2 46 10 40 20",'#e58a3a',6)}</g>'+P("M-30 0C-34 -18 -14 -24 2 -22C20 -21 32 -12 30 0Z",'#f0994a')+P("M-36 0C-44 -10 -40 -24 -28 -24C-16 -24 -12 -12 -18 0Z",'#f4a95e')+P("M-39 -18L-40 -30L-31 -24ZM-25 -24L-17 -30L-17 -17Z",'#f0994a')+L("M-34 -12Q-31 -9.5 -28 -12",'#5a2b16',1.8)+L("M-4 -21L-6 -13M6 -21L5 -13M15 -19L15 -12",'#d0742a',3)
def leaf(l,w,c): return P(f"M0 0C{n(l*.25)} {-w} {n(l*.75)} {-w} {l} 0C{n(l*.75)} {n(w*.8)} {n(l*.25)} {n(w*.8)} 0 0Z",c)+L(f"M4 0H{n(l*.92)}",'var(--vein)',1.6)
def window(k,w,h):
    "0,0 is the top left of the opening"
    o=f'<clipPath id="wc{k}"><rect width="{w}" height="{h}" rx="6"/></clipPath><g clip-path="url(#wc{k})">'+R(0,0,w,h,f'url(#sky{k})')
    o+='<g class="star" fill="#fff">'+''.join(C(w*a,h*b,1.5,'#fff') for a,b in ((.12,.2),(.3,.1),(.44,.3),(.86,.14),(.2,.44),(.9,.4)))+'</g>'
    o+=C(w*.63,h*.34,h*.42,f'url(#sg{k})')+C(w*.63,h*.34,h*.13,'var(--sun)')
    o+=P(f"M0 {n(h*.72)}C{n(w*.2)} {n(h*.6)} {n(w*.36)} {n(h*.66)} {n(w*.55)} {n(h*.69)}S{n(w*.9)} {n(h*.58)} {w} {n(h*.64)}V{h}H0Z",'var(--field2)')+P(f"M0 {n(h*.8)}C{n(w*.3)} {n(h*.74)} {n(w*.7)} {n(h*.8)} {w} {n(h*.74)}V{h}H0Z",'var(--field)')
    for i,(x,l,a) in enumerate(((-.04,.5,-72),(-.06,.44,-42),(-.04,.34,-14),(1.05,.36,-112),(1.06,.4,-142),(1.05,.32,-168))):
        o+=g(w*x,h*(1.0),leaf(h*l*1.35,h*.15,'var(--leaf)' if i%2 else 'var(--leaf2)'),rot=a,cls='sway',k=i)
    o+='</g>'
    f=R(-9,-9,w+18,h+18,'none',9,stroke='var(--wood)',stroke_width=12)+R(w/2-3.5,0,7,h*.0+0,'var(--wood)')
    sh=lambda x,d: f'<g transform="translate({x} -9)">'+P(f"M0 0L{d*48} -13V{h+31}L0 {h+18}Z",'var(--shut)')+''.join(L(f"M{d*8} {n(20+i*(h-10)/7)}L{d*40} {n(17+i*(h-10)/7)}",'var(--shut2)',5) for i in range(8))+'</g>'
    return sh(-15,-1)+sh(w+15,1)+o+f+R(-24,h+8,w+48,13,'var(--wood)',4)+L(f"M-20 {h+10}H{w+20}",'var(--rim)',2,opacity='.7')
def steam(k=0): return ''.join(f'<g class="steam" style="--k:{i+k}">{L(d,"var(--steam)",w)}</g>' for i,(d,w) in enumerate((("M-14 0C-24 -16 -4 -28 -14 -46",6),("M4 -4C-6 -22 14 -34 4 -56",7),("M20 0C12 -14 28 -26 20 -42",5))))
def stove():
    "a clay stove with a soup pot; base at y=0"
    o=C(0,-22,64,'url(#fire@)',cls='lit') if 0 else ''
    o+=P("M-40 0L-46 -44H46L40 0Z",'#c4683c')+P("M-46 -44H46L45 -34H-45Z",'#de8553')+P("M-18 0C-18 -22 18 -22 18 0Z",'#4a1d14')+f'<g class="flame">{P("M-9 0C-11 -10 -3 -11 -2 -18C6 -13 10 -8 8 0Z","#ff9b2f")}{P("M-4 0C-5 -5 0 -6 1 -10C4 -7 5 -4 4 0Z","#ffe08a")}</g>'
    return o+g(0,-104,steam())+P("M-42 -84C-46 -62 -34 -44 -20 -44H20C34 -44 46 -62 42 -84Z",'#51606b')+P("M-42 -84C-46 -62 -34 -44 -20 -44H-6C-22 -50 -28 -66 -26 -84Z",'#6f818d')+R(-48,-90,96,8,'#83969f',4)+L("M-48 -76C-58 -76 -58 -64 -46 -64M48 -76C58 -76 58 -64 46 -64",'#83969f',4)+P("M-34 -90C-30 -104 30 -104 34 -90Z",'#6f818d')+C(0,-104,5,'#c4683c')
def page(em=True):
    "the shared record on the wall: one sheet, lines and a small heart beside each"
    o=P("M-37 3L39 1L41 107L-36 109Z",'#000',opacity='.13')+P("M-40 0L38 -2L40 102L-38 104Z",'#fffdf4')+P("M-40 0L38 -2L38.3 13L-39.7 15Z",'var(--gold)')
    for i in range(4): o+=heart(-25,32+i*19,13,'var(--goldd)')+L(f"M-10 {30+i*19}H{(26,14,24,8)[i]}M-10 {36+i*19}H{(12,22,6,16)[i]}",'#b9a88a',2.6)
    return o+C(0,4,4,'#cf5a3c')
def rack(w):
    "a rail with pans and garlic, a plank with bowls above it"
    o=R(0,0,w,9,'var(--wood)',3)+L(f"M4 2H{w-4}",'var(--rim)',1.8,opacity='.6')
    x=22
    for c,s in (('#e8eef0',1),('#2f9aa0',.92),('#f2b22c',.84)):
        o+=g(x+10,0,P("M-22 -24C-20 -6 -10 0 -8 0H8C10 0 20 -6 22 -24Z",c)+L("M-20 -19H20",'#fff',2,opacity='.5'),s); x+=50
    o+=g(w-24,0,P("M-14 0C-20 -14 -16 -30 -10 -34H10C16 -30 20 -14 14 0Z",'#c4683c')+R(-12,-40,24,8,'#8f4527',3))
    y=9
    o+=L(f"M34 {y}V{y+22}",'var(--wood)',2.4)+g(34,y+22,L("M0 0V26",'#51606b',5)+C(0,48,24,'#51606b')+C(0,48,17,'#6f818d'))
    o+=L(f"M88 {y}V{y+16}",'var(--wood)',2.4)+g(88,y+16,L("M0 0V46",'#a9713c',5)+P("M-10 44C-12 62 12 62 10 44Z",'#a9713c'))
    o+=g(w-30,y,L("M0 0V70",'#b98a55',3)+''.join(C((-7,8,-6,7,0)[i],16+i*13,8.5,'#fbf1e2')+L(f"M{(-7,8,-6,7,0)[i]} {8+i*13}v5",'#c9a27a',1.5) for i in range(5)),cls='sway',k=3)
    return o
def bed(w):
    "the low bamboo bed; its top is y=0"
    o=''.join(R(x,8,13,h,'var(--wood)',3) for x,h in ((-w/2+16,70),(w/2-29,70)))+R(-w/2+10,40,w-20,7,'var(--wood)',3)
    return o+R(-w/2,-2,w,14,'#d9a45c',5)+''.join(L(f"M{n(-w/2+12+i*20)} 0V10",'#a9713c',1.8) for i in range(int(w/20)))+L(f"M{-w/2+4} 0H{w/2-4}",'var(--rim)',2,opacity='.8')
def mat(w,h):
    s=26
    o=P(f"M{-w/2+s} {-h}H{w/2-s}L{w/2} 0H{-w/2}Z",'#d9573f')
    for i,c in enumerate(('#f2b22c','#1f7a80','#f2b22c')):
        a=.16+i*.3; o+=P(f"M{n(-w/2+s*(1-a))} {n(-h*(1-a))}H{n(w/2-s*(1-a))}L{n(w/2-s*(1-a-.12))} {n(-h*(1-a-.12))}H{n(-w/2+s*(1-a-.12))}Z",c)
    return o
def lamp(d): return L(f"M0 {-d}V0",'var(--wood)',2.6)+P("M-30 22C-28 4 -12 0 0 0S28 4 30 22Z",'#2f6f78')+L("M-22 14C-16 6 -8 4 0 4",'#8fd0cf',2.4,opacity='.8')+P("M-11 22C-11 38 11 38 11 22Z",'var(--bulb)')
def defs(k): return f'<defs><linearGradient id="sky{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--k1)"/><stop offset="1" stop-color="var(--k2)"/></linearGradient><radialGradient id="sg{k}"><stop offset="0" stop-color="var(--sun)" stop-opacity=".9"/><stop offset="1" stop-color="var(--sun)" stop-opacity="0"/></radialGradient><radialGradient id="lg{k}"><stop offset="0" stop-color="#ffc861" stop-opacity=".62"/><stop offset=".5" stop-color="#ffb04a" stop-opacity=".2"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient><linearGradient id="bm{k}" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#fffbe6" stop-opacity=".85"/><stop offset="1" stop-color="#fffbe6" stop-opacity="0"/></linearGradient><pattern id="kr{k}" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="#fff6ea"/><path d="M0 0H4.5V9H0ZM0 0V4.5H9V0Z" fill="#c23b4a" opacity=".62"/></pattern></defs>'
def floor(W,y,H,seed):
    r=random.Random(seed); o=R(0,y,W,H-y,'var(--floor)')+R(0,y-8,W,10,'var(--skirt)')
    yy=y
    for i,h in enumerate((20,30,44,60)):
        yy+=h
        if yy<H: o+=L(f"M0 {yy}H{W}",'var(--floor2)',2)
        for _ in range(1 if W<500 else 3): x=r.uniform(20,W-20); o+=L(f"M{n(x)} {yy-h+3}V{min(H,yy)-3}",'var(--floor2)',2)
    return o
def motes(pts): return '<g fill="#fff8d8">'+''.join(f'<circle class="mote" style="--k:{i}" cx="{x}" cy="{y}" r="{1.6+i%3*.6}"/>' for i,(x,y) in enumerate(pts))+'</g>'
def gift(x,y): return f'<g class="glint">{coin(x,y,10)}</g><g class="lift">{heart(x+2,y-60,46)}</g>'
def bust(kind,c,sh): return torso(c,sh)+g(4,-150,head(kind),rot=8)
MO=('mother','#cf5a3c','#a13f2b'); GI=('girl','#f2b22c','#cd8a14'); BO=('boy','#2f9aa0','#1f7a80'); EL=('elder','#4c8a68','#2f6549')

def jar(hearts):
    o=P("M-34 -74C-46 -68 -48 -56 -48 -44V-14C-48 -4 -42 0 -32 0H32C42 0 48 -4 48 -14V-44C48 -56 46 -68 34 -74Z",'var(--glass)')
    for x,y,w in hearts: o+=heart(x,y,w)
    return o+L("M-38 -50V-18",'#fff',5,opacity='.6')+R(-38,-88,76,16,'#c4683c',5)+R(-38,-88,76,5,'#de8553',2)
def spot(tint,body): return f'<svg class="spot" viewBox="0 0 320 170" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="320" height="170" fill="var(--{tint})"/>{body}</svg>'
def ledge(y=138): return R(0,y,320,40,'var(--floor)')+R(0,y,320,4,'var(--skirt)')
def spots():
    o={}
    o['notice']=spot('t1',ledge()+g(98,152,stove(),.78)+heart(100,28,30)+g(222,216,bust(*MO),.88,flip=True)+L("M196 118C176 118 160 106 146 96",'#cf5a3c',22)+L("M158 104C146 98 134 90 124 82",SK,12)+L("M122 84L108 70",'#a9713c',5))
    o['shared']=spot('t2',ledge()+g(66,196,bust(*EL),.78)+g(256,200,bust(*GI),.72,flip=True)+g(161,148,jar(((-18,-20,24),(16,-22,26),(-3,-46,24))),1.02))
    o['passon']=spot('t3',ledge()+g(58,200,bust(*GI),.8)+L("M70 118C88 118 102 112 118 104",'#f2b22c',18)+L("M112 107C122 104 132 100 140 96",SK,11)+g(262,204,bust(*EL),.86,flip=True)+L("M236 128C220 126 206 118 196 108",'#4c8a68',20)+L("M200 111C192 106 186 102 180 100",SK,11)
      +P("M160 68A17 17 0 0 1 160 102Z",'var(--gold)')+P("M160 73A12 12 0 0 1 160 97",'none',stroke='var(--goldd)',stroke_width=2.4)+heart(162,40,30)+P("M54 126A15 15 0 0 0 54 156Z",'#fff0c4')+P("M54 131A10 10 0 0 0 54 151",'none',stroke='var(--goldd)',stroke_width=2.2))
    o['charge']=spot('t4',ledge()+g(152,222,bust(*MO),.92)+g(74,210,bust(*BO),.7)+g(246,210,bust(*GI),.7,flip=True)+L("M130 128C110 130 94 134 82 142",'#cf5a3c',22)+L("M174 128C198 130 214 134 228 142",'#cf5a3c',22)+C(78,145,8,SK)+C(232,145,8,SK))
    o['kitty']=spot('t1',ledge()+g(160,150,jar(((-22,-18,26),(18,-20,28),(-2,-46,26))),1.16)+heart(96,44,26)+heart(228,34,22)+heart(250,80,18)+heart(74,94,18))
    o['account']=spot('t2',ledge()+g(112,214,bust(*MO),.9)+L("M112 122C126 134 142 136 160 128",'#cf5a3c',22)+L("M150 131C164 128 176 122 188 114",SK,12)+g(222,82,R(-40,-54,80,104,'#fffdf4',9)+R(-40,-54,80,16,'var(--gold)',8)+heart(-22,-20,16,'var(--goldd)')+L("M-6 -23H28M-6 -15H14",'#b9a88a',4)+heart(-22,6,16,'var(--goldd)')+L("M-6 3H22M-6 11H26",'#b9a88a',4)+heart(-22,32,16,'var(--goldd)')+L("M-6 29H28M-6 37H8",'#b9a88a',4),rot=5)+C(190,112,8,SK))
    sprout=L("M0 0C-2 -20 2 -36 0 -54",'#3f8f5a',5)+P("M0 -30C-10 -52 -34 -54 -44 -48C-38 -32 -20 -24 0 -30Z",'#5fb06a')+P("M0 -44C8 -66 32 -70 42 -64C38 -48 20 -38 0 -44Z",'#3f9a5c')
    o['foundation']=spot('t4',ledge()+g(98,206,bust(*GI),.86)+L("M108 118C124 128 140 132 156 130",'#f2b22c',19)+L("M150 131C162 130 172 128 182 126",SK,11)+g(222,148,g(0,-44,sprout)+P("M-30 -46H30L24 0H-24Z",'#c4683c')+R(-34,-52,68,12,'#de8553',4))+heart(222,28,24))
    o['time']=spot('t3',ledge()+g(90,212,bust(*MO),.88)+g(236,210,bust(*EL),.88,flip=True)+heart(163,58,40)+L("M108 124C124 134 138 136 150 134",'#cf5a3c',21)+L("M218 124C202 134 188 136 176 134",'#4c8a68',21)+C(156,134,9,SK)+C(170,135,9,SK2))
    bk=P("M0 -70C-26 -86 -66 -86 -96 -76V6C-66 -4 -26 -4 0 12Z",'#fffdf4')+P("M0 -70C26 -86 66 -86 96 -76V6C66 -4 26 -4 0 12Z",'#fff3d6')+L("M0 -70V12",'#c79a5b',2.4)+L("M-80 -58C-58 -64 -36 -62 -18 -54M-80 -42C-58 -48 -36 -46 -18 -38M-80 -26C-58 -32 -36 -30 -18 -22M18 -38C36 -46 58 -48 80 -42M18 -22C36 -30 58 -32 80 -26",'#b9a88a',3.4)+P("M-102 -70V14C-68 4 -28 4 0 20C28 4 68 4 102 14V-70L96 -76V6C66 -4 26 -4 0 12C-26 -4 -66 -4 -96 6V-76Z",'#8c2f39')
    o['papers']=spot('t1',ledge()+g(160,128,bk)+heart(206,72,20,'var(--goldd)'))
    aw=''.join(P(f"M{80+i*32} 34H{112+i*32}V64C{112+i*32} 76 {80+i*32} 76 {80+i*32} 64Z",('#cf5a3c','#fff4dc')[i%2]) for i in range(5))
    o['shops']=spot('t2',ledge()+R(90,60,140,92,'#fff0cc')+R(182,90,34,62,'#8f5630',3)+C(190,122,2.6,'var(--gold)')+R(102,88,66,38,'#8fd0cf',3)+''.join(C(114+i*14,120,7,('#f0994a','#5fb06a','#f2b22c','#cf5a3c')[i]) for i in range(4))+R(98,126,74,8,'#8f5630',2)+R(74,26,172,10,'#8f5630',4)+aw)
    tr=lambda h,c,c2: L(f"M0 0V{-h*.55}",'#8f5630',h*.075)+C(0,-h*.72,h*.32,c)+C(-h*.2,-h*.56,h*.2,c)+C(h*.22,-h*.56,h*.22,c2)+C(h*.05,-h*.86,h*.16,c2)
    o['families']=spot('t4',R(0,132,320,40,'var(--grass)')+P("M0 132C60 112 120 124 170 128S280 112 320 124V136H0Z",'var(--grass2)')+g(84,146,tr(84,'#3f9a5c','#5fb06a'))+g(238,148,tr(80,'#2f8a57','#4aa566'))+g(162,150,tr(108,'#4aa566','#7cc47c')))
    o['thanks']=spot('t3',L("M24 88H296",'var(--goldd)',2.4,stroke_dasharray='2 9',opacity='.7')+L("M28 88Q61 6 94 88T160 88T226 88T292 88",'#1f7a80',7)+''.join(C(x,y,10,c) for x,y,c in ((61,47,'var(--gold)'),(127,129,'#7a5bb0'),(193,47,'var(--gold)'),(259,129,'#7a5bb0'))))
    return o
def foot():
    "the edge of the floor when the day is done: the cat, a basket, two pairs of sandals"
    o=g(560,86,cat(),1.25)+g(700,86,P("M-34 -30C-32 6 32 6 34 -30Z",'#c88a4a')+L("M-30 -20H30M-25 -10H25",'#8f5a2a',2.4)+R(-38,-36,76,9,'#dda768',4)+L("M-22 -38C-14 -50 0 -42 10 -52M-6 -38C4 -48 16 -42 26 -48",'#4f9a4c',6))
    sd=lambda c: P("M0 0C4 -9 28 -10 38 -5C40 0 36 4 29 4H6C2 4 -1 2 0 0Z",c)+L("M13 -6Q20 -14 28 -6",'var(--gold)',3.4)
    o+=g(766,84,sd('#8c2f39'))+g(806,86,sd('#8c2f39'))+g(858,84,sd('#1f7a80'),.72)+g(888,86,sd('#1f7a80'),.72)
    o+=g(350,86,stove(),.72)+g(990,86,jar(((-18,-20,24),(16,-22,26),(-3,-46,24))),.8)
    return f'<svg class="edge" viewBox="0 0 1280 100" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect y="84" width="1280" height="16" fill="var(--foot)"/>{o}</svg>'

def wide():
    k='w'; W,H,fy=1280,700,584; o=defs(k)
    o+=''.join(L(f"M600 {y}H{W}",'var(--plank)',2,opacity='.5') for y in ())
    o+=floor(W,fy,H,5)
    o+=f'<g class="beam">{P(f"M700 200H870L1130 {fy}H820Z",f"url(#bm{k})")}{P(f"M820 {fy}H1130L1210 {H}H868Z","#fffbe6",opacity=".4")}</g>'
    o+=g(690,104,window(k,190,204))+g(776,318,cat(),1.05)
    o+=g(1014,120,page(),1.02,rot=2)+g(1082,196,rack(178))
    o+=g(958,38,lamp(80))+C(958,72,330,f'url(#lg{k})',**{'class':'lamplight'})
    o+=motes(((800,330),(860,420),(910,360),(960,470),(1010,410),(880,520)))
    o+=g(1120,566,bed(300))+g(1130,564,elder('kr'+k),.98,flip=True)
    o+=g(800,672,mat(440,66))
    o+=g(700,650,mother(),1.06)+g(898,652,girl(),1.02,flip=True)+gift(819,516)
    o+=g(574,664,stove(),.95)
    # sandals left at the edge of the mat
    o+=g(1050,682,P("M0 0C4 -8 26 -9 34 -4C36 0 32 3 26 3H6C2 3 -1 2 0 0Z",'#8c2f39')+L("M12 -5Q18 -12 25 -5",'#f2b22c',3))+g(1092,690,P("M0 0C4 -8 26 -9 34 -4C36 0 32 3 26 3H6C2 3 -1 2 0 0Z",'#8c2f39')+L("M12 -5Q18 -12 25 -5",'#f2b22c',3))
    return f'<svg class="scene wide" viewBox="0 0 {W} {H}" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">{o}</svg>'
def narrow():
    k='n'; W,H,fy=390,440,352; o=defs(k)
    o+=floor(W,fy,H,9)
    o+=f'<g class="beam">{P(f"M76 100H200L350 {fy}H140Z",f"url(#bm{k})")}{P(f"M140 {fy}H350L390 {H}H168Z","#fffbe6",opacity=".4")}</g>'
    o+=g(72,34,window(k,132,150),1)+g(130,192,cat(),.8)
    o+=g(334,52,page(),.86,rot=2)
    o+=g(290,14,lamp(60),.7)+C(290,36,210,f'url(#lg{k})',**{'class':'lamplight'})
    o+=motes(((180,190),(226,236),(262,204),(300,250)))
    o+=g(330,334,bed(190),.8)+g(326,333,elder('kr'+k),.68,flip=True)
    o+=g(158,424,mat(330,52))
    o+=g(84,412,mother(),.82)+g(236,413,girl(),.79,flip=True)+gift(176,308)
    return f'<svg class="scene narrow" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{o}</svg>'

if __name__=='__main__':
    out=ROOT/'src/art'; out.mkdir(exist_ok=True)
    for name,svg in {'hero':wide()+narrow(),'foot':foot(),**spots()}.items(): (out/f'{name}.svg').write_text(svg); print(name,len(svg),end=' · ')
