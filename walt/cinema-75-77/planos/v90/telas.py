"""Ajustes do 90 nas telas do painel: telas que faltavam e chaves que mudam junto com a fala. Lê tempos.json e eventos-v90.json, grava eventos.json."""
import json,re
nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
TP=json.load(open('tempos.json'));ev=json.load(open('/home/user/prod/walt/motor-iphone/eventos-v90.json'));T=ev['telas'];E=ev['eventos']
def w(n,fr=None,off=0.):
    d=TP[f'{n:03d}']
    if fr is None: return d['ini']+off
    A=[nz(p) for p,_ in d['pal']];B=[nz(x) for x in fr.split()]
    for i in range(len(A)-len(B)+1):
        if A[i:i+len(B)]==B: return d['pal'][i][1]+off
    raise SystemExit(f'telas: {n} «{fr}»')
def tira(a,b,ops=None):
    global E;E=[e for e in E if not(a<=e['t']<b and (ops is None or e['op'] in ops))]
def poe(t,op,**k): E.append(dict(t=round(t,2),op=op,**k))
def show(t,s): poe(t,'show',s=s,top=1)
def toca(t,l): poe(t-.5,'hl',l=l);poe(t,'tap',l=l,d=.6)
def liga(t,s,l,v): poe(t-.6,'hl',l=l);poe(t,'tap',l=l,tg=1,d=.6);poe(t+.15,'tog',k=f'{s}|{l}',v=v,d=.45)
row=lambda l,v=None,**k:{'l':l,**({'v':v} if v else {}),**k}
# 21: quem deixa ligado
poe(w(21,None,-.2),'tog',k='sndrec|Sound Recognition',v=1,d=.1)
# 41: Preserve Settings, com a chave Live Photo
a=w(41,'Settings Camera');tira(a-.2,w(41,"That's ear"));poe(a-.1,'hl',l=None)
T['camset']={'title':'Camera','groups':[{'rows':[row('Record Video','4K at 30 fps'),row('Record Sound','Stereo'),row('Preserve Settings')]},{'rows':[row('Grid',tog=1),row('Level',tog=0)]}]}
T['camkeep']={'title':'Preserve Settings','groups':[{'rows':[row('Camera Mode',tog=0),row('Creative Controls',tog=0),row('Live Photo',tog=0)]}]}
show(a,'camset');b=w(41,'Preserve');toca(b+.5,'Preserve Settings');poe(b+.85,'hl',l=None);poe(b+.9,'push',s='camkeep',d=.4);liga(w(41,'Live Photo')+.3,'camkeep','Live Photo',1)
# 40: Live > Off na hora da fala
E=[e for e in E if not(w(40)<=e['t']<w(42) and (e.get('l')=='Off' or str(e.get('k','')).startswith('camlive')))]
b=w(40,'choose Off',.35);poe(b-.6,'hl',l='Off');poe(b,'tap',l='Off',d=.6);poe(b+.12,'ck',k='camlive|Off',off=['camlive|Auto','camlive|On'])
# 42: editar a foto que já existe
ICV='<circle cx=12 cy=12 r=3.2 /><circle cx=12 cy=12 r=6.6 /><circle cx=12 cy=12 r=10.2 stroke-dasharray=".6 2.07"/>'
def bt(l,x,y,ic,cor='#fff',nome=None):
    return f'<div data-l="{l}" style="position:absolute;left:{x}px;top:{y}px;width:230px;text-align:center;color:{cor}"><div style="width:140px;height:140px;border-radius:50%;background:rgba(120,120,128,.32);margin:0 auto 16px;display:flex;align-items:center;justify-content:center"><svg width=80 height=80 viewBox="0 0 24 24" fill=none stroke="{cor}" stroke-width=1.8 stroke-linecap=round>{ic}</svg></div><div style="font:600 42px Inter">{nome or l}</div></div>'
def foto(topo,baixo): return {'nonav':True,'abre':'show','cstyle':'padding:0;height:2532px;position:relative;background:#000','html':topo+'<img src="file:///home/user/c90/img/casal_foto.png" style="position:absolute;left:0;top:430px;width:100%;height:1430px;object-fit:cover">'+baixo}
SLI='<path d="M3 7h10M19 7h2M3 17h2M11 17h10"/><circle cx=16 cy=7 r=2.6 /><circle cx=8 cy=17 r=2.6 />'
FAL='<path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/>'
T['fotover']=foto('<div style="position:absolute;left:0;right:0;top:215px;text-align:center;font:600 52px Inter;color:#fff">Sunday<div style="font:500 40px Inter;opacity:.7;margin-top:8px">1:12 PM</div></div>',bt('Share',90,2010,'<path d="M12 15V3M8 6.500L12 3l4 3.500M6 11H5v10h14V11h-1"/>')+bt('Edit',470,2010,SLI)+bt('Delete',850,2010,'<path d="M4 6h16M9 6V4h6v2M6 6l1 15h10l1-15"/>'))
def edi(mudo,am): return foto('<div style="position:absolute;left:70px;top:235px;font:500 54px Inter;color:#fff">Cancel</div><div style="position:absolute;right:70px;top:235px;font:700 54px Inter;color:#ffd60a">Done</div>',bt('Adjust',90,2010,SLI)+bt('Live',470,2010,ICV,'#ffd60a' if am else '#fff')+(bt('Sound',850,2010,FAL+('<path d="M16 9.500l5 5M21 9.500l-5 5"/>' if mudo else '<path d="M15.500 9.500a4 4 0 0 1 0 5M18 7a8 8 0 0 1 0 10"/>'),'#fff' if mudo else '#ffd60a',nome='Muted' if mudo else 'Sound') if am else bt('Crop',850,2010,'<path d="M7 2v15h15M2 7h15v15"/>')))
T['fotoed'],T['fotolive'],T['fotomudo']=edi(0,0),edi(0,1),edi(1,1)
a=w(42,'Open the picture');tira(a-.3,w(43));show(a-.2,'fotover');b=w(42,'Edit');toca(b+.3,'Edit');poe(b+.6,'hl',l=None);show(b+.65,'fotoed');b=w(42,'Live');toca(b+.3,'Live');show(b+.6,'fotolive');b=w(42,'mute');poe(b-.5,'hl',l='Sound');poe(b+.2,'tap',l='Sound',d=.6);poe(b+.45,'hl',l=None);show(b+.5,'fotomudo')
# 47-48: gravação de tela, com o microfone
def rec(on):
    c='#ff3b30' if on else 'rgba(120,120,128,.5)'
    return {'nonav':True,'abre':'show','cstyle':'padding:0;height:2532px;position:relative;background:#000','html':'<div style="position:absolute;inset:0;background:linear-gradient(160deg,#1c2740,#090d17)"></div>'
     '<div style="position:absolute;left:135px;right:135px;top:520px;height:1010px;border-radius:90px;background:rgba(80,80,88,.6);text-align:center"><div style="font:700 74px Inter;padding:70px 0 40px">Screen Recording</div><div style="font:500 56px Inter;border-top:2px solid rgba(255,255,255,.16);padding:44px 0">✓ Photos</div><div data-l="Start Recording" style="font:600 62px Inter;border-top:2px solid rgba(255,255,255,.16);padding:58px 0">Start Recording</div><div style="margin:40px auto 0;width:170px;height:170px;border-radius:50%;border:12px solid #fff;display:flex;align-items:center;justify-content:center"><i style="width:110px;height:110px;border-radius:50%;background:#fff"></i></div></div>'
     f'<div data-l="Microphone" style="position:absolute;left:380px;right:380px;top:1650px;height:460px;text-align:center"><div style="width:230px;height:230px;border-radius:50%;background:{c};margin:26px auto 24px;display:flex;align-items:center;justify-content:center"><svg width=120 height=120 viewBox="0 0 24 24" fill=none stroke="#fff" stroke-width=2 stroke-linecap=round><rect x=9 y=2.500 width=6 height=12 rx=3 fill="#fff"/><path d="M5 11.500a7 7 0 0 0 14 0M12 18.500V22"/>{"" if on else "<path d=\'M3.500 3l17 18\' stroke-width=2.4 />"}</svg></div><div style="font:600 54px Inter">Microphone<br>{"On" if on else "Off"}</div></div>'}
T['recoff'],T['recon']=rec(0),rec(1)
show(w(47,"there's a microphone",-.1),'recoff');poe(w(47,"there's a microphone",.8),'hl',l='Microphone')
# 50-51: App Privacy Report
a=w(50,'all the way');tira(a-.1,w(52));poe(a,'scroll',l='App Privacy Report',d=1.2) if any(r.get('l')=='App Privacy Report' for g in T['privacy']['groups'] for r in g['rows']) else print('sem linha App Privacy Report')
toca(a+1.6,'App Privacy Report');poe(a+1.95,'hl',l=None)
T['apr0']={'title':'App Privacy Report','groups':[{'rows':[row('Turn On App Privacy Report',blue=1)],'f':'See how often apps use the permissions you’ve given them, such as Location, Camera, or Microphone.'}]}
hoje=lambda l,v:row(l,v)
T['apr']={'title':'App Privacy Report','groups':[{'h':'Data & Sensor Access','rows':[row('Flash Light Plus','3:04 AM'),row('Camera','Yesterday'),row('Weather','8:12 AM'),row('Phone','Yesterday')]},{'h':'Flash Light Plus','rows':[row('Microphone','3:04 AM'),row('Location','3:04 AM')]}]}
poe(a+2.0,'push',s='apr0',d=.4);toca(max(a+3.2,w(50,'Turn it on')+.3),'Turn On App Privacy Report');poe(w(51,None,-.3),'hl',l=None);show(w(51,None,-.2),'apr');poe(w(51,'and when',-.6),'hl',l='Flash Light Plus');poe(w(52,None,-.2),'hl',l=None)
# 65: pasta Call Recordings
a=w(65);tira(a,w(66),('push','show','tap','hl','scroll'));T['notasrec']={'app':'Notes','title':'Call Recordings','groups':[{'h':'Today','rows':[row('Call with Paul','9:12 AM')]},{'h':'Previous 30 Days','rows':[row('Call with Dr. Bennett','Nov 18'),row('Call with (614) 555-0192','Nov 9')]}]}
T['notaspastas']={'app':'Notes','title':'Folders','groups':[{'h':'iCloud','rows':[row('All iCloud','31'),row('Notes','28'),row('Call Recordings','3')]}]}
show(a+.1,'notaspastas');b=w(65,'Call Recordings');toca(b+.3,'Call Recordings');poe(b+.65,'hl',l=None);poe(b+.7,'push',s='notasrec',d=.4)
# 67-70: gravação já desligada
T['phoneapp2']=json.loads(json.dumps(T['phoneapp']));T['phoneapp2']['groups'][0]['rows'][0]['v']='Off'
for e in E:
    if w(67,None,-.3)<=e['t']<w(70) and e.get('s')=='phoneapp': e['s']='phoneapp2'
# 72: Voice Memos fora do iCloud
liga(w(72,'turn off Voice')+.4,'icvoice','Voice Memos',0);poe(w(73),'hl',l=None)
# 75: histórico da Siri
T['sirihist']={'title':'Siri & Dictation History','groups':[{'rows':[row('Delete Siri & Dictation History',red=1)],'f':'This will delete Siri and Dictation interactions currently associated with this iPhone from Apple servers.'}]}
T['siri2']=json.loads(json.dumps(T['siri']));T['siri2'].pop('de',None);T['siri2']['groups'][0]['rows'][0]={'l':'Requests','v':'Off'};T['siri2']['groups'].insert(1,{'rows':[row('Siri & Dictation History')]})
for e in E:
    if w(75,None,-.3)<=e['t']<w(76) and e.get('s')=='siri': e['s']='siri2'
b=max(w(75,'Siri and Dictation')+.6,w(75,None,3.6));toca(b,'Siri & Dictation History');poe(b+.35,'hl',l=None);poe(b+.4,'push',s='sirihist',d=.4);poe(max(b+1,w(75,'red line',-.1)),'hl',l='Delete Siri & Dictation History');poe(w(76,None,-.05),'hl',l=None)
# 82: o quebra-cabeça também
a=w(82,'A puzzle');liga(a+.9,'mic','Daily Puzzles',0)
# 87: tudo em Ask
T['safmicok']=json.loads(json.dumps(T['safmic']))
for g in T['safmicok']['groups']:
    for r in g['rows']: r['v']='Ask'
for e in E:
    if w(87,None,-.3)<=e['t']<w(88) and e.get('s')=='safmic': e['s']='safmicok'
# 116: While Using the App
a=w(116,'While Using');toca(a+.5,'While Using the App');poe(a+.65,'ck',k='loc-weather|While Using the App',off=['loc-weather|Always']);poe(w(117,None,-.1),'hl',l=None)
import sys;sys.path.insert(0,'/home/user/cine');import cc
T['cc']=cc.pagina(topo='Camera · Phone, recently')
for g in T['settings']['groups']:    # iOS 27: Appearance fica logo acima de Camera
    r=[x.get('l') for x in g['rows']]
    if 'Camera' in r and 'Appearance' not in r: g['rows'].insert(r.index('Camera'),{'l':'Appearance','ic':'aparencia'})
# toda chave muda enquanto a tela está sendo vista: se cair fora da cena, puxa para dentro dela
L=[s for s in json.load(open('shots.json')) if s.get('palco')]
for e in E:
    if e['op'] not in('tog','ck') or any(s['ini']+.2<=e['t']<=s['fim']-.7 for s in L): continue
    n=max((k for k in TP if TP[k]['ini']-.4<=e['t']),key=lambda k:TP[k]['ini']);C=[s for s in L if s['nome']==n]
    if not C: continue
    s=min(C,key=lambda s:min(abs(s['ini']-e['t']),abs(s['fim']-e['t'])));novo=round(min(max(e['t'],s['ini']+.7),max(s['ini']+.4,s['fim']-.9)),2);d=novo-e['t']
    print('puxei',n,e['k'],round(d,2))
    for o in E:
        if o is not e and e['t']-2.0<=o['t']<=e['t'] and o['op'] in('tap','hl') and o.get('l'): o['t']=round(max(s['ini']+.05,o['t']+d),2)
    e['t']=novo
ev['eventos']=sorted(E,key=lambda e:e['t']);json.dump(ev,open('eventos.json','w'));print('telas 90 ok',len(E))
