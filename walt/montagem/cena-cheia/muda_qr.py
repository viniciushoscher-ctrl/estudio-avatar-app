"""python muda_qr.py P A B [QR0] [corte=NOME:PALAVRA:NOVO]: leva o trecho [A,B) (fala + cartão do QR) para o instante P < A.
Nada é gerado de novo: move voz.wav, tempos, planos, eventos e os quadros do celular; a duração total não muda.
P, A e B são inícios de plano (B pode cair dentro do plano seguinte). QR0: instante (antigo) em que o QR deve entrar.
corte: divide uma fala; o começo dela, até antes de PALAVRA, vira a fala NOVO e anda junto. Imprime os planos a renderizar de novo."""
import sys,json,os,re,shutil,glob,numpy as np,soundfile as sf
C=json.load(open('config.json'));assert 'qr_movido' not in C,'já movido'
pos=[x for x in sys.argv[1:] if '=' not in x];P,A,B=map(float,pos[:3]);Q0=float(pos[3]) if len(pos)>3 else None
S=json.load(open('shots.json'));T=json.load(open('tempos.json'));E=json.load(open('eventos.json'));f=lambda t:round(t*25)
assert P<A<B and all(abs(x*25-f(x))<1e-6 for x in(P,A,B))
os.makedirs('antes_qr',exist_ok=True)
for x in('shots.json','tempos.json','eventos.json','config.json'): shutil.copy(x,'antes_qr/')
mv=lambda t:t-(A-P) if A<=t<B else t+(B-A) if P<=t<A else t
for x in sys.argv[1:]:
    if x.startswith('corte='):
        n,w,novo=x[6:].split(':');d=T[n];k=next(i for i,(p,_) in enumerate(d['pal']) if p==w);e=dict(d,fim=round(d['pal'][k-1][1]+.3,3),pal=d['pal'][:k]);e['txt']=' '.join(p for p,_ in e['pal'])
        d['ini']=d['pal'][k][1];d['pal']=d['pal'][k:];d['txt']=' '.join(p for p,_ in d['pal']);T[novo]=e
q=[i for i,s in enumerate(S) if s['tipo']=='carta' and s['g'].get('k')=='q' and A<=s['ini']<B]
if Q0: S[q[0]-1]['fim']=S[q[0]]['ini']=Q0
u=next(i for i,s in enumerate(S) if s['fim']>B+.001)          # plano em que B cai
refaz=[]
if abs(S[u]['ini']-B)>.001:                                      # o QR passava de B: o plano seguinte começa em B
    S[u]['fim']=B;S[u+1]['ini']=B;refaz+=[S[u+1]['id']] if S[u+1]['tipo']=='motor' else []
MK=lambda s:f"m{f(s['ini'])}_{f(s['fim']-s['ini'])}";mot=[]
i0=next(i for i,s in enumerate(S) if abs(s['ini']-P)<.001);ia=next(i for i,s in enumerate(S) if abs(s['ini']-A)<.001);ib=next(i for i,s in enumerate(S) if abs(s['ini']-B)<.001)
for i,s in enumerate(S):
    if i0<=i<ib:
        a=MK(s);n=f(s['fim'])-f(s['ini']);s['ini']=round(mv(s['ini']),2);s['fim']=round(s['ini']+n/25,2)
        if s['tipo']=='motor': mot.append((a,MK(s)))
S.sort(key=lambda s:s['ini'])
assert all(abs(a['fim']-b['ini'])<1e-6 for a,b in zip(S,S[1:]))
os.makedirs('fr/tmpq',exist_ok=True)
for a,_ in mot:
    for x in glob.glob(f'fr/{a}.json')+glob.glob(f'fr/{a}_*.png'): os.replace(x,'fr/tmpq/'+os.path.basename(x))
for a,b in mot:
    for x in glob.glob(f'fr/tmpq/{a}.json')+glob.glob(f'fr/tmpq/{a}_*.png'): os.replace(x,'fr/'+os.path.basename(x).replace(a,b,1))
for d in T.values():
    m=(d['ini']+d['fim'])/2;k=mv(m)-m
    if k: d['ini']=round(d['ini']+k,3);d['fim']=round(d['fim']+k,3);d['pal']=[(p,round(t+k,3)) for p,t in d['pal']]
T=dict(sorted(T.items(),key=lambda x:x[1]['ini']))
for e in E['eventos']: e['t']=round(mv(e['t']),2)
E['eventos'].sort(key=lambda e:e['t'])
v,sr=sf.read('voz.wav',dtype='float32');c=[int((x-.04)*sr) for x in(P,A,B)]
for x in c: print('nível no corte dB',round(20*np.log10(np.abs(v[x-240:x+240]).max()+1e-9)))
sf.write('voz.tmp.wav',np.concatenate([v[:c[0]],v[c[1]:c[2]],v[c[0]:c[1]],v[c[2]:]]),sr);os.replace('voz.tmp.wav','voz.wav')
C['qr_movido']=[P,A,B]
for n,o in(('shots',S),('tempos',T),('eventos',E),('config',C)): json.dump(o,open(n+'.json','w'))
qs=[s for s in S if s['tipo']=='carta' and s['g'].get('k')=='q'];print('QR',[(s['ini'],s['fim']) for s in qs])
ini,fim=i0//18*18,ib//18*18;fora=[]
if os.path.isdir('bl2160'):
    for b in range(max(0,(i0-1)//18*18),fim+1,18):
        for d in('bl2160','lv'):
            x=f'{d}/{b:04d}.mp4'
            if os.path.exists(x): os.makedirs('antes_qr/'+d,exist_ok=True);os.replace(x,'antes_qr/'+x);fora.append(x)
print('blocos a refazer',fora);print('motor de novo',refaz)
