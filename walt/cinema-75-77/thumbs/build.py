import sys,math,os,base64,io,json,subprocess
import numpy as np
from PIL import Image,ImageFilter
F='/mnt/project-files/canal-walt/walt-avatar/fotos-originais/'
IC='/home/user/estudio-avatar-app/walt/motor-iphone/'
from concurrent.futures import ThreadPoolExecutor
def ic(n,d='icones'): return f'file://{IC}{d}/{n}.png'
SB='''<div class=sb><span>9:41</span><svg viewBox="0 0 150 34" width=165><g fill="currentColor"><rect x=0 y=20 width=7 height=12 rx=2 /><rect x=11 y=14 width=7 height=18 rx=2 /><rect x=22 y=8 width=7 height=24 rx=2 /><rect x=33 y=2 width=7 height=30 rx=2 /><path d="M54 13a26 26 0 0 1 36 0l-5 5a19 19 0 0 0-26 0zM62 21a14 14 0 0 1 20 0l-10 11z"/><rect x=102 y=5 width=38 height=24 rx=8 /><rect x=142 y=13 width=4 height=9 rx=2 /></g></svg></div>'''
CS='''*{margin:0;box-sizing:border-box}body{width:600px;height:1300px;background:#f2f2f7;font-family:Inter;color:#000;overflow:hidden}
.sb{height:112px;display:flex;justify-content:space-between;align-items:flex-end;padding:0 46px 12px 56px;font-weight:700;font-size:36px}
.nav{color:#007aff;font-size:38px;padding:18px 30px;font-weight:500}h1{font-size:64px;font-weight:800;padding:6px 32px 28px;letter-spacing:-2px;line-height:1.02}
.g{background:#fff;margin:0 22px 26px;border-radius:34px;overflow:hidden}.r{display:flex;align-items:center;padding:0 26px;min-height:126px;font-size:42px;font-weight:600;border-bottom:2px solid #e5e5ea;gap:20px;letter-spacing:-1px;line-height:1.08}
.r:last-child{border:0}.r img{width:66px;height:66px;border-radius:16px}.r>span{flex:1}.r small{display:block;font-size:29px;color:#d11;font-weight:600;margin-top:5px;letter-spacing:0}.r small.k{color:#8e8e93}
.tg{width:128px;height:74px;border-radius:37px;background:#34c759;position:relative;flex:none}.tg:after{content:'';position:absolute;right:5px;top:5px;width:64px;height:64px;border-radius:50%;background:#fff;box-shadow:0 3px 8px rgba(0,0,0,.3)}
.off{background:#d5d5da}.off:after{right:auto;left:5px}'''
def page(b,st=''): return f'<html><head><style>{CS}{st}</style></head><body>{b}</body></html>'
def row(t,i=None,on=1,sub='',c='',d='icones',tog=1): return f'<div class=r>{f"<img src={ic(i,d)}>" if i else ""}<span>{t}{f"<small class={c}>{sub}</small>" if sub else ""}</span>{f"<i class=\'tg {"" if on else "off"}\'></i>" if tog else ""}</div>'
def st(back,h,*g,z=0): return page(SB+f'<div class=nav>‹ {back}</div><h1>{h}</h1>'+''.join(f'<div class=g>{"".join(x)}</div>' for x in g),'.r{min-height:215px;font-size:60px;padding:0 24px}.r img{width:92px;height:92px;border-radius:21px}.tg{transform:scale(1.25);margin-right:16px}h1{font-size:80px}' if z else '')
HEL='body{background:radial-gradient(circle at 20% 15%,#ffb14a,transparent 45%),radial-gradient(circle at 85% 35%,#ff3d7f,transparent 50%),radial-gradient(circle at 30% 85%,#3aa0ff,transparent 55%),#8a4bff;color:#fff}'
S={
'an':st('Privacy','Analytics',[row('Share iPhone Analytics')],[row('Improve Siri'),row('Share iCloud Analytics')]),
'fix':st('Back','Settings',[row('Bold Text','fonts',0),row('Auto-Lock','faceid',0),row('Charge Limit','battery',0),row('Medical ID','sos',0)],z=1),
'ai':st('Settings','Notifications',[row('Summarize Notifications')],[row('Siri Suggestions'),row('Screen Sharing')]),
'hello':page(SB+'<div style="text-align:center;margin-top:330px;font:italic 190px Georgia,serif">hello</div><div style="text-align:center;margin-top:430px;font-size:36px;font-weight:600">Swipe up to open</div>',HEL),
'ok':page(SB+'<div style="text-align:center;margin-top:190px;font-size:330px;color:#fff;font-weight:800;line-height:1">✓</div><div style="text-align:center;font-size:88px;font-weight:800;margin-top:70px;line-height:1.05">No one<br>following</div>','body{background:#18a948;color:#fff}'),
'bad':page(SB+f'<div style="text-align:center;margin-top:120px"><img src="{ic("location")}" style="width:270px;border-radius:62px"></div><div style="text-align:center;font-size:84px;font-weight:800;margin-top:60px;line-height:1.05;letter-spacing:-3px">AirTag<br>found<br>moving<br>with you</div>','body{background:#e0141c;color:#fff}'),
'er':page('<div style="text-align:center;padding-top:440px"><svg width=430 height=60><rect x=3 y=3 width=424 height=54 rx=27 fill=none stroke=#fff stroke-width=6 /><rect x=12 y=12 width=300 height=36 rx=18 fill=#fff /></svg></div><div style="text-align:center;font-size:78px;font-weight:800;margin-top:60px;line-height:1.1">Erasing<br>iPhone…</div>','body{background:#000;color:#fff}'),
'sys':st('Location','System Services',[row('Find My'),row('Analytics'),row('SOS Calls'),row('Maps')],z=1),
}
SHOT='''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const J=JSON.parse(require('fs').readFileSync(process.argv[2]));
await Promise.all([0,1,2].map(async k=>{for(let i=k;i<J.length;i+=3){const j=J[i];const p=await b.newPage({viewport:{width:j.w,height:j.h}});await p.goto('file://'+j.html);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:j.out});await p.close()}}));await b.close()})()'''
open('shot.js','w').write(SHOT)
def shots(J): json.dump(J,open('j.json','w'));subprocess.run(['node','shot.js','j.json'],check=True)
def solve(a,b):
    A=[];B=[]
    for (x,y),(u,v) in zip(a,b):
        A+= [[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
    return np.linalg.solve(np.array(A,float),np.array(B,float))
def app(c,x,y):
    w=c[6]*x+c[7]*y+1;return (c[0]*x+c[1]*y+c[2])/w,(c[3]*x+c[4]*y+c[5])/w
def quad(m,tilt):
    ys,xs=np.nonzero(m)
    if tilt: # retangulo minimo
        import cv2
        r=cv2.boxPoints(cv2.minAreaRect(np.stack([xs,ys],1).astype(np.float32)));r=r[np.argsort(r[:,1])]
        t=r[:2][np.argsort(r[:2,0])];b=r[2:][np.argsort(r[2:,0])]
        # topo = lado curto superior
        c=r.mean(0);P=sorted(r.tolist(),key=lambda p:math.atan2(p[1]-c[1],p[0]-c[0]))
        k=min(range(4),key=lambda i:(P[i][1]+P[(i+1)%4][1]) if math.dist(P[i],P[(i+1)%4])<math.dist(P[(i+1)%4],P[(i+2)%4]) else 1e9)
        return [P[(k+i)%4] for i in range(4)]
    s=xs+ys;d=xs-ys
    return [(xs[i],ys[i]) for i in (s.argmin(),d.argmax(),s.argmax(),d.argmin())]
def photo(n,screens=(),tilt=0):
    im=Image.open(F+f'walt-{n}.jpg').convert('RGB');a=np.array(im).astype(np.int16)
    if n=='26': a[:,:600]=255;im=Image.fromarray(a.astype('uint8'))
    if n in('09','27'): a[:545,612:]=255;a[:,800:]=255;im=Image.fromarray(a.astype('uint8'))
    m=(a[...,1]>120)&(a[...,1]>a[...,0]+45)&(a[...,1]>a[...,2]+45);H=[]
    out=im
    if m.any():
        import cv2
        _,lab,stt,_=cv2.connectedComponentsWithStats(m.astype('uint8'));ids=[i for i in range(1,len(stt)) if stt[i,4]>4000];ids.sort(key=lambda i:stt[i,0])
        g=a.copy();g[...,1]=np.minimum(g[...,1],(g[...,0]+g[...,2])//2+6)
        zone=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(15));out=Image.composite(Image.fromarray(g.astype('uint8')),im,zone)
        for i,s in zip(ids,screens):
            q=quad(lab==i,tilt);cx=sum(p[0] for p in q)/4;cy=sum(p[1] for p in q)/4
            e=1.0 if tilt else 1.035
            q=[(cx+(x-cx)*e,cy+(y-cy)*(1.0 if tilt else 1.015)) for x,y in q]
            sc=Image.open(f's_{s}.png').convert('RGB');R=[(0,0),(600,0),(600,1300),(0,1300)]
            w=sc.transform(im.size,Image.PERSPECTIVE,tuple(solve(q,R)),Image.BICUBIC,fillcolor=sc.getpixel((8,1290)))
            mi=Image.fromarray(((lab==i)*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.8))
            out=Image.composite(w,out,mi);H.append(solve(R,q))
    return out,H
def canvas(im,n,s,dx,dy,bg):
    """foto (fundo branco) multiplicada sobre fundo claro; a mascara protege o Walt da cor"""
    a=np.asarray(im).astype(np.uint16);a=np.minimum(255,a*255//238).astype('uint8');im=Image.fromarray(a)
    W=Image.new('RGB',(1280,720),(255,255,255));sz=(round(im.width*s),round(im.height*s))
    W.paste(im.resize(sz,Image.LANCZOS),(dx,dy))
    M=Image.new('L',(1280,720),0)
    if n!='09' and os.path.exists(f'/home/user/thumb/cut/m{n}.png'): M.paste(Image.open(f'/home/user/thumb/cut/m{n}.png').convert('L').resize(sz),(dx,dy))
    from PIL import ImageChops
    b=ImageChops.multiply(W,Image.new('RGB',(1280,720),bg))
    return Image.composite(W,b,M).filter(ImageFilter.UnsharpMask(1.4,55,2))
R='#E4141B'
def ring(x,y,a,b,rot=0,w=10): return f'<ellipse cx={x:.0f} cy={y:.0f} rx={a} ry={b} transform="rotate({rot} {x:.0f} {y:.0f})" fill=none stroke={R} stroke-width={w} />'
def arrow(x1,y1,cx,cy,x2,y2,w=13,c=R):
    t=math.atan2(y2-cy,x2-cx);L=44
    h=[(x2-L*math.cos(t+k),y2-L*math.sin(t+k)) for k in(-.55,.55)]
    d=f'<path d="M{x1:.0f},{y1:.0f} Q{cx:.0f},{cy:.0f} {x2:.0f},{y2:.0f} M{h[0][0]:.0f},{h[0][1]:.0f} L{x2:.0f},{y2:.0f} L{h[1][0]:.0f},{h[1][1]:.0f}" fill=none stroke-linecap=round stroke-linejoin=round '
    return d+f'stroke=#fff stroke-width={w+12} />'+d+f'stroke={c} stroke-width={w} />'
CT=f'''@font-face{{font-family:H;src:url(hand.ttf)}}*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:720px;position:relative;overflow:hidden;font-family:"Inter Display"}}
.t{{position:absolute;font-weight:900;color:{R};line-height:.9;letter-spacing:-.045em;paint-order:stroke fill;-webkit-text-stroke:16px #fff;white-space:nowrap}}
.h{{position:absolute;font-family:H;color:{R};line-height:.8;-webkit-text-stroke:5px {R};white-space:nowrap}}
b.x{{background:{R};color:#fff;-webkit-text-stroke:0;padding:0 .12em .05em;display:inline-block;font-weight:900}}
svg.o{{position:absolute;left:0;top:0;width:1280px;height:720px}}
.ph{{position:absolute;background:#111;border:5px solid #8d8d95;box-shadow:0 14px 40px rgba(0,0,0,.35);overflow:hidden}}.ph .in{{position:absolute;overflow:hidden;background:#f2f2f7}}'''
def T(x,y,fs,s,cls='t',ex=''): return f'<div class={cls} style="left:{x}px;top:{y}px;font-size:{fs}px;{ex}">{s}</div>'
def P(x,y,w,h,inner,bg='#f2f2f7',rot=0,col='#000'):
    """iPhone gigante, cortado pela borda da thumb"""
    return f'''<div class=ph style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{w*.15:.0f}px;transform:rotate({rot}deg)"><div class=in style="inset:{w*.022:.0f}px;border-radius:{w*.125:.0f}px;background:{bg};color:{col}">
<div style="position:absolute;left:50%;top:{w*.03:.0f}px;width:{w*.3:.0f}px;height:{w*.085:.0f}px;margin-left:-{w*.15:.0f}px;background:#000;border-radius:99px"></div>
<div style="position:absolute;left:{w*.09:.0f}px;top:{w*.036:.0f}px;font:700 {w*.056:.0f}px Inter">9:41</div>
<div style="position:absolute;right:{w*.07:.0f}px;top:{w*.045:.0f}px;font-size:0"><svg viewBox="0 0 150 34" width={w*.2:.0f}>{SB.split('width=165>')[1].split('</svg>')[0]}</svg></div>{inner}</div></div>'''
exec(open('t2.py').read())
