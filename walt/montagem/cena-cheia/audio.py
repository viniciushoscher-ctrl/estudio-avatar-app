"""python audio.py NN: junta falas e clipes do Walt -> voz.wav, tempos.json"""
import json,numpy as np,soundfile as sf,sys,re
SR=48000;V=sys.argv[1];W=json.load(open('palavras.json'));C=json.load(open('config.json'))
R=[l for l in open(f'/home/user/estudio-avatar-app/walt/video{V}/roteiro.txt',encoding='utf-8').read().splitlines() if l.strip()]
def rms(x,h=480): n=len(x)//h; return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)+1e-12)
def limite(x,t,jan=.22):
    a=max(0,int((t-jan)*100));b=int((t+jan)*100);r=np.convolve(rms(x)[a:b],np.ones(3)/3,'same');return (a+int(np.argmin(r)))/100
def trecho(k,i=0,j=None,maxs=.34):
    x,_=sf.read(f'voz/{k}.wav',dtype='float32');w=W[k];j=len(w)-1 if j is None else j
    r=rms(x);lim=max(r.max()*.02,10**(-52/20));fala=np.where(r>lim)[0]
    t0=max(0,fala[0]/100-.05) if i==0 else limite(x,w[i][1])
    t1=min(len(x)/SR,fala[-1]/100+.12) if j==len(w)-1 else limite(x,(w[j][2]+w[j+1][1])/2)
    if k[0]=='w':   # o Walt não aparece parado antes nem depois da fala
        t0=max(0,w[i][1]-.12);t1=min(t1,w[j][2]+.35)
    a,b=int(t0*100),min(int(t1*100),len(r));keep=np.ones(b-a,bool);q=r[a:b]<=lim;s=None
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
        seg=x[(a+n)*480:(a+m)*480].copy();f=240
        if len(seg)>2*f: seg[:f]*=np.linspace(0,1,f);seg[-f:]*=np.linspace(1,0,f)
        for z in range(n,m): mp.append(cur/SR+(z-n)/100)
        out.append(seg);cur+=len(seg);n=m
    return np.concatenate(out),[(p[0],mp[min(len(mp)-1,max(0,int(p[1]*100)-a))]) for p in w[i:j+1]],t0,t1
SEQ=[]
def poe(nome,k,i=0,j=None,g=.3): SEQ.append((nome,k,i,j,g))
def clp(c):   # v04/fala-022#If~love: do "If" até o "love" (os dois opcionais)
    c,_,q=c.partition('#');q,_,z=q.partition('~');k='w'+c[-3:];i=acha(k,q) if q else 0
    return k,i,next(p for p,x in enumerate(W[k]) if p>=i and x[0].strip('.,?!').lower()==z.lower()) if z else None
def acha(k,t): return [p for p,x in enumerate(W[k]) if x[0].strip('.,?!').lower()==t.lower()][0]
for z,c in enumerate(C.get('abre',[])): c,_,q=c.partition('#');k='w'+c[-3:];poe(f'W1{"abc"[z] if z else ""}',k,acha(k,q) if q else 0,g=0 if not z else .25)
for n,l in enumerate(R,1):
    s=str(n);p=re.search(r'\[pausa: ([\d.]+)\]',l);pa=min(2.2,float(p[1])) if p else 0
    novo='[virada: nova parte' in l
    for z,c0 in enumerate(C['antes'].get(s,[])):
        c,_,q=c0.partition('#');k='w'+c[-3:]
        if n==C.get('eu'): poe(f'W{n}',k,acha(k,"I'm"),acha(k,'Walt'),.45)
        else: poe(f'W{n}{"abc"[z] if z else ""}',*clp(c0),g=.35)
    if s in C['no_lugar']:
        for z,c in enumerate(C['no_lugar'][s]): poe(f'{n}{"abc"[z] if z else ""}','w'+c[-3:],g=.35)
        continue
    i0=C.get('corta',{}).get(s,0);i0=acha(f'n{n:03d}',i0) if isinstance(i0,str) else i0
    poe(s,f'n{n:03d}',i0,None,max(pa,.7 if novo else .32) if n>1 else .15)
t=0;P=[];T={}
for nome,k,i,j,g in SEQ:
    y,tw,a,b=trecho(k,i,j,9 if k[0]=='w' else .34);t+=g;P.append((t,y))
    T[nome]={'ini':round(t,3),'fim':round(t+len(y)/SR,3),'pal':[(w,round(t+x,3)) for w,x in tw],'chave':k,'src':[a,b]};t+=len(y)/SR
v=np.zeros(int((t+3)*SR),np.float32)
for a,y in P: v[int(a*SR):int(a*SR)+len(y)]+=y
sf.write('voz.wav',v,SR);json.dump(T,open('tempos.json','w'));print('dur',round(t/60,2),'min',len(SEQ),'falas')
