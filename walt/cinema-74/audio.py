import json,numpy as np,soundfile as sf
SR=48000;W=json.load(open('palavras.json'))
def rms(x,h=480): n=len(x)//h; return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)+1e-12)
def limite(x,t,jan=.22):   # ponto mais quieto perto de t
    a=max(0,int((t-jan)*100));b=int((t+jan)*100);r=rms(x)[a:b]
    r=np.convolve(r,np.ones(3)/3,'same');return (a+int(np.argmin(r)))/100
def trecho(k,i=0,j=None,maxs=.34,mant=()):
    """palavras i..j (inclusive) da fala k, silêncios encurtados; devolve som e tempos das palavras"""
    x,_=sf.read(f'voz/{k}.wav',dtype='float32');w=W[k];j=len(w)-1 if j is None else j
    r=rms(x);lim=max(r.max()*.02,10**(-52/20));fala=np.where(r>lim)[0]
    t0=max(0,fala[0]/100-.05) if i==0 else limite(x,w[i][1])
    t1=min(len(x)/SR,fala[-1]/100+.12) if j==len(w)-1 else limite(x,(w[j][2]+w[j+1][1])/2)
    a,b=int(t0*100),int(t1*100);keep=np.ones(b-a,bool);q=r[a:b]<=lim;s=None
    for n in range(b-a+1):
        on=n<b-a and q[n]
        if on and s is None:s=n
        if not on and s is not None:
            L=(n-s)/100
            if L>maxs: m=int(maxs*50);keep[s+m:n-m]=False
            s=None
    # corta em blocos de 10 ms com rampas curtas nas emendas
    out=[];mp=[];cur=0;n=0
    while n<b-a:
        if not keep[n]: mp.append(cur/SR);n+=1;continue
        m=n
        while m<b-a and keep[m]: m+=1
        seg=x[(a+n)*480:(a+m)*480].copy();f=240
        if len(seg)>2*f: seg[:f]*=np.linspace(0,1,f);seg[-f:]*=np.linspace(1,0,f)
        for z in range(n,m): mp.append(cur/SR+(z-n)/100)
        out.append(seg);cur+=len(seg);n=m
    y=np.concatenate(out)
    tw=[(p[0],mp[min(len(mp)-1,max(0,int(p[1]*100)-a))]) for p in w[i:j+1]]
    return y,tw,t0,t1
# (nome, chave, palavra inicial, final, silêncio antes)
def ix(k,txt,n=0):
    c=[p for p,x in enumerate(W[k]) if x[0].strip('.,?!').lower()==txt.lower()];return c[n]
SEQ=[('a_walt','w101',0,ix('w101','you'),0),
('n01','n01',0,None,.10),('n02','n02',0,None,.30),('n03','n03',0,None,.28),('n04','n04',0,None,.28),('n05','n05',0,None,.28),
('n06a','n06',0,ix('n06','phone',1),.32),('n06b','n06',ix('n06','phone',1)+1,None,.65),
('n07a','n07',0,ix('n07','apple',1),.45),('walt_panico','w070',0,None,.22),('n07b','n07',ix('n07','apple',1)+1,None,.25),
('walt_eu','w046',ix('w046',"I'm"),ix('w046','Walt'),.4),('n08','n08',ix('n08','From'),None,.15),('walt_devagar','w095',0,None,.25),
('n09','n09',0,None,.45),('n10','n10',0,None,.3),('n11','n11',0,None,.3),('n12','n12',0,None,.35),('walt_sei','w001',ix('w001','I'),None,.3),
('n13','n13',0,None,.3),('n14','n14',0,None,.35),('n15','n15',0,None,.4),
('walt_regra','w080',0,ix('w080','keep'),.35),('n18','n18',ix('n18','Your'),None,.2),('n19','n19',0,None,.3)]
# --- minuto 3 em diante: pausas mais longas (público 65+)
PAU={31:.8,125:.5,'w030':5.2,'w031':5.0,'w033':4.4}          # silêncio antes da fala
CLA={20:0}
def resto():
    out=[]
    add=lambda k,g=.5,i=0,j=None,nome=None:out.append((nome or k,k,i,j,g))
    W1={22:['w060','w097'],26:['w103'],30:['w030'],32:['x1'],38:['w031'],48:['x2'],55:['w033'],63:['w088'],64:['w085'],67:['w043'],68:['x3','w014'],89:['x4'],78:['w081'],82:['w059'],86:['w034'],88:['w099'],91:['w032'],96:['w005'],99:['w044'],104:['x5'],109:['w012'],132:['w111'],135:['w112','w022']}
    for n in range(20,136):
        if n in (23,69): pass
        else:
            g=PAU.get(n,.62)
            if n in PARTE: g=1.25
            add(f'n{n:02d}',g)
        for c in W1.get(n,[]):
            j=None;i=0
            if c=='w030': j=ix('w030','go');  out.append((c,c,0,j,PAU[c]));continue
            if c=='w112': i=ix('w112','Let')
            out.append((c,c,i,j,1.1 if c=='x3' else PAU.get(c,.5)))
    return out
PARTE={25,41,51,62,71,76,90,96,105,110,117,124}
VELHAS={x[0] for x in SEQ}
SEQ+=resto()
def monta():
    t=0;P=[];T={};seg={}
    for nome,k,i,j,g in SEQ:
        y,tw,a,b=trecho(k,i,j,9 if k[0]=='w' else (.34 if nome in VELHAS else .62));t+=g;P.append((t,y));T[nome]={'ini':round(t,3),'fim':round(t+len(y)/SR,3),'pal':[(w,round(t+x,3)) for w,x in tw],'chave':k,'src':[a,b]};t+=len(y)/SR
    v=np.zeros(int((t+2)*SR),np.float32)
    for a,y in P: v[int(a*SR):int(a*SR)+len(y)]+=y
    return v,T,t
if __name__=='__main__':
    v,T,t=monta();sf.write('voz.wav',v,SR);json.dump(T,open('tempos.json','w'))
    for n,d in T.items(): print(n,d['ini'],d['fim'],' '.join(f'{w}@{x-d["ini"]:.1f}' for w,x in d['pal']))
