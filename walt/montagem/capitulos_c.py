#!/usr/bin/env python3
"""Põe no youtube.md os tempos reais dos capítulos, medidos pelo montar_c.py (etapa audio).

  python capitulos_c.py 60
Capítulo antigo "Fix 1 ..." ou "#2 ..." vira o tempo da linha com a mesma marca [p: ]; os que não têm marca vêm de
montagem.json "capitulos": {"linha": "texto"}. O primeiro é sempre 0:00.
"""
import json, os, re, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent; V = sys.argv[1]; R = W / f"video{V}"
TMP = Path(os.environ.get("TMP_MONT", f"/home/user/mont{V}"))
L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
tl = json.loads((TMP / "linha_do_tempo.json").read_text()); ini = {}
for p in tl:
    n = p.get("linha")
    if n and n not in ini: ini[n] = p["ini"] / 25          # clipe do Walt antes da linha já conta como começo dela
cap = {int(k): v for k, v in json.loads((R / "montagem.json").read_text())["capitulos"].items()}
for n, l in enumerate(L, 1):
    m = re.search(r"\[p:\s*([^\]]*  [^\]]*)\]", l)
    if m and n not in cap: cap[n] = re.sub(r"  +", " ", m.group(1)).strip().replace("→", "-")
itens = [(0 if n == min(cap) else ini[n], t) for n, t in sorted(cap.items()) if t]
ok = [itens[0]]
for i, t in itens[1:]:
    if i - ok[-1][0] < 10: print("curto demais, fora:", t); continue      # o YouTube exige 10 s por capítulo
    ok.append((i, t))
txt = "\n".join(f"{int(i // 60)}:{int(i % 60):02d} {t}" for i, t in ok)
y = R / "youtube.md"; s = y.read_text(encoding="utf-8")
s = re.sub(r"(⏱️ Chapters\n).*?(\n\n)", lambda m: m.group(1) + txt + m.group(2), s, count=1, flags=re.S)
tot = (tl[-1]["ini"] + tl[-1]["n"]) / 25; s = re.sub(r"\(longo, [\d:]+\)", f"(longo, {int(tot // 60)}:{int(tot % 60):02d})", s, count=1)
y.write_text(s, encoding="utf-8"); print(txt)
