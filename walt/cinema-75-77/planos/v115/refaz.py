"""Imagens refeitas do 115 (defeitos vistos nas folhas). Uso: refaz.py nome nome...: troca o texto em p.json e guarda o PNG ruim em img_ruins."""
import json
exec(open('/home/user/cine/planos/v115/prompts.py').read().split("P=dict(")[0])
Q=dict(
#+
)
import sys,os
D='/home/user/c115/';pj=json.load(open(D+'p.json'));os.makedirs(D+'img_ruins',exist_ok=True)
for k,v in Q.items(): pj[k]=[v[0]+v[1],v[2]] if len(v)>2 else v[0]+v[1]        # terceiro item: foto de referência
for k in sys.argv[1:]:
    if os.path.exists(D+f'img/{k}.png'): os.replace(D+f'img/{k}.png',D+f'img_ruins/{k}.png')
json.dump(pj,open(D+'p.json','w'),indent=0)
