"""plano_l.py NN (na pasta amNN): plano.txt + tempos.json + roteiro -> shots.json. Linhas sem plano = iPhone, com câmera escolhida sozinha.
Segmento: [@palavra[#k][+s]] tipo[:args] ["texto"(@palavra|+s)]  separados por ' ; '.
 i:foto[,mov[,zoom]] | f[:cam[,gesto]] | h:estado | p:n[,"título"] | d:a,b (duelo) | L:n,foto,"título"[,zoom] | R lista | r:n,foto | c apostila | q QR | w Walt | steps"""
import json,re,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];V=sys.argv[1];T=json.load(open('tempos.json'));FPS=25
L=[l for l in (R/f'video{V}/roteiro.txt').read_text().splitlines() if l.strip()]
PL={}
for l in open('plano.txt'):
    if l.strip() and l[0].isdigit(): n,s=l.split('|',1);PL[int(n)]=[x.strip() for x in s.split(' ; ')]
lim=lambda p:p.strip('.,?!:;“”"').lower().replace('’',"'")
def pal(n):   # palavras da fala narrada (não a do clipe inserido antes)
    D=[d for d in T.values() if d['n']==n];return D,[x for d in D if d['chave'][0]=='n' or all(q['chave'][0]=='w' for q in D) for x in d['pal']]
AV=[]
def quando(n,a):
    D,P=pal(n);d=0.
    if '+' in a: a,x=a.split('+',1);d=float(x)
    if not a: return D[0]['ini']+d
    k=0
    if '#' in a: a,k=a.split('#');k=int(k)
    c=[t for p,t in P if lim(p)==a.lower()]
    if len(c)<=k: AV.append(f"linha {n}: palavra {a}#{k} não achada em: {' '.join(p for p,_ in P)}");return None
    return c[k]+d
S=[];TX=re.compile(r'"([^"]*)"(@[^\s;"]+|\+[\d.]+)?')
def passos(n,ini):
    m=re.search(r'\[p:\s*([^\]]*›[^\]]*)\]',L[n-1])
    if not m: return None
    q=[x.strip() for x in m[1].split('›')];_,P=pal(n);out=[];j=0;ws=[(re.sub(r'[^a-z0-9]','',lim(p)),t) for p,t in P]
    for x in q:
        w0=re.sub(r'[^a-z0-9]','',x.split()[0].lower());c=[i for i in range(j,len(ws)) if ws[i][0]==w0 or (w0=='wifi' and ws[i][0].startswith('wi'))]
        t=ws[c[0]][1] if c else (out[-1]+.9 if out else ini);j=c[0]+1 if c else j;out.append(t)
    return dict(itens=q,at=[round(max(0,t-ini),2) for t in out])
zw=0
for n in range(1,len(L)+1):
    D,P=pal(n);auto=[];tl='[w:' in L[n-1] or D[0]['chave'][0]=='w' and len(D)==1
    st=re.search(r'\[p:\s*[^\]]*›',L[n-1])
    segs=PL.get(n) or (['w'] if tl else ['steps'] if st else ['f'])
    if len(D)>1 and segs[0][0]!='w' and any(d['chave'][0]=='w' for d in D):   # clipe do Walt antes da fala
        k=f"@{lim(P[0][0])}+-.1 ";segs=['w',(k+segs[0]) if segs[0][0]!='@' else segs[0]]+segs[1:]
    for s in segs:
        a='';s0=s
        if s[0]=='@': a,s=(s[1:].split(' ',1)+[''])[:2]
        t=quando(n,a) if a else D[0]['ini']
        if t is None: continue
        tx=[]
        m=re.match(r'(p:\d+|L:\d+,\w+),"([^"]*)"(?:,([\d.]+))?',s);tit=None
        if m: tit=m[2];s2=m[1];z=float(m[3] or 1);resto=''
        else:
            s2=TX.sub('',s).strip();z=1.
            for h,q in TX.findall(s):
                if not h: continue
                at=t+.35 if not q else quando(n,q[1:]) if q[0]=='@' else t+float(q)
                if at is not None: tx.append([h,at-.12])
        k,_,ar=s2.partition(':');ar=[x for x in ar.split(',') if x]
        x=dict(ini=t,n=n,txt=[dict(html=h,at=round(max(.05,q-t),2)) for h,q in tx])
        if k=='i': x.update(tipo='img',src=ar[0],mov=ar[1] if len(ar)>1 else 'in',z0=float(ar[2]) if len(ar)>2 else 1.)
        elif k=='f': x.update(tipo='fone',cam=ar[0] if ar else 'auto',g=ar[1] if len(ar)>1 else None)
        elif k=='steps': x.update(tipo='fone',cam='abre',g=None,passos=passos(n,t))
        elif k=='h': x.update(tipo='hw',est=ar[0])
        elif k=='p': x.update(tipo='placar',k=int(ar[0]),tit=tit)
        elif k=='L': x.update(tipo='img',src=ar[1],mov='in',z0=z,licao=int(ar[0]),tit=tit)
        elif k=='d': x.update(tipo='placar',k=int(ar[1]),duelo=[int(ar[0]),int(ar[1])],tit=None)
        elif k=='R': x.update(tipo='lista')
        elif k=='r': x.update(tipo='img',src=ar[1],mov='in',z0=1.05,item=int(ar[0]))
        elif k=='c': x.update(tipo='capa')
        elif k=='q': x.update(tipo='qr')
        elif k=='w':
            W=[(q,d) for q,d in T.items() if d['n']==n and d['chave'][0]=='w' and d['fim']>t+.2][0]
            x.update(tipo='walt',nome=W[0],z=[1.0,1.16][zw%2]);zw+=1
        else: AV.append(f'linha {n}: não entendi {s0}');continue
        S.append(x)
S.sort(key=lambda x:x['ini']);fim=max(d['fim'] for d in T.values())+1.2
S[0]['ini']=0
# cortes longos do iPhone viram dois ou três, no começo de uma frase
def frases(a,b): 
    o=[]
    for d in T.values():
        if d['chave'][0]!='n' or d['fim']<a or d['ini']>b: continue
        p=d['pal'];o+=[p[i][1]-.08 for i in range(1,len(p)) if p[i-1][0][-1] in '.?!,;:' and a+2.2<p[i][1]<b-1.8]
    return o
O=[]
for i,x in enumerate(S):
    b=S[i+1]['ini'] if i+1<len(S) else fim;O.append(x)
    if x['tipo']=='fone' and not x['g']:
        a=x['ini']+(max(0,x['passos']['at'][-1]-1.2) if x.get('passos') else 0)
        while b-a>6.2:
            c=frases(a,b)
            if not c: break
            q=min(c,key=lambda t:abs(t-a-4.2));O.append(dict(ini=q,n=x['n'],txt=[],tipo='fone',cam='auto',g=None));a=q
            for tt in x['txt'][:]:
                if tt['at']+x['ini']>=q-.2: O[-1]['txt'].append(dict(tt,at=round(max(.05,tt['at']+x['ini']-q),2)));O[-1]['cam']='abre';x['txt'].remove(tt)
S=O
for i,x in enumerate(S):
    x['ini']=round(x['ini']*FPS)/FPS;x['id']=i
for i,x in enumerate(S): x['fim']=S[i+1]['ini'] if i+1<len(S) else round(fim*FPS)/FPS
S=[x for x in S if x['fim']-x['ini']>=.2]
for i,x in enumerate(S): x['id']=i;x['fim']=S[i+1]['ini'] if i+1<len(S) else x['fim']
CIC=['zoom','lado','meio','zoom','esq'];c=0
for i,x in enumerate(S):
    if x['tipo']=='fone' and x['cam']=='auto':
        if x['txt']: x['cam']='abre'
        else:
            x['cam']=CIC[c%5];c+=1
            if i and S[i-1].get('cam')==x['cam']: x['cam']=CIC[c%5];c+=1
json.dump(S,open('shots.json','w'));json.dump([[x['ini'],x['fim']] for x in S if x['tipo']=='fone'],open('intervalos.json','w'))
d=[x['fim']-x['ini'] for x in S];print(len(S),'cortes, média %.1f s, maior %.1f'%(sum(d)/len(d),max(d)))
from collections import Counter;print(Counter(x['tipo'] for x in S),{k:round(sum(x['fim']-x['ini'] for x in S if x['tipo']==k)/60,1) for k in {x['tipo'] for x in S}})
for x in S:
    if x['fim']-x['ini']>8 or x['fim']-x['ini']<.9: print('  corte',x['n'],x['tipo'],round(x['fim']-x['ini'],1))
for a in AV: print('AVISO',a)
