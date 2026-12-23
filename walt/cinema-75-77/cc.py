"""Central de Controle do iPhone (telas em HTML para o palco): página, edição, galeria e os menus que abrem ao segurar o dedo."""
_s=lambda d,w=2,f='none',vb='0 0 24 24':(lambda n=110,c='#fff':f'<svg width={n} height={n} viewBox="{vb}" fill="{f if f=="none" else c}" stroke="{c}" stroke-width={w} stroke-linecap=round stroke-linejoin=round style="flex:none">{d}</svg>')
IC=dict(
 airplane=_s('<path d="M12 2c.9 0 1.500 1.200 1.500 3v3.700l7.500 4.600v2l-7.500-2.300v4.600l2.300 1.700V21L12 20l-3.800 1v-1.700l2.300-1.700V13L3 15.300v-2l7.500-4.600V5c0-1.800.6-3 1.500-3z"/>',.3,'x'),
 wifi=_s('<path d="M2.500 9a14 14 0 0 1 19 0M5.700 12.500a9.300 9.300 0 0 1 12.600 0M8.900 16a4.600 4.600 0 0 1 6.200 0"/><circle cx=12 cy=19 r=.9 />',2.4),
 bt=_s('<path d="M7 7.500l10 9L12 21V3l5 4.500-10 9"/>',2),
 cell=_s('<path d="M4 19v-3M9.300 19v-7M14.600 19V8M20 19V4"/>',3.4),
 airdrop=_s('<path d="M8.500 17a5 5 0 1 1 7 0M6 19.500a8.600 8.600 0 1 1 12 0M12 13.500l-2.500 6.500h5z"/>',1.8),
 play=_s('<path d="M7 4.500v15l12-7.500z"/>',1,'x'),nxt=_s('<path d="M3 6v12l8.500-6zM12 6v12l8.500-6z"/>',1,'x'),prv=_s('<path d="M21 6v12l-8.500-6zM12 6v12L3.500 12z"/>',1,'x'),pause=_s('<path d="M7 5v14M17 5v14"/>',4),
 cast=_s('<path d="M8.300 15a5 5 0 1 1 7.400 0M5.500 17.500a8.800 8.800 0 1 1 13 0M12 13l-4 6h8z"/>',1.8),
 lock=_s('<rect x=8.500 y=11 width=7 height=5.500 rx=1.200 fill="currentColor"/><path d="M10 11V9.500a2 2 0 0 1 4 0V11M12 3a9 9 0 1 1-8.300 5.500M12 .8L9.500 3 12 5.300"/>',1.7),
 bell=_s('<path d="M12 3a6 6 0 0 0-6 6c0 5-2 6.500-2 6.500h16S18 14 18 9a6 6 0 0 0-6-6zM10 19a2 2 0 0 0 4 0"/>',1.9),
 belloff=_s('<path d="M12 3a6 6 0 0 0-6 6c0 5-2 6.500-2 6.500h16S18 14 18 9a6 6 0 0 0-6-6zM10 19a2 2 0 0 0 4 0M3.500 2.500l17 19"/>',1.9),
 sun=_s('<circle cx=12 cy=12 r=4 /><path d="M12 2.500v2.200M12 19.300v2.200M2.500 12h2.200M19.300 12h2.200M5.300 5.300l1.500 1.500M17.200 17.200l1.500 1.500M5.300 18.700l1.500-1.500M17.200 6.800l1.500-1.500"/>',2),
 vol=_s('<path d="M3 9.500v5h3.500L11 18.500v-13L6.500 9.500zM14.500 9a4.500 4.500 0 0 1 0 6M17.300 6.300a8.400 8.400 0 0 1 0 11.400"/>',1.9),
 moon=_s('<path d="M20 14.500A8.500 8.500 0 1 1 9.500 4a7 7 0 0 0 10.500 10.500z"/>',1,'x'),
 torch=_s('<path d="M8 2.500h8v3l-1.800 3.200V21.500H9.800V8.700L8 5.500zM12 11.500v2.500"/>',1.9),
 timer=_s('<circle cx=12 cy=12.500 r=8.800 /><path d="M12 3.700V7M12 12.500L7.500 8"/>',2),
 camera=_s('<path d="M8.300 6l1.500-2h4.400l1.500 2H20a1.500 1.500 0 0 1 1.500 1.500v10A1.500 1.500 0 0 1 20 19H4a1.500 1.500 0 0 1-1.500-1.500v-10A1.500 1.500 0 0 1 4 6z"/><circle cx=12 cy=12.300 r=3.600 />',1.8),
 calc=_s('<rect x=5 y=2.500 width=14 height=19 rx=2.500 /><path d="M8.500 7h7M8.700 12h.1M12 12h.1M15.300 12h.1M8.700 16.500h.1M12 16.500h.1M15.300 16.500h.1"/>',2),
 mirror=_s('<rect x=2.500 y=8 width=12.500 height=10 rx=2 /><path d="M8 5.200A1.700 1.700 0 0 1 9.700 3.500h10a1.800 1.800 0 0 1 1.800 1.800v7.400a1.700 1.700 0 0 1-1.700 1.700H18"/>',1.9),
 mag=_s('<circle cx=10.500 cy=10.500 r=7 /><path d="M15.700 15.700l5.300 5.300M7.700 10.500h5.600M10.500 7.700v5.600"/>',2),
 ear=_s('<path d="M6 9.500a6 6 0 0 1 12 0c0 3.500-3.200 4.300-3.800 7-.4 2.200-1.800 4-4 4s-3.700-1.600-3.700-3.500"/><path d="M9.300 11V9.500a2.700 2.700 0 0 1 5.400 0c0 1.900-2 2.200-2 4"/>',2),
 text=_s('<path d="M2.500 18l4-10 4 10M3.800 15h5.400M11.500 18l5-13.500L21.500 18M13.200 13.800h6.600"/>',1.9),
 batt=_s('<rect x=2 y=7 width=17.500 height=10 rx=2.600 /><path d="M22 10.500v3"/><rect x=4.300 y=9.300 width=6 height=5.400 rx=1 fill="#fff"/>',1.8),
 qr=_s('<path d="M3 8V4.500A1.500 1.500 0 0 1 4.500 3H8M16 3h3.500A1.500 1.500 0 0 1 21 4.500V8M21 16v3.500a1.500 1.500 0 0 1-1.500 1.500H16M8 21H4.500A1.500 1.500 0 0 1 3 19.500V16M7.500 7.500h3v3h-3zM13.500 7.500h3v3h-3zM7.500 13.500h3v3h-3zM13.500 13.500h3v3h-3z"/>',1.8),
 rec=_s('<circle cx=12 cy=12 r=9 /><circle cx=12 cy=12 r=5 fill="#fff"/>',1.9),
 remote=_s('<rect x=7.500 y=2 width=9 height=20 rx=2.600 /><circle cx=12 cy=7.300 r=2.300 /><path d="M10.500 13h.1M13.500 13h.1M10.500 16h.1M13.500 16h.1"/>',1.9),
 song=_s('<path d="M9 17.500V5l11-2v12.500"/><circle cx=6.300 cy=17.500 r=2.700 /><circle cx=17.300 cy=15.500 r=2.700 />',1.9),
 alarm=_s('<circle cx=12 cy=13 r=7.500 /><path d="M12 8.800V13l2.800 1.800M3 6.500L6.500 3.500M21 6.500l-3.500-3M6.500 19l-1.800 2M17.500 19l1.800 2"/>',1.9),
 rain=_s('<path d="M7 14.500a4.200 4.200 0 0 1 0-8.400 5.500 5.500 0 0 1 10.500 1.500 3.500 3.500 0 0 1-.5 6.900M8 17.500l-1 3M12.500 17.500l-1 3M17 17.500l-1 3"/>',1.8),
 selfie=_s('<circle cx=12 cy=12 r=9.300 /><circle cx=12 cy=10 r=3 /><path d="M6 18.500a7 7 0 0 1 12 0"/>',1.8),video=_s('<rect x=2 y=6.500 width=13.500 height=11 rx=2.500 /><path d="M15.500 11l6-3.200v8.400l-6-3.200"/>',1.8),
 mic=_s('<rect x=9 y=2.500 width=6 height=12 rx=3 /><path d="M5 11.500a7 7 0 0 0 14 0M12 18.500V22"/>',1.9),tv=_s('<rect x=2.500 y=4.500 width=19 height=12.500 rx=2 /><path d="M8 20.500h8"/>',1.8),
 heart=_s('<path d="M12 20S3.500 14.500 3.500 9A4.500 4.500 0 0 1 12 7a4.500 4.500 0 0 1 8.500 2c0 5.500-8.500 11-8.500 11z"/>',1,'x'),power=_s('<path d="M12 2.500v9M6.300 6.300a8 8 0 1 0 11.400 0"/>',2.2),plus=_s('<path d="M12 4v16M4 12h16"/>',2.2),
 dark=_s('<circle cx=12 cy=12 r=9 /><path d="M12 3a9 9 0 0 1 0 18z" fill="#fff"/>',1.8),night=_s('<circle cx=12 cy=12 r=4 /><path d="M12 2.500v2M2.500 12h2M19.500 12h2M5.300 5.300l1.400 1.400M17.300 6.700l1.400-1.400M4 17h16M7 20.500h10"/>',1.9))
VID='background:rgba(108,112,126,.42);box-shadow:inset 0 2px 2px rgba(255,255,255,.16)'
FU='<div style="position:absolute;inset:0;background:radial-gradient(90% 60% at 25% 20%,#5a7fae,transparent),radial-gradient(90% 60% at 85% 75%,#7a5a8e,transparent),linear-gradient(160deg,#2f4666,#151d33)"></div><div style="position:absolute;inset:0;background:rgba(8,12,22,.38)"></div>'
def tela(h,**k): return {'nonav':True,'abre':'show','cstyle':'padding:0;height:2532px;position:relative;background:#101727','html':FU+h,**k}
X=[82,347,612,877];Y=lambda r:410+265*r
def bt(l,ic,c,r,w=1,h=1,bg=None,cor='#fff',txt='',n=112,ed=0,sub='',fora=0):
    W,H=235*w+30*(w-1),235*h+30*(h-1);R=117 if h==1 else 78
    s=f'<div data-l="{l}" style="position:absolute;left:{X[c] if isinstance(c,int) else c}px;top:{Y(r)}px;width:{W}px;height:{H}px;border-radius:{R}px;{"background:"+bg if bg else VID};display:flex;align-items:center;justify-content:{"flex-start;padding-left:44px" if txt else "center"};gap:32px;color:{cor}">{IC[ic](n,cor) if ic else ""}{f"<div style=\'font:600 46px/1.15 Inter\'>{txt}<div style=\'font:400 38px Inter;opacity:.7\'>{sub}</div></div>" if txt else ""}</div>'
    if ed:
        x0=X[c];s+=f'<div {"data-l=Remove" if ed==2 else ""} style="position:absolute;left:{x0-14}px;top:{Y(r)-14}px;width:80px;height:80px;border-radius:40px;background:#d9dbe2;color:#111;font:700 70px/70px Inter;text-align:center">−</div><div style="position:absolute;left:{x0+W-62}px;top:{Y(r)+H-62}px;width:62px;height:62px;border:12px solid #fff;border-left:0;border-top:0;border-radius:0 0 60px 0"></div>'
    return s
def barra(l,ic,c,r,p,ed=0):
    return f'<div data-l="{l}" style="position:absolute;left:{X[c]}px;top:{Y(r)}px;width:235px;height:500px;border-radius:86px;{VID};overflow:hidden"><div style="position:absolute;left:0;right:0;bottom:0;height:{int(500*p)}px;background:#fff"></div><div style="position:absolute;left:0;right:0;bottom:44px;display:flex;justify-content:center">{IC[ic](100,"#5b6170" if p>.3 else "#fff")}</div></div>'+(f'<div style="position:absolute;left:{X[c]-14}px;top:{Y(r)-14}px;width:80px;height:80px;border-radius:40px;background:#d9dbe2;color:#111;font:700 70px/70px Inter;text-align:center">−</div>' if ed else '')
def mini(l,ic,x,y,bg,d=208,n=96): return f'<div data-l="{l}" style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;{"background:"+bg if bg else VID};display:flex;align-items:center;justify-content:center">{IC[ic](n)}</div>'
def pagina(air=0,wifi=1,bt_=1,cel=1,foco=0,mudo=0,trava=0,luz=0,bri=.62,vol=.45,toca=1,topo='',ed=0,extra=(),grande=0,app='',tira=()):
    A='#0a84ff';h=''
    if topo: h+=f'<div data-l="Recent" style="position:absolute;left:0;right:0;top:190px;text-align:center;font:600 46px Inter">{topo}</div>'
    if app: h+=f'<div data-l="App" style="position:absolute;left:300px;top:185px;width:570px;height:120px;border-radius:60px;{VID};display:flex;align-items:center;justify-content:center;gap:24px;font:600 50px Inter">{IC["mic"](60)}{app}</div>'
    h+=f'<div data-l="Add" style="position:absolute;left:60px;top:190px;width:110px;height:110px;border-radius:55px;display:flex;align-items:center;justify-content:center">{IC["plus"](72)}</div><div data-l="Power" style="position:absolute;right:60px;top:190px;width:110px;height:110px;border-radius:55px;display:flex;align-items:center;justify-content:center">{IC["power"](76)}</div>'
    x,y=X[0],Y(0);h+=f'<div data-l="Group" style="position:absolute;left:{x}px;top:{y}px;width:500px;height:500px;border-radius:110px;{VID}"></div>'
    h+=mini('Airplane Mode','airplane',x+30,y+30,'#ff9f0a' if air else None)+mini('AirDrop','airdrop',x+262,y+30,A)+mini('Wi-Fi','wifi',x+30,y+262,A if wifi else None)+mini('Cellular','cell',x+258,y+258,'#30d158' if cel else None,104,54)+mini('Bluetooth','bt',x+370,y+258,A if bt_ else None,104,58)+mini('Hotspot','cast',x+258,y+370,None,104,54)
    if ed: h+=f'<div style="position:absolute;left:{x-14}px;top:{y-14}px;width:80px;height:80px;border-radius:40px;background:#d9dbe2;color:#111;font:700 70px/70px Inter;text-align:center">−</div>'
    x=X[2];h+=f'<div data-l="Music" style="position:absolute;left:{x}px;top:{y}px;width:500px;height:500px;border-radius:110px;{VID};text-align:center"><div style="font:600 48px Inter;padding-top:150px">{"Morning Radio" if toca else "Not Playing"}</div><div style="font:400 40px Inter;opacity:.7;margin-top:10px">{"iPhone" if toca==1 else "Kitchen Speaker" if toca else "&nbsp;"}</div><div style="display:flex;justify-content:center;gap:60px;margin-top:70px">{IC["prv"](76)}{IC["pause" if toca else "play"](76)}{IC["nxt"](76)}</div></div><div data-l="Output" style="position:absolute;left:{x+392}px;top:{y+36}px;width:72px;height:72px;border-radius:36px;{VID};display:flex;align-items:center;justify-content:center">{IC["cast"](46)}</div>'
    q=[] if grande else [bt('Orientation Lock','lock',0,2,bg='#fff' if trava else None,cor='#ff3b30' if trava else '#fff',ed=ed),bt('Silent Mode','belloff' if mudo else 'bell',1,2,bg='#fff' if mudo else None,cor='#ff3b30' if mudo else '#fff',ed=ed),
      bt('Focus','moon',0,3,2,txt='Do Not Disturb' if foco else 'Focus',sub='On' if foco else '',bg='#fff' if foco else None,cor='#5e5ce6' if foco else '#fff',n=90,ed=ed)]
    q+=[barra('Brightness','sun',2,2,bri,ed),barra('Volume','vol',3,2,vol,ed)]
    if grande: q+=[bt('Flashlight','torch',0,2,2,2,n=190),bt('Magnifier','mag',0,4,2,1,txt='Magnifier'),bt('Timer','timer',2,4,2,1,txt='Timer')]
    else:
        q+=[bt('Flashlight','torch',0,4,bg='#fff' if luz else None,cor='#0a84ff' if luz else '#fff',ed=ed),bt('Timer','timer',1,4,ed=ed),bt('Calculator','calc',2,4,ed=2 if ed else 0),bt('Camera','camera',3,4,ed=ed),bt('Screen Mirroring','mirror',0,5,ed=ed)]
        q=[z for z in q if not any(f'data-l="{t}"' in z for t in tira)]
    for i,(l,ic) in enumerate(extra): q.append(bt(l,ic,(1+i)%4 if not grande else i%4,5+(1+i)//4,ed=ed))
    h+=''.join(q)+'<div data-l="Pages" style="position:absolute;right:8px;top:1010px;display:flex;flex-direction:column;gap:34px;opacity:.9">'+''.join(IC[i](42) for i in ('heart','song','wifi'))+'<i style="width:30px;height:30px;border-radius:15px;border:5px solid #fff;margin-left:5px"></i></div>'
    if ed: h+=f'<div data-l="Add a Control" style="position:absolute;left:285px;right:285px;top:2290px;height:130px;border-radius:65px;{VID};display:flex;align-items:center;justify-content:center;gap:26px;font:600 52px Inter">{IC["plus"](56)}Add a Control</div>'
    return tela(h)
def menu(tit,itens,ic=None,ck=None,sub=''):
    r=''.join(f'<div data-l="{l}" style="display:flex;align-items:center;gap:36px;padding:48px 60px;border-top:2px solid rgba(255,255,255,.14);font:500 60px Inter"><span style="width:60px;font-weight:700">{"✓" if ck is not None and i==ck else ""}</span><span style="flex:1">{l}</span>{IC[k](74) if k else ""}</div>' for i,(l,k) in enumerate(itens))
    if ck is None: r=r.replace('<span style="width:60px;font-weight:700"></span>','')
    return tela(f'<div style="position:absolute;inset:0;background:rgba(0,0,0,.25)"></div><div style="position:absolute;left:110px;right:110px;top:{max(480,1150-90*len(itens))}px;border-radius:90px;background:rgba(74,82,102,.93);box-shadow:0 40px 120px rgba(0,0,0,.45);overflow:hidden"><div style="display:flex;align-items:center;justify-content:center;gap:30px;padding:60px 40px;font:700 68px Inter">{IC[ic](84) if ic else ""}<div>{tit}{f"<div style=\'font:400 44px Inter;opacity:.7\'>{sub}</div>" if sub else ""}</div></div>{r}</div>')
def slider(ic,p,tit='',baixo=(),marcas=(),bot=''):
    m=''.join(f'<div style="position:absolute;left:0;right:0;top:{int(1000*(i+.5)/len(marcas))-34}px;text-align:center;font:600 54px Inter;color:{"#fff" if 1000*(1-p)>1000*(i+.5)/len(marcas) else "#4a5060"}">{x}</div>' for i,x in enumerate(marcas))
    b=''.join(f'<div data-l="{l}" style="text-align:center;width:300px"><div style="width:210px;height:210px;border-radius:50%;margin:0 auto 24px;{"background:#fff" if on else VID};display:flex;align-items:center;justify-content:center">{IC[k](104,"#111" if on else "#fff")}</div><div style="font:600 46px/1.2 Inter">{l}<br><span style="opacity:.7;font-weight:400">{"On" if on else "Off"}</span></div></div>' for l,k,on in baixo)
    return tela(f'<div style="position:absolute;inset:0;background:rgba(0,0,0,.3)"></div><div style="position:absolute;left:0;right:0;top:330px;text-align:center;font:700 74px Inter">{tit}</div><div data-l="Slider" style="position:absolute;left:375px;width:420px;top:600px;height:1000px;border-radius:130px;overflow:hidden;background:rgba(150,156,172,.45)"><div style="position:absolute;left:0;right:0;bottom:0;height:{int(1000*p)}px;background:#fff"></div>{m}{"" if marcas else "<div style=\'position:absolute;left:0;right:0;bottom:80px;display:flex;justify-content:center\'>"+IC[ic](150,"#5b6170" if p>.25 else "#fff")+"</div>"}</div>'
      +(f'<div data-l="{bot}" style="position:absolute;left:335px;width:500px;top:1760px;height:150px;border-radius:75px;background:rgba(150,156,172,.5);font:600 64px/150px Inter;text-align:center">{bot}</div>' if bot else '')+f'<div style="position:absolute;left:80px;right:80px;top:1800px;display:flex;justify-content:space-around">{b}</div>')
def galeria(itens,busca=''):
    g=''.join(f'<div data-l="{l}" style="width:310px;text-align:center"><div style="width:225px;height:225px;border-radius:113px;margin:0 auto 24px;background:rgba(120,126,142,.5);display:flex;align-items:center;justify-content:center">{IC[k](112)}</div><div style="font:500 44px/1.15 Inter;height:110px">{l}</div></div>' for l,k in itens)
    return {**tela(f'<div style="position:absolute;left:0;right:0;top:170px;bottom:0;border-radius:80px 80px 0 0;background:#1f2431"><div style="width:100px;height:12px;border-radius:6px;background:#697086;margin:26px auto 40px"></div><div data-l="Search" style="margin:0 60px;height:130px;border-radius:65px;background:#343a4a;display:flex;align-items:center;gap:26px;padding:0 46px;font:400 56px Inter;color:{"#fff" if busca else "#9aa1b3"}">{IC["mag"](58,"#9aa1b3")}{busca or "Search Controls"}</div><div style="font:700 60px Inter;margin:70px 70px 44px">{"Results" if busca else "Controls"}</div><div style="display:flex;flex-wrap:wrap;gap:56px 40px;padding:0 60px">{g}</div></div>')}
GAL=[('Magnifier','mag'),('Text Size','text'),('Scan Code','qr'),('Low Power Mode','batt'),('Recognize Music','song'),('Apple TV Remote','remote'),('Alarm','alarm'),('Screen Recording','rec'),('Hearing','ear'),('Background Sounds','rain')]
