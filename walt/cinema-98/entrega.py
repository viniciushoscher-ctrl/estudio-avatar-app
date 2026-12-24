"""entrega.py NN PASTA musicas: capítulos com o tempo real, crédito da música e legenda .srt (de tempos.json). Saída em PASTA/saida/"""
import json,re,sys,os
NN,D,MUS=sys.argv[1:4];T=json.load(open(D+'/tempos.json'));R=f'/home/user/prod/walt/video{NN}/'
L=[l for l in open(R+'roteiro.txt',encoding='utf-8').read().splitlines() if l.strip()];os.makedirs(D+'/saida',exist_ok=True)
no=lambda s:re.sub(r'[^a-z0-9#]+',' ',s.lower()).strip();f=lambda s:f'{int(s//60)}:{int(s%60):02d}'
et=[(n,no(m)) for n,l in enumerate(L,1) for m in re.findall(r'\[p:\s*([^\]]*)\]',l)];ult=[0]
y=open(R+'youtube.md',encoding='utf-8').read();fim=max(d['fim'] for d in T.values())
lug={}
def ini(n): return T[f'{n:03d}']['ini']
def cap(m):
    if m[1]=='0:00': return m[0]
    a=no(m[2]);x=next((n for n,e in et if n>=ult[0] and (e==a or a.startswith(e) or e.startswith(a) or a in e)),None)
    if not x: print('SEM LINHA',m[0]);return m[0]
    ult[0]=x+1;return f'{f(ini(x)-.3)} {m[2]}'
y=re.sub(r'(?m)^(\d+:\d\d) (.+)$',cap,y);y=re.sub(r'(?m)^\*\*Duração.*$',f'**Duração:** {f(fim)}',y)
cred='🎵 Music: '+', '.join(f'"{m.replace("_"," ")}"' for m in MUS.split(','))+' by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0, https://creativecommons.org/licenses/by/4.0/'
y=re.sub(r'Archive footage:.*?here\)\. ?','',y)
if 'Kevin MacLeod' not in y: y=y.replace('## 📚 Sources',cred+'\n\n## 📚 Sources',1) if '## 📚 Sources' in y else y+'\n\n'+cred+'\n'
open(f'{D}/saida/youtube-v{NN}.md','w',encoding='utf-8').write(y)
W=sorted((t,p) for d in T.values() for p,t in d['pal']);B=[];c=[]
for i,(t,p) in enumerate(W):
    c.append((t,p));tx=' '.join(q for _,q in c);px=W[i+1][0] if i+1<len(W) else fim
    if re.search(r'[.?!]["”]?$',p) and len(tx)>18 or len(tx)>62 or px-t>1.4 or (p.endswith(',') and len(tx)>40):
        B.append((c[0][0],min(px-.04,t+1.1),tx));c=[]
if c: B.append((c[0][0],fim,' '.join(q for _,q in c)))
h=lambda s:f'{int(s//3600):02d}:{int(s//60%60):02d}:{int(s%60):02d},{int(s*1000%1000):03d}'
def dois(s):
    if len(s)<=40: return s
    m=min((i for i,ch in enumerate(s) if ch==' '),key=lambda i:abs(i-len(s)/2));return s[:m]+'\n'+s[m+1:]
open(f'{D}/saida/walt-v{NN}.srt','w',encoding='utf-8').write('\n'.join(f'{i}\n{h(a)} --> {h(b)}\n{dois(t)}\n' for i,(a,b,t) in enumerate(B,1)))
ds=re.search(r'## Descrição\n(.*)',y,re.S);print(len(B),'legendas',f(fim),'descrição',len(re.split(r'\n## (?!📚|Chapters)',ds[1])[0]) if ds else '','caracteres')
