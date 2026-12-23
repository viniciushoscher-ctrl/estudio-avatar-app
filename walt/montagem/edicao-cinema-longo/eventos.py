"""eventos.py NN PASTA: eventos do iPhone com o primeiro 'show' 2 s antes (a tela não abre preta)."""
import json,sys
d=json.load(open(f'/home/user/prod/walt/motor-iphone/eventos-v{sys.argv[1]}.json'));e=next(x for x in d['eventos'] if x['op']=='show');print(e)
e['t']=max(0,e['t']-2);d['eventos'].sort(key=lambda x:x['t']);json.dump(d,open(f'{sys.argv[2]}/eventos.json','w'),ensure_ascii=False)
