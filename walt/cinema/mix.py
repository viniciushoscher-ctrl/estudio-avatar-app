"""voz + ambiente + efeitos reais (FSD50K, CC0) + música (Kevin MacLeod, CC BY 4.0). Níveis em dB relativos à voz (~-17 LUFS)."""
import json,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;S={s['id']:s for s in json.load(open('shots.json'))};L=list(S.values());T=json.load(open('tempos.json'))
v,_=sf.read('voz.wav',dtype='float32');N=int((L[-1]['fim']+.05)*SR);v=np.pad(v,(0,max(0,N-len(v))))[:N]
def ler(p,ini=0,d=None):
    c=['ffmpeg','-v','quiet','-ss',str(ini)]+(['-t',str(d)] if d else [])+['-i',p,'-ac','2','-ar','48000','-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
db=lambda x:10**(x/20)
def filt(x,lo=None,hi=None):
    if lo: x=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),x,axis=0)
    if hi: x=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),x,axis=0)
    return x.astype(np.float32)
def pico(x,d): return x*(db(d)/(np.abs(x).max()+1e-9))
def env(x,a=.004,r=.05):
    n,m=int(a*SR),int(r*SR);x=x.copy();x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=np.linspace(1,0,m)[:,None];return x
rng=np.random.default_rng(3);ir=np.exp(-np.linspace(0,7,int(1.1*SR)))[:,None]*rng.normal(0,1,(int(1.1*SR),2));ir=filt(ir,200,5000);ir/=np.sqrt((ir**2).sum(0))
def rev(x,q=.25):
    y=np.pad(x,((0,int(1.1*SR)),(0,0)));w=np.stack([fftconvolve(x[:,c],ir[:,c]) for c in (0,1)],1)[:len(y)];y[:len(w)]+=q*w;return y
fx=np.zeros((N,2),np.float32);am=np.zeros((N,2),np.float32)
LOG=[]
def poe(x,t,d,nome='',bus=fx,pan=0):
    x=pico(x,d);x=x*np.array([1-max(0,pan),1+min(0,pan)],np.float32);a=int(t*SR)
    if a<0:x=x[-a:];a=0
    x=x[:max(0,N-a)];bus[a:a+len(x)]+=x;LOG.append((round(t,2),d,nome))
F=lambda i,ini=0,d=None:ler(f'sfx/{i}.wav',ini,d)
def grave(t,d,f0=62,dur=1.1):
    n=int(dur*SR);x=np.linspace(0,dur,n);f=f0*np.exp(-x*1.6)+30;w=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*4.2)
    y=np.stack([w,w],1).astype(np.float32);h=filt(F(332668),None,900);h=pico(h,-7);y[:len(h)]+=h[:n];poe(rev(env(y),.18),t,d,'impacto grave')
def riser(fim,dur,d):
    c=F(153404,0,dur)[::-1].copy();c=filt(c,250,9000);n=len(c);c*=np.linspace(0,1,n)[:,None]**1.6;c[-240:]*=np.linspace(1,0,240)[:,None];poe(c,fim-n/SR,d,'riser')
tap=[env(filt(F(428634,a,.09),300,7000),.002,.03) for a in (2.31,4.62,9.9,12.4)]
def melhor(x,j):   # começa no toque mais forte da gravação
    e=np.abs(x).max(1);i=int(np.argmax(e));return x[max(0,i-200):i+int(j*SR)]
TP=F(428634);toques=[]
e=np.abs(TP).max(1);e2=e.copy()
for _ in range(9):
    i=int(np.argmax(e2));toques.append(env(filt(TP[max(0,i-240):i+3600],250,8000),.002,.04));e2[max(0,i-24000):i+24000]=0
def amb(x,t0,t1,d,fi=.35,fo=.5):
    n=int((t1-t0+fo)*SR);r=np.sqrt((x**2).mean());k=int(np.ceil(n/max(1,len(x)-SR//2)));y=np.zeros((k*len(x),2),np.float32);h=SR//2;p=0;x=x.copy();x[:h]*=np.linspace(0,1,h)[:,None];x[-h:]*=np.linspace(1,0,h)[:,None]
    for _ in range(k): y[p:p+len(x)]+=x;p+=len(x)-h
    y=env(y[:n],fi,fo)*(db(d)/r);a=int(t0*SR);y=y[:max(0,N-a)];am[a:a+len(y)]+=y
bar=filt(F(260123),120,6500);gar=F(419471,0,12);rua=filt(F(425077),90,6000);trem=F(398683,5,6)
i=lambda k:S[k]['ini']
W=['402238','402204','402203','402209','402262','394103']
def whoosh(k,q,d): x=F(W[q]);e=np.abs(x).max(1);j=np.argmax(e)/SR;poe(filt(x,140,9000),i(k)-j+.03,d,'whoosh '+W[q])
# --- ambientes
for a,b in ((3,4),(10,13),(22,22),(28,28),(31,31),(35,37),(54,56)): amb(bar,i(a),S[b]['fim'],-37)
poe(filt(gar[int(1*SR):int(3*SR)],300),i(10)+.6,-24,'copos',am);poe(filt(gar[int(6*SR):int(8*SR)],300),i(28)+.9,-25,'copos',am);poe(filt(gar[int(8*SR):int(10*SR)],300),i(36)+.5,-26,'copos',am)
for a,b in ((1,1),(29,29),(32,32),(34,34),(38,38),(59,59),(61,61)): amb(rua,i(a),S[b]['fim'],-38)
amb(trem,i(33)-.1,S[33]['fim'],-33)
# --- abertura
grave(.1,-15);whoosh(1,4,-20);whoosh(2,3,-23)
whoosh(3,0,-19);whoosh(5,1,-20);whoosh(6,2,-21);whoosh(8,5,-21)
z=0
def teclas(k,d,ks=None):
    global z
    for t in ks or S[k]['tela']['ks']: poe(toques[z%9],i(k)+t,d-(z%3),'toque na tela');z+=1
teclas(4,-20)
f=S[5]['tela']['fake'];poe(rev(filt(F(332668),60,3500),.1),i(5)+f,-14,'carimbo FAKE')
lk=F(429144);poe(filt(F(432913),200),i(8)+.12,-22,'chave/trava')
poe(rev(filt(F(405705),50,2500),.12),i(9)+.35,-13,'tijolo')
# --- gancho
riser(i(13)-.12,2.1,-19);grave(i(13)+.06,-10,58,1.5);teclas(13,-18)
poe(filt(F(400115),300),i(16)+.6,-23,'moedas')
vib=filt(F(426615,.1,.55),90,4000);poe(env(vib,.01,.08),i(17)+1.28,-19,'celular vibra');poe(env(vib,.01,.08),i(17)+1.95,-21,'celular vibra')
riser(i(20)+.15,1.3,-25)
whoosh(24,3,-24)
# --- parte 1
grave(i(28)+.05,-17,50);whoosh(29,0,-22)
whoosh(33,2,-27)
sh=F(398412);poe(sh,i(36)+.7,-23,'obturador')
whoosh(38,1,-20);poe(env(filt(F(433673 if False else 411179),200),.002,.05),i(40)+1.62,-23,'senha trocada')
poe(toques[0],i(41)+.55,-20,'chave desliga');teclas(42,-24,[.8,.92,1.04,1.16,1.28,1.4]);poe(filt(F(400116) if False else F(400115),250)[::1],i(43)+.95,-22,'dinheiro sai');poe(filt(F(400115),500),i(43)+1.3,-25,'dinheiro sai')
grave(i(44)+.02,-19,46);
poe(rev(filt(F(432913),200),.3),i(48)+.35,-22,'chave de latão');teclas(49,-23)
# --- placar
for n,t in enumerate(S[52]['passo']): poe(toques[(n*2)%9],i(52)+t,-21,'placar')
poe(sh,i(52)+3.35,-20,'foto do placar')
teclas(53,-23)
riser(i(54)+.15,1.2,-24);grave(i(54)+.2,-12,54,1.3)
whoosh(58,5,-25);whoosh(61,4,-24)
def sino(t,d):
    n=int(1.6*SR);x=np.arange(n)/SR;y=np.zeros(n)
    for f0,a,at in ((783.99,.8,0),(1174.66,1,.11)):
        m=int(at*SR);q=x[:n-m];y[m:]+=a*(np.sin(2*np.pi*f0*q)*np.exp(-q*4.5)+.22*np.sin(2*np.pi*f0*3.93*q)*np.exp(-q*14))
    poe(rev(env(np.stack([y,y],1).astype(np.float32),.003,.2),.22),t,d,'proteção marcada')
poe(filt(F(432913),300),i(62)+.85,-24,'destrava');sino(i(64)+.92,-17)
# --- música: some no gancho e no "No.", abaixa sob a voz
m=ler('mus/I_Can_Feel_it_Coming.mp3',0,N/SR+2)[:N];m=np.pad(m,((0,N-len(m)),(0,0)));m=filt(m,45,None)
g=np.ones(N)*db(-15.5)
def rampa(t0,t1,a,b):
    p,q=int(t0*SR),int(t1*SR);g[p:q]*=np.linspace(a,b,q-p)
def corta(t0,t1,volta=.8): rampa(t0-.35,t0,1,0);g[int(t0*SR):int(t1*SR)]=0;rampa(t1,t1+volta,0,1)
g[:int(.6*SR)]*=np.linspace(.3,1,int(.6*SR));corta(i(13)-.12,i(13)+.12,.4);corta(i(54)+.1,i(54)+1.5,1.2);rampa(N/SR-1.2,N/SR-.02,1,0);g[int((N/SR-.02)*SR):]=0
e=np.sqrt(np.convolve(v**2,np.ones(9600)/9600,'same'));duck=1-.42*np.clip(e/db(-24),0,1);duck=np.convolve(duck,np.ones(7200)/7200,'same')
mus=m*(g*duck)[:,None]
vv=np.stack([v,v],1);mix=vv+fx+am+mus
def nivel(x): 
    r=np.sqrt((x**2).mean());return 20*np.log10(r+1e-9)
print('voz',round(nivel(vv),1),'mus',round(nivel(mus),1),'amb',round(nivel(am),1),'fx',round(nivel(fx),1),'pico',np.abs(mix).max())
sf.write('mix_cru.wav',mix,SR);sf.write('fx.wav',fx+am+mus,SR)
subprocess.run('ffmpeg -v error -y -i mix_cru.wav -af alimiter=limit=0.84:level=0:attack=3:release=60,volume=0.2dB,alimiter=limit=0.84:level=0 -ar 48000 mix.wav',shell=True,check=True)
print(subprocess.run('ffmpeg -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|LRA:|Peak:" | tail -3',shell=True,capture_output=True,text=True).stdout)
for x in sorted(LOG): print(*x)
