"""python entrega.py NN: legenda .srt (texto do roteiro no tempo da voz) e youtube.md com capítulos reais e crédito da música"""
import json,re,sys
from pathlib import Path
V=sys.argv[1];RA=Path(f'/home/user/estudio-avatar-app/walt/video{V}');T=json.load(open('tempos.json'));C=json.load(open('config.json'))
R=[l for l in (RA/'roteiro.txt').read_text(encoding='utf-8').splitlines() if l.strip()]
FT={a[1][-3:]:a[2] for a in (l.rstrip('\n').split('\t') for l in open('/mnt/project-files/canal-walt/walt-clipes-videos-4-a-8/falas-texto.tsv',encoding='utf-8')) if len(a)>2}
nrm=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
def corta(t,w):      # começa o texto na palavra em que o áudio começa
    p=t.split()
    for i,x in enumerate(p):
        if nrm(x)==nrm(w): return ' '.join(p[i:])
    return t
def blocos(t,mx=74):
    o=[]
    for f in re.findall(r'[^.!?]+[.!?]+["”’]?\s*|[^.!?]+$',t):
        w=f.split();k=max(1,-(-len(f.strip())//mx));n=len(f.strip())/k;b=''
        for x in w:
            if b and (len(b)+len(x)+1>mx or (len(b)>=n*.75 and b[-1] in ',;') or len(b)>=n*1.05): o.append(b);b=x
            else: b=(b+' '+x).strip()
        if b: o.append(b)
    j=[]
    for b in o:          # frases curtas ficam juntas
        if j and len(j[-1])+len(b)+1<=48: j[-1]+=' '+b
        else: j.append(b)
    return j
def ts(s): s=max(0,s);return f'{int(s//3600):02d}:{int(s%3600//60):02d}:{int(s%60):02d},{int(round(s%1*1000))%1000:03d}'
S=[]
for nome,d in T.items():
    ch=d['chave']
    if ch[0]=='w':
        t=FT[ch[1:]]
        if d['pal'] and nrm(d['pal'][0][0])!=nrm(t.split()[0]): t=corta(t,d['pal'][0][0])
        if nome==f"W{C.get('eu')}": t="I'm Walt."
        p=t.split();N=len(d['pal']);ok=[i for i,x in enumerate(p) if d['pal'] and nrm(x)==nrm(d['pal'][-1][0]) and abs(i+1-N)<=4]      # clipe cortado antes do fim: a legenda para na última palavra ouvida
        if ok: t=re.sub(r'[,;:]$','.',' '.join(p[:min(ok,key=lambda i:abs(i+1-N))+1]))
    else:
        n=int(re.sub(r'\D','',nome));t=re.sub(r'\[[^\]]*\]\s*','',R[n-1]).strip()
        if str(n) in C.get('corta',{}): t=corta(t,str(C['corta'][str(n)]))
    t=re.sub(r'\b(?:[A-Z]\.){2,}|\b[A-Z](?:[ -][A-Z]\b){1,}',lambda m:re.sub(r'[. -]','',m[0]),t)      # F.B.I. virava três frases
    t=d.get('txt',t)          # fala dividida por muda_qr.py
    B=blocos(t);tot=sum(len(b.split()) for b in B);P=[x[1] for x in d['pal']];u=0
    for q,b in enumerate(B):
        a=d['ini'] if q==0 else P[min(len(P)-1,round(u/tot*len(P)))];S.append([a,d['fim'],b]);u+=len(b.split())
out=[]
for i,(a,f,b) in enumerate(S):
    f=min(f+.25,S[i+1][0]-.02) if i+1<len(S) else f+.4
    if len(b)>42:
        w=b.split();m=min(range(1,len(w)),key=lambda k:abs(len(' '.join(w[:k]))-len(' '.join(w[k:]))));b=' '.join(w[:m])+'\n'+' '.join(w[m:])
    out.append(f'{i+1}\n{ts(a)} --> {ts(f)}\n{b}\n')
Path(f'walt-v{V}.srt').write_text('\n'.join(out),encoding='utf-8')
fmt=lambda s:f'{int(s//60)}:{int(s%60):02d}'
y=(RA/'youtube.md').read_text(encoding='utf-8');cap=[re.search(r'(?m)^0:00 .*$',y)[0]];ult=0;tit=cap[0][5:]
for n,l in enumerate(R,1):
    m=re.search(r'\[p:\s*([^\]]+?)\s{2,}([^\]]+)\]',l)
    e=C.get('capitulos',{}).get(str(n))
    if not (m or e) or str(n) not in T: continue
    t=min(T[k]['ini'] for k in T if int(re.sub(r'\D','',k))==n);x=e or f"{m[1].replace('PART','Part')}: {m[2].strip()}"
    if t-ult>=10 and x!=tit: cap.append(f'{fmt(t)} {x}');ult=t;tit=x
y=re.sub(r'(?ms)(^(?:## |⏱️ )Chapters\n+).*?(?=\n\n)',lambda m:m[1]+'\n'.join(cap),y)
fim=fmt(max(d['fim'] for d in T.values())+1.6);y=re.sub(r'\(longo, [\d:]+\)',f'(longo, {fim})',y);y=re.sub(r'\*\*Duração[^\n]*',f'**Duração:** {fim}',y)
MU='Music: "I Can Feel it Coming" Kevin MacLeod (incompetech.com)\nLicensed under Creative Commons: By Attribution 4.0\nhttp://creativecommons.org/licenses/by/4.0/'
filme=any(s['tipo']=='film' for s in json.load(open('shots.json')))
if 'Kevin MacLeod' not in y:
    y=re.sub(r'Archival footage: [^\n]*?\(public domain\)\.\s*',lambda m:MU+'\n\n'+(m[0] if filme else ''),y)
(RA/'youtube.md').write_text(y,encoding='utf-8');print(len(S),'legendas',len(cap),'capítulos',fim)
