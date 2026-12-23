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
    n,m=min(int(a*SR),len(x)//2),min(int(r*SR),len(x)//2);x=x.copy();x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=np.linspace(1,0,m)[:,None];return x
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
# --- do minuto 3 em diante: regras por tipo de cena
F2=lambda i,ini=0,d=None:ler(f'sfx2/{i}.wav',ini,d)
def ev(nome,i,x,dt,d): poe(env(x,.004,.12),S[i]['ini']+dt,d,nome)
lim_=lambda n:n.rstrip('xy') if n else n
AMB={}   # cena -> gravação de ambiente
def reg(x,d,*ns):
    for n in ns: AMB[n]=(x,d)
aer=filt(F(260123),200,3500);chuva=filt(F2(329760,6),200,6000);metro=filt(F2(187303),80,5000);passaros=filt(F2(344968),300,9000);carros=filt(F2(280204,4),70,4500);praca=filt(F2(251977),60,2200)
reg(rua,-38,'a20a','a28a','a37a','a37b','a29b','a41b','a42a','a46a','a57b','a67a','a96a','a121b','a132a','a132b','a132c','a10a','a112a')
reg(bar,-38,'a22a','a22b','a22c','s02_olha','s15_longe','s16_grupo','s09b_espreita','a49b','a110a','a106a','a105a')
reg(metro,-34,'a41c','a34a');reg(carros,-36,'a47a','a47b','a47c','a48a','a48b','a43b','a68a','a68b','a116b','a49a','a58b')
reg(passaros,-34,'a20b','a44a','a45a','a57a','a60a','a85a','a121a','a133a','a133b','a79a');reg(aer,-37,'a71a','a71b','a72a','a72b','a72c','a73a','a73b','a75b','a21b','a43a','a44b','a81a','a86a','a65b','a77a','a116a','a122a','a105c','s08_penhor')
reg(praca,-36,'a75a','a119b','a119a')
k=65
while k<len(L):
    s0=L[k];n=lim_(s0.get('src'));
    if n in AMB:
        x,d=AMB[n];j=k
        while j+1<len(L) and lim_(L[j+1].get('src')) in AMB and AMB[lim_(L[j+1]['src'])][0] is x: j+=1
        amb(x,s0['ini'],L[j]['fim'],d);k=j+1
    else: k+=1
vidro=melhor(F2(371786),2.4);zip_=F2(63516);tecl=filt(F2(417549),200,9000);lapis=filt(F2(335516),250,9000);moto=filt(F2(251969,1.2,4.5),60,6000);gaveta=F2(364106,0,1.1);porta=F2(152888,.6,1.2);trinco=F2(337153,3.8,2.2);moeda=F2(423342);papel=F2(270364,.4,1.6);cafe=F2(376862,1,2.2);relog=filt(F2(367688,2,5),400,9000);torc=filt(F2(397434,1,4),150,6000);passos=filt(F2(215990,1,3),150,7000);portat=F2(146204,0,2.5);campn=F2(383595)
EV={'a47b':('vidro',vidro,.12,-15),'a43a':('zíper',zip_,.7,-19),'a100a':('teclado',tecl[:int(3*SR)],.1,-22),'a64b':('teclado',tecl[int(5*SR):int(8*SR)],.1,-23),'a61a':('teclado',tecl[int(9*SR):int(12*SR)],.1,-23),'a78b':('teclado',tecl[int(12*SR):int(15*SR)],.2,-24),
'a41b':('moto',moto,0,-18),'a46a':('moto',moto,.6,-20),'a82a':('gaveta',gaveta,.5,-20),'a65c':('telefone no gancho',toques[2],.5,-18),'a114a':('porta',trinco,.1,-20),'a59a':('lápis',lapis,.6,-24),'a70b':('lápis',lapis,.5,-22),'a78c':('moeda',moeda,.35,-20),'a63b':('dinheiro',filt(F(400115),300),.3,-22),
'a85a':('envelope',papel,.4,-22),'a85b':('papel',papel,.2,-24),'a115a':('papel',papel,.5,-24),'a102a':('xícara',cafe,.5,-25),'a29a':('relógio',relog,.05,-24),'a105b':('show',torc,0,-24),'a48a':('porta-luvas',porta,.6,-20),'a80b':('cofre',rev(filt(F(405705),50,2500),.3),.3,-19),'a50a':('cadeado',filt(F(432913),200),.35,-21),
'a37a':('passos',passos,0,-24),'a132c':('passos',passos,.1,-22),'a71b':('carrinho/porta',portat,0,-26),'a103a':('caixa',papel,.4,-25),'s05b_tijolo':('tijolo',rev(filt(F(405705),50,2500),.12),.35,-15),'a13':(0,0,0,0),'a45a':('sino de bicicleta',campn,.5,-28),'a18':(0,0,0,0),'a118a':('peças',filt(gar[int(3*SR):int(4*SR)],600),.3,-26),'a109a':('lápis',lapis,.4,-25)}
usado={};wk=0;ultw=-9
for s0 in L[65:]:
    k=s0['id'];n=lim_(s0.get('src'));t=s0['ini'];txt=' '.join(x['html'] for x in s0.get('txt',[]))
    if '<i>PART' in txt: riser(t-.02,1.1,-26);grave(t+.04,-15,54);ultw=t
    if 'MYTH' in txt: grave(t+.05,-21,70,.8);ultw=t
    if n in EV and EV[n][0]:
        nm,x,dt,d=EV[n]
        if t-usado.get(nm,-99)>14: ev(nm,k,x,dt,d);usado[nm]=t
    if s0['tipo']=='img' and t-ultw>9 and n not in EV and '<i>' not in txt: whoosh(k,wk%6,-25-(wk%3));wk+=1;ultw=t
    q=s0.get('tela') or {}
    if q.get('tela')=='senha': teclas(k,-23,[x for x in q['ks'] if x<s0['fim']-t-.1])
    if q.get('fake') and q['fake']<s0['fim']-t: poe(rev(filt(F(332668),60,3500),.1),t+q['fake'],-15,'carimbo FAKE')
    for g in q.get('g',[]):
        for r in g['r']:
            if len(r.get('tg',[]))==3 and r['tg'][2]<s0['fim']-t: poe(toques[z%9],t+r['tg'][2],-20,'chave');z+=1
            if 'tap' in r: poe(toques[z%9],t+r['tap'],-21,'toque');z+=1
    if q.get('tela')=='mapa' and 'tap' in q: poe(toques[z%9],t+q['tap'],-21,'toque');z+=1
    if q.get('tela')=='centro' and q.get('av',99)<s0['fim']-t: poe(toques[z%9],t+q['av'],-20,'toque');z+=1
    if q.get('tela')=='menu': poe(toques[z%9],t+.2,-21,'toque');z+=1
    for x in q.get('n',[]): poe(env(vib,.01,.08),t+x['t'],-21,'celular vibra')
    if q.get('tela')=='naoabre' and q['em']<s0['fim']-t:
        for h in (0,.16): poe(env(filt(F(332668),60,700),.003,.1),t+q['em']+h,-22,'recusado')
    if q.get('tela') in('bancoface','pagar','restaura') and q.get('em',99)<s0['fim']-t: poe(filt(F(432913),300),t+q['em'],-25,'destrava')
    for j,x in enumerate(s0.get('passo',[])): sino(t+x,-20)
    if s0['tipo']=='recap' and s0['n']>0: poe(toques[(s0['n']*2)%9],t+.08,-20,'item')
    if s0['tipo']=='recap' and s0['n']==7: poe(sh,t+6.4,-20,'foto')
    if 'No.' in txt: grave(t+.1,-16,54)
# --- música por parte: some antes de cada parte nova e volta com outra faixa
FX=[('mus/I_Can_Feel_it_Coming',0,'n25'),('mus2/Interloper','n25','n41'),('mus2/Hidden_Agenda','n41','n51'),('mus2/Windswept','n51','n61'),('mus2/Echoes_of_Time_v2','n61','n71'),('mus2/Airport_Lounge','n71','x7'),('mus2/Crypto','x7','n90'),('mus2/Spy_Glass','n90','n96'),('mus2/Lightless_Dawn','n96','n105'),('mus2/Easy_Lemon','n105','n110'),('mus2/Investigations','n110','n117'),('mus2/Comfortable_Mystery_4','n117','n123'),('mus2/Perspectives','n123',None)]
x7=[s0['ini'] for s0 in L if s0.get('a')=='n75:now+-0.1'][0]
tt=lambda a:0 if a==0 else x7 if a=='x7' else N/SR if a is None else T[a]['ini']
m=np.zeros((N,2),np.float32);r0=None
for nome,a,b in FX:
    x=filt(ler(nome+'.mp3'),45,None);e=np.abs(x).max(1);x=x[int(np.argmax(e>.01)):]
    r=np.sqrt((x[:200*SR]**2).mean());r0=r0 or r
    if r<r0*1e9: x=x*(r0/r)
    A=int(tt(a)*SR);B=int((tt(b)-(1.6 if b else 0))*SR);n=B-A
    if len(x)<n:           # emenda com fusão de 3 s
        h=3*SR;y=x.copy();y[-h:]*=np.linspace(1,0,h)[:,None];z2=x.copy();z2[:h]*=np.linspace(0,1,h)[:,None];w=np.zeros((2*len(x)-h,2),np.float32);w[:len(x)]+=y;w[len(x)-h:]+=z2;x=w
    x=x[:n].copy();f=int(2.2*SR);x[-f:]*=np.linspace(1,0,f)[:,None]
    if A: x[:SR]*=np.linspace(0,1,SR)[:,None]
    m[A:A+len(x)]+=x
g=np.ones(N)*db(-15.5)
def rampa(t0,t1,a,b):
    p,q=int(t0*SR),int(t1*SR);g[p:q]*=np.linspace(a,b,q-p)
def corta(t0,t1,volta=.8): rampa(t0-.35,t0,1,0);g[int(t0*SR):int(t1*SR)]=0;rampa(t1,t1+volta,0,1)
g[:int(.6*SR)]*=np.linspace(.3,1,int(.6*SR));corta(i(13)-.12,i(13)+.12,.4);corta(i(54)+.1,i(54)+1.5,1.2)
for a in ('n61+8.7','n64+5.6','n111+4.1','n95+6.0'):
    k_,d_=a.split('+');t0=T[k_]['ini']+float(d_);corta(t0,t0+1.1,1.0)
e=np.sqrt(np.maximum(0,fftconvolve(v**2,np.ones(9600)/9600,'same')));duck=1-.42*np.clip(e/db(-24),0,1);duck=np.clip(fftconvolve(duck,np.ones(7200)/7200,'same'),.5,1)
mus=m*(g*duck)[:,None].astype(np.float32)
vv=np.stack([v,v],1);mix=vv+fx+am+mus
def nivel(x): 
    r=np.sqrt((x**2).mean());return 20*np.log10(r+1e-9)
print('voz',round(nivel(vv),1),'mus',round(nivel(mus),1),'amb',round(nivel(am),1),'fx',round(nivel(fx),1),'pico',np.abs(mix).max())
sf.write('mix_cru.wav',mix,SR);sf.write('fx.wav',fx+am+mus,SR)
subprocess.run('ffmpeg -v error -y -i mix_cru.wav -af alimiter=limit=0.84:level=0:attack=3:release=60,volume=0.2dB,alimiter=limit=0.84:level=0 -ar 48000 mix.wav',shell=True,check=True)
print(subprocess.run('ffmpeg -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|LRA:|Peak:" | tail -3',shell=True,capture_output=True,text=True).stdout)
open('fx.log','w').write('\n'.join(' '.join(map(str,x)) for x in sorted(LOG)))
