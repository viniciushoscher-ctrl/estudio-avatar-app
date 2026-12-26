"""python gatilhos.py NN: acerta os números dos gatilhos do cenas.txt (":The" vira a 1ª vez, com a mesma maiúscula, depois da cena anterior)
e mostra o trecho em que cada cena com palavra curta entra, para conferir."""
import sys, re
from plano import W, roteiro, limpa, norm
nn = sys.argv[1]; L = roteiro(nn); p = W / f"video{nn}/cenas.txt"; S = p.read_text(encoding="utf-8"); a, b = S.split("[imagens]", 1); out, ult, ant = [], -1, 0
for l in a.splitlines():
    q = l.split()
    if l.startswith("#") or not q or "+" in q[0]: out.append(l); continue
    n = int(q[0]); P = limpa(L[n - 1]).split()
    if n != ant: ult, ant = -1, n
    if q[1] == ".": ult = -1 if q[2] == "walt" else 0; out.append(l); continue
    w = q[1][1:].split("#")[0]; tira = lambda x: re.sub(r"[^A-Za-z0-9']", "", x)
    c = [i for i, x in enumerate(P) if norm(x) == norm(w) and i > ult]; e = [i for i in c if tira(P[i]) == tira(w)] or c
    if not e: print("fala", n, q[1], "não achado depois da cena anterior"); out.append(l); continue
    ult = e[0]; k = [i for i, x in enumerate(P) if norm(x) == norm(w)].index(ult); out.append(l.replace(q[1], ":" + w + (f"#{k}" if k else ""), 1))
    if len(w) < 5: print(n, " ".join(P[ult:ult + 6]), "=>", " ".join(q[2:])[:70])
p.write_text("\n".join(out) + "\n[imagens]" + b, encoding="utf-8")
