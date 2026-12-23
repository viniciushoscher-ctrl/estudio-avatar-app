"""ajustes do 88 depois do plano.py e antes do telas.js"""
import json
p = '/home/user/am88/shots.json'; S = json.load(open(p)); q = [i for i, s in enumerate(S) if s.get('qr')]
assert len(q) == 2 and S[q[0] - 1]['tipo'] == 'walt'
S[q[0] - 1].update(qr=True, qrd=0); S[q[0]]['qrd'] = 9; S[q[1]]['qrd'] = .4   # QR cedo: mais de 6 s na tela, somando o fim do clipe anterior
json.dump(S, open(p, 'w'), ensure_ascii=False)
