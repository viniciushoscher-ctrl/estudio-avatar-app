"""Telas dos Ajustes e do WhatsApp do 97, com os toques presos à fala. Lê tempos.json e eventos-v97.json, grava eventos.json."""
import json,re
nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
TP=json.load(open('tempos.json'));ev=json.load(open('/home/user/prod/walt/motor-iphone/eventos-v97.json'));T=ev['telas'];E=[]
def w(n,fr=None,off=0.):
    d=TP[f'{n:03d}']
    if fr is None: return d['ini']+off
    A=[nz(p) for p,_ in d['pal']];B=[nz(x) for x in fr.split()]
    for i in range(len(A)-len(B)+1):
        if A[i:i+len(B)]==B: return d['pal'][i][1]+off
    raise SystemExit(f'telas: {n} «{fr}»')
def poe(t,op,**k): E.append(dict(t=round(t,2),op=op,**k))
def show(t,s): poe(t-.02,'hl',l=None);poe(t,'show',s=s,top=1)
def hl(t,l): poe(t,'hl',l=l)
def toca(t,l,s=None):
    poe(t-.5,'hl',l=l);poe(t,'tap',l=l,d=.6);poe(t+.3,'hl',l=None)
    if s: poe(t+.35,'push',s=s,d=.4)
row=lambda l,v=None,**k:{'l':l,**({'v':v} if v else {}),**k}
DV=[row('Google Chrome (Windows)','Active'),row('My laptop','Today')]
def link(rows): return {'title':'Linked devices','groups':[{'rows':[row('Link a device',blue=1)]},{'h':'Device status','rows':rows,'f':'Tap a device to log out.'}]}
T['link97']=link(DV);T['link97b']=link(DV[1:])
T['wset']={'title':'Settings','groups':[{'rows':[row('Account'),row('Privacy'),row('Chats')]},{'rows':[row('Notifications'),row('Linked devices'),row('Storage and data')]},{'rows':[row('Help')]}]}
T['chrome97']={'title':'Google Chrome (Windows)','groups':[{'rows':[row('Status','Active'),row('Last active','Just now')]},{'rows':[row('Log Out',red=1)]}]}
T['swup']={'title':'Software Update','groups':[{'rows':[row('Automatic Updates','On')]},{'h':'Your iPhone','rows':[row('iOS is up to date')]}]}
show(w(90,None,-.4),'link97');hl(w(90,None,.6),'Google Chrome (Windows)')
show(w(91,'Open it',-.3),'wset');hl(w(91,'or to You',.2),None);toca(w(91,'Linked',.35),'Linked devices','link97');a=w(91,'If you see one');hl(a,'Google Chrome (Windows)');toca(w(91,'tap it and',.2),'Google Chrome (Windows)','chrome97');toca(w(91,'log it out',.35),'Log Out');show(w(91,'log it out',.95),'link97b')
a=w(93,'log out every');show(a-.3,'link97');toca(a+.8,'Google Chrome (Windows)','chrome97');toca(a+2.3,'Log Out');show(a+2.9,'link97b')
a=w(103,'Settings General');show(a-.4,'settings');poe(a-.35,'scroll',l='General',d=.4);toca(a+.7,'General','general');toca(max(a+1.9,w(103,'Software Update',.2)),'Software Update','swup')
a=w(109,'Settings General');show(a-.4,'settings');poe(a-.35,'scroll',l='General',d=.4);toca(a+.7,'General','general');b=max(a+1.6,w(109,'and then VPN',-.1));poe(b,'scroll',l='VPN & Device Management',d=.7);toca(b+1.35,'VPN & Device Management','vazio97')
T['vazio97']=json.loads(json.dumps(T['dev97']));T['vazio97']['groups']=T['vazio97']['groups'][:1]
a=w(109,"If there's a");show(a-.3,'dev97');hl(a+.3,'Parking Helper');toca(w(109,'tap it',.1),'Parking Helper','prof97')
show(w(110,None,-.3),'prof97');toca(w(110,'Remove Profile',.3),'Remove Profile')
E.sort(key=lambda e:e['t']);ev['eventos']=E;json.dump(ev,open('eventos.json','w'),ensure_ascii=False);print(len(E),'eventos de tela')
