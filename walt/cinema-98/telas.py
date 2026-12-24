"""Telas do 98 (Ajustes > Apps > Phone e o contato do banco), cada toque preso à palavra. Rodar em /home/user/c98 -> eventos.json"""
import json,re
nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
TP=json.load(open('tempos.json'));ev=json.load(open('/home/user/prod/walt/motor-iphone/eventos-v98.json'));T=ev['telas'];E=[]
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
def tap(t,l): poe(t,'tap',l=l,d=.6)
c=json.loads(json.dumps(T['contact98']));c.pop('de',None);c['groups'][0]['rows'][0]['v']='MY BANK';T['contacta']=c
T['contact98']['groups']=[{'h':'Name','rows':[{'l':'MY BANK, I CALL THEM'}]},{'h':'Phone','rows':[{'l':'(555) 010-0142'}],'f':'Copy the number from the back of your own card.'}]
for g in T['phone98']['groups']:
    for r in g['rows']:
        if 'ck' in r: r['ck']=int(r['l']=='Never')
show(0,'contacta');show(w(20,None,-2),'contacta');hl(w(20,'and you saved',.5),'Name')
show(w(21,None,-2.2),'contact98');hl(w(21,None,.5),'MY BANK, I CALL THEM')
show(w(54,None,-2.5),'settings');poe(w(54,'scroll down'),'scroll',l='Apps',d=1.5)
hl(w(54,'and tap Apps',.15),'Apps');tap(w(54,'and tap Apps',.75),'Apps');poe(w(54,'and tap Apps',1.0),'hl',l=None);poe(w(54,'and tap Apps',1.05),'push',s='apps',d=.4)
t=w(54,'Then find');poe(t,'scroll',l='Phone',d=.8);hl(t+.45,'Phone');tap(t+1.0,'Phone');poe(t+1.25,'hl',l=None);poe(t+1.3,'push',s='phone98',d=.4)
hl(w(54,"You'll see",.4),'Never');hl(w(54,'Never'),'Never');hl(w(54,'Ask Reason'),'Ask Reason for Calling');hl(w(54,'Silence'),'Silence')
t=w(55,'Ask Reason');hl(w(55,None,.1),'Ask Reason for Calling');tap(t+.2,'Ask Reason for Calling');poe(t+.35,'ck',k='phone98|Ask Reason for Calling',off=['phone98|Never'])
show(w(58,None,-2.5),'phone98');poe(w(58,None,.2),'scroll',l='Spam',d=1.0);hl(w(58,'look for Spam',.3),'Spam')
hl(w(58,'it goes to'),'Spam')
json.dump(dict(ev,eventos=sorted(E,key=lambda e:e['t'])),open('eventos.json','w'));print('telas 98 ok',len(E))
