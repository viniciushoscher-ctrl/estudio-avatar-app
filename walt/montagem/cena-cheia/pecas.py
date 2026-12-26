"""peças das telas próprias do iPhone (menus, casa, glifos); ver v81/telas81.py e v82/telas82.py"""
WP='radial-gradient(100% 70% at 50% 30%,#2d3a66,#121629 60%,#06070d)'
S=lambda d,sw=2,extra='',c='#fff',z=60:f'<svg width="{z}" height="{z}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/>{extra}</svg>'
G=dict(
 selfie=('M4 7h3l2-3h6l2 3h3v12H4z M9 13a3 3 0 0 0 6 0M15 13l1.500-1.500M15 13l-1.500-1.500',''),video=('M3 7h12v10H3zM15 11l6-3v8l-6-3',''),retrato=('M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c0-5 4-7 8-7s8 2 8 7',''),
 home=('M5 4h5v5H5zM14 4h5v5h-5zM5 14h5v5H5zM14 14h5v5h-5z',''),menos=('M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM8 12h8',''),mais=('M12 5v14M5 12h14',''),pessoa=('M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c0-5 4-7 8-7s8 2 8 7',''),
 aba=('M4 4h12v12H4zM8 20h12V8',''),mao=('M12 3v10M8 6v8M16 6v8M5 11c0 6 2 10 7 10s7-4 7-10',''),livro=('M4 5c3-1 6-1 8 1 2-2 5-2 8-1v13c-3-1-6-1-8 1-2-2-5-2-8-1zM12 6v13',''),lapis=('M4 20h4L19 9l-4-4L4 16z',''),
 lista=('M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01',''),scan=('M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M8 12h8',''),timer=('M12 21a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM12 9v4l3 2M10 2h4',''),alarme=('M12 21a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM12 9v4h3M4 5l3-2M20 5l-3-2',''),
 cal=('M4 6h16v14H4zM4 10h16M8 3v4M16 3v4',''),seta=('M21 3L3 11l8 2 2 8z',''),lupa=('M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM16 16l5 5',''),copia=('M8 8h12v12H8zM4 16V4h12',''),bateria=('M3 8h16v8H3zM21 11v2M6 11v2M9 11v2M12 11v2',''),
 wifi=('M3 9c5-5 13-5 18 0M6 12.500c3.500-3.500 8.500-3.500 12 0M9 16c1.700-1.700 4.300-1.700 6 0M12 19.500h.01',''),bt=('M7 7l10 10-5 4V3l5 4L7 17',''),cel=('M5 19v-4M10 19v-8M15 19V8M20 19V4',''),face=('M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M9 9v1M15 9v1M9 15c2 2 4 2 6 0',''),
 share=('M12 15V3M8 6l4-4 4 4M6 10H5v11h14V10h-1',''),coracao=('M12 21S3 15 3 9a5 5 0 0 1 9-3 5 5 0 0 1 9 3c0 6-9 12-9 12z',''),lixo=('M4 7h16M10 7V4h4v3M6 7l1 14h10l1-14',''),pino=('M9 3h6l-1 7 4 4H6l4-4zM12 14v7',''),cadeado=('M6 11h12v10H6zM8 11V8a4 4 0 0 1 8 0v3',''),
 pasta=('M3 6h7l2 2h9v11H3z',''),sino=('M6 17V11a6 6 0 0 1 12 0v6l2 2H4zM10 21h4M3 3l18 18',''),x=('M6 6l12 12M18 6L6 18',''),adesivo=('M4 4h16v10l-6 6H4zM14 20v-6h6',''),baixa=('M12 4v11M8 11l4 4 4-4M5 20h14',''),responde=('M10 8L4 13l6 5M4 13h9c4 0 7 2 7 6',''),traduz=('M4 5h9M8 3v2M11 5c0 5-4 8-7 9M6 9c1 3 4 5 6 5M13 21l4-10 4 10M14.500 17.500h5',''),pontos=('M6 12h.01M12 12h.01M18 12h.01',''),
 engr=('M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM12 3v3M12 18v3M3 12h3M18 12h3M5.600 5.600l2 2M16.400 16.400l2 2M5.600 18.400l2-2M16.400 7.600l2-2',''),relogio=('M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3 2',''),lua=('M20 14A8 8 0 1 1 10 4a7 7 0 0 0 10 10z',''),
 lanterna=('M8 3h8v4l-2 3v11h-4V10L8 7zM12 13v2',''),camera=('M4 7h4l2-3h4l2 3h4v12H4z','<circle cx="12" cy="13" r="3.500"/>'),aviao=('M12 3v18M12 8l9 6M12 8l-9 6M12 18l4 3M12 18l-4 3',''),sol=('M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.500 1.500M17.500 17.500L19 19M5 19l1.500-1.500M17.500 6.500L19 5',''),
 som=('M4 9h4l5-4v14l-5-4H4zM16 9c1.500 2 1.500 4 0 6M19 7c3 3 3 7 0 10',''),musica=('M9 18V5l11-2v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM20 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0z',''),espelho=('M4 5h11v9H4zM9 10h11v9H9z',''),foco=('M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z','<circle cx="12" cy="12" r="3"/>'),antena=('M12 13v8M8 9a5 5 0 0 1 8 0M5 6a9 9 0 0 1 14 0',''))
g=lambda n,c='#fff',z=60,sw=2:S(G[n][0],sw,G[n][1],c,z)
MAPS='<svg viewBox="0 0 87 87" style="width:100%;height:100%;display:block"><rect width="87" height="87" rx="20" fill="#F2EFE6"/><path d="M0 60L87 30V44L0 74z" fill="#FFD25A"/><path d="M30 0h12L60 87H48z" fill="#fff"/><path d="M0 22h87v6H0z" fill="#B9E3A3"/><circle cx="56" cy="42" r="12" fill="#0A84FF" stroke="#fff" stroke-width="4"/><path d="M56 35l5 11-5-3-5 3z" fill="#fff"/></svg>'
CALC='<svg viewBox="0 0 87 87" style="width:100%;height:100%;display:block"><rect width="87" height="87" rx="20" fill="#1c1c1e"/><rect x="17" y="12" width="53" height="14" rx="4" fill="#636366"/>'+''.join(f'<circle cx="{24+j*19.500}" cy="{38+i*17}" r="6.800" fill="{"#ff9f0a" if j==2 else "#8e8e93"}"/>' for i in range(3) for j in range(3))+'</svg>'
JOGO='<svg viewBox="0 0 87 87" style="width:100%;height:100%;display:block"><rect width="87" height="87" rx="20" fill="#7a1fa2"/><circle cx="43.500" cy="43.500" r="27" fill="#ffc83d" stroke="#e08e00" stroke-width="5"/><text x="43.500" y="57" font-family="Inter" font-weight="800" font-size="38" fill="#b86a00" text-anchor="middle">$</text></svg>'
def ico(n,z,r=.225):
    s=dict(maps=MAPS,calculator=CALC,jogo=JOGO).get(n)
    return f'<div style="width:{z}px;height:{z}px;border-radius:{z*r}px;overflow:hidden">{s}</div>' if s else f'<img src="apps/{n}.png" style="width:{z}px;height:{z}px;border-radius:{z*r}px;display:block">'
AP=[('mail','Mail'),('calendar','Calendar'),('photos','Photos'),('camera','Camera'),('clock','Clock'),('weather','Weather'),('notes','Notes'),('maps','Maps'),('settings','Settings'),('appstore','App Store'),('calculator','Calculator'),('translate','Translate'),('books','Books'),('jogo','Lucky Coins')]
DK=[('phone','Phone'),('safari','Safari'),('messages','Messages'),('music','Music')]
def casa(ap=AP,dk=DK,z=180,gira=0,nomes=1,topo=300):
    h='';p=1170/4
    for i,(n,l) in enumerate(ap):
        x=p*(i%4)+(p-z)/2;y=topo+(i//4)*(z+(110 if nomes else 90));r=(1.8 if i%2 else -1.8)*gira
        h+=f'<div style="position:absolute;left:{x}px;top:{y}px;width:{z}px;transform:rotate({r}deg)">'+ico(n,z)+(f'<div style="position:absolute;left:-60px;right:-60px;top:{z+12}px;text-align:center;font:500 32px Inter;color:#fff">{l}</div>' if nomes else '')+('<div style="position:absolute;left:-22px;top:-22px;width:62px;height:62px;border-radius:31px;background:#d1d1d6;font:600 60px/50px Inter;text-align:center;color:#1c1c1e">−</div>' if gira else '')+'</div>'
    h+='<div data-l="Dock" style="position:absolute;left:36px;right:36px;bottom:56px;height:290px;border-radius:90px;background:rgba(255,255,255,.2)">'
    for i,(n,l) in enumerate(dk): h+=f'<div style="position:absolute;left:{(1098/4)*i+(1098/4-z)/2}px;top:{(290-z)/2}px;transform:rotate({(1.8 if i%2 else -1.8)*gira}deg)">{ico(n,z)}</div>'
    return h+'</div>'
tela=lambda h,bg=WP,**k:dict(title='',nonav=True,abre='show',bg=bg,cstyle='padding:0;height:2532px;position:relative',html=h,**k)
BORR=lambda h,b=26,l=.5:f'<div style="position:absolute;inset:0;filter:blur({b}px) brightness({l})">{h}</div>'
def menu(its,x=120,y=800,w=880,sep=None):
    h=f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;border-radius:60px;background:rgba(52,52,58,.97);overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6),inset 0 2px 1px rgba(255,255,255,.14)">'
    for i,(l,gl) in enumerate(its):
        c='#ff453a' if gl.startswith('!') else '#fff';gl=gl.lstrip('!')
        h+=f'<div data-l="{l}" style="display:flex;align-items:center;justify-content:space-between;padding:38px 50px;font:500 56px Inter;color:{c};border-bottom:{0 if i==len(its)-1 else 2}px solid rgba(255,255,255,.1)">{l}{g(gl,c)}</div>'
    return h+'</div>'
conv='<div style="position:absolute;left:0;right:0;top:150px;text-align:center;color:#fff"><div style="width:130px;height:130px;border-radius:65px;margin:auto;background:linear-gradient(160deg,#9aa3b5,#5b6478);font:600 60px/130px Inter">M</div><div style="font:500 40px Inter;margin-top:12px">Mary</div></div>'
nav=lambda t:f'<div style="position:absolute;left:44px;top:150px;width:120px;height:120px;border-radius:60px;background:rgba(120,120,128,.32);display:flex;align-items:center;justify-content:center">{S("M15 5l-7 7 7 7",2.4)}</div><div style="position:absolute;left:0;right:0;top:178px;text-align:center;font:600 52px Inter;color:#fff">{t}</div>'
linha=lambda t,s,d='':f'<div data-l="{t}" style="display:flex;align-items:center;gap:36px;padding:38px 44px;border-bottom:2px solid #38383a">{d}<div style="flex:1"><div style="font:500 52px Inter;color:#fff">{t}</div><div style="font:400 40px Inter;color:#8e8e93;margin-top:8px">{s}</div></div>{S("M9 5l7 7-7 7",2.4,"","#636366",44)}</div>'
