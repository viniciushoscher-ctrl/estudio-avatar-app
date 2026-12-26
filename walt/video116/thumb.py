"""thumb do 116: python thumb.py w_thumb.png SAIDA.jpg (o fundo liso da foto vira o fundo da thumb; conta de restaurante em papel, sem marca)"""
import sys, pathlib
import subprocess
from PIL import Image
w, out = map(lambda p: pathlib.Path(p).resolve(), sys.argv[1:3])
L = lambda a, b, s="": f'<div class=l style="{s}"><span>{a}</span><span>{b}</span></div>'
cor = "rgb%s" % (Image.open(w).convert("RGB").resize((1, 1), box=(20, 20, 120, 120)).getpixel((0, 0)),)
H = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:720px;overflow:hidden;position:relative;background:{cor};font-family:Inter,Arial}}
.p{{position:absolute;left:40px;top:205px;width:560px;height:620px;background:#fffefa;transform:rotate(-4deg);box-shadow:0 14px 34px #0004;padding:26px 36px;font:700 44px "DejaVu Sans Mono",monospace;letter-spacing:-3px;color:#222}}
.l{{display:flex;justify-content:space-between;height:66px;align-items:center}}.t{{position:absolute;left:30px;top:22px;font:900 138px/1 Inter,Arial;letter-spacing:-8px;color:#e4141b;-webkit-text-stroke:16px #fff;paint-order:stroke fill;filter:drop-shadow(0 4px 8px #0003);white-space:nowrap}}
.t b{{background:#e4141b;color:#fff;-webkit-text-stroke:0;padding:0 22px 8px 14px}}svg{{position:absolute;left:0;top:0;width:1280px;height:720px;fill:none;stroke:#e4141b;stroke-width:13;stroke-linecap:round}}</style>
<div class=p>{L("Pot roast","$42")}{L("Pie","$18")}<div style="border-top:4px dashed #999;margin:8px 0"></div>{L("gratuity 20%","$12.00","font-size:27px;letter-spacing:-1px;height:56px;color:#444")}<div style="border-top:4px dashed #999;margin:8px 0"></div>{L("TIP","_______","font-size:60px;height:96px;font-weight:900")}</div>
<img src="file://{w}" style="position:absolute;right:-140px;bottom:0;height:720px;-webkit-mask-image:linear-gradient(90deg,#0000 3%,#000 14%)">
<svg><ellipse cx=325 cy=435 rx=290 ry=44 transform="rotate(-4 325 435)"/><path d="M720 610C690 540 670 490 632 452M632 452l8 52M632 452l52 14"/></svg><div class=t>DON’T <b>SIGN!</b></div>'''
f = out.with_suffix(".html"); f.write_text(H)
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720}});await p.goto('file://'+process.argv[1]);await p.waitForTimeout(400);await p.screenshot({path:process.argv[2]});await b.close()})()"
subprocess.run(["node", "-e", js, str(f), str(out.with_suffix(".png"))], check=True)
Image.open(out.with_suffix(".png")).convert("RGB").save(out, quality=93)
