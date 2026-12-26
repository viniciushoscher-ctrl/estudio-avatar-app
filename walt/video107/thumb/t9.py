import sys,os
src=open('t3.py').read().split("D={}")[0].replace("import sys\n","",1);A9=sys.argv[1:];sys.argv=['x'];exec(src)
TG=lambda on:f'<span style="flex:none;width:150px;height:88px;border-radius:44px;background:{"#34c759" if on else "#d5d5da"};position:relative"><i style="position:absolute;top:6px;{"right" if on else "left"}:6px;width:76px;height:76px;border-radius:50%;background:#fff;box-shadow:0 3px 8px #0005"></i></span>'
D={}
EX={'94':'<div style="position:absolute;left:692px;top:500px;transform:rotate(-16deg);font:900 54px Inter;letter-spacing:-1px;color:#e5141b;border:8px solid #e5141b;border-radius:12px;padding:0 12px;line-height:72px;opacity:.92">PRIVATE</div>','91':'<div style="position:absolute;left:672px;top:300px;width:142px;text-align:center;transform:rotate(-4deg);font:900 34px/44px Inter;letter-spacing:-1px;color:#111">TICKET<br><span style="font-size:60px;line-height:64px;color:#e5141b">No.1</span></div>'}
D['94']=('envelope',1.12,390,-10,0,'#a9d6f2',
 P(-20,222,680,1000,card(hd('Gmail',62)+grp(rw('Smart features',TG(0),112,54),rw('Other products',TG(1),138,54)),80))+T(30,26,190,'still <b class=x>ON!</b>')+O(ring(326,592,316,76,0,13)),0)
D['91']=('ticket',.95,482,-10,0,'#e4e6ee',
 P(-20,222,680,1000,card(hd('Share My Location',56)+grp(rw('One Hour','',92,54),rw('End of Day','',92,54),rw(rs('Indefinitely'),'',120,76)),80))+T(30,12,184,'<b class=x>illegal!</b>')+O(ring(262,640,268,56,0,13)),0)
D['102']=('mailbox2',1.0,420,-6,0,'#fdf3d7',
 P(-20,196,650,1000,card(hd('Mail today',62)+'<div style="background:linear-gradient(#cfcfca,#bdbdb7);border-radius:14px;height:270px;padding:22px 40px;position:relative;font:700 32px Courier New,monospace;color:#222;box-shadow:inset 0 0 40px #0003">Card services<div style="position:absolute;right:22px;top:20px;width:66px;height:78px;border:4px dashed #666"></div><div style="position:absolute;left:150px;top:118px;font:700 40px/1.12 Courier New,monospace;letter-spacing:-1px">14 Maple St<br>Your Town</div><div style="position:absolute;left:150px;bottom:16px;width:330px;height:26px;background:repeating-linear-gradient(90deg,#222 0 5px,transparent 5px 11px)"></div></div>',84))+T(30,24,128,'<b class=x>THEY SEE IT!</b>')+O(ring(318,512,286,166,0,13)),0)
D['103']=('longe',.96,480,34,0,'#ffffff',
 P(-20,206,650,1000,card('<div style="text-align:center;font:600 38px Inter;color:#777;margin-bottom:22px">Unknown Number</div><div style="background:#e2e2e7;border-radius:52px;padding:30px 38px;font:800 68px/1.12 Inter;letter-spacing:-4px;white-space:nowrap">Your iPhone<br>was <span style="color:#0a6cff;text-decoration:underline">found</span></div>',100))+T(30,26,142,'don&rsquo;t <b class=x>answer!</b>')+O(ring(300,500,290,126,0,13)),0)
D['107']=('glasses',.92,505,34,0,'#ffe9c9',
 P(-20,206,690,1000,card('<div style="text-align:center;font:900 168px/1 Liberation Serif,serif;letter-spacing:4px;border-bottom:8px double #111;margin:-14px 0 0">DEED</div><div style="position:relative;height:220px"><span style="position:absolute;left:0;top:14px;white-space:nowrap;font:400 81px/2 Homemade Apple;letter-spacing:-5px;word-spacing:-6px;color:#1b2f8a;-webkit-text-stroke:3px #1b2f8a">Margaret Hill</span></div>',100))+T(30,26,150,'<b class=x>who</b> signed?')+O(ring(324,574,312,100,-2,13)),0)
for k in [a for a in D if (not A9 or a in A9) and os.path.exists(f'cut_{D[a][0]}.png')]:
    n,s,dx,dy,fl,bg,h,fr=D[k];im=Image.open(f'cut_{n}.png');im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);im.save(f'w_{k}.png')
    w=f'<img src="w_{k}.png" style="position:absolute;left:{dx}px;top:{dy}px;filter:drop-shadow(0 0 14px #0003)">'
    open(f'{k}.html','w').write(f'<html><head><style>{CT}body{{background:{bg}}}</style></head><body>{h+w if fr else w+h}{EX.get(k,'')}</body></html>')
    shots([dict(w=1280,h=720,html=os.path.abspath(f'{k}.html'),out=f'{k}.png')])
