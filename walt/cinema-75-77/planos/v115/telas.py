"""Telas de contato novo do 115, com os toques presos à fala. Lê tempos.json e eventos-v115.json, grava eventos.json."""
import json,re
nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
TP=json.load(open('tempos.json'));ev=json.load(open('/home/user/prod/walt/motor-iphone/eventos-v115.json'));T=ev['telas'];E=[]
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
def toca(t,l): poe(t-.5,'hl',l=l);poe(t,'tap',l=l,d=.6)
show(w(94,'You get on',-.35),'lic115')
hl(w(94,'contractor license',0),'my state contractor license lookup');hl(w(94,'And you look for',.3),'State license board')
show(w(98,None,-.35),'roof115')
hl(w(98,'roof man',0),'Name')
E.sort(key=lambda e:e['t']);ev['eventos']=E;json.dump(ev,open('eventos.json','w'),ensure_ascii=False);print(len(E),'eventos de tela')
