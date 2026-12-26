"""legenda.py NN saida.srt: legenda em inglês pelos tempos de cada palavra (tempos.json). Até 2 linhas de 42 letras, quebra em pausa ou fim de frase."""
from comum import *
L = json.loads((T / "tempos.json").read_text()); W = []
for s in L:
    p = s.get("pal") or []
    for i, (w, t) in enumerate(p):
        ini = t; prox = p[i + 1][1] if i + 1 < len(p) else s["fim"]
        W.append([w, ini, min(prox, ini + 1.2), i + 1 == len(p)])
B, a = [], []
def fecha():
    global a
    if a: B.append(a); a = []
for i, w in enumerate(W):
    a.append(w); n = len(" ".join(x[0] for x in a)); prox = W[i + 1] if i + 1 < len(W) else None
    if w[3] or not prox or prox[1] - w[2] > .6 or (n > 24 and re.search(r"[.!?][\"”’']?$", w[0])) or (n > 58 and re.search(r"[,;:]$", w[0])) or n + len(prox[0]) + 1 > 78: fecha()
def linhas(t):
    if len(t) <= 42: return t
    P = t.split(); k = min(range(1, len(P)), key=lambda k: (abs(len(" ".join(P[:k])) - len(" ".join(P[k:]))) - 6 * (P[k - 1][-1] in ",.!?")))
    return " ".join(P[:k]) + "\n" + " ".join(P[k:])
f = lambda s: "%02d:%02d:%02d,%03d" % (s // 3600, s // 60 % 60, s % 60, round(s % 1 * 1000) % 1000)
o = []
for i, b in enumerate(B):
    ini = b[0][1]; fim = max(b[-1][2] + .15, ini + 1); fim = min(fim, B[i + 1][0][1] - .04) if i + 1 < len(B) else fim
    o.append(f"{i + 1}\n{f(ini)} --> {f(fim)}\n{linhas(' '.join(x[0] for x in b))}\n")
Path(sys.argv[2]).write_text("\n".join(o)); print(len(o), "legendas; maior linha", max(len(x) for b in o for x in b.split("\n")[2:]))
