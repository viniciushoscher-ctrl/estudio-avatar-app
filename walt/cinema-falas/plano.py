"""plano.py NN: cenas.txt + tempos.json -> shots.json (cada cena presa a uma palavra da narração).
cenas.txt:  N: [palavra[#k]@] tipo ... ["letreiro"] / ...
  i IMAGEM [in|lento|dir|esq]   foto em tela cheia com a câmera andando
  f [L|R|C|alvo]                iPhone grande (telas do roteiro); alvo = perto do que está marcado na tela
  p PLACAR n                    placar com n itens marcados          t "A|B|*C*"   caminho em letras enormes
  c CAM NOME "<recebida|>enviada|!aviso"   conversa no iPhone ("<=TEXTO" = letra enorme)         x CAM "$valor|+variação|alerta"   aplicativo falso de investimento
  b PÁGINA                      página da apostila                   v [FILME INÍCIO]  filme de domínio público (sem nada: o próximo de montagem.json)
  l "TÍTULO|palavra>item|0>item"   lista com título; cada item entra na palavra dele (0 = já aparece)
  >palavra[#k] depois do letreiro de uma imagem: o letreiro entra nessa palavra
letreiro: *amarelo*, ~ quebra a linha. Linha sem cena = iPhone, com câmera alternada."""
from comum import *
S = json.loads((T / "tempos.json").read_text()); FAL = {s["n"]: s for s in S if s["tipo"] == "fala"}
EV = json.loads((W / f"motor-iphone/eventos-v{V}.json").read_text())["eventos"]
FPS = 25; q25 = lambda x: round(x * FPS) / FPS
html = lambda s: re.sub(r"\*([^*]+)\*", r"<b>\1</b>", s).replace("~", "<br>")
C = {}
for l in (VD / "cenas.txt").read_text(encoding="utf-8").splitlines():
    if l.strip() and not l.startswith("#"): n, _, r = l.partition(":"); C[int(n)] = [x.strip() for x in re.split(r'\s/\s(?=(?:[^"]*"[^"]*")*[^"]*$)', r.strip()) if x.strip()]
avisos = []
MJ = json.loads((VD / "montagem.json").read_text())["filmes"] if (VD / "montagem.json").exists() and "filmes" in (VD / "montagem.json").read_text() else {}
MJ = {k: list(v) for k, v in MJ.items()}
def quando(n, a, apos):
    f = FAL[n]; a, _, k = a.partition("#"); c = [t for w, t in f["pal"] if norm(w) == norm(a)]
    if k: k = int(k)
    else:                                              # sem #k: a próxima depois da cena anterior, de preferência com a mesma maiúscula («And» começa frase, «and» não)
        cru = lambda w: re.sub(r"[^\w']", "", w.replace("’", "'"))
        d = [t for w, t in f["pal"] if cru(w) == cru(a) and t > apos + .3]
        c = d or [t for t in c if t > apos + .3] or c; k = 0
    if k >= len(c):
        avisos.append(f"linha {n}: palavra '{a}#{k}' não achada"); return None
    return c[k]
bgs = lambda n: CENA["partes"][str(max(int(k) for k in CENA["partes"] if int(k) <= n))]
OUT, cont = [], dict(mov=0, cam=0, bg=0)
MOV = ["in", "dir", "lento", "esq"]
def rotulo_auto(t0, t1):
    """letreiro do iPhone: o que está marcado ou é tocado nesse trecho"""
    for e in EV:
        if t0 - .3 <= e["t"] <= t1 - .8 and e.get("l"):
            if e["op"] == "hl": return "*" + e["l"] + "*", max(.15, e["t"] - t0)
            if e["op"] == "tap": return "Tap~*" + e["l"] + "*", max(.15, e["t"] - t0)
    return None, 0
def quebra(s):
    s = s.replace("Walt Harper", "your name").replace("*Walt's Old iPhone*", "your~*old iPhone*") if s.startswith("Tap") else s
    if "~" in s or len(s) < 17: return s
    a = s.strip("*"); p = a.split(); r, l = [], ""
    for w in p:
        if len(l) + len(w) > 13 and l: r.append(l); l = w
        else: l = (l + " " + w).strip()
    return "~".join("*" + x + "*" for x in r + [l])
def cena(n, txt, t):
    asp = re.findall(r'"([^"]*)"', txt); let = asp[0] if asp else None; p = re.sub(r'"[^"]*"', "", txt).split(); w = next((x[1:] for x in p if x[0] == ">"), None); p = [x for x in p if x[0] != ">"]; k = p[0]; d = dict(ini=t, n=n)
    if k == "i":
        if len(p) > 2: mv = p[2]
        else: mv = MOV[cont["mov"] % 4]; cont["mov"] += 1
        d.update(tipo="img", src=p[1], mov=mv)
        if let: d["txt"] = [dict(html=html(let), at=max(.2, (quando(n, w, t - .4) or t) - t - .1) if w else .2, pos="be")]
    elif k == "l":
        q = [x.split(">", 1) for x in let.split("|")[1:]]; d.update(tipo="trilha", tit=html(let.split("|")[0]), itens=[html(b) for _, b in q], cru=[], passo=[]); u = t
        for a, _ in q: u = u if a == "0" else max(u, (quando(n, a, u - .3) or u) - .05); d["passo"].append(0 if a == "0" else round(max(.05, u - t), 2))
    elif k == "f": d.update(tipo="fone", cam=p[1] if len(p) > 1 else None, let=let)
    elif k == "p": d.update(tipo="placar", nome=p[1], n0=int(p[2]), tit=html(let or ""))
    elif k == "t": d.update(tipo="trilha", itens=[html(x) for x in let.split("|")], cru=[re.sub(r"[*~]", "", x) for x in let.split("|")])
    elif k == "b": d.update(tipo="papel", pag=int(p[1]), txt=[dict(html=html(let), at=.3, pos="dir")] if let else [])
    elif k == "c": d.update(tipo="fone", cam=p[1], chat=let.split("|"), nome=p[2], let=asp[1] if len(asp) > 1 else "")
    elif k == "x": d.update(tipo="fone", cam=p[1], saldo=(let.split("|") + ["", ""])[:3], let=asp[1] if len(asp) > 1 else "")
    elif k == "v" and len(p) == 1:
        if not MJ.get(str(n)): raise SystemExit(f"linha {n}: sem filme em montagem.json")
        a, b, _ = MJ[str(n)].pop(0); d.update(tipo="filme", arq=a, de=float(b), txt=[dict(html=html(let), at=.2, pos="be")] if let else [])
    elif k == "v": d.update(tipo="filme", arq=p[1], de=float(p[2]), txt=[dict(html=html(let), at=.2, pos="be")] if let else [])
    else: raise SystemExit(f"linha {n}: cena '{txt}'")
    return d
for s in S:
    n = s["n"]
    if s["tipo"] == "sub": OUT.append(dict(tipo="sub", ini=s["ini"], n=n, clipe=s["clipe"], base=s["ini"])); continue
    if s["tipo"] == "walt":
        x = dict(tipo="walt", ini=s["ini"], n=n, clipe=s["clipe"], src=s["src"], base=s["ini"], z=1.0, qr=s["qr"], txt=[])
        if s["clipe"] == CENA.get("nome_em"): x["txt"] = [dict(html="Walt Harper<small>Walter Harper Tips</small>", at=.05, pos="be")]
        OUT.append(x); u = s["ini"]; z = 0
        for (w, t), (w2, t2) in zip(s["pal"], s["pal"][1:]):   # aproxima ou afasta no começo de uma frase
            if w[-1] in ".,?" and t2 - u > 2.6 and s["fim"] - t2 > 1.6 and not s["qr"]:
                z ^= 1; OUT.append(dict(x, ini=t2 - .06, z=1.16 if z else 1.0, txt=[])); u = t2
        continue
    L = []
    for i, c in enumerate(C.get(n, ["f"])):
        m = re.match(r"([\w'’.-]+(?:#\d)?)@\s*(.*)", c); t = s["ini"] - (.12 if i == 0 else 0)
        if m:
            t = quando(n, m.group(1), L[-1]["ini"] if L else s["ini"] - 1); c = m.group(2)
            if t is None: continue
            t -= .1
        L.append(cena(n, c, t))
    for a, b in zip(L, L[1:]):
        if b["ini"] <= a["ini"]: avisos.append(f"linha {n}: cena fora de ordem ({b['ini']:.1f})")
    OUT += L
OUT.sort(key=lambda x: x["ini"]); FIM = q25(S[-1]["fim"] + (ENC["fim"] if ENC else 1.6)); OUT[0]["ini"] = 0
i = 1
while i < len(OUT):                                  # cena de menos de 0,75 s: a anterior continua no lugar dela
    prox = OUT[i + 1]["ini"] if i + 1 < len(OUT) else FIM
    if prox - OUT[i]["ini"] < .75 and OUT[i]["tipo"] != "walt": OUT.pop(i)
    else: i += 1
for i, s in enumerate(OUT): s["fim"] = OUT[i + 1]["ini"] if i + 1 < len(OUT) else FIM
# cenas compridas: corta no começo de uma palavra perto do meio, com outro enquadramento
PAL = sorted((t, w, a[-1]) for s in S if s["tipo"] == "fala" for (a, _), (w, t) in zip([(".", 0)] + s["pal"], s["pal"]))
def corte(a, b, alvo):
    c = [(abs(t - alvo) - (1.6 if p in ".?!" else .8 if p in ",:" else 0), t) for t, w, p in PAL if a + 1.7 < t < b - 1.5]; return min(c)[1] - .08 if c else None
R = []
for s in OUT:
    mx = {"img": 6.2, "fone": 5.2, "papel": 6, "filme": 5}.get(s["tipo"], 99); fila = [s]
    while fila:
        x = fila.pop(0); d = x["fim"] - x["ini"]; t = corte(x["ini"], x["fim"], x["ini"] + d / max(2, round(d / (mx * .72)))) if d > mx else None
        if not t: R.append(x); continue
        b = dict(x, ini=t); x = dict(x, fim=t); R.append(x); tarde = []
        if x["tipo"] == "img":       # letreiro que só entra depois do corte vai para a segunda metade
            tarde = [dict(q, at=max(.2, q["at"] - (t - x["ini"]))) for q in x.get("txt", []) if q["at"] > t - x["ini"] - .8]; x["txt"] = [q for q in x.get("txt", []) if q["at"] <= t - x["ini"] - .8]
        if b["tipo"] == "img": b.update(txt=tarde, z0=1.0 if x.get("z0", 1) > 1 else 1.28, mov={"in": "esq", "lento": "dir", "dir": "lento", "esq": "in"}[x["mov"]])
        if b["tipo"] == "fone": b.update(cam="C" if x.get("cam") == "alvo" else None, let="" if "chat" in b or "saldo" in b else None, pronto=1)
        if b["tipo"] == "papel": b.update(txt=[dict(q, at=-1) for q in b["txt"]])
        if b["tipo"] == "filme": b.update(txt=[], de=b["de"] + t - x["ini"])
        fila.insert(0, b)
for s in R:                                          # letreiro no fim da cena: entra antes, para ficar pelo menos 1,7 s (público 65+)
    if s["tipo"] in ("img", "filme"):
        for q in s.get("txt") or []: q["at"] = max(.2, min(q["at"], s["fim"] - s["ini"] - 1.7))
ant = None; CAMS = ["L", "alvo", "R", "alvoR"]
for i, s in enumerate(R):
    s["id"] = i; s["ini"], s["fim"] = q25(s["ini"]), q25(s["fim"])
    if s["tipo"] == "fone":
        if not s["cam"]:
            s["cam"] = CAMS[cont["cam"] % 4]; cont["cam"] += 1
            if s["cam"] == ant: s["cam"] = CAMS[cont["cam"] % 4]; cont["cam"] += 1
        elif s["cam"] == "alvo" and cont["cam"] % 2: s["cam"] = "alvoR"
        cont["cam"] += s["cam"].startswith("alvo"); let = s.pop("let"); at = .25
        if let is None: let, at = rotulo_auto(s["ini"], s["fim"]); let = quebra(let) if let else None
        s["txt"] = [dict(html=html(let), at=round(at, 2), pos="esq" if s["cam"] in ("R", "alvoR") else "dir")] if let and s["cam"] != "C" else []
        if "chat" in s:
            q = len(s["chat"]); D = s["fim"] - s["ini"]; s["passo"] = [0] * q if s.get("pronto") else [round(.12 + j * max(.4, (D - 1.2) / q), 2) for j in range(q)]
        if not s["txt"]: s["cam"] = "C"
        if s["cam"] == "C" and ant == "C": s["cam"] = "C2"
        ant = s["cam"]
    if s["tipo"] in ("fone", "papel", "placar", "trilha"):
        g = bgs(s["n"]); s["bg"] = g[s["n"] % len(g)]
    if s["tipo"] == "trilha" and not s["cru"] and s["tit"]: pass
    elif s["tipo"] == "trilha":
        ps = [(norm(w), t) for w, t in FAL[s["n"]]["pal"]]; k = 0; s["passo"] = []
        for j, it in enumerate(s["cru"]):
            a = [norm(w) for w in it.split()]; h = next((x for x in range(k, len(ps)) if ps[x][0] == a[0] or (len(a) > 1 and ps[x][0] == a[1])), None)
            if h is None: s["passo"].append(round((s["fim"] - s["ini"]) * (j + .3) / (len(s["cru"]) + .3), 2))
            else: k = h + 1; s["passo"].append(round(max(.05, ps[h][1] - s["ini"] - .05), 2))
        s["passo"].sort()
    if s["tipo"] == "placar": s["itens"] = CENA["placares"][s["nome"]]; s["passo"] = [.55] if s["n0"] else []
    if s["fim"] - s["ini"] < .7: avisos.append(f"cena {i} linha {s['n']} curta: {s['fim'] - s['ini']:.2f}")
json.dump(R, open(T / "shots.json", "w"))
from collections import Counter
print(len(R), "cenas", dict(Counter(s["tipo"] for s in R)), f"{FIM / 60:.2f} min, média {FIM / len(R):.1f} s")
D = Counter(); [D.update({s["tipo"]: s["fim"] - s["ini"]}) for s in R]; print({k: f"{v / 60:.1f} min" for k, v in D.items()})
im = {s["src"] for s in R if s["tipo"] == "img"} | {s["bg"] for s in R if "bg" in s}; fl = [x for x in sorted(im) if not (T / f"img/{x}.png").exists()]; print("imagens usadas", len(im), "faltam", len(fl))
for a in avisos: print("AVISO", a)
