BASE={};HT={}
BAR='<div style="margin:0 40px"><div style="height:110px;border-radius:26px;background:#e0141c"></div></div>'
S.update({'full':page(SB+'<h1 style="font-size:84px;margin-top:40px">iPhone Storage</h1><div style="padding:30px 34px 26px;font-size:58px;font-weight:700;letter-spacing:-2px">128 of 128 GB</div>'+BAR+'<div style="padding:60px 34px;font-size:140px;font-weight:900;color:#e0141c;letter-spacing:-6px;line-height:1">FULL</div>')})
def go(k,n,scr,s,dx,dy,bg,f,tilt=0,cru=0):
    im,H=photo(n,scr,tilt)
    if cru:
        W0=Image.new('RGB',(1280,720));W0.paste(im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS),(dx,dy));W0.filter(ImageFilter.UnsharpMask(1.4,55,2)).save(f'b_{k}.png')
    else: canvas(im,n,s,dx,dy,bg).save(f'b_{k}.png')
    pt=lambda i,x,y:(lambda p:(p[0]*s+dx,p[1]*s+dy))(app(H[i],x,y))
    open(f'{k}.html','w').write(f'<html><head><style>{CT}body{{background:url(b_{k}.png)}}</style></head><body>{f(pt)}</body></html>')
def O(*a): return '<svg class=o>'+''.join(a)+'</svg>'
W=(255,255,255)
def t70(p):
    A=['mail','calendar','photos','camera','clock','weather','notes','maps','settings','appstore','messages','phone']
    A=[a for a in A if os.path.exists(IC+f'apps/{a}.png')][:9]
    ic3=''.join(f'<img src="{ic(n,"apps")}" style="position:absolute;top:{100+i//3*160}px;left:{38+i%3*166}px;width:128px">' for i,n in enumerate(A))
    return P(36,290,560,1100,ic3,'linear-gradient(#2a4bd0,#0b1230)',-5,'#fff')+T(34,22,150,'start here','h','transform:rotate(-3deg);color:#fff;-webkit-text-stroke:6px #fff;text-shadow:0 6px 22px #000c')+O(arrow(300,170,330,215,300,275,15,'#FFC21A').replace('stroke=#fff','stroke=#0006'))+'<div style="position:absolute;right:26px;bottom:26px;background:#FFC21A;color:#111;font-weight:900;font-size:84px;letter-spacing:-3px;padding:4px 30px 12px;border-radius:18px;box-shadow:0 8px 26px #0009">LESSON 1</div>'
def t73(p):
    r=lambda i,t,b,c,co='#fff':f'<div style="display:flex;align-items:center;gap:20px;height:146px;border-bottom:2px solid #ddd;font:800 46px Inter;letter-spacing:-2px"><img src="{ic(i)}" style="width:86px;border-radius:20px"><span style="flex:1">{t}</span><b style="background:{c};color:{co};font:900 44px Inter Display;padding:12px 18px;border-radius:16px;letter-spacing:-1px">{b}</b></div>'
    scr='<div style="position:absolute;left:24px;right:24px;top:96px;background:#fff;border-radius:36px;padding:0 22px">'+r('faceid','Face ID','SET IT','#13923c')+r('cellular','Cellular','CHECK','#FFC21A','#111')+r('general','General','LEAVE','#8e8e93')+'</div>'
    return P(24,196,700,1200,scr)+T(26,26,132,'<b class=x>every</b> setting')
def t83(p):
    x,y=p(0,300,470);return T(24,60,176,'still<br>full?!','h','transform:rotate(-5deg)')+O(ring(x,y,150,52,20,12),arrow(150,420,190,590,x-130,y+40,14))
def t84(p):
    keys=''.join(f'<i style="position:absolute;left:{64+(i%3)*150}px;top:{250+i//3*142}px;width:122px;height:122px;border-radius:50%;background:#ffffff30;display:grid;place-items:center;font:600 62px Inter">{i+1}</i>' for i in range(9))
    scr='<div style="position:absolute;left:0;right:0;top:98px;text-align:center;font:700 46px Inter">Enter Passcode</div><div style="position:absolute;left:0;right:0;top:168px;text-align:center;font:44px Inter;letter-spacing:14px">●●●●●○</div>'+keys
    cl=f'<g transform="translate(690 330)"><circle r=112 fill=#fff stroke={R} stroke-width=24 /><path d="M0,-70 L0,0 L46,30" fill=none stroke=#111 stroke-width=16 stroke-linecap=round stroke-linejoin=round /></g>'
    return P(700,150,560,1100,scr,'linear-gradient(#5b2a86,#1a1038)',7,'#fff')+T(540,18,128,'<b class=x>60</b> seconds')+O(cl)
A=[('70','25',[],1.36,0,-75,W,t70,0,1),('73','26',[],1.55,-560,-20,(255,246,214),t73),('83','17',['full'],1.0,235,-15,(226,240,255),t83,1),('84','27',[],1.42,-150,-30,(255,236,232),t84)]
if __name__=='__main__':
    only=sys.argv[1:]
    if not only or 's' in only:
        for k,v in S.items(): open(f's_{k}.html','w').write(v)
        shots([dict(w=600,h=1300,html=os.path.abspath(f's_{k}.html'),out=f's_{k}.png') for k in S])
    B=[a for a in A if not only or a[0] in only or 's' in only]
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda a:go(*a),B))
    shots([dict(w=1280,h=720,html=os.path.abspath(f'{a[0]}.html'),out=f'{a[0]}.png') for a in B])
    G=Image.new('RGB',(2*640,2*360),(90,90,90))
    for i,a in enumerate(A): G.paste(Image.open(f'{a[0]}.png').convert('RGB').resize((632,355)),(i%2*640,i//2*360))
    G.save('g.jpg',quality=88)
