import sys,os,numpy as np,soundfile as sf,subprocess,json,re
N=sys.argv[1];os.chdir(f'/home/user/va{N}');SR=48000
mus,p,g={'69':('I_Can_Feel_it_Coming',70.23,.894),'72':('At_Rest',74.59,.884)}[N];p=float(os.environ.get('POS',p))
src=open('/home/user/cine/mix2.py').read();a=src.index('def filt(');b=src.index('R=[l for l in open');NS=dict(__name__='m')
L=json.load(open('shots.json'));n=int(L[-1]['fim']*SR)
exec("import json,subprocess,re,sys,numpy as np,soundfile as sf\nfrom scipy.signal import butter,sosfilt,fftconvolve\nC='/home/user/cine/';SR=48000;N=%d\n"%n+src[src.index('def ler('):b],NS)
v,_=sf.read('voz.wav',dtype='float32');v=np.pad(v,(0,max(0,n-len(v))))[:n]
NS['whoosh'](.02,-20)
for s in L:
    t=s['ini']
    if s['tipo']=='fone': NS['vibra'](t+.1,s['fim'],mx=2 if N=='69' else 1)
    elif s['id']==L[-1]['id']: NS['whoosh'](t,-26)
x=NS['norm'](NS['filt'](NS['ler'](f'/home/user/cine/mus/{mus}.mp3'),45)) if 'norm' in NS else None
if x is None:
    x=NS['filt'](NS['ler'](f'/home/user/cine/mus/{mus}.mp3'),45);x=x*(10**(-1)/np.sqrt((x**2).mean()))
m=x[int(p*SR):int(p*SR)+n]
from scipy.ndimage import uniform_filter1d
db=lambda q:10**(q/20)
e=np.sqrt(np.maximum(uniform_filter1d(v[::48]**2,200),0));du=1-.48*np.clip(e/db(-24),0,1);du=np.interp(np.arange(n),np.arange(len(du))*48,uniform_filter1d(du,150))
gg=du*db(-13);q=int(.3*SR);gg[-q:]*=np.linspace(1,.25,q)
mix=(v[:,None]+m*gg[:,None]+NS['fx'])*g
print('pico',abs(mix).max(),'voz',20*np.log10(np.sqrt((v**2).mean())),'música',20*np.log10(np.sqrt(((m*gg[:,None])**2).mean())))
sf.write('cru.wav',mix.astype(np.float32),SR);subprocess.run('ffmpeg -v error -y -i cru.wav -af alimiter=limit=0.84:level=0:attack=3:release=60:latency=1 -ar 48000 mix.wav',shell=True,check=True)
