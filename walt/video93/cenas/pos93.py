"""depois do plano.py: o QR entra 1,6 s antes, ainda na fala do Walt sobre a apostila (6 a 8 s na tela)"""
import json
S=json.load(open('shots.json'))
for a,b in zip(S,S[1:]):
    if b['tipo']=='carta' and b['g']['k']=='q' and a['tipo']=='walt':
        t=round((b['fim']-6.72)*25)/25
        if t<b['ini']: a['fim']=b['ini']=t
        print('QR',b['ini'],b['fim'])
json.dump(S,open('shots.json','w'))
