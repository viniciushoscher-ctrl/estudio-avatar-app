"""Telas do my Social Security do 106 (versão simples, sem logotipo), com os toques presos à fala. Lê tempos.json e eventos-v106.json, grava eventos.json."""
import json,re
nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
TP=json.load(open('tempos.json'));ev=json.load(open('/home/user/prod/walt/motor-iphone/eventos-v106.json'));T=ev['telas'];E=[]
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
T['in106']['groups'][1]['rows']=[{'l':'Mailing Address','v':'Your street'},{'l':'Phone Number'},{'l':'Email Address'}]
show(w(39,None,-.3),'ssa106')
hl(w(39,"And there's a",.3),'Create an Account');toca(w(39,'Create an Account',.8),'Create an Account')
show(w(40,None,-.35),'ssa106');hl(w(40,'Login dot gov'),'Login.gov');hl(w(40,'Or I D'),'ID.me')
show(w(42,None,-.3),'in106');hl(w(42,"The first one's",.1),'Direct Deposit');hl(w(42,"It won't show",0),'Direct Deposit')
show(w(43,None,-.3),'in106');hl(w(43,None,.4),'Mailing Address');hl(w(43,'And then you look',.1),'Phone Number');hl(w(43,'and the email'),'Email Address')
E.sort(key=lambda e:e['t']);ev['eventos']=E;json.dump(ev,open('eventos.json','w'),ensure_ascii=False);print(len(E),'eventos de tela')
