"""Põe em palavras.json o tempo das palavras do pedido de inscrição (sub/3), tirado da legenda do kit."""
import json,re
K='/mnt/project-files/canal-walt/producao/ferramentas/pedido-inscricao/sub-3.srt'
h=lambda s:sum(float(x)*m for x,m in zip(s.replace(',','.').split(':'),(3600,60,1)))
p=[]
for b in open(K,encoding='utf-8').read().strip().split('\n\n'):
    _,t,*x=b.splitlines();a,z=map(h,t.split(' --> '));w=' '.join(x).split();n=sum(map(len,w));c=0
    for q in w: p.append([q,round(a+(z-a)*c/n,2),round(a+(z-a)*(c+len(q))/n,2)]);c+=len(q)
W=json.load(open('palavras.json'));W['sub/3']=dict(t=' '.join(q[0] for q in p),p=p);json.dump(W,open('palavras.json','w'));print(len(p),'palavras no sub/3')
