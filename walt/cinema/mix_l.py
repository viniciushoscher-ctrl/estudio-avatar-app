"""mix_l.py NN (na pasta amNN): voz + efeitos reais (FSD50K, CC0) + música (Kevin MacLeod, CC BY 4.0) para o vídeo inteiro, tudo tirado do plano:
marcas [sfx:] do roteiro, aberturas de lição, placar, toques e chaves do iPhone, gestos e ambiente das fotos (visual.json: ambiente, musicas)."""
import json,re,subprocess,sys,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;V=sys.argv[1];R=Path(__file__).resolve().parents[1];L=json.load(open('shots.json'));T=json.load(open('tempos.json'));VI=json.load(open('visual.json'))
EV=json.load(open(R/f'motor-iphone/eventos-v{V}.json'))['eventos'];RO=[l for l in (R/f'video{V}/roteiro.txt').read_text().splitlines() if l.strip()]
v,_=sf.read('voz.wav',dtype='float32');N=int((L[-1]['fim']+.05)*SR);v=np.pad(v,(0,max(0,N-len(v))))[:N]
def ler(p,ini=0,d=None):
    c=['ffmpeg','-v','quiet','-ss',str(ini)]+(['-t',str(d)] if d else [])+['-i',p,'-ac','2','-ar','48000','-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
db=lambda x:10**(x/20)
def filt(x,lo=None,hi=None):
    if lo: x=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),x,axis=0)
    if hi: x=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),x,axis=0)
    return x.astype(np.float32)
def env(x,a=.004,r=.05):
    n,m=int(a*SR),int(r*SR);x=x.copy();x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=np.linspace(1,0,m)[:,None];return x
rng=np.random.default_rng(3);ir=np.exp(-np.linspace(0,7,int(1.1*SR)))[:,None]*rng.normal(0,1,(int(1.1*SR),2));ir=filt(ir,200,5000);ir/=np.sqrt((ir**2).sum(0))
def rev(x,q=.25):
    y=np.pad(x,((0,int(1.1*SR)),(0,0)));w=np.stack([fftconvolve(x[:,c],ir[:,c]) for c in (0,1)],1)[:len(y)];y[:len(w)]+=q*w;return y
fx=np.zeros((N,2),np.float32);am=np.zeros((N,2),np.float32);CONTA={}
def poe(x,t,d,nome='',bus=fx):
    x=x*(db(d)/(np.abs(x).max()+1e-9));a=int(t*SR)
    if a<0:x=x[-a:];a=0
    x=x[:max(0,N-a)];bus[a:a+len(x)]+=x;CONTA[nome]=CONTA.get(nome,0)+1
F=lambda i,ini=0,d=None:ler(f'sfx/{i}.wav',ini,d)
def _grave(f0,dur):
    n=int(dur*SR);x=np.linspace(0,dur,n);f=f0*np.exp(-x*1.6)+30;w=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*4.2);y=np.stack([w,w],1).astype(np.float32);h=filt(F(332668),None,900);h*=db(-7)/np.abs(h).max();m=min(n,len(h));y[:m]+=h[:m];return rev(env(y),.18)
def _riser(dur):
    c=F(153404,0,dur)[::-1].copy();c=filt(c,250,9000);c*=np.linspace(0,1,len(c))[:,None]**1.6;c[-240:]*=np.linspace(1,0,240)[:,None];return c
def _sino(notas):
    n=int(1.6*SR);x=np.arange(n)/SR;y=np.zeros(n)
    for f0,a,at in notas: m=int(at*SR);q=x[:n-m];y[m:]+=a*(np.sin(2*np.pi*f0*q)*np.exp(-q*4.5)+.22*np.sin(2*np.pi*f0*3.93*q)*np.exp(-q*14))
    return rev(env(np.stack([y,y],1).astype(np.float32),.003,.2),.22)
G=[_grave(62,1.4),_grave(50,1.2),_grave(56,1.3)];RI=_riser(2.0);SINO=_sino([(783.99,.8,0),(1174.66,1,.11)]);PLIM=[_sino([(f,1,0)]) for f in (880,987.77,1046.5)]
TP=F(428634);toques=[];e2=np.abs(TP).max(1).copy()
for _ in range(9): i=int(np.argmax(e2));toques.append(env(filt(TP[max(0,i-240):i+3600],250,8000),.002,.04));e2[max(0,i-24000):i+24000]=0
W=[]
for q in ['402238','402204','402203','402209','402262','394103']: x=filt(F(q),140,9000);W.append((x,np.argmax(np.abs(x).max(1))/SR))
CH=filt(F(432913),300);OB=F(398412);zt=zw=0
def toque(t,d=-23):
    global zt;poe(toques[zt%9],t,d-(zt%3),'toque');zt+=1
def whoosh(t,d=-22):
    global zw;x,j=W[zw%6];zw+=1;poe(x,t-j+.03,d-(zw%2),'whoosh')
linha=lambda n:min(d['ini'] for d in T.values() if d['n']==n and (d['chave'][0]=='n' or not any(z['n']==n and z['chave'][0]=='n' for z in T.values())))
MARCA=[]
for n,l in enumerate(RO,1):
    m=re.search(r'\[sfx:\s*([\w-]+)',l)
    if not m or any(s['n']==n and s.get('licao') for s in L): continue
    t=linha(n);k=m[1]
    if k=='riser': poe(RI,t-2.0+.05,-20,'riser');poe(G[1],t+.03,-15,'impacto')
    elif k in('hit','boom','swell','heartbeat'): poe(RI[SR//2:],t-1.5+.03,-24,'riser');poe(G[0],t+.03,-13,'impacto');MARCA.append(t)
    elif k in('ding','tick'): poe(PLIM[n%3],t+.05,-26,'nota')
    elif k=='scratch': whoosh(t,-19)
    else: whoosh(t,-20)
ult=-9
for i,s in enumerate(L):
    t=s['ini'];an=L[i-1] if i else None
    if s.get('licao'): poe(G[s['licao']%3],t+.04,-14,'abertura de lição');whoosh(t,-19);poe(SINO,t+.2,-25,'nota de lição')
    elif s['tipo']=='placar':
        tm=min(.9,(s['fim']-t)*.4)
        for q in range(max(0,s['k']-s['anterior'])): toque(t+tm+.07*q,-22)
        if s['k']: poe(SINO,t+tm+.1,-19,'placar')
    elif s.get('item'): poe(PLIM[s['item']%3],t+.05,-23,'item');whoosh(t,-25)
    elif s['tipo']=='lista': poe(OB,t+.6,-22,'obturador')
    elif s['tipo'] in('img','walt','capa') and an and an['tipo']!=s['tipo'] and t-ult>7: whoosh(t,-25);ult=t
    if s['tipo']=='hw': poe(CH,t+(.6 if s['est']=='apaga' else .56),-22,'botão')
    if s.get('passos'):
        for a in s['passos']['at']: toque(t+a,-21)
    if s.get('g'):
        q=.35
        while t+q+1<s['fim']: x,j=W[4];poe(x,t+q+.3-j,-30,'dedo desliza');q+=1.7
    for at in (x['at'] for x in s['txt']):
        if at>.6 and s['tipo']!='walt': toque(t+at,-27)
FO=[(s['ini'],s['fim']) for s in L if s['tipo']=='fone'];vis=lambda t:any(a<=t<b for a,b in FO)
for e in EV:
    if e['op']=='tap' and vis(e['t']): toque(e['t']+.05,-20)
    if e['op'] in('tog','ck') and vis(e['t']): poe(PLIM[1] if e['op']=='ck' or e.get('v') else PLIM[0],e['t']+.1,-27,'chave')
# ambiente das fotos
def amb(x,t0,t1,d,fi=.25,fo=.4):
    n=int((t1-t0+fo)*SR);r=np.sqrt((x**2).mean());k=int(np.ceil(n/max(1,len(x)-SR//2)));y=np.zeros((k*len(x),2),np.float32);h=SR//2;p=0;x=x.copy();x[:h]*=np.linspace(0,1,h)[:,None];x[-h:]*=np.linspace(1,0,h)[:,None]
    for _ in range(k): y[p:p+len(x)]+=x;p+=len(x)-h
    y=env(y[:n],fi,fo)*(db(d)/r);a=int(t0*SR);y=y[:max(0,N-a)];am[a:a+len(y)]+=y
A={'bar':filt(F(260123),120,6500),'rua':filt(F(425077),90,6000)}
for s in L:
    k=VI.get('ambiente',{}).get(s.get('src',''))
    if k: amb(A[k],s['ini'],s['fim'],-36)
# música: uma faixa por bloco de lições, com respiro entre elas; some por um instante nos impactos
m=np.zeros((N,2),np.float32);BL=VI['musicas'];ts=[0 if n==1 else linha(n)-.2 for n,_ in BL]+[N/SR]
for q,(n,f) in enumerate(BL):
    x=ler(f'mus/{f}.mp3');x=x/(np.sqrt((x**2).mean())+1e-9)*db(-20);d=ts[q+1]-ts[q];n0=int(d*SR);h=3*SR
    y=x[:n0]
    while len(y)<n0: y=np.concatenate([y[:-h],y[-h:]*np.linspace(1,0,h)[:,None]+x[:h]*np.linspace(0,1,h)[:,None],x[h:]])[:n0]
    y=y.copy();fo=int(min(2.5,d/4)*SR);y[-fo:]*=np.linspace(1,0,fo)[:,None]
    if q: fi=int(1.2*SR);y[:fi]*=np.linspace(0,1,fi)[:,None]
    a=int(ts[q]*SR);y=y[:N-a];m[a:a+len(y)]+=y
m=filt(m,45,None);g=np.ones(N,np.float32)*db(VI.get('musica_db',-10.5))
for t in MARCA:
    a,b,c=int(max(0,t-.3)*SR),int((t+.25)*SR),int((t+1.4)*SR);k=np.ones(N,np.float32)
    if a<int(.5*SR): continue
    g[a:b]*=np.linspace(1,.05,b-a);g[b:c]*=np.linspace(.05,1,c-b)
e=np.sqrt(np.convolve(v[::48]**2,np.ones(200)/200,'same'));dk=1-.45*np.clip(e/db(-24),0,1);dk=np.convolve(dk,np.ones(150)/150,'same');dk=np.interp(np.arange(N),np.arange(len(dk))*48,dk).astype(np.float32)
mus=m*(g*dk)[:,None];f=int(2*SR);mus[-f:]*=np.linspace(1,0,f)[:,None]
vv=np.stack([v,v],1);niv=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1)
print('níveis: voz',niv(vv),'música',niv(mus),'ambiente',niv(am),'efeitos',niv(fx),CONTA)
sf.write('mix_cru.wav',vv+fx+am+mus,SR)
subprocess.run('ffmpeg -v error -y -i mix_cru.wav -af volume=0.1dB,alimiter=limit=0.84:level=0:attack=3:release=60 -ar 48000 mix.wav',shell=True,check=True)
print(subprocess.run('ffmpeg -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|LRA:|Peak:" | tail -3',shell=True,capture_output=True,text=True).stdout)
