"""python de_cenas.py NN: converte o cenas.txt (motor cinema-longo) em plano.txt deste motor. O letreiro entra na palavra destacada, quando ela é dita."""
from comum import *
LN = L; out = []; W = lambda n: [norm(w) for w in limpa(LN[n - 1]).split()]
C = {}
for l in (D / "cenas.txt").read_text(encoding="utf-8").split("[imagens]")[0].splitlines():
    if not l.strip() or l[0] == "#": continue
    tx = re.findall(r'"([^"]*)"', l); p = re.sub(r'"[^"]*"', "", l).split()
    if p[0][-1] == "+": continue
    C.setdefault(int(p[0]), []).append((p[1], p[2], p[3:], tx[0] if tx else ""))
LISTAS = {}
for n in range(1, len(LN) + 1):
    ps, w = C.get(n, []), W(n); pos = []
    for g, *_ in ps:
        if g == ".": pos.append((0, "")); continue
        a, _, q = g[1:].partition("#"); a = norm(a); q = int(q or 0) + 1; ix = [i for i, x in enumerate(w) if x == a]
        assert len(ix) >= q, (n, g, ix); pos.append((ix[q - 1], a + (f"#{q}" if q > 1 else "")))
    j = 0
    while j < len(ps):
        g, tp, ar, tx = ps[j]; i0, anc = pos[j]; i1 = pos[j + 1][0] if j + 1 < len(ps) else len(w)
        def marca(i): return w[i] + (f"#{w[:i + 1].count(w[i])}" if w[:i + 1].count(w[i]) > 1 else "")
        def texto(tx):
            if not tx: return ""
            b = [norm(x) for y in re.findall(r"<b>(.*?)</b>", tx) for x in re.sub("<br>", " ", y).split()]; t = re.sub("<br>", "/", re.sub("</?b>", "*", tx)).replace("*/*", "/")
            c = [i for i in range(i0, i1) if w[i] in b and len(w[i]) > 2 and w[i] not in ("the", "and", "you", "for", "your")]
            return t + (f"@{marca(c[0])}" if c and c[0] > i0 else "")
        if tp == "img": z = next((x[1:] for x in ar if re.match(r"z[\d.]+$", x)), ""); r = ar[0] + (f"~{z}" if z else "") + "|" + texto(tx)
        elif tp == "fone": r = ("@lado|" + texto(tx)) if tx else ("@|" if anc == "" else "@perto|")
        elif tp in ("numero", "carimbo"):
            t = re.sub("</?b>", "*", tx); r = f"#t *{' '.join(ar) if False else ' '.join(ar)}*/{t.replace('<br>', ' ')}|"
        elif tp == "placar": r = f"#placar {ar[0].split('/')[1]} {ar[0].split('/')[0]} {re.sub('</?b>', '*', tx)}|"
        elif tp == "lista" and n <= 130:
            ks, ws = [ar[1]], [marca(i0)]
            while j + 1 < len(ps) and ps[j + 1][1] == "lista" and ps[j + 1][2][0] == ar[0]: j += 1; ks.append(ps[j][2][1]); ws.append(marca(pos[j][0]))
            r = f"#itens {ar[0]} {','.join(ks)} {','.join(ws)}|"
        elif tp == "lista": r = "#lista summary|" if n == 131 else None
        elif tp == "pausa": r = "@|"
        elif tp == "guia": r = "folha_papel~1.2|"
        else: r = None; print("pulei", n, tp)
        if r: out.append(f"{n}|{anc}|{r}")
        j += 1
(AQUI / f"v{V}/plano.txt").write_text("\n".join(out) + "\n", encoding="utf-8"); print(len(out), "cenas")
