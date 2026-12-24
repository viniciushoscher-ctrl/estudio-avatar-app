"""python realinha.py NN: leva eventos_base.json (feito com itens_base.json) para os tempos do itens.json novo, depois de trocar ou incluir falas."""
from comum import *
a, b = (json.loads((D / f).read_text())["itens"] for f in ("itens_base.json", "itens.json"))
novo = {(i["n"], i["k"], j): i["ini"] for j, i in [(sum(x["n"] == i["n"] and x["k"] == i["k"] for x in b[:q]), i) for q, i in enumerate(b)]}
ini, des = [], []
for q, i in enumerate(a):
    c = (i["n"], i["k"], sum(x["n"] == i["n"] and x["k"] == i["k"] for x in a[:q])); assert c in novo, c
    ini.append(i["ini"]); des.append(novo[c] - i["ini"])
def leva(t):
    q = max([k for k, x in enumerate(ini) if x - .75 <= t], default=0); return round(t + des[q], 3)     # o que se prepara até 0,75 s antes já pertence à fala que vem
E = json.loads((D / "eventos_base.json").read_text())
for e in E["eventos"]: e["t"] = leva(e["t"])
E["eventos"].sort(key=lambda e: e["t"]); (D / "eventos.json").write_text(json.dumps(E, ensure_ascii=False)); print(len(E["eventos"]), "eventos; deslocamento", sorted({round(d, 2) for d in des}))
