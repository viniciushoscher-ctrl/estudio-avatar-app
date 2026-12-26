"""lista os trechos de celular com os eventos que caem em cada um (para escrever ajuste.json)"""
import json
L=json.load(open('shots.json'));E=json.load(open('eventos.json'))['eventos'];M=[s for s in L if s['tipo']=='motor']
for s in M: s['k']=[]
for e in E:
    if e['op'] in('pill','card','crum','focu'): continue
    c=[s for s in M if s['ini']-6<=e['t']<s['fim']+8]
    if c: min(c,key=lambda s:0 if s['ini']<=e['t']<s['fim'] else min(abs(s['ini']-e['t']),abs(e['t']-s['fim'])))['k'].append(f"{e['t']:.1f}{e['op'][:4]}:{str(e.get('s') or e.get('l') or '')[:14]}")
print('\n'.join(f"{s['id']} {s['ini']:.1f}-{s['fim']:.1f} {' '.join(s['k'])}" for s in M))
