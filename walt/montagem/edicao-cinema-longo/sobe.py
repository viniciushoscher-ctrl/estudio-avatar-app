"""sobe.py PASTA: quando um toque abre uma tela nova, a câmera volta para o alto do iPhone (o conteúdo fica lá em cima)."""
import json,sys
p=sys.argv[1];ev=json.load(open(p+'/eventos.json'))['eventos']
for s in json.load(open(p+'/shots.json')):
    if not s.get('palco'): continue
    f=f"{p}/fr/y{s['id']}.json";y=json.load(open(f));m=0
    for e in ev:
        if e['op']=='show' and e.get('s')!='home' and s['ini']<=e['t']<s['fim']:
            i=round((e['t']-s['ini'])*25)+1
            for k in range(i,min(i+3,len(y))):
                if y[k] is None or k<i+2: y[k]=500.;m=1
    if m: json.dump(y,open(f,'w'));print('sobe',s['id'])
