"""Thumb do 112: foto walt-09 (Walt de controle na mão, TV de tela verde) com um olho e um botão na tela. python thumb112.py pasta_img saida.jpg
Desenha com Chromium (Inter) por cima da foto; fundo claro, sem marca."""
import cv2, numpy as np, subprocess, sys, json, os
I, S = sys.argv[1], os.path.abspath(sys.argv[2]); T = "/home/user/trab/thumb"
im = cv2.imread("/mnt/project-files/canal-walt/walt-avatar/fotos-originais/walt-09.jpg"); h, w = im.shape[:2]; Z = 2   # 2560x1440
b, g, r = [x.astype(np.int16) for x in cv2.split(im)]; vd = np.clip((g - np.maximum(r, b) - 25) / 90, 0, 1).astype(np.float32)
o = cv2.imread(f"{I}/thumb_olho.png"); o = np.full((768, 1344, 3), 60, np.uint8) if o is None else o
TW, TH = 1600, 990; o = cv2.resize(o, (TW, TW * o.shape[0] // o.shape[1])); o = cv2.copyMakeBorder(o, 0, max(0, TH - o.shape[0]), 0, 0, cv2.BORDER_REFLECT)[:TH]
o = cv2.convertScaleAbs(o, alpha=1.12)
cv2.rectangle(o, (0, 690), (TW, TH), (30, 22, 16), -1)   # faixa do ajuste
cv2.imwrite(f"{T}/tela.png", o)
html = f'<body style="margin:0;width:{TW}px;height:{TH}px;background:url(tela.png);position:relative;font-family:Inter;color:#fff"><div style="position:absolute;left:90px;top:745px;font-weight:800;font-size:150px;letter-spacing:-5px">Viewing Data</div><div style="position:absolute;right:90px;top:738px;width:330px;height:190px;border-radius:95px;background:#2f7bff"><i style="position:absolute;right:14px;top:14px;width:162px;height:162px;border-radius:50%;background:#fff"></i></div>'
def foto(nome, html, W, H, z=1):
    open(f"{T}/{nome}.html", "w").write(html)
    js = f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:{W},height:{H}}},deviceScaleFactor:{z}}});await p.goto('file://{T}/{nome}.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{T}/{nome}.png'}});await b.close()}})()"
    subprocess.run(["node", "-e", js], check=True)
foto("tv", html, TW, TH); tv = cv2.imread(f"{T}/tv.png")
M = cv2.getPerspectiveTransform(np.float32([[0, 0], [TW, 0], [TW, TH], [0, TH]]), np.float32([[630, 159], [1271, 123], [1268, 560], [632, 522]]) * Z)
im2 = cv2.resize(im, None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); a = cv2.resize(vd, (w * Z, h * Z))[..., None]
q = cv2.warpPerspective(tv, M, (w * Z, h * Z), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); s = im2.copy(); s[..., 1] = np.minimum(s[..., 1], np.minimum(np.maximum(s[..., 0], s[..., 2]).astype(np.int16) + 4, 255).astype(np.uint8))
f = s * (1 - a) + q * a; f = f.clip(0, 255).astype(np.uint8)
fd = np.array([214, 244, 255], np.float32) / 255   # fundo creme claro (BGR), por multiplicação
br = np.clip((cv2.cvtColor(im2, cv2.COLOR_BGR2GRAY).astype(np.float32) - 200) / 50, 0, 1)[..., None] * (1 - a); f = (f * (1 - br + br * fd)).astype(np.uint8)
cv2.imwrite(f"{T}/base.png", f)
R = "#E4141B"; k = 1280 / w * 1.1; dx, dy = -66, -64   # foto um pouco maior e mais alta, para o texto caber embaixo
P = lambda x, y: (x * k + dx, y * k + dy); bx, by = P(1177, 497)
pg = f'''<style>@font-face{{font-family:H;src:url(hand.ttf)}}body{{margin:0;width:1280px;height:720px;overflow:hidden;position:relative;background:#fff}}.t{{position:absolute;white-space:nowrap;font:900 122px/1 "Inter Display",Inter;letter-spacing:-5px;word-spacing:22px;color:{R};-webkit-text-stroke:18px #fff;paint-order:stroke fill;filter:drop-shadow(0 5px 6px #0005)}}svg{{position:absolute;inset:0;filter:drop-shadow(0 0 3px #fff) drop-shadow(0 3px 5px #0008)}}</style>
<img src=base.png style="position:absolute;left:{dx}px;top:{dy}px;width:{w*k}px"><svg width=1280 height=720 fill=none stroke="{R}" stroke-width=15 stroke-linecap=round stroke-linejoin=round><ellipse cx={bx} cy={by} rx=98 ry=64 transform="rotate(4 {bx} {by})"/><path d="M905 575 Q 1010 590 {bx-92} {by+58}"/><path d="M{bx-150} {by+62} L{bx-92} {by+56} L{bx-100} {by+112}"/></svg><div class=t style="left:488px;top:588px">TURN IT OFF!</div>'''
foto("final", pg, 1280, 720, 1.5); x = cv2.imread(f"{T}/final.png"); cv2.imwrite(S, cv2.resize(x, (1920, 1080), interpolation=cv2.INTER_AREA), [1, 93])
