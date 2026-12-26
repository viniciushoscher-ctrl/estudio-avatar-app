# depois do plano.py: junta planos curtos demais e deixa o QR 6 s na tela (acha cada plano pelo tempo)
import json
s=json.load(open('shots.json'))
def em(t): return next(i for i,x in enumerate(s) if x['ini']<=t+.02<x['fim'])
def junta(t):                       # some com o plano que começa em t; o anterior dura até o fim dele
    i=em(t);s[i-1]['fim']=s[i]['fim'];s.pop(i)
def corte(t,novo): i=em(t);s[i-1]['fim']=s[i]['ini']=novo
junta(1716.6);junta(1771.12);junta(991.88)
i=em(1069.0);s[i+1]['ini']=s[i]['ini'];s.pop(i)
corte(359.88,359.12);corte(1746.36,1746.92)
q=next(i for i,x in enumerate(s) if x['tipo']=='carta' and x['g'].get('k')=='q');s[q]['fim']=s[q+1]['ini']=round(s[q]['ini']+6,2)
for i,x in enumerate(s): x['id']=i
assert all(abs(a['fim']-b['ini'])<1e-6 for a,b in zip(s,s[1:])) and all(x['fim']-x['ini']>.4 for x in s)
json.dump(s,open('shots.json','w'),ensure_ascii=False);print(len(s))
