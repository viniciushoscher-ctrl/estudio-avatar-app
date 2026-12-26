"""insere.py NN ARQ: põe falas novas no meio do roteiro e renumera roteiro, plano, voz e conferência. ARQ define INS={linha:[texto]} e CEN={(linha,pos):'cenas'}"""
import re,json,os,sys
v,arq=sys.argv[1:3];exec(open(arq,encoding='utf-8').read());os.chdir(f'/home/user/v{v}')
P=f'/home/user/prod/walt/video{v}/roteiro.txt';PL=os.path.realpath('plano.py');L=[l for l in open(P).read().splitlines() if l.strip()]
assert not set(INS)&{None} and all(len(INS[k])==sum(1 for q in CEN if q[0]==k) for k in INS)
N=[];d={};nv={}
for n,l in enumerate(L,1):
    N.append(l);d[n]=len(N)
    for i,x in enumerate(INS.get(n,[])): N.append(x);nv[(n,i)]=len(N)
s=open(PL).read();sem=int(re.search(r'^SEM=(\d+)',s,flags=re.M)[1])
s=re.sub(r"^A\((\d+),",lambda m:f"A({d[int(m[1])]},",s,flags=re.M)
for nm in('ANTES','LUGAR'): s=re.sub(rf"^{nm}=\{{(.*)\}}$",lambda m:nm+'={'+re.sub(r"(\d+):\[",lambda q:f"{d[int(q[1])]}:[",m[1])+'}',s,flags=re.M)
s=re.sub(r'^SEM=\d+',f'SEM={d[sem]}',s,flags=re.M).replace(f"T['{sem-1:03d}']",f"T['{d[sem]-1:03d}']")
def fim(a): # fim da chamada A(a, ...): linha seguinte que não é continuação
    m=re.search(rf"^A\({a},.*\n(?: .*\n)*",s,flags=re.M);return m.end()
for k in sorted(CEN): p=fim(d[k[0]] if k[1]==0 else nv[(k[0],k[1]-1)]);s=s[:p]+f"A({nv[k]},{CEN[k]})\n"+s[p:]
for f in('palavras.json','confere.json'):
    if os.path.exists(f): T=json.load(open(f));json.dump({((f"{d[int(k)]:03d}" if f[0]=='p' else str(d[int(k)])) if k.isdigit() else k):x for k,x in T.items()},open(f,'w'))
for n in range(len(L),0,-1):
    for a,b in((f'linhas/fala-{n:03d}.wav',f'linhas/fala-{d[n]:03d}.wav'),(f'voz/{n:03d}.wav',f'voz/{d[n]:03d}.wav')):
        if a!=b and os.path.exists(a): os.rename(a,b)
open(PL,'w').write(s);open(P,'w').write('\n'.join(N)+'\n')
M=f'/home/user/prod/walt/video{v}/montagem.json'
if os.path.exists(M):
    J=json.load(open(M))
    for c in('antes','no_lugar'):
        if c in J: J[c]={str(d[int(k)]):x for k,x in J[c].items()}
    json.dump(J,open(M,'w'),ensure_ascii=False,indent=1)
print('LINHAS',*nv.values(),'palavras',sum(len(re.sub(r'\[[^\]]*\]','',x).split()) for x in N))
