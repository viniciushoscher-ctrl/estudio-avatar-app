"""ajustes feitos à mão no plano do 86 depois de ver as cenas (rodar depois do plano.py e antes do telas.js)"""
import json
p = '/home/user/am86/shots.json'; S = json.load(open(p)); DESL = 3   # cenas do QR cedo entraram depois, na fala 13: os números abaixo são os de antes delas
g = lambda i: i + DESL if i > 45 else i; MOV = ['in', 'dir', 'lento', 'esq']
def img(i, src, txt=None):                             # celular (ou figura) que não batia com a fala -> outra imagem
    s = S[g(i)]; keep = {k: s[k] for k in ('id', 'ini', 'fim', 'n')}; s.clear(); s.update(keep, tipo='img', src=src, mov=MOV[i % 4])
    s['txt'] = [dict(html=txt, at=.2, pos='be')] if txt else []
for i, src, t in [(9, 'm37', 'One little <b>rule</b>'), (28, 'm75', None), (93, 'j29', 'Your <b>grandson’s</b><br>old phone?'), (94, 'e06', 'Not a <b>spy</b>…'), (134, 'm27', None), (149, 'm17', None), (150, 'm30', None),
                  (162, 'm19', None), (163, 'm32', None), (170, 'm73', 'That’s <b>healthy</b>'), (233, 'm73', 'Zero is <b>healthy</b>'), (287, 'm49', None), (292, 'm41', None), (384, 'm52', None),
                  (434, 'm47', 'Recovery<br><b>Contact</b>'), (459, 'm19', 'Back to <b>test 1</b>'), (460, 'm69', 'Sign out<br><b>from here</b>'), (488, 'm75', '<b>h.marsh</b>…'), (489, 'm17', None), (499, 'm52', None), (500, 'm19', 'Patient <b>4</b>'), (501, 'm27', None)]: img(i, src, t)
for i in (70, 72, 73, 82, 83, 87, 90, 92, 105, 106, 133, 147, 148, 151, 161, 174, 176, 195, 230, 234, 252, 253, 271, 277, 279, 289, 294, 295, 301, 302, 321, 322, 331, 348, 366, 367, 379, 383):
    assert S[g(i)]['tipo'] == 'fone', i; S[g(i)]['cam'] = 'Q'   # celular mais perto, letra maior
for s in S:
    if s['tipo'] == 'placar': s['tit'] = s['tit'].replace('<br>', ' ')
json.dump(S, open(p, 'w'), ensure_ascii=False)

# exame 5: a marca amarela acompanha a palavra "Reply-to address" (o roteiro só aceita uma marca por fala)
import json as _j, pathlib as _p
_a = _p.Path(__file__).resolve().parent.parent / 'motor-iphone' / 'eventos-v86.json'; _e = _j.loads(_a.read_text())
if not any(x.get('l') == 'Reply-to address' for x in _e['eventos']):
    _e['eventos'].append({'t': 906.3, 'op': 'hl', 'l': 'Reply-to address'}); _e['eventos'].sort(key=lambda x: x['t'])
    _a.write_text(_j.dumps(_e, ensure_ascii=False))

# conferência marca amarela x fala: ligar a marca e o letreiro à palavra certa
_L = _e['eventos'] = [x for x in _e['eventos'] if not (x['op'] == 'hl' and x.get('l') == 'Recovery email changed' and x['t'] == 407.17)]
if not any(x['t'] == 408.9 for x in _L):
    _L += [{'t': 406.75, 'op': 'hl', 'l': 'New sign-in'}, {'t': 408.9, 'op': 'hl', 'l': 'Recovery email changed'}, {'t': 1324.95, 'op': 'hl', 'l': None}]
    _L.sort(key=lambda x: x['t']); _a.write_text(_j.dumps(_e, ensure_ascii=False))
S = json.load(open(p)); S[385]['txt'] = []; S[387]['txt'] = [dict(html='6. The<br><b>second lock</b>', at=.2, pos='be')]
json.dump(S, open(p, 'w'), ensure_ascii=False)

# QR cedo: entra na segunda metade do clipe anterior e continua, para ficar mais de 6 s na tela
S = json.load(open(p)); S[45].update(qr=True, qrd=0); S[46]['qrd'] = 9; json.dump(S, open(p, 'w'), ensure_ascii=False)
