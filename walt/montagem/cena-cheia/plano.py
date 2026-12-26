"""python plano.py NN: plano.txt + tempos.json -> shots.json + eventos do celular"""
import os,json,re,sys,difflib
V=sys.argv[1];RA='/home/user/estudio-avatar-app/walt';T=json.load(open('tempos.json'));C=json.load(open('config.json'))
R=[l for l in open(f'{RA}/video{V}/roteiro.txt',encoding='utf-8').read().splitlines() if l.strip()]
TELAS=json.load(open('telas.json'));LIS=json.load(open('listas.json'))
P={}
for l in open('plano.txt',encoding='utf-8'):
    if l.strip() and l[0]!='#': a,_,b=l.partition('|');P[a.strip()]=b.strip()
nrm=lambda s:re.sub(r"[^a-z0-9']",'',s.lower().replace('’',"'"))
AV=[]
def quando(nome,anc):
    d=0.
    if re.search(r'\+[\d.]+$',anc): anc,x=anc.rsplit('+',1);d=float(x)
    w,_,k=anc.partition('#');k=int(k or 0);c=[t for p,t in T[nome]['pal'] if nrm(p)==nrm(w)]
    if len(c)<=k:
        m=difflib.get_close_matches(nrm(w),[nrm(p) for p,_ in T[nome]['pal']],1,.6)
        if m and not k: c=[t for p,t in T[nome]['pal'] if nrm(p)==m[0]]
        else: AV.append(f'{nome}: não achei "{anc}" em {" ".join(p for p,_ in T[nome]["pal"])[:120]}');return None
    return c[min(k,len(c)-1)]-.1+d
def titulo(n):
    if not n.isdigit(): return None
    m=re.search(r'\[p: ([^\]]*)\]',R[int(n)-1]);return m[1] if m else None
S=[];secao=C['fundos'][0][1]
nf=0;BG={int(a):b for a,b in C['fundos']};bgs=[C['fundos'][0][1][0]];ultimg=None
for nome in T:
    n=int(re.sub(r'\D','',nome))
    for a in sorted(BG):
        if n>=a: bgs=BG[a]
    linha=P.get(nome)
    if T[nome]['chave'][0]=='w':
        z=[1.0,1.13,1.05,1.2][len([s for s in S if s['tipo']=='walt'])%4]
        s=dict(tipo='walt',nome=nome,z=z,txt=[],a=T[nome]['ini'])
        for h,x,p in re.findall(r'"([^"]*)"(?:@([\d.]+))?(?:>(\w+))?',linha or ''): s['txt'].append(dict(html=h,at=float(x or .15),pos=p or 'be',tam=1.0))
        S.append(s);continue
    if not linha: AV.append(f'sem plano {nome}');linha='f frente ; '
    tit=titulo(nome);jap=False
    segs=[x.strip() for x in linha.split(' ; ') if x.strip()]
    for q,seg in enumerate(segs):
        a=T[nome]['ini']
        if q:
            anc,_,seg=seg.partition(': ');a=quando(nome,anc)
            if a is None: continue
        txt=[dict(html=h,at=float(x or .15),pos=p or 'be',tam=1.0) for h,x,p in re.findall(r'"([^"]*)"(?:@([\d.]+))?(?:>(\w+))?',seg)]
        k=re.sub(r'"[^"]*"\S*','',seg).split();tipo=k[0]
        if tipo=='i':
            s=dict(tipo='img',src=k[1],mov=k[2] if len(k)>2 else 'in',z0=1.0,txt=txt)
            us=sum(x.get('src')==k[1] for x in S);s['z0']=[1.0,1.16,1.3,1.1][us%4]
            if tit and not jap and '›' not in tit and not txt: x,_,b=tit.partition('  ');s['txt']=[dict(html=f'<i>{x}</i>{b}' if b else x,at=.1,pos='be',tam=.95 if len(b)<26 else .8)];jap=True
        elif tipo=='s': s=dict(tipo='seq',src=os.path.abspath(f'seq/{k[1]}.mp4'),txt=[]);jap=True   # abertura de capítulo animada, com o título dentro
        elif tipo=='a': s=dict(tipo='film',src=k[1],s=k[2],txt=txt)
        elif tipo=='f':
            cam=k[1];nf+=1;bg=bgs[nf%len(bgs)]
            if cam=='path':
                cam='lado';ps=[x.strip() for x in tit.split('›')];jap=True
                txt=[dict(html='<div class=cam>'+''.join(f'<p>{"<em>›</em>" if z else ""}{x}</p>' for z,x in enumerate(ps))+'</div>',at=.1,pos='dir',tam=.78 if max(map(len,ps))<20 else .62)]
            elif cam=='frente' and not txt:
                if tit and not jap and '›' not in tit: x,_,b=tit.partition('  ');txt=[dict(html=f'<i>{x}</i>{b}' if b else x,at=.1,pos='dir',tam=.8)];jap=True;cam=['lado','frente'][nf%2]
                else: cam=['meio','meio2','alto'][nf%3]
            elif cam=='perto': cam='zoom2'
            elif cam=='meio': cam='meio2'
            if cam in('meio','meio2') and txt: cam='frente'
            if cam in('zoom','zoom2') and any(x['pos']=='dir' for x in txt): cam='zoomE'
            s=dict(tipo='motor',cam=cam,bg=bg,txt=txt)
        elif tipo=='t':
            t=TELAS[k[1]];s=dict(tipo='fone',tela=t,bg=k[2] if len(k)>2 else bgs[0],cam=k[3] if len(k)>3 else 'meio',txt=txt)
        elif tipo=='w': continue
        else:
            bg=bgs[len(S)%len(bgs)];g=dict(k=tipo)
            if tipo=='g': g.update(N=int(k[1]),n=int(k[2]),tit=txt[0]['html'])
            elif tipo=='l':
                m=[x for x in sorted(map(int,LIS)) if x<=n][-1];L=LIS[str(m)];g.update(tit=L['tit'],itens=L['itens'],n=int(k[1]),passo=5 if len(L['itens'])>8 else 1)
                if L.get('bgs'): bg=L['bgs'][int(k[1])%len(L['bgs'])]
            elif tipo=='h': g.update(b=int(k[1]),e=int(k[2]))
            elif tipo=='r': g.update(tit=txt[0]['html'],p=k[1])
            s=dict(tipo='carta',g=g,bg=bg,txt=[dict(x) for x in txt] if tipo=='k' else [])
        s['a']=a;S.append(s)
S.sort(key=lambda s:s['a']);S[0]['a']=0;fim=max(d['fim'] for d in T.values())+1.6
O=[]
for i,s in enumerate(S):
    # fala do Walt começa exatamente com a voz; o corte antes de uma fala nova fica no meio da pausa
    s['ini']=round((s.pop('a')-(0 if s['tipo']=='walt' else .06))*25)/25;O.append(s)
O[0]['ini']=0
for i,s in enumerate(O): s['ini']=max(0,s['ini']);s['fim']=O[i+1]['ini'] if i+1<len(O) else round(fim*25)/25
O=[s for s in O if s['fim']-s['ini']>=.2]
for i,s in enumerate(O):
    s['fim']=O[i+1]['ini'] if i+1<len(O) else s['fim'];s['id']=i;d=s['fim']-s['ini']
    s['txt']=[x for x in s['txt'] if x['at']<d-.5] or [dict(x,at=.1) for x in s['txt'][:1]]
    if d>7.3: AV.append(f'longo {d:.1f}s id{i} t={s["ini"]:.0f} {s["tipo"]} {s.get("src","")}')
    if d<.9: AV.append(f'curto {d:.2f}s id{i} t={s["ini"]:.0f} {s["tipo"]} {s.get("src","")}')
_N=json.load(open('config.json')).get('no_lugar',{})   # clipe que diz "aponte a câmera": mostra o QR na tela inteira
for i,s in enumerate(O):
    m=re.match(r'(\d+)([a-z]?)$',str(s.get('nome',''))) if s['tipo']=='walt' else None
    if m and m[1] in _N:
        c=_N[m[1]][ord(m[2])-97 if m[2] else 0].rstrip('*')
        if c in('v08/fala-097','v06/fala-053','v07/fala-075','v04/fala-007','v05/fala-029'): O[i]=dict(tipo='carta',ini=s['ini'],fim=s['fim'],id=s['id'],g=dict(k='q'),bg=next(x['src'] for x in reversed(O[:i]) if x['tipo']=='img'),txt=[])
json.dump(O,open('shots.json','w'))
sys.argv=['x'];sys.path.insert(0,RA+'/motor-iphone');import painel
from pathlib import Path
Lm=[re.sub(r'\[a: (card|reveal|stamp)[^\]]*\]|\[qr\]','',l) for l in R];F={};u=0
for n in range(1,len(R)+1):
    d=T.get(str(n));F[n]=(d['ini'],d['fim']) if d else (u,u+.01);u=F[n][1]
telas,extra=painel.carregar_telas(V);G=painel.Linha(V,Lm,F,telas,extra);ev=G.gerar() if any('[a:' in l for l in Lm) else []   # vídeo sem telas de iPhone navegadas
def ajusta(ev,f='ajuste.json'):
    """ajuste.json: mapa [t0,t1,n0,n1,filtro?] leva os eventos desse trecho para outro; poe [t,op,tela]; tira [t,op]. Serve para a tela não chegar depois da fala."""
    if not os.path.exists(f): return ev
    A=json.load(open(f));o=[dict(e) for e in ev]
    for m in A.get('mapa',[]):
        a,b,x,y=m[:4];n=0
        for e,w in zip(o,ev):
            if a-.06<=w['t']<=b+.06 and (len(m)<5 or m[4] in str(w.get('l') or '')+str(w.get('s') or '')): e['t']=round(x+(w['t']-a)*(y-x)/max(.01,b-a),2);n+=1
        if not n: print('AVISO ajuste sem evento',m)
    o=[e for e,w in zip(o,ev) if not any(a<=w['t']<=b for a,b in A.get('limpa',[]))]
    for t,op in A.get('tira',[]): o=[e for e in o if not(abs(e['t']-t)<.06 and e['op']==op)]
    o+=[dict(t=x[0],op=x[1],**({'s':x[2]} if x[2] else {}),**({'l':x[3]} if len(x)>3 and not x[2] else {})) for x in A.get('poe',[])]
    return sorted(o,key=lambda e:e['t'])
ev=ajusta(ev)
if os.path.exists('telas_extra.json'): telas.update(json.load(open('telas_extra.json')))   # telas próprias do vídeo
for k,v in telas.items():                                   # degradê com o mesmo id em duas telas some na segunda
    for c in('over','html'):
        if isinstance(v.get(c),str): v[c]=re.sub(r'(id="|url\(#)([\w-]+)',lambda m:m[1]+m[2]+'_'+k,v[c]) if 'url(#' in v[c] else v[c]
M=Path(RA)/'motor-iphone'
json.dump(dict(eventos=ev,telas=telas,cartoes={},resumo=[],fundo=None,card=None,icones=sorted(p.stem for p in (M/'icones').glob('*.png')),apps=sorted(p.stem for p in (M/'apps').glob('*.png')),palco_ini=0,palco_fim=fim),open('eventos.json','w'))
for a in AV+G.avisos: print('AVISO',a)
imgs={s['src'] for s in O if s['tipo']=='img'}|{s['bg'] for s in O if s.get('bg')};tem=set(json.load(open('p.json')))
print('sem prompt',imgs-tem);print('sem uso',tem-imgs)
from collections import Counter;print(len(O),'planos',Counter(s['tipo'] for s in O),'fim',fim/60,'média',fim/len(O),'Walt',sum(s['fim']-s['ini'] for s in O if s['tipo']=='walt'))
