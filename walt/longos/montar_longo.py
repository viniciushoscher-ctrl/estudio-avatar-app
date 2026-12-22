"""Monta um vídeo longo (30+ min) do Walt juntando roteiros prontos.

Uso: python3 walt/longos/montar_longo.py walt/longos/L01.json
Gera walt/videoNN/roteiro.txt + resumo.json e walt/motor-iphone/telas/vNN.json,
onde NN = "num" do spec. Depois: cd walt/motor-iphone && python3 painel.py NN

Spec (JSON):
  num      número do vídeo longo (falas do Walt novas: 765+30·(num-31) em diante)
  abertura linhas novas que abrem o vídeo (no lugar do gancho da 1ª parte)
  partes   lista de {v, cortar:[n,...] ou "a-b", trocar:{n: linha}, antes:[linhas], depois:[linhas]}
           n = número da linha (1 = primeira linha não vazia) no roteiro da parte
  final    linhas novas no fim
Linhas novas do Walt: "[w: NOVA] texto" (numeradas aqui, em ordem).
Telas: as de cada parte entram com o mesmo nome; se o nome já existe com conteúdo diferente,
a tela da parte vira nome@v e as ações da parte passam a usar o nome novo. Cartões idem.
"""
import json, re, sys
from pathlib import Path

R = Path(__file__).resolve().parents[2]
M = R / "walt" / "motor-iphone" / "telas"
spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
num = spec["num"]; base = 765 + 30 * (num - 31); prox = [base]

def faixa(c):
    s = set()
    for x in (c if isinstance(c, list) else [c]):
        x = str(x)
        if "-" in x: a, b = map(int, x.split("-")); s |= set(range(a, b + 1))
        elif x: s.add(int(x))
    return s

def nova(l):
    if l.startswith("[w: NOVA]"):
        l = f"[w: fala-{prox[0]}]" + l[len("[w: NOVA]"):]; prox[0] += 1
    return l

telas, cartoes, remendos, resumo = {}, {}, {}, {"itens": []}
COMUM = set(json.loads((M / "comum.json").read_text(encoding="utf-8"))["telas"])
saida = [nova(l) for l in spec.get("abertura", [])]

ESPECIAIS = {"home", "settings", "lock", "root"}   # nomes fixos usados pelas ações home/root: não renomear

def renomeia(obj, mapa):
    """Troca só referências a telas: chaves "go" e o 1º item de "de"."""
    if isinstance(obj, dict):
        out = {}
        for k, x in obj.items():
            if k == "go" and isinstance(x, str): out[k] = mapa.get(x, x)
            elif k == "de" and isinstance(x, list) and x: out[k] = [mapa.get(x[0], x[0])] + x[1:]
            else: out[k] = renomeia(x, mapa)
        return out
    if isinstance(obj, list): return [renomeia(x, mapa) for x in obj]
    return obj

def junta_especial(a, b):
    """Duas versões de uma tela fixa (ex.: home): a nova vale, mas linhas/apps da antiga que faltam continuam."""
    c = json.loads(json.dumps(b))
    if "apps" in a:
        nomes = {n for _, n in c.get("apps", [])}
        c["apps"] = c.get("apps", []) + [x for x in a["apps"] if x[1] not in nomes]
    if "groups" in a and "groups" in c:
        ja = {r.get("l") for g in c["groups"] for r in g.get("rows", [])}
        for g in a["groups"]:
            extra = [r for r in g.get("rows", []) if r.get("l") not in ja]
            if extra: c["groups"].append({"rows": extra})
    return c

for p in spec["partes"]:
    v = p["v"]
    T = json.loads((M / f"v{v}.json").read_text(encoding="utf-8"))
    mt, mc = {}, {}
    for k, s in T.get("telas", {}).items():
        if k in ESPECIAIS and "over" in s and len(spec["partes"]) > 1:
            mt[k] = f"{k}@{v}"; continue          # tela inicial feita à mão: vale só nesta parte
        if k in COMUM and k not in ESPECIAIS and len(spec["partes"]) > 1:
            mt[k] = f"{k}@{v}"; continue          # versão própria de uma tela comum: só nesta parte
        if k in telas and telas[k] != s:
            if k in ESPECIAIS and "over" not in s and "over" not in telas[k]:
                print(f"aviso: tela fixa '{k}' difere em v{v}; juntei as duas")
            else: mt[k] = f"{k}@{v}"
    for k, s in T.get("cartoes", {}).items():
        if k in cartoes and cartoes[k] != s: mc[k] = f"{k}@{v}"
    for k, s in T.get("telas", {}).items():
        s = renomeia(s, mt)
        nk = mt.get(k, k)
        telas[nk] = junta_especial(telas[k], s) if (nk in ESPECIAIS and k in telas) else s
    for k, s in T.get("cartoes", {}).items(): cartoes[mc.get(k, k)] = s
    for k, s in T.get("remendos", {}).items():
        s = renomeia(s, mt); r = remendos.setdefault(k, {})
        for linha, x in s.items():
            if linha in r and r[linha] != x: print(f"AVISO remendo '{k}/{linha}' de v{v} difere; fica o primeiro")
            r.setdefault(linha, x)
    L = [l for l in (R / "walt" / f"video{v}" / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    corta, troca = faixa(p.get("cortar", [])), {int(k): x for k, x in p.get("trocar", {}).items()}
    saida += [nova(l) for l in p.get("antes", [])]
    primeira = True
    for i, l in enumerate(L, 1):
        if i in corta: continue
        l = troca.get(i, l)
        if isinstance(l, list):                # trocar por várias linhas: a última segue o caminho normal
            saida.extend(nova(x) for x in l[:-1]); l = l[-1]
        if primeira and "[a:" in l:          # o painel só abre os Ajustes sozinho na 1ª ação do vídeo: aqui, em cada parte
            primeira = False
            if not re.search(r"\[a:\s*(go|home|root|lockdemo)\b", l) and saida:
                l = (f"[a: go {mt['settings']}] " if "settings" in mt else "[a: root] ") + l
        if l.startswith("[w: NOVA]"): l = nova(l)
        def tr(m):
            verbo, arg = m.group(1), m.group(2).strip()
            if verbo == "go" and arg in mt: arg = mt[arg]
            if verbo == "card" and arg in mc: arg = mc[arg]
            return f"[a: {verbo} {arg}]"
        l = re.sub(r"\[a:\s*(go|card)\s+([^\]]+)\]", tr, l)
        if "home" in mt: l = re.sub(r"\[a:\s*home\s*\]", f"[a: go {mt['home']}]", l)
        if "settings" in mt: l = re.sub(r"\[a:\s*root\s*\]", f"[a: go {mt['settings']}]", l)
        saida.append(l)
    saida += [nova(l) for l in p.get("depois", [])]
saida += [nova(l) for l in spec.get("final", [])]
assert prox[0] <= base + 30, "falas novas demais para o bloco"

dest = R / "walt" / f"video{num}"; dest.mkdir(exist_ok=True)
(dest / "roteiro.txt").write_text("\n".join(saida) + "\n", encoding="utf-8")
out = {"telas": telas, "cartoes": cartoes}
if remendos: out["remendos"] = remendos
(M / f"v{num}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
w = sum(len(re.sub(r"\[[^\]]*\]", "", l).split()) for l in saida)
pz = sum(float(x) for l in saida for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
s = w * 0.384 + len(saida) * 0.45 + pz
print(f"v{num}: {len(saida)} linhas, {w} palavras, ~{int(s//60)}:{int(s%60):02d} (voz real), falas novas {base}–{prox[0]-1}")
print("telas renomeadas:", sorted(k for k in telas if "@" in k))
