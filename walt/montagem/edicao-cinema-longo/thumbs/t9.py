import sys,os
src=open('t3.py').read().split("D={}")[0].replace("import sys\n","",1);sys.argv=['x'];exec(src)
TG=lambda on:f'<span style="flex:none;width:150px;height:88px;border-radius:44px;background:{"#34c759" if on else "#d5d5da"};position:relative"><i style="position:absolute;top:6px;{"right" if on else "left"}:6px;width:76px;height:76px;border-radius:50%;background:#fff;box-shadow:0 3px 8px #0005"></i></span>'
D={}
EX={'94':'<div style="position:absolute;left:692px;top:500px;transform:rotate(-16deg);font:900 54px Inter;letter-spacing:-1px;color:#e5141b;border:8px solid #e5141b;border-radius:12px;padding:0 12px;line-height:72px;opacity:.92">PRIVATE</div>','91':'<div style="position:absolute;left:672px;top:300px;width:142px;text-align:center;transform:rotate(-4deg);font:900 34px/44px Inter;letter-spacing:-1px;color:#111">TICKET<br><span style="font-size:60px;line-height:64px;color:#e5141b">No.1</span></div>'}
D['94']=('envelope',1.12,390,-10,0,'#a9d6f2',
 P(-20,222,680,1000,card(hd('Gmail',62)+grp(rw('Smart features',TG(0),112,54),rw('Other products',TG(1),138,54)),80))+T(30,26,190,'still <b class=x>ON!</b>')+O(ring(326,592,316,76,0,13)),0)
D['91']=('ticket',.95,482,-10,0,'#e4e6ee',
 P(-20,222,680,1000,card(hd('Share My Location',56)+grp(rw('One Hour','',92,54),rw('End of Day','',92,54),rw(rs('Indefinitely'),'',120,76)),80))+T(30,12,184,'<b class=x>illegal!</b>')+O(ring(262,640,268,56,0,13)),0)
for k in [a for a in D if os.path.exists(f'cut_{D[a][0]}.png')]:
    n,s,dx,dy,fl,bg,h,fr=D[k];im=Image.open(f'cut_{n}.png');im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);im.save(f'w_{k}.png')
    w=f'<img src="w_{k}.png" style="position:absolute;left:{dx}px;top:{dy}px;filter:drop-shadow(0 0 14px #0003)">'
    open(f'{k}.html','w').write(f'<html><head><style>{CT}body{{background:{bg}}}</style></head><body>{h+w if fr else w+h}{EX.get(k,'')}</body></html>')
    shots([dict(w=1280,h=720,html=os.path.abspath(f'{k}.html'),out=f'{k}.png')])
