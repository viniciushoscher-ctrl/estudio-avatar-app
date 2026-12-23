"""python confere_ancora.py NN: depois do plano.py, acha cenas fora da ordem escrita e textos cuja palavra não cai dentro da própria cena."""
from comum import *
IT = {}
for x in json.loads((D / "itens.json").read_text())["itens"]: IT.setdefault(x["n"], []).append(x)
P = {}
for r in (AQUI / f"v{V}/plano.txt").read_text(encoding="utf-8").splitlines():
    if r.strip(): n, a, k, *t = r.split("|"); P.setdefault(int(n), []).append((a, k, t[0] if t else ""))
def acha(n, a):
    a, _, d = a.partition("+"); w, _, k = a.partition("#"); c = [t for x in IT[n] for p, t in x.get("pal", []) if norm(p) == norm(w)]
    return (c[int(k or 1) - 1] + float(d or 0) if len(c) >= int(k or 1) else None), c
for n, ps in P.items():
    if n not in IT: continue
    t = [IT[n][0]["ini"] if not a else acha(n, a)[0] for a, _, _ in ps]; fim = max((x.get("fim") or 0) for x in IT[n])
    for i, (a, k, tx) in enumerate(ps):
        if t[i] is None: print(n, "sem palavra", a); continue
        if i and t[i - 1] is not None and t[i] < t[i - 1]: print(f"{n} FORA DE ORDEM {a}|{k}|{tx}  {t[i]:.1f} < {t[i-1]:.1f}; ocorrências {[round(x,1) for x in acha(n, a)[1]]}")
        elif i and t[i - 1] is not None and t[i] - t[i - 1] < 1: print(f"{n} curta {t[i]-t[i-1]:.1f}s antes de {a}|{k}|{tx} oc {[round(x,1) for x in acha(n, a)[1]]}")
        if "@" in tx:
            w = tx.rpartition("@")[2]; tw, c = acha(n, w); f = t[i + 1] if i + 1 < len(ps) and t[i + 1] else fim
            if tw is None: print(n, "texto sem palavra", tx)
            elif not t[i] - .3 <= tw <= f - .5: print(f"{n} texto fora da cena {a}|{k}|{tx} cena {t[i]:.1f}–{f:.1f} palavra {[round(x,1) for x in c]}")
