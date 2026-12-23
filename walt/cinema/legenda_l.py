"""legenda_l.py NN (na pasta amNN): legenda .srt nos tempos reais, com o texto do roteiro, em blocos de até duas linhas."""
import difflib, json, re, sys
from pathlib import Path

NN = sys.argv[1]
AQUI = Path(__file__).resolve().parent
LINHA, BLOCO, FIM = 42, 80, re.compile(r'[.?!]["”’]?$')


def limpa(t):
    return re.sub(r'\s+', ' ', re.sub(r'\[[^\]]*\]', '', t)).strip()


def chave(p):
    return re.sub(r'[^a-z0-9]', '', p.lower())


def tempos_das_palavras(palavras, f):
    """Início de cada palavra do roteiro: igual à ouvida quando bate, interpolado entre vizinhas quando não."""
    ouv = f['pal']
    ini = [None] * len(palavras)
    sm = difflib.SequenceMatcher(None, [chave(p) for p in palavras], [chave(p) for p, _ in ouv], autojunk=False)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            ini[a + k] = ouv[b + k][1]
    if ini[0] is None:
        ini[0] = ouv[0][1] if ouv else f['ini']
    pontos = [(i, t) for i, t in enumerate(ini) if t is not None] + [(len(palavras), f['fim'])]
    for (i, t), (j, u) in zip(pontos, pontos[1:]):
        for k in range(i + 1, j):
            ini[k] = t + (u - t) * (k - i) / (j - i)
    return ini


def blocos(palavras):
    """Corta no fim de frase quando o bloco já tem corpo, e na vírgula quando ele está cheio."""
    a = 0
    while a < len(palavras):
        b, ult = a, None
        while b < len(palavras) and len(' '.join(palavras[a:b + 1])) <= BLOCO:
            n = len(' '.join(palavras[a:b + 1]))
            if FIM.search(palavras[b]) and n >= 18:
                ult = b + 1
                break
            if palavras[b].endswith((',', ':', ';')) and n >= 30:
                ult = b + 1
            b += 1
        b = len(palavras) if b == len(palavras) and not (ult and FIM.search(palavras[ult - 1])) else (ult or b)
        yield a, max(b, a + 1)
        a = max(b, a + 1)


def duas_linhas(t):
    if len(t) <= LINHA:
        return t
    cortes = [m.start() for m in re.finditer(' ', t)]
    c = min(cortes, key=lambda i: abs(i - len(t) / 2), default=None)
    return t if c is None else t[:c] + '\n' + t[c + 1:]


def hora(s):
    ms = round(s * 1000)
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'


roteiro = [l for l in (AQUI.parent / f'video{NN}' / 'roteiro.txt').read_text().splitlines() if l.strip()]
T = json.load(open('tempos.json'))
saida = []
falas = {}
for f in sorted(T.values(), key=lambda f: f['ini']):  # uma fala pode estar em pedaços (8, 8b): junta tudo
    if f['n'] in falas:
        falas[f['n']]['fim'] = f['fim']
        falas[f['n']]['pal'] += f['pal']
    else:
        falas[f['n']] = {**f, 'pal': list(f['pal'])}
for f in falas.values():
    palavras = limpa(roteiro[f['n'] - 1]).split()
    if not palavras:
        continue
    ini = tempos_das_palavras(palavras, f)
    for a, b in blocos(palavras):
        saida.append([ini[a], ini[b] if b < len(palavras) else f['fim'], ' '.join(palavras[a:b])])
for c, prox in zip(saida, saida[1:] + [None]):
    limite = prox[0] - 0.04 if prox else c[1] + 1
    c[1] = min(max(c[1], c[0] + 1.0), limite)
with open(f'v{NN}.srt', 'w') as arq:
    for i, (a, b, t) in enumerate(saida, 1):
        arq.write(f'{i}\n{hora(a)} --> {hora(b)}\n{duas_linhas(t)}\n\n')
curtas = [c for c in saida if c[1] - c[0] < 0.6]
print(len(saida), 'legendas; fim', hora(saida[-1][1]), '; curtas demais:', len(curtas), curtas[:3], '; maior linha', max(len(l) for c in saida for l in duas_linhas(c[2]).split('\n')))
