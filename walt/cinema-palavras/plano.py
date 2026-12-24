"""python plano.py NN: junta plano.txt (cena | palavra | imagem ou celular | texto@palavra) com o tempo real e devolve shots.json, fones.json e grafs-tarefas.json.
Linha sem cena no plano.txt mostra o iPhone em tamanho grande, com o texto tirado das marcas do roteiro."""
from comum import *
import html
J = json.loads((D / "itens.json").read_text()); IT = J["itens"]; G = json.loads((AQUI / f"v{V}/grafs.json").read_text()); EV = json.loads((D / "eventos.json").read_text())["eventos"]
q25 = lambda t: round(t * FPS) / FPS
def neg(s): return re.sub(r"\*([^*]*)\*", r"<b>\1</b>", html.escape(s, quote=False).replace("/", "<br>")) if s else s
def quando(it, a):
    if not a: return it["ini"]
    a, _, d = a.partition("+"); w, _, k = a.partition("#"); c = [t for p, t in it["pal"] if norm(p) == norm(w)]
    if len(c) < int(k or 1): print("AVISO palavra", it["k"], a); return it["ini"]
    return c[int(k or 1) - 1] + float(d or 0)
P = {}
for r in (AQUI / f"v{V}/plano.txt").read_text(encoding="utf-8").splitlines():
    if r.strip(): n, a, k, *t = r.split("|"); P.setdefault(int(n), []).append((a, k, t[0] if t else ""))
MOVS, LIVRE = ["in", "esq", "dir", "lento"], ["perto", "ladoE", "perto2", "ladoD", "perto3"]; S, nm, nc, fundo, partes, bgs = [], 0, 0, 0, 0, G["fundos"]
def cena(t, **k): S.append(dict(ini=q25(t), txt=[], **k)); return S[-1]
def texto(s, bruto, at, pos="be"):
    if bruto: s["txt"].append(dict(html=neg(bruto), at=at, pos=pos))
def fone(t, cam=None, com_texto=False):
    global nc
    if not cam: nc += 1; cam = ("lado" if nc % 3 else "ladoT") if com_texto else LIVRE[nc % len(LIVRE)]
    return cena(t, tipo="fone", bg=bgs[fundo % len(bgs)], cam=cam)
def autotexto(it, l, s):
    """Texto grande ao lado do iPhone, tirado das marcas da linha."""
    t0 = it["ini"]; ac = [v for k, v in tags(l) if k == "a"]; p = [v for k, v in tags(l) if k == "p"]; tx = norm(limpa(l).replace(" ", "~")) and limpa(l).lower()
    if p and "  " in p[0]:
        a, _, b = p[0].partition("  "); s["txt"].append(dict(html=f"<i>{html.escape(a)}</i>{html.escape(b)}", at=.15, pos="dir")); return True
    if p and "›" in p[0]:
        ps = [x.strip() for x in p[0].split("›")]; ws = [(norm(w), t) for w, t in it["pal"]]; at, ult = [], it["ini"]
        for x in ps:
            w = norm(x.split()[0]); c = [t for y, t in ws if y == w and t >= ult - .01] or [ult + .5]; ult = c[0] + .05; at.append(round(c[0] - it["ini"], 2))
        s["graf"] = dict(k="caminho", itens=[html.escape(x) for x in ps]); s["passos"] = at; s["cam"] = "lado"; return True
    for v in ac:
        vb, _, x = v.partition(" ")
        if vb in ("off", "on"): s["txt"].append(dict(html=f"{html.escape(x)}<br><b>{vb.upper()}</b>", at=1.7, pos="dir")); return True
        if vb == "check": s["txt"].append(dict(html=f"Pick<br><b>{html.escape(x)}</b>", at=1.5, pos="dir")); return True
        if vb == "tap" or (vb in ("hl",) and "tap" in tx and x.lower() in tx): s["txt"].append(dict(html=f"Tap<br><b>{html.escape(x)}</b>", at=.7, pos="dir")); return True
def frases(it):
    pal = it["pal"]; return [pal[i + 1][1] for i in range(len(pal) - 1) if re.search(r"[.?!]$", pal[i][0])]
fim_lista = 0
for i, it in enumerate(IT):
    n, l, t0 = it["n"], L[it["n"] - 1], it["ini"] - (.08 if i else 0); prox = IT[i + 1]["ini"] if i + 1 < len(IT) else J["dur"]
    if it["tipo"] == "inscr": s = cena(it["ini"], tipo="inscr", src=it["k"]); s["n"] = n; continue
    if it["tipo"] == "walt":
        s = cena(t0, tipo="walt", nome=it["k"], src=it["src"], t0=it["ini"], z=[1.0, 1.16][sum(x["tipo"] == "walt" for x in S) % 2]); s["n"] = n
        if sum(x["tipo"] == "walt" for x in S) == G.get("nome_em", 2): s["txt"].append(dict(html=f"{G['nome'][0]}<small>{G['nome'][1]}</small>", at=.1, pos="be"))
        if it["qr"]: cena(it["ini"] + 1.4, tipo="qr", ate=it["ini"] + 8.8)
        continue
    if any(k == "p" and "  " in v for k, v in tags(l)): fundo += 1
    if str(n) in G.get("fundos_parte", {}): bgs = G["fundos_parte"][str(n)]
    if n <= fim_lista:                                       # lista de recapitulação: uma cena por linha, fundo do item
        q = LST["passos"].get(str(n), []); at = [round(quando(it, w) - t0, 2) for w in q]
        cena(t0, tipo="graf", bg=LST["bg"][min(len(LST["bg"]) - 1, feito + (1 if q else 0))], graf=dict(k="lista", tit=neg(LST["tit"]), itens=LST["itens"]), n0=feito, passos=at)["n"] = n; feito += len(q); continue
    ps = P.get(n, []); alvo = []
    if not ps or ps[0][0]:
        alvo.append(("", "@", ""))
    for a, k, t in alvo + ps:
        t1 = quando(it, a) - (.1 if a else 0) if a else t0; tx, _, w = t.rpartition("@") if "@" in t else (t, "", ""); at = max(.1, quando(it, w) - t1 - .1) if w else .2
        if k[0] == "@":
            cam = k.strip("@") or None; auto = not tx and k == "@"
            s = fone(t1, cam, bool(tx)); s["n"] = n
            if tx: texto(s, tx, at, "dir"); s["cam"] = "lado" if s["cam"] not in ("lado", "ladoT") else s["cam"]
            elif auto and autotexto(it, l, s): s["cam"] = "lado" if s.get("graf") else ["lado", "ladoT"][nc % 2]
        elif k[0] == "#":
            tp, _, ar = k[1:].partition(" ")
            if tp == "lista":
                LST = G["lista"][ar]; fim_lista = LST["fim"]; q = LST["passos"].get(str(n), []); at = [max(.2, round(quando(it, w) - t1, 2)) for w in q]
                s = cena(t1, tipo="graf", bg=LST["bg"][0], graf=dict(k="lista", tit=neg(LST["tit"]), itens=LST["itens"]), n0=0, passos=at); feito = len(q)
            elif tp == "itens":                             # #itens nome 2,3 palavra,palavra : esses itens da lista, um por palavra
                nome, qs, ws = ar.split(" "); LS = G["lista"][nome]; qs = [int(x) for x in qs.split(",")]
                s = cena(t1, tipo="graf", bg=LS["bg"][(qs[0] - 1) % len(LS["bg"])], graf=dict(k="lista", tit=neg(LS["tit"]), itens=LS["itens"]), n0=qs[0] - 1, passos=[max(.2, round(quando(it, w) - t1 - .1, 2)) for w in ws.split(",")])
            elif tp == "placar": N, f, tit = [int(x) if x.isdigit() else x for x in ar.split(" ", 2)] if ar else G["placar"][str(n)]; s = cena(t1, tipo="graf", bg=bgs[(fundo + 1) % len(bgs)], graf=dict(k="placar", N=N, tit=neg(tit)), n0=max(0, f - 1) if f else 0, passos=[.7] if f else [])
            elif tp == "mosaico": ms = G["mosaico"][str(n)]; s = cena(t1, tipo="graf", bg=ms[0][0], graf=dict(k="mosaico", itens=[m[:2] for m in ms]), n0=0, passos=[max(.05, round(quando(it, m[2]) - t1 - .1, 2)) if j else .05 for j, m in enumerate(ms)])
            elif tp == "t": s = cena(t1, tipo="graf", bg=bgs[fundo % len(bgs)], graf=dict(k="grande", html=neg(ar)), n0=0, passos=[.25])
            else: s = cena(t1, tipo="graf", bg=bgs[fundo % len(bgs)], graf=dict(k=tp, v=ar), n0=0, passos=[.9 if tp != "aviso" else .05])
            s["n"] = n
        else:
            k, _, z = k.partition("~"); nm += 1; s = cena(t1, tipo="img", src=k, mov=MOVS[nm % 4]); s["n"] = n; s.update(z0=float(z)) if z else 0; texto(s, tx, at)
    if it.get("pausa"): s = fone(it["fim"] + .1, "lado"); s["n"] = n; s["graf"] = dict(k="conta", tot=int(it["pausa"])); s["passos"] = [.05 + j for j in range(int(it["pausa"]) + 1)]
S.sort(key=lambda s: s["ini"]); 
for i, s in enumerate(S):                                    # o QR cobre o começo da linha seguinte
    if s["tipo"] == "qr":
        for x in S[i + 1:]:
            if x["ini"] < s["ate"]:
                d = s["ate"] - x["ini"]; x["ini"] = q25(s["ate"]) if x is S[i + 1] or True else 0; 
S = [s for i, s in enumerate(S) if i + 1 == len(S) or S[i + 1]["ini"] - s["ini"] >= .04]
for i, s in enumerate(S): s["fim"] = S[i + 1]["ini"] if i + 1 < len(S) else q25(J["dur"])
FR = sorted(x for it in IT if it["tipo"] == "fala" for x in frases(it) + [it["ini"]])
def corta(s):
    d = s["fim"] - s["ini"]; lim = {"img": 6.8, "fone": 8.5}.get(s["tipo"])
    if not lim or d < lim or s.get("graf", {}).get("k") == "conta": return [s]
    c = [x - .08 for x in FR if s["ini"] + 2.6 < x < s["fim"] - 2.2]
    if not c:
        if d < lim * 1.6: return [s]
        c = [s["ini"] + d / 2]
    m = q25(min(c, key=lambda x: abs(x - (s["ini"] + d / 2)))); a, b = dict(s), dict(s, txt=[]); a["fim"] = b["ini"] = m; b.pop("graf", None) if s["tipo"] == "fone" and max(s.get("passos", [0])) < m - s["ini"] - 1.5 else None
    a["txt"] = [x for x in s["txt"] if s["ini"] + x["at"] < m - .8]; b["txt"] = [dict(x, at=max(.1, s["ini"] + x["at"] - m)) for x in s["txt"] if s["ini"] + x["at"] >= m - .8]
    if s["tipo"] == "img": b["z0"] = s.get("z0", 1) * 1.22; b["mov"] = {"in": "dir", "dir": "lento", "esq": "in", "lento": "esq"}[s["mov"]]
    else:
        if b.get("graf"): return [s]
        b["cam"] = "lado" if b["txt"] else {"lado": "perto", "ladoT": "perto2", "perto": "ladoE", "perto2": "ladoD", "perto3": "ladoE"}.get(s["cam"], "perto")
    return corta(a) + corta(b)
S = [y for s in S for y in corta(s)]
j = 0
while j < len(S) - 1:                                        # cena curta demais vira parte da vizinha
    a, b = S[j], S[j + 1]
    if a["fim"] - a["ini"] < 1.0 and a["tipo"] != "walt":
        d = b["ini"] - a["ini"]
        if b["tipo"] == "walt": S[j - 1]["fim"] = a["fim"]
        else:
            b["ini"] = a["ini"]; b["txt"] = [dict(x, at=x["at"] + d) for x in b["txt"]] or ([x for x in a["txt"]] if b["tipo"] == a["tipo"] else [])
            if "passos" in b: b["passos"] = [round(x + d, 2) for x in b["passos"]]
        S.pop(j); j = max(0, j - 1); continue
    j += 1
for i, s in enumerate(S): s["id"] = i; s["fim"] = round(s["fim"], 2); s["ini"] = round(s["ini"], 2)
for s in S:
    for x in s["txt"]: x["at"] = round(min(x["at"], max(.1, s["fim"] - s["ini"] - 1.0)), 2)
for s in S:
    if G.get("cor"):
        for x in s["txt"] + ([s["graf"]] if "graf" in s else []): x["cor"] = G["cor"]
(D / "shots.json").write_text(json.dumps(S, ensure_ascii=False, indent=0))
(D / "fones.json").write_text(json.dumps([dict(id=s["id"], ini=s["ini"], n=round((s["fim"] - s["ini"]) * FPS)) for s in S if s["tipo"] == "fone"]))
from collections import Counter
tt = Counter(); 
for s in S: tt[s["tipo"]] += s["fim"] - s["ini"]
im = Counter(s["src"] for s in S if s["tipo"] == "img"); print(len(S), "cenas, média", round(J["dur"] / len(S), 2), "s;", {k: round(v) for k, v in tt.items()}, "| imagens usadas", len(im), "mais repetidas", im.most_common(6))
print("longas:", [(s["n"], s["tipo"], round(s["fim"] - s["ini"], 1)) for s in S if s["fim"] - s["ini"] > 9 and "n" in s][:40])
print("curtas:", [(s.get("n"), s["tipo"], round(s["fim"] - s["ini"], 2)) for s in S if s["fim"] - s["ini"] < 1.0])
