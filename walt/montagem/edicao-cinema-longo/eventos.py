"""eventos.py NN PASTA: eventos do iPhone com o primeiro 'show' 2 s antes (a tela não abre preta) e a tela inicial já no começo da cena."""
import json,sys
import os
v,p=sys.argv[1:3];d=json.load(open(f'/home/user/prod/walt/motor-iphone/eventos-v{v}.json'));E=d['eventos']
if os.path.exists(p+'/eventos_pl.json'): E=d['eventos']=json.load(open(p+'/eventos_pl.json'))   # tempos escritos no plano.py
e=next(x for x in E if x['op']=='show');print(e)
go=[x for x in E if x['op']=='show'];usa=any(s.get('palco') for s in json.load(open(p+'/shots.json')))
if usa and len(go)<2: sys.exit(f'ERRO: v{v} tem cenas de iPhone mas nenhuma tela; falta telas/v{v}.json no motor')
e['t']=max(0,e['t']-2)
for s in json.load(open(p+'/shots.json')):
    if s.get('palco'):
        for x in go:
            if x.get('s')=='home' and 0<x['t']-s['ini']<1.2: x['t']=s['ini']
E.sort(key=lambda x:x['t']);json.dump(d,open(f'{p}/eventos.json','w'),ensure_ascii=False)
