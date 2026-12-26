"""Desenha o mostrador do elevador (ext_and0 a 9), a placa do quarto e o visor do telefone: python walt/video114/desenhos114.py PASTA_IMG [nomes]
Tudo inventado: sem nome nem logotipo de hotel."""
import sys, subprocess, tempfile, math
from pathlib import Path
out = Path(sys.argv[1]).resolve(); so = sys.argv[2].split(",") if len(sys.argv) > 2 else None; t = tempfile.mkdtemp()
GRAO = '<svg style="position:absolute;inset:0" width="1344" height="768"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency="%s" numOctaves="4" seed="%d"/><feColorMatrix values="0 0 0 0 .07  0 0 0 0 .03  0 0 0 0 .015  .9 .5 0 0 -.38"/></filter><rect width="100%%" height="100%%" filter="url(#g)" opacity="%s"/></svg>'
MAD = "background:linear-gradient(100deg,#4a2415,#6b3620 35%,#552a18 70%,#3a1a0f)"
LUZ = '<div style="position:absolute;inset:0;background:radial-gradient(70% 80% at 58% 30%,#ffd9a044,#0000 60%),radial-gradient(90% 95% at 55% 45%,#0000 55%,#000b)"></div>'
OURO = '<linearGradient id="o" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f8e2a0"/><stop offset=".35" stop-color="#c99a45"/><stop offset=".6" stop-color="#e9c675"/><stop offset="1" stop-color="#8a5f22"/></linearGradient><linearGradient id="o2" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#7a5220"/><stop offset="1" stop-color="#f3d990"/></linearGradient><filter id="s"><feDropShadow dx="0" dy="8" stdDeviation="9" flood-opacity=".7"/></filter>'
def pag(x): return f'<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1344px;height:768px;overflow:hidden;position:relative;{MAD}}}</style>{GRAO % (".004 .09", 3, 1)}{x}{LUZ}'
def dial(n):
    cx, cy, R = 700, 590, 440; s = ""
    a = lambda i: math.radians(180 - (12 + i * (156 / 9)))
    p = lambda ang, r: (cx + r * math.cos(ang), cy - r * math.sin(ang))
    arco = lambda r0, r1: f"M{cx - r1} {cy + 60} L{cx - r1} {cy} A{r1} {r1} 0 0 1 {cx + r1} {cy} L{cx + r1} {cy + 60} Z"
    s += f'<path d="{arco(0, R + 70)}" fill="url(#o2)" filter="url(#s)"/><path d="{arco(0, R + 52)}" fill="url(#o)"/><path d="{arco(0, R + 34)}" fill="#1d120c"/><path d="{arco(0, R + 28)}" fill="#f3e6c8"/>'
    for i in range(10):
        x, y = p(a(i), R - 46); at = i == n
        if at: s += f'<circle cx="{x}" cy="{y}" r="60" fill="#a5202c"/>'
        s += f'<text x="{x}" y="{y + 30}" text-anchor="middle" font-family="DejaVu Serif" font-weight="700" font-size="{88 if at else 74}" fill="{"#fff4d6" if at else "#2a1a10"}">{"B" if i == 0 else i}</text>'
        (x1, y1), (x2, y2) = p(a(i), R + 8), p(a(i), R + 26); s += f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#2a1a10" stroke-width="7"/>'
    g = math.degrees(a(n)); 
    s += f'<g transform="rotate({90 - g} {cx} {cy})" filter="url(#s)"><path d="M{cx - 15} {cy} L{cx - 6} {cy - 270} L{cx - 26} {cy - 262} L{cx} {cy - 326} L{cx + 26} {cy - 262} L{cx + 6} {cy - 270} L{cx + 15} {cy} L{cx + 10} {cy + 60} L{cx - 10} {cy + 60} Z" fill="#241510"/></g><circle cx="{cx}" cy="{cy}" r="52" fill="url(#o2)" filter="url(#s)"/><circle cx="{cx}" cy="{cy}" r="36" fill="url(#o)"/>'
    return pag(f'<svg style="position:absolute;inset:0" width="1344" height="768"><defs>{OURO}</defs>{s}</svg>')
def placa(n): return pag(f'<div style="position:absolute;left:90px;top:-60px;width:1164px;height:940px;border:16px solid #0004;border-radius:10px;box-shadow:inset 0 0 60px #000a,0 0 0 6px #ffffff10"></div><svg style="position:absolute;inset:0" width="1344" height="768"><defs>{OURO}</defs><g filter="url(#s)"><rect x="352" y="120" width="640" height="330" rx="42" fill="url(#o2)"/><rect x="368" y="136" width="608" height="298" rx="32" fill="url(#o)"/></g><text x="672" y="362" text-anchor="middle" font-family="DejaVu Serif" font-weight="700" font-size="216" letter-spacing="10" fill="#2a170c">{n}</text><circle cx="400" cy="285" r="11" fill="#6b4518"/><circle cx="944" cy="285" r="11" fill="#6b4518"/></svg>')
def visor(): return f'''<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1344px;height:768px;overflow:hidden;position:relative;background:linear-gradient(160deg,#2b2016,#0c0907)}}</style>
<div style="position:absolute;left:120px;top:40px;width:1100px;height:900px;border-radius:70px;background:linear-gradient(170deg,#e9dcc0,#b9a783 55%,#8d7c5c);box-shadow:0 40px 90px #000c,inset 0 6px 10px #fff8"></div>
<div style="position:absolute;left:210px;top:110px;width:920px;height:330px;border-radius:34px;background:#171410;box-shadow:0 2px 0 #fff6"></div>
<div style="position:absolute;left:240px;top:138px;width:860px;height:274px;border-radius:16px;background:linear-gradient(170deg,#c9f0b4,#93cf86);box-shadow:inset 0 0 40px #2d5a2a88,0 0 120px #a8f09a55;font-family:'DejaVu Sans Mono';font-weight:700;color:#13260f"><div style="display:flex;justify-content:space-between;font-size:46px;padding:22px 40px 0"><span>INCOMING CALL</span><span>2:00 AM</span></div><div style="font-size:124px;letter-spacing:-3px;text-align:center;padding-top:14px">FRONT DESK</div></div>
{"".join(f'<div style="position:absolute;left:{260 + (i % 3) * 290}px;top:{490 + (i // 3) * 150}px;width:240px;height:112px;border-radius:26px;background:linear-gradient(#fbf5e6,#d8ccb0);box-shadow:0 10px 16px #0006,inset 0 3px 3px #fff;font:700 62px/112px Inter;text-align:center;color:#3a2f20">{i + 1}</div>' for i in range(6))}
<div style="position:absolute;inset:0;background:radial-gradient(80% 80% at 50% 30%,#0000 45%,#000c)"></div>'''
D = {f"ext_and{k}": dial(k) for k in range(10)} | {f"ext_n{n}": placa(n) for n in (412, 414, 416)} | {"ext_visor": visor()}
if so: D = {k: v for k, v in D.items() if k in so}
for k, v in D.items(): Path(t, k + ".html").write_text(v, encoding="utf-8")
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1344,height:768},deviceScaleFactor:2});for(const k of %s){await p.goto('file://%s/'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/'+k+'.png'})}await b.close()})()" % (list(D), t, out)
subprocess.run(["node", "-e", js], check=True); print(len(D), "imagens")
