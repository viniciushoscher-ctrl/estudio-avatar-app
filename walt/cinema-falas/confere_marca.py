"""confere_marca.py NN [todas]: lista as cenas de celular em que a linha com a marca amarela não aparece nem na fala nem no letreiro (com «todas», lista todas)"""
import json, os, re, sys
from pathlib import Path
NN = sys.argv[1]; T = Path(os.environ.get("TRAB", Path.home() / f"am{NN}")); D = Path(__file__).resolve().parent
S = json.loads((T / "shots.json").read_text()); L = json.loads((D.parent / f"motor-iphone/eventos-v{NN}.json").read_text())["eventos"]
W = [(w[1], w[0]) for s in json.loads((T / "tempos.json").read_text()) for w in s.get("pal") or []]
pal = lambda x: {w for w in re.sub(r"[^a-z0-9 ]", "", x.lower().replace("-", " ")).split() if len(w) > 2 and w not in ("the", "and", "your", "for")}
n = 0
for i, s in enumerate(S):
    if s["tipo"] != "fone": continue
    m = s["ini"] + .7 * (s["fim"] - s["ini"]); hl = tela = None
    for e in L:
        if e["t"] > m: break
        if e["op"] == "hl": hl = e["l"]
        if e["op"] in ("push", "go", "pop"): tela, hl = e.get("s"), None
    if not hl: continue
    letra = " / ".join(re.sub("<[^>]+>", " ", t["html"]) for t in s.get("txt") or [])
    fala = " ".join(w for t, w in W if s["ini"] - 1 <= t < s["fim"])
    if len(sys.argv) > 2 or not pal(hl) & pal(letra if letra else fala):
        n += 1; print(i, f"{int(s['ini'] // 60)}:{int(s['ini'] % 60):02d}", tela, "| MARCA:", hl, "| LETRA:", letra, "| FALA:", fala[:120])
print(n, "para olhar")
