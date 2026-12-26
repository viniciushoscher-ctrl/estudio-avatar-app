"""python grafs.py NN pasta: completa as cenas (letreiros, passos do caminho, listas, lado e câmera do celular).
Grava pasta/plano.json (para cinema.py) e pasta/grafs.json (para grafs.js). Rodar depois do telas.js."""
import sys, json, re, math, cv2
from pathlib import Path
from plano import roteiro, tags, norm
nn, D = sys.argv[1], Path(sys.argv[2]); W = Path(__file__).resolve().parent.parent
L = roteiro(nn); C = json.loads((D / "cenas.json").read_text()); X = json.loads((W / f"motor-iphone/telas/v{nn}.json").read_text()).get("cartoes", {})
arq = (W / f"video{nn}/cenas.txt").read_text(encoding="utf-8"); LI = {}
if "[listas]" in arq:
    for l in arq.split("[listas]")[1].split("\n[")[0].splitlines():
        if " = " in l: a, b = l.split(" = ", 1); it = [z.strip() for z in b.split("|")]; LI[int(a) if a.isdigit() else a] = dict(titulo=it[0], itens=[z.split(";") + [""] for z in it[1:]])
DES = set(arq.split("[desenhos]")[1].split("\n[")[0].split()) if "[desenhos]" in arq else set()
G = []; esc = lambda s: s.replace("&", "&amp;")
def graf(nome, **k): G.append(dict(arq=nome, **k)); return nome
def auto(n):
    for v in reversed(tags(L[n - 1], "a")):
        verbo, _, a = v.partition(" "); a = esc(a.split(" @")[0])
        if len(a) > 27: continue
        if verbo in ("on", "off"): return f"{a}<br><b>{verbo.upper()}</b>"
        if verbo == "check": return f"Pick<br><b>{a}</b>"
        if verbo == "tap": return f"Tap<br><b>{'the + button' if a == '+' else a}</b>"
        if verbo == "hl": return f"<b>{a}</b>"
    return None
_ct = {}
def conteudo(id, k):
    """meio do que está escrito na tela quando ele ocupa só uma parte dela (conversa curta, lista pequena); None se a tela está cheia"""
    if (id, k) not in _ct:
        q = cv2.resize(cv2.imread(str(D / f"fr/f{id}_{k}.jpg"), 0), (122, 258), interpolation=cv2.INTER_AREA)[:, 10:112]
        r = [y for y in range(14, 200) if int(q[y].max()) - int(q[y].min()) > 45]; _ct[(id, k)] = (r[0] + r[-1]) * 5. if r and r[-1] < 160 else None
    return _ct[(id, k)]
lado, fundo, lst, feito, run, est, ang, ant, titulo = "dir", None, None, 0, 0.0, None, 1, None, None
duelo = (0, 0)
VAR = [(-11, -1.5, 1.0), (9, 1.5, 1.08), (-7, 1, 1.14), (12, -1, 1.03)]
for i, c in enumerate(C):
    n, d = c["linha"], c["fim"] - c["ini"]; T = []; prim = c["gat"] == "." and not c["mais"]; pt = tags(L[n - 1], "p"); cab = bool(pt) and "  " in pt[0]
    if prim and cab: titulo = None
    if prim and cab: lado = "esq" if lado == "dir" else "dir"
    if prim:
        for v in tags(L[n - 1], "a"):
            if v.startswith("card ") and v[5:].strip() != lst: lst = v[5:].strip(); feito = 0   # mesma lista de volta: continua do item em que parou
    if "pisca" in c["arg"]: c["pisca"] = 1; c["arg"].remove("pisca")   # luz azul da imagem pisca
    if c["tipo"] == "neve": fundo = c["arg"][0]
    if c["tipo"] == "img": fundo = c["arg"][0]; c["mov"] = c["arg"][1]; c["z0"] = float(c["arg"][2][1:]) if len(c["arg"]) > 2 else 1.0
    if c["tipo"] == "img" and d > 6.2 and c["arg"][0] not in DES and not c.get("pisca"): c["corta"] = 1   # foto por muito tempo: no meio, corta para mais perto
    c["bg"] = c["arg"][0] if c["tipo"] in ("img", "pausa", "neve") else fundo or next(z["arg"][0] for z in C if z["tipo"] == "img")
    m = re.match(r"<i>CHANNEL (\w+)", c["txt"][0][0]) if c["txt"] else None
    if m:   # troca de canal: rajada de chuvisco no começo da cena e o número do canal no alto, em verde
        c["canal"] = 1; c["txt"][0][1] = max(c["txt"][0][1], .42)
        v = "ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN".split(); T.append(dict(png=graf(f"t{c['id']}_c", k="canal", v=v.index(m.group(1)) + 1 if m.group(1) in v else m.group(1)), at=.36, ate=4.2, pos="p", seco=1))
    if c["tipo"] in ("img", "walt", "pausa", "neve"):
        for k, (h, at) in enumerate(c["txt"]): T.append(dict(png=graf(f"t{c['id']}_{k}", k="t", html=h, pos="be"), at=at, pos="be"))
    if c["tipo"] == "fone":
        f = json.loads((D / f"fr/f{c['id']}.json").read_text()); N = len(f["m"]); viz = i and C[i - 1]["tipo"] == "fone"; html, passos = None, None
        if c["txt"]: html, at = c["txt"][0]
        elif pt and not cab: passos = [esc(re.sub(r"^\((.*)\)$", r"\1", z.strip())) for z in pt[0].split("›")]
        elif pt and cab and not any(z["tipo"] == "fone" and z["linha"] == n for z in C[:i]):
            a, b = pt[0].split("  ", 1); html, at = f"<i>{esc(a).replace('#', 'NUMBER ').upper()}</i>{esc(b.strip())}", .1
        else: html, at = auto(n), .5
        if passos: titulo = None
        elif pt and cab and html and "<i>" in html: titulo = html
        elif not html and titulo: html, at = titulo, .1      # sem letreiro próprio: segue o título do ajuste até o caminho aparecer
        if passos:
            u = -1; P = c.get("pal", []); tt = []
            for z in passos:
                w = norm(z.split()[0]); j = next((q for q in range(u + 1, len(P)) if norm(P[q][0]) == w), None)
                if j is not None: u = j; tt.append(max(0, P[j][1] - c["ini"] - .1))
                else: tt.append((tt[-1] + .6) if tt else .1)
            for k in range(1, len(passos) + 1): T.append(dict(png=graf(f"t{c['id']}_{k}", k="passos", itens=passos, n=k, pos=lado), at=round(tt[k - 1], 2), ate=round(tt[k], 2) if k < len(tt) else None, pos=lado, seco=k > 1))
        elif html:
            igual = viz and ant == (html, lado); T.append(dict(png=graf(f"t{c['id']}_0", k="t", html=html, pos=lado), at=-1 if igual else at, pos=lado))
        ant = (html, lado); c["lado"] = lado if T else "meio"
        # câmera: segue o que está em destaque; continua a mesma tomada por até 7 s e depois corta para outro ângulo
        novo = not viz or (prim and cab) or run > 7 or est is None or C[i - 1].get("lado") != c["lado"]
        if novo: ang += 1; run = 0.0
        ry, rz, z = VAR[ang % 4]; x0 = {"dir": .30, "esq": .70, "meio": .5}[c["lado"]]; ry = abs(ry) * (1 if c["lado"] == "dir" else -1) if c["lado"] != "meio" else ry
        cam = []
        for k in range(N):
            y = next((q for q in f["y"][k:k + 9] if q is not None), None)
            if y is None: y = conteudo(c["id"], f["m"][k])
            s = (z if c["lado"] != "meio" else z * 1.02) if y is None else min(1.52, z * 1.42) if c["lado"] != "meio" else z * 1.62
            meio, alt = 1080.0, 1292 * s; cy = meio + 40 if y is None else meio - (y - 1292) * s
            cy = min(130 + alt, max(2030 - alt, cy)) if alt > 950 else meio
            alvo = [x0, cy / 2160, s]
            if est is None or (novo and k == 0): est = [[x0, cy / 2160, s * .95], [x0, cy / 2160, s * .95]]; r0 = 0.0
            a = 1 - math.exp(-1 / (25 * .22))
            for q in range(3): est[0][q] += a * (alvo[q] - est[0][q]); est[1][q] += a * (est[0][q] - est[1][q])
            tr = run + k / 25; gira = math.exp(-tr / 1.6)
            cam.append([round(est[1][0], 5), round(est[1][1], 5), round(est[1][2] * (1 + .004 * tr), 5), round(ry * (.35 + .65 * gira), 3), round(rz * (.4 + .6 * gira), 3)])
        run += d; c["cam"] = cam; c["m"] = f["m"]; c["toque"] = f["toque"]
    else: est = None
    if c["tipo"] == "carimbo": T.append(dict(png=graf(f"t{c['id']}_0", k="carimbo", v=c["arg"][0].replace("_", " "), tit=c["txt"][0][0]), at=.05, pos="p", bate=1))
    if c["tipo"] == "numero": T.append(dict(png=graf(f"t{c['id']}_0", k="numero", v=c["arg"][0], tit=c["txt"][0][0]), at=0, pos="p"))
    if c["tipo"] == "placar":
        a, b = map(int, c["arg"][0].split("/")); pq = min(.45, d * .2); ps = min(.11, (d - pq - .5) / max(1, a))   # cena curta: marca mais depressa
        for k in range(a + 1): T.append(dict(png=graf(f"t{c['id']}_{k}", k="placar", total=b, n=k, tit=c["txt"][0][0]), at=0 if k == 0 else round(pq + ps * k, 2), ate=round(pq + ps * (k + 1), 2) if k < a else None, pos="p", seco=k > 0))
    if c["tipo"] == "duelo":   # placar de dois: "duelo a b"; os nomes vêm do bloco [duelo] (NOME A | NOME B)
        a, b = map(int, c["arg"][:2]); no = [z.strip() for z in arq.split("[duelo]")[1].split("\n[")[0].strip().split("|")]; a0, b0 = duelo; duelo = (a, b)
        P2 = [(a0, b0)] + [(k, b0) for k in range(a0 + 1, a + 1)] + [(a, k) for k in range(b0 + 1, b + 1)]; ps = min(.5, (d - 1) / max(1, len(P2)))
        for k, (u, w) in enumerate(P2): T.append(dict(png=graf(f"t{c['id']}_{k}", k="duelo", a=u, b=w, nomes=no), at=0 if k == 0 else round(.4 + ps * (k - 1), 2), ate=round(.4 + ps * k, 2) if k < len(P2) - 1 else None, pos="p", seco=k > 0))
    if c["tipo"] == "mapa":
        k = int(c["arg"][0]); it = [[esc(z[0]), ""] for z in X["map"]["itens"]]
        T.append(dict(png=graf(f"t{c['id']}_0", k="lista", itens=it, n=k + 1, hot=[k + 1, k + 1]), at=0 if k == 0 else -1, pos="p"))
    if c["tipo"] == "lista":
        if len(c["arg"]) > 2: c["bg"] = c["arg"][2]   # imagem de fundo própria
        if c["arg"]:                     # "lista NOME k": lista por nome ([listas] ou cartão), acesa até o item k
            if lst != c["arg"][0]: feito = 0
            lst = c["arg"][0]
        ks = [z for z in sorted(k for k in LI if isinstance(k, int)) if z <= n]; K = LI[ks[-1]] if not c["arg"] and lst and X.get(lst, {}).get("tipo") == "html" and ks else LI.get(lst) or X[lst]
        K = dict(K, titulo=re.sub(r"<style>.*?</style>", "", K["titulo"]))
        if c["arg"]: alvo_n = int(c["arg"][1])
        elif n in LI: c["custom"] = 1; alvo_n = 4
        else: alvo_n = next((int(re.match(r"\d+", v[7:]).group()) for v in tags(L[n - 1], "a") if v.startswith("reveal ")), feito)
        if alvo_n < feito: feito = 0
        it = [[esc(z[0]), esc(z[1])] for z in K["itens"]]; de = feito
        base = dict(k="lista", itens=it, tit=esc(K["titulo"]) if "<b>" not in K["titulo"] else K["titulo"], num=K.get("num", True))
        T.append(dict(png=graf(f"t{c['id']}_0", n=de, **base), at=0 if de == 0 else -1, pos="p")); q = alvo_n - de
        for k in range(1, q + 1):
            t = .15 + (d - .6) * (k - 1) / max(1, q); T[-1]["ate"] = round(t, 2)
            T.append(dict(png=graf(f"t{c['id']}_{k}", n=de + k, hot=[de + k, de + k], **base), at=round(t, 2), pos="p", seco=1))
        feito = alvo_n
    if c["tipo"] == "guia": T.append(dict(png=graf(f"t{c['id']}_0", k="guia"), at=0, pos="p"))
    c["letras"] = T
json.dump(C, open(D / "plano.json", "w"), ensure_ascii=False); json.dump(G, open(D / "grafs.json", "w"), ensure_ascii=False)
(D / "cor.txt").write_text(arq.split("[cor]")[1].split("\n[")[0].strip() if "[cor]" in arq else "#FFD21F")   # [cor]: cor de destaque dos letreiros
print(len(C), "cenas,", len(G), "letreiros")
