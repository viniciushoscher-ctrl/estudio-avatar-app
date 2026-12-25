"""mix2.py (na pasta do vídeo): voz + efeitos reais (FSD50K, CC0) + música (Kevin MacLeod, CC BY 4.0), tudo tirado do shots.json e das marcas [sfx:] do roteiro.
Uso: mix2.py NN musica1,musica2,...   -> mix.wav e creditos-musica.txt"""
import json,subprocess,re,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
C='/home/user/cine/';NN=sys.argv[1];MUS=sys.argv[2].split(',')
SR=48000;L=json.load(open('shots.json'));T=json.load(open('tempos.json'))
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
fx=np.zeros((N,2),np.float32);LOG=[];_f={}
def F(i,ini=0,d=None):
    k=(i,ini,d)
    if k not in _f: _f[k]=ler(f'{C}sfx/{i}.wav',ini,d)
    return _f[k]
def poe(x,t,d,nome=''):
    x=x*(db(d)/(np.abs(x).max()+1e-9));a=int(t*SR)
    if a<0:x=x[-a:];a=0
    x=x[:max(0,N-a)];fx[a:a+len(x)]+=x;LOG.append((round(t,2),d,nome))
def grave(t,d,f0=58,dur=1.2):
    n=int(dur*SR);x=np.linspace(0,dur,n);f=f0*np.exp(-x*1.6)+30;w=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*4.2)
    y=np.stack([w,w],1).astype(np.float32);h=filt(F('332668'),None,900);h=h*(db(-7)/np.abs(h).max());y[:len(h)]+=h[:n];poe(rev(env(y),.18),t,d,'impacto')
def riser(fim,dur,d):
    c=F('153404',0,dur)[::-1].copy();c=filt(c,250,9000);n=len(c);c*=np.linspace(0,1,n)[:,None]**1.6;c[-240:]*=np.linspace(1,0,240)[:,None];poe(c,fim-n/SR,d,'riser')
TP=F('428634');toques=[];e2=np.abs(TP).max(1).copy()
for _ in range(9):
    i=int(np.argmax(e2));toques.append(env(filt(TP[max(0,i-240):i+3600],250,8000),.002,.04));e2[max(0,i-24000):i+24000]=0
z=0
def toque(t,d=-22):
    global z;poe(toques[z%9],t,d-(z%3),'toque');z+=1
WH=['402238','402204','402203','402209','402262','394103'];wi=0
def whoosh(t,d):
    global wi;x=F(WH[wi%6]);wi+=1;j=np.argmax(np.abs(x).max(1))/SR;poe(filt(x,140,9000),t-j+.03,d,'whoosh')
def sino(t,d):
    n=int(1.6*SR);x=np.arange(n)/SR;y=np.zeros(n)
    for f0,a,at in ((783.99,.8,0),(1174.66,1,.11)):
        m=int(at*SR);q=x[:n-m];y[m:]+=a*(np.sin(2*np.pi*f0*q)*np.exp(-q*4.5)+.22*np.sin(2*np.pi*f0*3.93*q)*np.exp(-q*14))
    poe(rev(env(np.stack([y,y],1).astype(np.float32),.003,.2),.22),t,d,'sino')
vib=env(filt(F('426615',.1,.55),90,4000),.01,.08)
def vibra(t,ate,d=-20,mx=2):
    for q in range(mx):
        if t+q*.95+.5<ate: poe(vib,t+q*.95,d-q*2,'vibra')
def papel(t,d=-23): poe(filt(F('402209'),900,7000),t+.02,d,'papel');poe(rev(filt(F('405705'),60,1800),.08),t+.3,d-3,'cartão na mesa')
def carimbo(t): poe(rev(filt(F('332668'),60,3500),.1),t,-15,'carimbo')
def chave(t,d=-22): poe(filt(F('432913'),200),t,d,'trava')
def moedas(t,d=-23): poe(filt(F('400115'),300),t,d,'moedas')
def rebob(t,d,v):
    # fita voltando: motor que acelera, com trepidação e chiado
    n=int(d*SR);x=np.arange(n)/SR;f=520+900*np.minimum(1,x/.35)+60*np.sin(2*np.pi*13*x);w=np.sin(2*np.pi*np.cumsum(f)/SR);w=.45*w+.3*np.sign(w)*.5
    r=filt(rng.normal(0,1,(n,2)).astype(np.float32),1800,7000);y=(w[:,None]*.6+r*.35)*(.55+.45*np.sign(np.sin(2*np.pi*21*x)))[:,None];poe(env(filt(y.astype(np.float32),300,6000),.02,.09),t,v,'fita voltando')
def desliga(t): toque(t,-19);poe(rev(env(filt(F('411179'),200),.002,.05),.1),t+.14,-23,'desligou')
R=[l for l in open(f'/home/user/prod/walt/video{NN}/roteiro.txt',encoding='utf-8').read().splitlines() if l.strip()]
SIL=next((f'{n:03d}' for n,l in enumerate(R,1) if '[pausa' in l),'006');G0=None   # gancho: 1ª linha com riser
for n,l in enumerate(R,1):
    m=re.search(r'\[sfx:\s*([\w-]+)',l);k=f'{n:03d}'
    if not m or k not in T: continue
    s=m[1];t=T[k]['ini']
    if s=='riser' and G0 is None: G0=t;riser(t-.08,2.0,-19);grave(t+.02,-11,56,1.5)
    elif s=='riser': riser(t,1.6,-22);grave(t+.02,-15)
    elif s=='swell': riser(t,1.8,-24)
    elif s=='hit': grave(t,-15)
    elif s=='heartbeat': grave(t-.05,-17,48,.5);grave(t+.3,-20,44,.5)
    elif s=='scratch': riser(t,.7,-25);whoosh(t,-21)
    elif s=='lock': chave(t)
    elif s=='buzz': vibra(t,t+3,-21)
    elif s=='cash': moedas(t)
    elif s=='ding': sino(t,-22)
    elif s=='whoosh': whoosh(t,-20)
    else: toque(t,-23)
ant=-9
for s in L:
    t=s['ini'];q=s.get('sub',0)
    if s['tipo']=='fone' and not q:
        o=s['tela'];k=o['tela']
        if k in('liga','lock'): vibra(t+.1,s['fim'])
        elif k=='emc': (desliga(t+o['fim']) if isinstance(o.get('fim'),(int,float)) and o['fim']<90 else whoosh(t,-26))
        elif k=='sms': poe(env(vib,.01,.08),t+.05,-24,'mensagem')
        elif k=='web': sino(t+.1,-25);sino(t+.8,-27)
        elif k=='senha': [toque(t+x) for x in o['ks'] if x<s['fim']-t]
        if isinstance(o.get('fake'),(int,float)) and o['fake']<90: carimbo(t+o['fake'])
        for r in o.get('resp',[]): toque(t+r[0],-22)
    elif s['tipo']=='graf':
        sm=s.get('som')
        for a,o in s['est']:
            if o['k']=='ficha': papel(t+a)
            elif o['k']=='selo': carimbo(t+a);grave(t+a,-19)
            elif sm=='grave': grave(t+a,-17)
            elif sm=='ding': sino(t+a,-21)
            elif sm=='toques': toque(t+a,-19)
    elif s.get('modo')=='rew' and not q: rebob(t,min(1.5,s['fim']-t),-21)
    elif s.get('modo')=='pausa' and not q: chave(t,-22)
    elif s['tipo']=='img' and not q:
        num=any('<i>' in x['html'] for x in s['txt'])
        if num: grave(t,-19,50);whoosh(t,-21)
        elif t-ant>7: whoosh(t,-27)      # um corte com ar de vez em quando, não em todos
        else: continue
    else: continue
    ant=t
# toques na tela dos Ajustes
import os
if os.path.exists('eventos.json'):
    pc=[(s['ini'],s['fim']) for s in L if s.get('palco')]
    for e in json.load(open('eventos.json'))['eventos']:
        if e['op'] in('tap','tog') and any(a<=e['t']<b for a,b in pc): toque(e['t'],-21)
# música: uma faixa por bloco, troca com fusão; some no gancho e nas viradas fortes
mus=np.zeros((N,2),np.float32);p=0;i=0;usadas=[]
def norm(x): r=np.sqrt((x**2).mean());return x*(db(-20)/r)
while p<N:
    m=norm(filt(ler(f'{C}mus/{MUS[i%len(MUS)]}.mp3'),45));usadas.append((MUS[i%len(MUS)],p/SR));i+=1
    e=np.sqrt((m**2).mean(1));vivo=np.where(np.convolve(e[::480],np.ones(50)/50,'same')>db(-45))[0];m=m[vivo[0]*480:vivo[-1]*480]
    m=env(m,1.5,3.5)[:N-p];mus[p:p+len(m)]+=m;p=N if p+len(m)>=N else p+max(SR,len(m)-3*SR)
g=np.ones(N,np.float32)*db(-13)
def corta(t0,t1,volta=.9):
    a,b,c,d=[max(0,min(N,int(x*SR))) for x in (t0-.35,t0,t1,t1+volta)];g[a:b]*=np.linspace(1,0,b-a);g[b:c]=0;g[c:d]*=np.linspace(0,1,d-c)
if G0: corta(G0-.1,G0+.15,.5);corta(T[SIL]['ini']-.55,T[SIL]['ini']+.05,.8)
for n,l in enumerate(R,1):
    if re.search(r'\[sfx: (hit|heartbeat|swell)',l) and f'{n:03d}' in T and n>8: t=T[f'{n:03d}']['ini'];corta(t-.2,t+1.6,1.6)
a=int(1.8*SR);g[-a:]*=np.linspace(1,0,a)
from scipy.ndimage import uniform_filter1d
e=np.sqrt(np.maximum(uniform_filter1d(v[::48]**2,200),0));duck=1-.48*np.clip(e/db(-24),0,1);duck=np.interp(np.arange(N),np.arange(len(duck))*48,uniform_filter1d(duck,150)).astype(np.float32)
g*=duck
for c in(0,1): mus[:,c]*=g
vv=v[:,None];mix=fx;NF=nivel(fx) if 0 else round(20*np.log10(float(np.sqrt((fx[::7]**2).mean()))+1e-9),1);mix+=mus;mix+=vv
nivel=lambda x:round(20*np.log10(np.sqrt((x[::7]**2).mean())+1e-9),1)
print('voz',nivel(vv),'música',nivel(mus),'efeitos',NF,len(LOG),'efeitos','pico',round(float(np.abs(mix).max()),2),usadas)
sf.write('mix_cru.wav',mix.astype(np.float32),SR)
subprocess.run('ffmpeg -v error -y -i mix_cru.wav -af loudnorm=I=-15:TP=-1.5:LRA=9:linear=true,alimiter=limit=0.84:level=0:attack=3:release=60 -ar 48000 mix.wav',shell=True,check=True)
print(subprocess.run('ffmpeg -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|LRA:|Peak:" | tail -3',shell=True,capture_output=True,text=True).stdout)
json.dump(LOG,open('efeitos.json','w'))
