"""thumb do 116: python thumb.py w_thumb.png SAIDA.jpg (o fundo liso da foto vira o fundo da thumb; conta de restaurante em papel, sem marca)"""
import sys, pathlib
import subprocess
from PIL import Image
w, out = map(lambda p: pathlib.Path(p).resolve(), sys.argv[1:3])
L = lambda a, b, s="": f'<div class=l style="{s}"><span>{a}</span><span>{b}</span></div>'
import cv2, numpy as np
a = cv2.imread(str(w)); lab = cv2.cvtColor(a, cv2.COLOR_BGR2LAB).astype(int); m = np.full(a.shape[:2], cv2.GC_PR_FGD, np.uint8)
fundo = np.median(lab[:60].reshape(-1, 3), 0); d = np.abs(lab - fundo).max(2); m[(d < 16) & (np.abs(lab[..., 2] - fundo[2]) < 12)] = cv2.GC_PR_BGD; m[:40] = m[:, :60] = m[:, -60:] = cv2.GC_BGD   # recorte: o fundo é liso
cv2.grabCut(a, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK); k = np.isin(m, (1, 3)).astype(np.uint8)
n, r, e, _ = cv2.connectedComponentsWithStats(k); k = (r == 1 + e[1:, 4].argmax()).astype(np.uint8) * 255; k = cv2.GaussianBlur(cv2.erode(k, np.ones((3, 3))), (0, 0), 1)
w = out.with_name("walt-recorte.png"); cv2.imwrite(str(w), np.dstack([a, k])[:, ::-1])
H = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:720px;overflow:hidden;position:relative;background:#fff1c9;font-family:Inter,Arial}}
.p{{position:absolute;left:26px;top:318px;width:520px;height:520px;background:#fffefa;transform:rotate(-4deg);box-shadow:0 14px 34px #0004;padding:14px 30px;font:700 44px "DejaVu Sans Mono",monospace;letter-spacing:-3px;color:#222}}
.l{{display:flex;justify-content:space-between;height:66px;align-items:center}}.t{{position:absolute;left:30px;top:12px;font:900 142px/.98 Inter,Arial;letter-spacing:-8px;color:#e4141b;-webkit-text-stroke:16px #fff;paint-order:stroke fill;filter:drop-shadow(0 4px 8px #0003);white-space:nowrap}}
.t b{{background:#e4141b;color:#fff;-webkit-text-stroke:0;padding:0 22px 2px 10px;line-height:.98;display:inline-block;margin-top:4px}}svg{{position:absolute;left:0;top:0;width:1280px;height:720px;fill:none;stroke:#e4141b;stroke-width:13;stroke-linecap:round}}</style>
<div class=p>{L("Pot roast","$42")}{L("Pie","$18")}<div style="border-top:4px dashed #999;margin:8px 0"></div>{L("gratuity 20%","$12.00","font-size:31px;letter-spacing:-1px;height:56px;color:#444")}<div style="border-top:4px dashed #999;margin:8px 0"></div>{L("TIP","_______","font-size:60px;height:96px;font-weight:900")}</div>
<img src="file://{w}" style="position:absolute;left:245px;bottom:-4px;height:690px;filter:drop-shadow(0 0 14px #0003)">
<svg><ellipse cx=286 cy=509 rx=270 ry=50 transform="rotate(-4 286 509)"/></svg><div class=t>DON’T<br><b>SIGN!</b></div>'''
f = out.with_suffix(".html"); f.write_text(H)
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720}});await p.goto('file://'+process.argv[1]);await p.waitForTimeout(400);await p.screenshot({path:process.argv[2]});await b.close()})()"
subprocess.run(["node", "-e", js, str(f), str(out.with_suffix(".png"))], check=True)
Image.open(out.with_suffix(".png")).convert("RGB").save(out, quality=93)
