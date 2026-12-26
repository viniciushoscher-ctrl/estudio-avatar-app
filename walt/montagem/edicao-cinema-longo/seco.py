"""seco.py NN: confere as âncoras de um plano sem precisar da voz (tempos estimados)."""
import sys,re,types,json
NN=sys.argv[1];sys.path.insert(0,'/home/user/cine')
FT={a+'/'+b:c for a,b,c in (x.split('\t')[:3] for x in open('/mnt/project-files/canal-walt/walt-clipes-videos-4-a-8/falas-texto.tsv',encoding='utf-8') if x.count('\t')>=2)}
L=[l for l in open(f'/home/user/prod/walt/video{NN}/roteiro.txt',encoding='utf-8').read().splitlines() if l.strip()]
nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower());pal=lambda t:[a for a in re.sub(r'\[[^\]]*\]','',t).replace('—',' ').split() if nz(a)]
W={f'{n:03d}':{'p':[[a,.36*i,.36*i+.3] for i,a in enumerate(pal(l))]} for n,l in enumerate(L,1)}
W.update({k:{'p':[[a,.36*i,.36*i+.3] for i,a in enumerate(pal(t))]} for k,t in FT.items()})
def monta(S,**k):
    t=0;T={}
    for nome,c,i,j,g,d in S:
        w=W[c]['p'];w=w[i:(j+1 if j is not None else None)];t+=g;z=w[0][1];T[nome]={'ini':t,'fim':t+w[-1][2]-z,'pal':[(a,t+b-z) for a,b,_ in w],'chave':c,'src':[0,1]};t=T[nome]['fim']+d
    return T
m=types.ModuleType('audio2');m.W=W;m.monta=monta;sys.modules['audio2']=m
import builtins;_o=builtins.open
def op(f,mode='r',*a,**k):
    if 'w' in mode and str(f) in('shots.json','pecas.json'): f='/tmp/seco-'+str(f)
    return _o(f,mode,*a,**k)
src=_o(f'/home/user/v{NN}/plano.py').read();g={'__name__':'x','open':op};import lib;lib.open=op;exec(compile(src,'plano','exec'),g)
