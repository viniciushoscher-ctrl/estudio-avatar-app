"""Capítulos do youtube.md pelos tempos REAIS (pecas.json da etapa audio). Um capítulo por [p: a  b] do roteiro; mantém o nome do 1º.
  python walt/cinema-falas/capitulos.py 70"""
import json, re, sys
from pathlib import Path
W = Path(__file__).resolve().parents[1]; V = sys.argv[1]; R = W / f"video{V}"
L = [l for l in (R / "roteiro.txt").read_text().splitlines() if l.strip()]
P = json.loads((R / "pecas.json").read_text()); F = {f["n"]: f["ini"] for f in P["frases"]}
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
y = (R / "youtube.md").read_text()
primeiro = re.search(r"(?m)^0:00 (.+)$", y).group(1); caps, ult = [(0, primeiro)], 0
for n, l in enumerate(L, 1):
    m = re.search(r"\[p:\s*([^\]]*?)  ([^\]]*)\]", l)
    if not m or "Practice" in m.group(2): continue
    a, b = m.group(1).strip(), m.group(2).strip()
    if F[n] - ult < 10: continue                      # o YouTube exige 10 s entre capítulos
    a = a.replace(" · ", ". ", 1) if re.match(r"\d", a) else a
    caps.append((F[n], f"{a} ({b})" if re.match(r"\d+\.", a) else f"{a}: {b}")); ult = F[n]
bloco = "\n".join(f"{fmt(t)} {n}" for t, n in caps)
y = re.sub(r"(?ms)^0:00 .*?(?=\n\n)", lambda m: bloco, y, count=1)
y = re.sub(r"(\*\*Duração[^:]*:\*\*) .*", lambda m: f"**Duração:** {fmt(P['duracao'])}", y)
(R / "youtube.md").write_text(y); print(bloco)
