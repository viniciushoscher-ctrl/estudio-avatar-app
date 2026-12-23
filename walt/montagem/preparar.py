"""Prepara um vídeo vindo da fila de roteiros para o montar_b.py: fundo emendado, telas "liso", letreiros laterais e filmes antigos.
  python3 walt/montagem/preparar.py NN    (os filmes de cada vídeo ficam em FILMES; o resto vale para qualquer um)"""
import json, re, sys
from pathlib import Path
W = Path(__file__).resolve().parents[1]; V = sys.argv[1]
COR = {"83": "#4a4220,#14120a", "84": "#22405f,#0a121c"}
FILMES = {
 "83": {"8": ["RelaxedW1957", 356], "46": ["Sleepfor1950", 579.3], "70": ["Exercise1949", 60], "74": [["Townandt1950", 255.3], ["Townandt1950", 579.3]], "89": ["Photogra1946", 83.8],
        "100": ["OnceUpon1956", 404.3], "129": ["Sleepfor1950", 370.3]},
 "84": {"2": ["YourPerm1951", 444.3], "8": ["AsOthers1953", 165.5], "40": [["PlaneTal1965", 215], ["HowtoGoP1954", 494.3]], "48": ["Townandt1950", 202.3],
        "73": ["ThisIsYo1951", 473], "75": ["YourPerm1951", 535.3], "79": ["Sleepfor1950", 487.3], "137": ["Nationat1951", 88.3]}}
fundo = f"radial-gradient(60% 85% at 50% 42%,{COR.get(V, '#21406b,#0a1220')}) center/3840px 2160px"
p = W / f"video{V}/montagem.json"; m = json.loads(p.read_text())
m.update(fundo_painel=fundo, laterais=m.get("laterais", {}), filmes=FILMES.get(V, {})); p.write_text(json.dumps(m, indent=1, ensure_ascii=False))
b = W / f"video{V}/broll.json"
if not b.exists(): b.write_text("[]")
t = W / f"motor-iphone/telas/v{V}.json"; D = json.loads(t.read_text()); D["fundo"], D["liso"] = fundo, 1
for c in D["cartoes"].values(): c["fundo"] = fundo
t.write_text(json.dumps(D, ensure_ascii=False, indent=1))
L = [l for l in (W / f"video{V}/roteiro.txt").read_text().splitlines() if l.strip()]
print("linhas [b:] sem filme:", [n for n, l in enumerate(L, 1) if "[b:" in l and str(n) not in m["filmes"]])
