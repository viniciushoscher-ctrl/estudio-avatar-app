"""python mix.py: voz + ambiente + efeitos (FSD50K, CC0) + música (CC BY 4.0) para o vídeo inteiro, a partir de shots.json/tempos.json/roteiro"""
import json,subprocess,numpy as np,soundfile as sf,re,sys,os
from scipy.signal import butter,sosfilt,fftconvolve
NU=os.path.dirname(os.path.abspath(__file__));V=sys.argv[1];SR=48000;L=json.load(open('shots.json'));T=json.load(open('tempos.json'));C=json.load(open('config.json'))
R=[l for l in open(f'/home/user/estudio-avatar-app/walt/video{V}/roteiro.txt',encoding='utf-8').read().splitlines() if l.strip()]
v,_=sf.read('voz.wav',dtype='float32');N=int(L[-1]['fim']*SR);v=np.pad(v,(0,max(0,N-len(v))))[:N]
def ler(p,ini=0,d=None):
    c=['ffmpeg','-v','quiet','-ss',str(ini)]+(['-t',str(d)] if d else [])+['-i',p,'-ac','2','-ar','48000','-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
db=lambda x:10**(x/20)
def filt(x,lo=None,hi=None):
    if lo: x=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),x,axis=0)
    if hi: x=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),x,axis=0)
    return x.astype(np.float32)
def env(x,a=.004,r=.05):
    n,m=int(a*SR),int(r*SR);x=x.copy();x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=np.linspace(1,0,m)[:,None];return x
rng=np.random.default_rng(int(V));ir=np.exp(-np.linspace(0,7,int(1.1*SR)))[:,None]*rng.normal(0,1,(int(1.1*SR),2));ir=filt(ir,200,5000);ir/=np.sqrt((ir**2).sum(0))
def rev(x,q=.25):
    y=np.pad(x,((0,int(1.1*SR)),(0,0)));w=np.stack([fftconvolve(x[:,c],ir[:,c]) for c in (0,1)],1)[:len(y)];y[:len(w)]+=q*w;return y
fx=np.zeros((N,2),np.float32);am=np.zeros((N,2),np.float32);LOG=[]
def poe(x,t,d,nome='',bus=None):
    bus=fx if bus is None else bus;x=x*(db(d)/(np.abs(x).max()+1e-9));a=int(t*SR)
    if a<0:x=x[-a:];a=0
    x=x[:max(0,N-a)];bus[a:a+len(x)]+=x;LOG.append((round(t,2),d,nome))
_f={}
def F(i,ini=0,d=None):
    k=(i,ini,d)
    if k not in _f:_f[k]=ler(f'{NU}/sfx/{i}.wav',ini,d)
    return _f[k].copy()
def grave(t,d,f0=62,dur=1.1):
    n=int(dur*SR);x=np.linspace(0,dur,n);f=f0*np.exp(-x*1.6)+30;w=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*4.2)
    y=np.stack([w,w],1).astype(np.float32);h=filt(F('332668'),None,900);h=h*(db(-7)/np.abs(h).max());m=min(n,len(h));y[:m]+=h[:m];poe(rev(env(y),.18),t,d,'impacto grave')
def riser(fim,dur,d):
    c=F('153404',0,dur)[::-1].copy();c=filt(c,250,9000);n=len(c);c*=np.linspace(0,1,n)[:,None]**1.6;c[-240:]*=np.linspace(1,0,240)[:,None];poe(c,fim-n/SR,d,'riser')
TP=F('428634');toques=[];e2=np.abs(TP).max(1)
for _ in range(9):
    i=int(np.argmax(e2));toques.append(env(filt(TP[max(0,i-240):i+3600],250,8000),.002,.04));e2[max(0,i-24000):i+24000]=0
W=['402238','402204','402203','402209','402262','394103']
def whoosh(t,q,d): x=F(W[q%6]);j=np.argmax(np.abs(x).max(1))/SR;poe(filt(x,140,9000),t-j+.03,d,'whoosh')
def sino(t,d,k=0):
    n=int(1.6*SR);x=np.arange(n)/SR;y=np.zeros(n);b=[1,1.122,.891,1.335][k%4]
    for f0,a,at in ((783.99*b,.8,0),(1174.66*b,1,.11)):
        m=int(at*SR);q=x[:n-m];y[m:]+=a*(np.sin(2*np.pi*f0*q)*np.exp(-q*4.5)+.22*np.sin(2*np.pi*f0*3.93*q)*np.exp(-q*14))
    poe(rev(env(np.stack([y,y],1).astype(np.float32),.003,.2),.22),t,d,'sino')
vib=env(filt(F('426615',.1,.55),90,4000),.01,.08);trava=filt(F('432913'),250);foto=F('398412')
def amb(x,t0,t1,d,fi=.35,fo=.5):
    n=int((t1-t0+fo)*SR);r=np.sqrt((x**2).mean());k=int(np.ceil(n/max(1,len(x)-SR//2)))+1;y=np.zeros((k*len(x),2),np.float32);h=SR//2;p=0;x=x.copy();x[:h]*=np.linspace(0,1,h)[:,None];x[-h:]*=np.linspace(1,0,h)[:,None]
    for _ in range(k): y[p:p+len(x)]+=x;p+=len(x)-h
    y=env(y[:n],fi,fo)*(db(d)/r);a=int(t0*SR);y=y[:max(0,N-a)];am[a:a+len(y)]+=y
bar=filt(F('260123'),120,6500);rua=filt(F('425077'),90,6000)
A=C.get('ambiente',{})
for s in L:
    if s['tipo']=='img':
        if s['src'] in A.get('bar',[]): amb(bar,s['ini'],s['fim'],-38)
        if s['src'] in A.get('rua',[]): amb(rua,s['ini'],s['fim'],-39)
# --- efeitos: um por virada, mais os que a cena pede; nunca dois a menos de 0,5 s
z=0
for n,l in enumerate(R,1):
    if str(n) not in T: continue
    t=T[str(n)]['ini'];m=re.search(r'\[sfx: (\w+)',l)
    if not m: continue
    k=m[1];z+=1
    if k=='hit': grave(t+.05,-15)
    elif k=='riser': riser(t+.1,1.9,-20);grave(t+.15,-11,58,1.4)
    elif k=='whoosh': whoosh(t-.1,z,-20-z%3)
    elif k=='tick': poe(toques[z%9],t-.12,-20,'toque');poe(toques[(z+3)%9],t+.02,-22,'toque')
    elif k=='ding': sino(t-.1,-20,z)
    elif k=='swell': riser(t+.1,1.3,-24)
    elif k=='scratch': grave(t+.05,-15,50);whoosh(t-.2,3,-24)
    elif k=='buzz': poe(vib,t+.1,-20,'vibra');poe(vib,t+.75,-22,'vibra')
    else: whoosh(t-.1,z,-22)
ult=-9
for s in L:
    t=s['ini']
    if s['tipo']=='fone':
        for x in s['tela'].get('n',[]): poe(vib,t+x['t'],-21,'celular vibra')
        if s['tela'].get('dot'): poe(toques[2],t+.3,-24,'ponto')
    if s['tipo']=='carta':
        g=s['g']
        if g['k']=='l': (sino(t+.05,-26,s['id']) if g['n'] else poe(foto,t+.4,-24,'foto'))
        elif g['k']=='h': poe(trava,t+.15,-23,'botão')
        elif g['k']=='r': sino(t+.1,-20,s['id'])
        elif g['k']=='g': poe(toques[s['id']%9],t+.1,-20,'placar');poe(toques[(s['id']+2)%9],t+.22,-22,'placar')
    if s['tipo']=='img' and s['src'] in C.get('sons',{}):
        a,b,c=C['sons'][s['src']]
        if t-ult>20: poe(env(filt(F(a,0,c),200),.02,.3),t+.1,b,s['src']);ult=t
for e in json.load(open('eventos.json'))['eventos']:
    s=next((s for s in L if s['ini']<=e['t']<s['fim']),None)
    if not s or s['tipo']!='motor': continue
    z+=1
    if e['op']=='tap': poe(toques[z%9],e['t']+.05,-25-(z%3),'toque')
    elif e['op']=='tog': poe(trava,e['t']+.1,-25,'chave')
# --- música: baixa sob a voz, muda de trecho em cada parte, para no gancho
D=N/SR;M=ler(NU+'/mus/'+C.get('musica','I_Can_Feel_it_Coming.mp3'));M=filt(M,45,None);m=np.zeros((N,2),np.float32)
part=[0]+[T[str(p)]['ini']-.4 for p in C['partes']]+[D];g=np.zeros(N,np.float32)
niv=C.get('mus_db',-16.5)
for a,b in zip(part,part[1:]):
    p=int(a*SR);q=int(b*SR);x=0;k=0
    while p<q:              # emenda o fim com o começo em 3 s
        w=min(len(M),q-p);y=M[:w].copy();f=min(3*SR,w//3)
        if k: y[:f]*=np.linspace(0,1,f)[:,None]**.5
        if w==len(M): y[-f:]*=np.linspace(1,0,f)[:,None]**.5
        m[p:p+w]+=y;p+=w-f if w==len(M) else w;k+=1
    q0=int(a*SR);seg=np.ones(q-q0,np.float32);f=int(1.2*SR);seg[:f//2]*=np.linspace(0,1,f//2);seg[-f:]*=np.linspace(1,0,f);g[q0:q]=seg
g*=db(niv)
sec=np.interp(np.arange(N,dtype=np.float32)/SR,[0,200,260,D-60,D-30,D],[1,1,.62,.62,1,1]).astype(np.float32);g*=sec;del sec      # depois da abertura a música fica mais baixa
for n in C.get('silencio',[6]):
    t=T[str(n)]['ini'];p=int((t-.4)*SR);q=int((t+.6)*SR);r=int((t+1.6)*SR);g[p:p+int(.3*SR)]*=np.linspace(1,0,int(.3*SR));g[p+int(.3*SR):q]=0;g[q:r]*=np.linspace(0,1,r-q)
# nível da voz medido a cada 10 ms (o vídeo inteiro não cabe na memória em 48 kHz com fft)
q=480;ne=N//q;e=np.sqrt(np.convolve((v[:ne*q].reshape(ne,q)**2).mean(1),np.ones(20)/20,'same'))
du=np.convolve(1-.42*np.clip(e/db(-24),0,1),np.ones(15)/15,'same').astype(np.float32)
nv=lambda x:10*np.log10(np.mean([float((x[i:i+SR*60]**2).mean()) for i in range(0,N,SR*60)])+1e-18)
for i in range(0,N,SR*60):
    j=min(N,i+SR*60);m[i:j]*=(g[i:j]*np.interp(np.arange(i,j)/q-.5,np.arange(ne),du))[:,None].astype(np.float32)
print('voz',round(nv(v),1),'mus',round(nv(m),1),'amb',round(nv(am),1),'fx',round(nv(fx),1),'efeitos',len(LOG))
m+=fx;del fx;m+=am;del am;m+=v[:,None];mix=m
sf.write('mix_cru.wav',mix,SR,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i mix_cru.wav -af alimiter=limit=0.84:level=0:attack=3:release=60 -ar 48000 mix.wav',shell=True,check=True)
print(subprocess.run('ffmpeg -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|LRA:|Peak:" | tail -3',shell=True,capture_output=True,text=True).stdout)
os.remove('mix_cru.wav')
