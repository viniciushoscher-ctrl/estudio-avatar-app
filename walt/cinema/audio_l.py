"""audio_l.py NN (na pasta amNN): junta as falas do roteiro no ritmo do modelo e escreve voz.wav, tempos.json e walt/videoNN/pecas.json.
cfg.py do vídeo: ANTES={linha:[(clipe,i,j)]} toca antes; TROCA={linha:[(clipe,i,j) ou ('n',i,j)]} substitui; PAUSA={linha:s} muda a pausa; ALVO=segundos."""
import json,re,sys,numpy as np,soundfile as sf
from pathlib import Path
sys.path.insert(0,'.');import cfg
SR=48000;V=sys.argv[1];W=json.load(open('palavras.json'));R=Path(__file__).resolve().parents[1]
L=[l for l in (R/f'video{V}/roteiro.txt').read_text().splitlines() if l.strip()]
def rms(x,h=480): n=len(x)//h; return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)+1e-12)
def limite(r,t,jan=.22):
    a=max(0,int((t-jan)*100));b=int((t+jan)*100);q=np.convolve(r[a:b],np.ones(3)/3,'same');return (a+int(np.argmin(q)))/100
def trecho(k,i=0,j=None,maxs=.55):
    x,_=sf.read(f'voz/{k}.wav',dtype='float32');w=W[k];j=len(w)-1 if j is None else j
    r=rms(x);lim=max(r.max()*.02,10**(-52/20));fala=np.where(r>lim)[0]
    t0=max(0,fala[0]/100-.05) if i==0 else limite(r,w[i][1]);t1=min(len(x)/SR,fala[-1]/100+.12) if j==len(w)-1 else limite(r,(w[j][2]+w[j+1][1])/2)
    a,b=int(t0*100),int(t1*100);b=min(b,len(r));keep=np.ones(b-a,bool);q=r[a:b]<=lim;s=None
    for n in range(b-a+1):
        on=n<b-a and q[n]
        if on and s is None:s=n
        if not on and s is not None:
            if (n-s)/100>maxs: m=int(maxs*50);keep[s+m:n-m]=False
            s=None
    out=[];mp=[];cur=0;n=0
    while n<b-a:
        if not keep[n]: mp.append(cur/SR);n+=1;continue
        m=n
        while m<b-a and keep[m]: m+=1
        g=x[(a+n)*480:(a+m)*480].copy();f=240
        if len(g)>2*f: g[:f]*=np.linspace(0,1,f);g[-f:]*=np.linspace(1,0,f)
        mp+=[cur/SR+(z-n)/100 for z in range(n,m)];out.append(g);cur+=len(g);n=m
    y=np.concatenate(out);tw=[(p[0],mp[min(len(mp)-1,max(0,int(p[1]*100)-a))]) for p in w[i:j+1]];return y,tw,t0,t1
SEQ=[]
def poe(n,k,i,j,g): SEQ.append((n,k,i,j,g))
for n,l in enumerate(L,1):
    m=re.search(r'\[pausa:\s*([\d.]+)',l);pa=cfg.PAUSA.get(n,float(m[1]) if m else 0)
    if getattr(cfg,'PAUSA_DEPOIS',{}).get(n-1): pa+=cfg.PAUSA_DEPOIS[n-1]
    for c in cfg.ANTES.get(n,[]): poe(n,*c,pa);pa=0
    m=re.search(r'\[w:\s*v\d+/fala-(\d+)',l)
    for q in cfg.TROCA.get(n) or [(f'w{m[1]}' if m else 'n',0,None)]: poe(n,f'n{n:03d}' if q[0]=='n' else q[0],q[1],q[2],pa);pa=0
B=[(n,k,trecho(k,i,j,9 if k[0]=='w' else .55),pa) for n,k,i,j,pa in SEQ]
base=sum(len(b[2][0])/SR+b[3] for b in B);ab=getattr(cfg,'ABERTURA',8);curto=.28
nl=sum(1 for b in B[1:] if b[0]>ab);g=(cfg.ALVO-base-curto*(len(B)-1-nl))/nl
print(f'falas {base/60:.2f} min; intervalo entre falas {g:.2f} s')
if g>.95: sys.exit('CURTO demais: acrescente fala')
g=max(.40,g);t=0;P=[];T={}
for q,(n,k,(y,tw,a,b),pa) in enumerate(B):
    t+=(0 if q==0 else curto if n<=ab else g)+pa;nome=f'{n}' if f'{n}' not in T else f'{n}b' if f'{n}b' not in T else f'{n}c'
    P.append((t,y));T[nome]=dict(n=n,ini=round(t,3),fim=round(t+len(y)/SR,3),chave=k,src=[a,b],pal=[(w,round(t+x,3)) for w,x in tw]);t+=len(y)/SR
v=np.zeros(int((t+2)*SR),np.float32)
for a,y in P: v[int(a*SR):int(a*SR)+len(y)]+=y
sf.write('voz.wav',v,SR);json.dump(T,open('tempos.json','w'))
F=[dict(n=n,ini=min(d['ini'] for d in T.values() if d['n']==n),fim=max(d['fim'] for d in T.values() if d['n']==n)) for n in range(1,len(L)+1)]
json.dump(dict(frases=F,duracao=t),open(R/f'video{V}/pecas.json','w'));print(f'total {t/60:.2f} min')
