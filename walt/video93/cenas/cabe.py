"""cabe.py: telas de TV com painel ou lista aparecem inteiras (sem zoom que corte a chave); lista os blocos que mudam"""
import json
L={'boost0','boost','stable','capstyle','speed','quality','menu','report','adopt','priv_on','priv_off','pic','timer','bt','reset','auto_on','auto_off','prev_on','prev_off','rail_set','rail_kid','rail_me','rail_sub','parent','clear','pause','unlink','link'}
S=json.load(open('shots.json'));B=json.load(open('blocos.json'));m=set()
for i,s in enumerate(S):
    if s['tipo']=='img' and s['src'][3:] in L and s['src'].startswith('tv_') and (s.get('z0',1)>1.02 or s['mov'] in('esq','dir')):
        s['z0']=1.0;s['mov']='lento' if s['mov']!='in' else 'in';m.add(next(a for a,b in B if a<=i<=b))
json.dump(S,open('shots.json','w'),ensure_ascii=False);json.dump(sorted(m),open('refazer.json','w'));print(sorted(m))
