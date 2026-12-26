"""Junta falas e clipes na ordem do plano, encurta pausas longas da narração (nunca nos clipes). Usa voz/ e palavras.json da pasta atual."""
import json,re,numpy as np,soundfile as sf
SR=48000;W=json.load(open('palavras.json'))
arq=lambda k:'voz/'+k.replace('/','-')+'.wav'
def rms(x,h=480): n=len(x)//h; return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)+1e-12)
def limite(x,t,jan=.22):
    a=max(0,int((t-jan)*100));r=rms(x)[a:int((t+jan)*100)];r=np.convolve(r,np.ones(3)/3,'same');return (a+int(np.argmin(r)))/100
def trecho(k,i=0,j=None,maxs=.36):
    x,_=sf.read(arq(k),dtype='float32');w=W[k]['p'];j=len(w)-1 if j is None else j
    r=rms(x);lim=max(r.max()*.02,10**(-52/20));f=np.where(r>lim)[0]
    t0=max(0,f[0]/100-.05) if i==0 else limite(x,w[i][1]);t1=min(len(x)/SR,f[-1]/100+.12) if j==len(w)-1 else limite(x,(w[j][2]+w[j+1][1])/2)
    a,b=int(t0*100),int(t1*100);keep=np.ones(b-a,bool);q=r[a:b]<=lim;s=None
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
        g=x[(a+n)*480:(a+m)*480].copy();fd=240
        if len(g)>2*fd: g[:fd]*=np.linspace(0,1,fd);g[-fd:]*=np.linspace(1,0,fd)
        mp+=[cur/SR+(z-n)/100 for z in range(n,m)];out.append(g);cur+=len(g);n=m
    return np.concatenate(out),[(p[0],mp[min(len(mp)-1,max(0,int(p[1]*100)-a))]) for p in w[i:j+1]],t0,t1
def monta(SEQ,fimextra=1.6):
    """SEQ: (nome, chave, palavra ini, palavra fim, silêncio antes, silêncio depois)"""
    t=0;P=[];T={}
    for nome,k,i,j,g,d in SEQ:
        if k.startswith('sub/'): y,_=sf.read(arq(k),dtype='float32');tw=[(w,x) for w,x,_ in W[k]['p']];a,b=0.,len(y)/SR     # pedido de inscrição: som inteiro, preso à imagem
        else: y,tw,a,b=trecho(k,i,j,9 if '/' in k else .36)
        t+=g;P.append((t,y));T[nome]={'ini':round(t,3),'fim':round(t+len(y)/SR,3),'pal':[(w,round(t+x,3)) for w,x in tw],'chave':k,'src':[a,b]};t+=len(y)/SR+d
    v=np.zeros(int((t+fimextra)*SR),np.float32)
    for a,y in P: v[int(a*SR):int(a*SR)+len(y)]+=y
    sf.write('voz.wav',v,SR);json.dump(T,open('tempos.json','w'));return T
