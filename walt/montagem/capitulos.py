"""Capítulos do youtube.md com os tempos REAIS (pecas.json, depois da etapa audio do montar_b.py).
Um capítulo por linha com [p: NOME  Título] (dois espaços); o 0:00 fica com o texto que já estava.
  python walt/montagem/capitulos.py 69"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent / f"video{sys.argv[1]}"
L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
P = json.loads((R / "pecas.json").read_text()); ini = {f["n"]: f["ini"] for f in P["frases"]}
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
y = (R / "youtube.md").read_text(encoding="utf-8")
cap = [re.search(r"(?m)^0:00 .*$", y).group(0)]
PLANO = R / "montagem.json"
extra = json.loads(PLANO.read_text(encoding="utf-8")).get("capitulos", {}) if PLANO.exists() else {}   # {linha: título} das partes sem [p:]
for n, l in enumerate(L, 1):
    if str(n) in extra: cap.append(f"{fmt(ini[n])} {extra[str(n)]}"); continue
    m = re.search(r"\[p:\s*([^\]]+?)\s{2,}([^\]]+)\]", l)
    if m: cap.append(f"{fmt(ini[n])} {m.group(1).replace('PART', 'Part')}: {m.group(2).strip()}")
seg = lambda c: sum(int(x) * k for x, k in zip(c.split()[0].split(":"), (60, 1)))
ok = []      # o YouTube descarta todos os capítulos se um deles tiver menos de 10 s
for c in cap:
    if not ok or (seg(c) - seg(ok[-1]) >= 10 and c.split(" ", 1)[1] != ok[-1].split(" ", 1)[1]): ok.append(c)
cap = ok
y = re.sub(r"(?ms)(^(?:## |⏱️ )Chapters\n+).*?(?=\n\n)", lambda m: m.group(1) + "\n".join(cap), y)
y = re.sub(r"\*\*Duração[^\n]*", f"**Duração:** {fmt(P['duracao'])}", y)
y = re.sub(r"(Stock|Archival) footage: [^\n]*?\)\.", "Archival footage: Prelinger Archives, archive.org (public domain).", y)
(R / "youtube.md").write_text(y, encoding="utf-8"); print("\n".join(cap))
