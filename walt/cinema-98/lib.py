"""Ajuda para escrever o plano de um vídeo inteiro. Plano: [(linha_ou_clipe, 'frase âncora' ou None, cena, desloc)]"""
import json,re,cv2,numpy as np,os
nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
def tx(html,at=.15,pos='be',tam=1.0,**k): return dict(html=html,at=at,pos=pos,tam=tam,**k)
def I(src,mov='in',*txt,**k): return dict(tipo='img',src=src,mov=mov,txt=[tx(t) if isinstance(t,str) else t for t in txt],**k)
def F(tela,bg,cam,*txt,**k): return dict(tipo='fone',tela=tela if isinstance(tela,dict) else dict(tela=tela),bg=bg,cam=cam,txt=[tx(t,pos="dir") if isinstance(t,str) else {**t,"pos":"dir"} for t in txt],**k)
def S(bg,*txt,cam='segue',**k): return dict(tipo='fone',tela=dict(tela='palco'),palco=1,bg=bg,cam=cam,txt=[tx(t,pos='dir',tam=.8) if isinstance(t,str) else t for t in txt],**k)
def WL(z=1.0,*txt): return dict(tipo='walt',z=z,txt=[tx(t) if isinstance(t,str) else t for t in txt])
def G(bg,*est,**k):
    """est: (tempo ou 'frase', opções do graf.html)"""
    return dict(tipo='graf',bg=bg,est=list(est),txt=[],**k)
def ficha(txt,num='',bg='cafe',at=0,tit='SAY THIS',**k): return G(bg,(at,dict(k='ficha',txt=txt,num=num,tit=tit)),som='ficha',**k)
class Plano:
    def __init__(s,T): s.T=T;s.P=[]
    def t(s,k,fr=None,off=0.):
        d=s.T[k]
        if fr is None: return d['ini']+off
        A=[nz(p) for p,_ in d['pal']];B=[nz(x) for x in fr.split() if nz(x)];n=0
        for i in range(len(A)-len(B)+1):
            if A[i:i+len(B)]==B: return d['pal'][i][1]+off
        print(f'ÂNCORA: {k} «{fr}»');s.ruim=1;return d['ini']+off
    def add(s,k,*it):
        k=f'{k:03d}' if isinstance(k,int) else k
        ant=-1
        for x in it:
            fr,c=(None,x) if isinstance(x,dict) else x[:2];off=x[2] if not isinstance(x,dict) and len(x)>2 else (-.08 if fr else -.12)
            c=dict(c);c['ini']=round(max(0,s.t(k,fr,off))*25)/25;c['nome']=k
            if c['ini']<=ant: print('FORA DE ORDEM',k,fr)
            ant=c['ini']
            if c['tipo']=='graf': c['est']=[(max(0,(s.t(k,a)-c['ini'] if isinstance(a,str) else a)),o) for a,o in c['est']]
            for x2 in c.get('txt',[]): 
                if isinstance(x2['at'],str): x2['at']=max(0,s.t(k,x2['at'],-.1)-c['ini'])
            if c['tipo']=='fone': c['tela']={a:(round(s.t(k,b[1:])-c['ini'],2) if isinstance(b,str) and b.startswith('@') else b) for a,b in c['tela'].items()}
            if c['tipo']=='fone' and c['tela'].get('resp'): c['tela']['resp']=[[round(s.t(k,r[0][1:])-c['ini'],2) if isinstance(r[0],str) else r[0],*r[1:]] for r in c['tela']['resp']]
            if c['tipo']=='fone' and c['tela'].get('tela')=='sms' and c['cam'] in('frente','texto','texto2') and not c['tela'].get('resp'): c['cam']='msg' if c['txt'] else 'texto'
            s.P.append(c)
    def lista(s,maxi=5.0):
        if getattr(s,'ruim',0): raise SystemExit('corrigir as âncoras')
        P=sorted(s.P,key=lambda c:c['ini']);fim=max(d['fim'] for d in s.T.values())+1.5
        W=sorted((t,p) for d in s.T.values() for p,t in d['pal']);out=[];alt={'in':'lento','lento':'in','dir':'esq','esq':'dir'}
        IN=sorted(d['ini'] for d in s.T.values());pont={}
        for d in s.T.values():
            q=d['pal']
            for (p,_),(_,t) in zip(q,q[1:]): pont[round(t,3)]=0 if p[-1] in '.?!' else .7 if p[-1] in ',:;' else 1.5
        for i in IN: pont[round(i,3)]=-.4
        for i,c in enumerate(P):
            c['fim']=round((P[i+1]['ini'] if i+1<len(P) else fim)*25)/25
            if c['fim']-c['ini']<.3: print('CURTO',c['nome'],c['ini'],c.get('src'),c['fim']-c['ini'])
            L=c['fim']-c['ini'];n=1
            mx={'img':maxi,'fone':8.5}.get(c['tipo'],99)
            if c.get('fixo'): mx=99
            n=int(np.ceil(L/mx-.12)) if L>mx else 1
            cor=[c['ini']]
            for q in range(1,n):
                alvo=c['ini']+L*q/n;c2=[(abs(t-alvo)*.8+v,t) for t,v in pont.items() if abs(t-alvo)<1.8 and t-cor[-1]>1.6 and c['fim']-t>1.4]
                if c2: cor.append(round((min(c2)[1]-.08)*25)/25)
            cor.append(c['fim'])
            for q in range(len(cor)-1):
                e=dict(c);e['ini'],e['fim']=cor[q],cor[q+1]
                if q:
                    e['txt']=[{**x,'at':x['at']-(cor[q]-c['ini'])} for x in c['txt']];e['sub']=q
                    if c['tipo']=='img': e['mov']=alt[c['mov']] if q%2 else c['mov'];e['z0']=c.get('z0',1.)*([1.0,1.24,1.1][q%3])
                    else: e['toff']=cor[q]-c['ini'];e['cam']=c['cam'] if c['cam']=='segue' else ({'frente':'texto2','texto2':'frente','texto':'notif','meio':'texto'}.get(c['cam'],c['cam']) if not c['txt'] else c['cam'])
                e['txt']=[x for x in e['txt'] if x['at']<e['fim']-e['ini']-.25 and not (x.get('ate') and x['ate']<=0)]
                e['id']=len(out);out.append(e)
        json.dump(out,open('shots.json','w'),ensure_ascii=False)
        D=[e['fim']-e['ini'] for e in out];tp={}
        for e,d in zip(out,D): tp[e['tipo']]=tp.get(e['tipo'],0)+d
        im=[e['src'] for e in out if e['tipo']=='img'];print(len(out),'cenas,',round(fim/60,2),'min, média',round(np.mean(D),2),'maior',round(max(D),1),{a:round(b) for a,b in tp.items()},'imagens',len(set(im)))
        for e,d in zip(out,D):
            if d>9: print('LONGO',e['id'],e['nome'],e['tipo'],round(d,1))
        return out
