"""python poe_linhas.py NN novas.json: põe falas novas no meio de um roteiro já narrado e renumera tudo (roteiro, plano.txt, config, listas, linhas/).
novas.json: [[depois_da_linha, "[tags] texto", "plano"], ...] na numeração ANTIGA. Depois: narrar_lote.py (só as que faltam), voz.py, audio.py, plano.py."""
import sys,json,re,os,shutil
V=sys.argv[1];N=json.load(open(sys.argv[2]));RT=f'/home/user/estudio-avatar-app/walt/video{V}/roteiro.txt'
L=[l for l in open(RT,encoding='utf-8').read().splitlines() if l.strip()];O=[];M={};novas=[]
for n,l in enumerate(L,1):
    O.append(l);M[n]=len(O)
    for d,t,p in N:
        if d==n: O.append(t);novas.append((len(O),p))
print('novas:',[a for a,_ in novas])
for f in(RT,'plano.txt','config.json','listas.json'): shutil.copy(f,f'/tmp/{os.path.basename(f)}.antes{V}')
open(RT,'w',encoding='utf-8').write('\n'.join(O)+'\n')
P=[re.sub(r'^(W?)(\d+)',lambda m:m[0] if m[0]=='W1' else m[1]+str(M[int(m[2])]),l.rstrip('\n'),count=1) for l in open('plano.txt',encoding='utf-8')]
P+=[f'{a} | {p}' for a,p in novas];P.sort(key=lambda l:(int(re.match(r'W?(\d+)',l)[1]),l[0]!='W'))
open('plano.txt','w',encoding='utf-8').write('\n'.join(P)+'\n')
C=json.load(open('config.json'));k=lambda d:{str(M[int(a)]):b for a,b in d.items()}
for c in('antes','no_lugar','capitulos','corta'): C[c]=k(C.get(c,{}))
C['partes']=[M[x] for x in C['partes']];C['silencio']=[M[x] for x in C['silencio']];C['fundos']=[[M[a],b] for a,b in C['fundos']]
json.dump(C,open('config.json','w'));json.dump(k(json.load(open('listas.json'))),open('listas.json','w'))
for a in sorted(M,reverse=True):
    x,y=f'linhas/fala-{a:03d}.wav',f'linhas/fala-{M[a]:03d}.wav'
    if x!=y and os.path.exists(x): assert not os.path.exists(y),y;os.rename(x,y)
if os.path.exists('palavras.json'):                    # voz já processada: mesma mudança de número
    T=json.load(open('palavras.json'));U={c:v for c,v in T.items() if c[0]!='n'}
    for a in sorted(M,reverse=True):
        x,y=f'n{a:03d}',f'n{M[a]:03d}'
        if x in T: U[y]=T[x]
        if x!=y and os.path.exists(f'voz/{x}.wav'): os.rename(f'voz/{x}.wav',f'voz/{y}.wav')
    json.dump(U,open('palavras.json','w'))
