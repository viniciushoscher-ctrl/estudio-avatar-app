"""toques.py PASTA: diz se cada toque do iPhone cai dentro de uma cena em que o iPhone aparece, com folga."""
import json, sys
p = sys.argv[1]; S = json.load(open(f'{p}/shots.json')); E = json.load(open(f'{p}/eventos.json'))['eventos']
fone = [s for s in S if s['tipo'] in ('fone', 'tela', 'S')]
print('tipos', sorted({s['tipo'] for s in S}), len(fone))
for e in E:
    if e['op'] not in ('tog', 'ck'): continue
    s = next((s for s in S if s['ini'] <= e['t'] < s['fim']), None)
    ok = s in fone and s.get('palco') and s['fim'] - e['t'] >= .6
    print('ok ' if ok else 'RUIM', round(e['t'], 2), e['op'], e['k'], s and (s['id'], s['nome'], s['tipo'], round(s['ini'], 2), round(s['fim'], 2)))
