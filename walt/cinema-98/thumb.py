import subprocess
from PIL import Image
POSE='/mnt/project-files/canal-walt/walt-avatar/poses-novas-23-12/ear.png'
im=Image.open(POSE);im.crop(im.getbbox()).save('w.png')
CS='''*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;background:#e4f0ff;font-family:Inter}
.f{position:absolute;left:44px;top:206px;width:560px;height:1100px;border-radius:92px;background:#0b0b0d;padding:17px;box-shadow:0 18px 44px #0005,inset 0 0 0 4px #55585f}
.s{width:100%;height:100%;border-radius:76px;background:linear-gradient(170deg,#39506f,#141d2b);color:#fff;position:relative;overflow:hidden;text-align:center}
.i{position:absolute;left:50%;top:18px;width:170px;height:48px;margin-left:-85px;border-radius:30px;background:#000}
.h{position:absolute;left:36px;top:18px;font:900 150px/1 Inter Display,Inter;letter-spacing:-4px;word-spacing:8px;color:#fff;background:#e0141c;padding:2px 30px 16px 24px;border-radius:14px;-webkit-text-stroke:3px #fff}'''
H=f'''<html><head><style>{CS}</style></head><body><img src="w.png" style="position:absolute;left:560px;top:30px;width:880px;filter:drop-shadow(0 0 14px #0003)">
<div class=f><div class=s><div class=i></div><div style="font:600 40px Inter;opacity:.85;margin-top:76px">incoming call</div><div style="font:800 96px/1.1 Inter;letter-spacing:-4px;margin-top:24px">MY BANK</div>
<div style="display:flex;justify-content:space-around;margin-top:52px;padding:0 24px"><i style="width:138px;height:138px;border-radius:50%;background:#ff3b30;display:flex;align-items:center;justify-content:center"><svg width=86 viewBox="0 0 24 24" fill="#fff"><path transform="rotate(135 12 12)" d="M6.600 10.800a15 15 0 0 0 6.600 6.600l2.200-2.200c.3-.3.7-.4 1-.2 1.100.4 2.300.6 3.600.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.500c.6 0 1 .4 1 1 0 1.300.2 2.500.6 3.600.1.300 0 .7-.2 1z"/></svg></i><i style="width:138px;height:138px;border-radius:50%;background:#34c759;display:flex;align-items:center;justify-content:center"><svg width=86 viewBox="0 0 24 24" fill="#fff"><path d="M6.600 10.800a15 15 0 0 0 6.600 6.600l2.200-2.200c.3-.3.7-.4 1-.2 1.100.4 2.300.6 3.600.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.500c.6 0 1 .4 1 1 0 1.300.2 2.500.6 3.600.1.300 0 .7-.2 1z"/></svg></i></div></div></div>
<div class=h>HANG UP!</div>
<svg style="position:absolute;left:0;top:0" width=1280 height=720 fill=none stroke="#e0141c" stroke-linecap=round stroke-linejoin=round stroke-width=13><ellipse cx=324 cy=432 rx=262 ry=66 transform="rotate(-3 324 432)"/><path d="M700 262C716 330 690 398 616 424M650 384L610 425L664 440"/></svg></body></html>'''
open('t.html','w').write(H)
open('t.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});await p.goto('file://'+process.cwd()+'/t.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'t.png'});await b.close()})()")
subprocess.run('NODE_PATH=/opt/node22/lib/node_modules node t.js',shell=True,check=True)
im=Image.open('t.png').convert('RGB');im.save('thumb-v98.jpg',quality=93)
G=Image.new('RGB',(1280,820),'#888');G.paste(im,(0,0));G.paste(im.resize((160,90),Image.LANCZOS),(20,725));G.save('v.jpg')
