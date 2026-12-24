import re
K='/mnt/project-files/canal-walt/producao/ferramentas/pedido-inscricao/';C=306.04;D=15.72
seg=lambda t:sum(float(p)*m for p,m in zip(t.replace(',','.').split(':'),(3600,60,1)))
def bl(f):
    r=[]
    for b in re.split(r'\n\s*\n',open(f,encoding='utf-8-sig').read().strip()):
        l=b.split('\n');i,g=l[1].split(' --> ');r.append((seg(i),seg(g),'\n'.join(l[2:])))
    return r
h=lambda s:(lambda q:f'{q//3600000:02d}:{q//60000%60:02d}:{q//1000%60:02d},{q%1000:03d}')(round(s*1000))
B=bl('saida/walt-v92.srt');A=[(i,min(f,C),t) for i,f,t in B if i<C-.05]
N=A+[(i+C,f+C,t) for i,f,t in bl(K+'sub-3.srt')]+[(i+D,f+D,t) for i,f,t in B if i>=C-.05]
for a,b in zip(N,N[1:]): assert a[1]<=b[0]+.001,(a,b)
open('final92.srt','w').write('\n'.join(f'{n}\n{h(i)} --> {h(f)}\n{t}\n' for n,(i,f,t) in enumerate(N,1)))
def anda(m):
    t=int(m[1])*60+int(m[2])
    if t<C-.5: return m[0]
    t=int(t+D);return f'{t//60}:{t%60:02d} '
x=open('saida/youtube-v92.md').read();x=re.sub(r'(?m)^(\d+):(\d\d) ',anda,x);x=re.sub(r'\*\*Duração.*','**Duração:** 30:49',x);open('final92.md','w').write(x)
i=len(A);print(len(N),N[i-1],N[i],N[i+3:i+6],N[-1])
