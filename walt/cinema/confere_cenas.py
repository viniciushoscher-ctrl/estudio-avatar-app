"""confere_cenas.py NN: antes de ter a voz, confere se cada âncora de cenas.txt existe na fala e está em ordem"""
from comum import *
for l in (VD / "cenas.txt").read_text(encoding="utf-8").splitlines():
    if not l.strip(): continue
    n, _, r = l.partition(":"); n = int(n); P = [norm(w) for w in TEXTO[n - 1].split()]; ult = -1
    if (CENA.get("desde") or {}).get(str(n)): ult = P.index(norm(CENA["desde"][str(n)])) - 1
    if str(n) in CENA["no_lugar"]: print(n, "fala trocada por clipe: cenas ignoradas")
    for c in re.split(r'\s/\s(?=(?:[^"]*"[^"]*")*[^"]*$)', r.strip()):
        m = re.match(r"([\w'’.-]+)(?:#(\d))?@", c)
        if not m: continue
        x = [i for i, w in enumerate(P) if w == norm(m.group(1))]
        i = (x[int(m.group(2))] if m.group(2) and int(m.group(2)) < len(x) else None) if m.group(2) else next((i for i in x if i > ult), None)
        if i is None: print(n, "sem âncora", m.group(0), "ocorre", len(x), "vez(es)")
        elif i <= ult: print(n, "fora de ordem", m.group(0))
        else: ult = i
