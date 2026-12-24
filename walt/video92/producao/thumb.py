import sys,base64,subprocess,json,os
sys.path.insert(0,'/home/user/cine7')
import cc
R='#E4141B';walt=sys.argv[1] if len(sys.argv)>1 else None
def b(ic,x,y,s=190,bg='rgba(255,255,255,.17)',n=104,r=99): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:{r}px;background:{bg};display:grid;place-items:center">{cc.IC[ic](n)}</div>'
fone=f'''<div class=ph><div class=in>
<div style="position:absolute;left:50%;top:22px;width:200px;height:56px;margin-left:-100px;background:#000;border-radius:99px"></div>
<div style="position:absolute;left:58px;top:26px;font:700 38px Inter;color:#fff">9:41</div>
<div style="position:absolute;right:46px;top:34px;font-size:0;color:#fff"><svg viewBox="0 0 150 34" width=132><g fill="currentColor"><rect x=0 y=20 width=7 height=12 rx=2 /><rect x=11 y=14 width=7 height=18 rx=2 /><rect x=22 y=8 width=7 height=24 rx=2 /><rect x=33 y=2 width=7 height=30 rx=2 /><path d="M54 13a26 26 0 0 1 36 0l-5 5a19 19 0 0 0-26 0zM62 21a14 14 0 0 1 20 0l-10 11z"/><rect x=102 y=5 width=38 height=24 rx=8 /></g></svg></div>
{b('torch',42,112)}{b('ear',252,112,190,'#fff',0)}<div style="position:absolute;left:252px;top:112px;width:190px;height:190px;display:grid;place-items:center">{cc.IC['ear'](132,'#111')}</div>{b('timer',462,112)}
{b('moon',42,322)}{b('camera',252,322)}{b('bell',462,322)}
</div></div>'''
html=f'''<html><head><style>@font-face{{font-family:H;src:url(hand.ttf)}}*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:720px;position:relative;overflow:hidden;background:radial-gradient(circle at 72% 40%,#eaf7ff,#a9dcff 75%)}}
.ph{{position:absolute;left:-22px;top:222px;width:740px;height:1300px;background:#111;border:6px solid #8d8d95;border-radius:104px;box-shadow:0 14px 40px rgba(0,0,0,.35)}}.in{{position:absolute;inset:15px;border-radius:84px;overflow:hidden;background:radial-gradient(90% 60% at 25% 10%,#4a78b5,transparent),radial-gradient(80% 60% at 90% 40%,#8a5aa8,transparent),linear-gradient(160deg,#2b4672,#141d36)}}
.t{{position:absolute;left:30px;top:26px;font:900 150px/.9 "Inter Display",Inter;letter-spacing:-.045em;color:{R};paint-order:stroke fill;-webkit-text-stroke:16px #fff;white-space:nowrap}}b{{background:{R};color:#fff;-webkit-text-stroke:0;padding:0 .12em .05em;display:inline-block}}
svg.o{{position:absolute;left:0;top:0;width:1280px;height:720px}}</style></head><body>{fone}
{f'<img src="{walt}" style="position:absolute;{sys.argv[2]}">' if walt else ''}
<div class=t>swipe <b>here!</b></div>
<svg class=o><g fill=none stroke-linecap=round stroke-linejoin=round><ellipse cx=346 cy=450 rx=128 ry=122 stroke="{R}" stroke-width=15 /><path d="M668 190 Q700 290 664 392 M620 352 L664 400 L712 360" stroke="#fff" stroke-width=30 /><path d="M668 190 Q700 290 664 392 M620 352 L664 400 L712 360" stroke="{R}" stroke-width=17 /></g></svg></body></html>'''
open('t.html','w').write(html)
open('s.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});await p.goto('file:///home/user/thumb92/t.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'t.png'});await b.close()})()")
subprocess.run(['node','s.js'],check=True)
