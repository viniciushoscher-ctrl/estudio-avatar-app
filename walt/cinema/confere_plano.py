"""python confere_plano.py NN: palavras-âncora que não existem na fala e imagens sem prompt."""
from comum import *
P = json.loads((AQUI / f"v{V}/p.json").read_text()); uso = set(re.findall(r'"([a-z_0-9]+)"', (AQUI / f"v{V}/grafs.json").read_text()))
for r in (AQUI / f"v{V}/plano.txt").read_text().splitlines():
    n, a, k, *t = r.split("|"); f = limpa(L[int(n) - 1]); w = [norm(x) for x in f.split()]; uso.add(k)
    def ok(x): x, _, q = x.partition("+")[0].partition("#"); return w.count(norm(x)) >= int(q or 1)
    if int(n) in LUGAR: print(n, "é clipe do Walt")
    if a and not ok(a): print(n, "âncora", a, "::", f[:170])
    if t and "@" in t[0] and not ok(t[0].rsplit("@", 1)[1]): print(n, "texto", t[0], "::", f[:170])
    if k[0] not in "@#" and k not in P and not (D / f"img/{k}.png").exists(): print(n, "sem prompt:", k)
print("prompts sem uso:", [k for k in P if k not in uso])
