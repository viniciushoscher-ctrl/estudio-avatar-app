"""Esboço automático de um spec de vídeo longo (revise antes de usar).
python3 walt/longos/esboco.py NUM "Título" v1 v2 v3 ...  > walt/longos/Lxx.json
Regras: 1ª parte perde o gancho (entra a "abertura"); as outras mantêm o gancho e ganham "Part N." antes;
todas perdem o fim (falas depois do último resumo); QR só na 1ª parte; quadro só na 2ª parte.
Linhas cortadas que tinham ação [a: ...] saem listadas em "_revisar"."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
num, titulo, vs = int(sys.argv[1]), sys.argv[2], [int(x) for x in sys.argv[3:]]
ORD = ["one", "two", "three", "four", "five", "six", "seven"]
spec = {"num": num, "titulo": titulo, "cap0": "", "nomes_partes": [], "thumb": "", "descricao": "",
        "abertura": ["[w: NOVA] TODO"], "partes": [], "final": ["[w: NOVA] TODO", "[w: NOVA] [end] Talk soon. I'm Walt. Take good care of yourself."], "_revisar": []}
for i, v in enumerate(vs):
    L = [l for l in (R / f"walt/video{v}/roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    W = lambda l: l.startswith("[w:")
    corta = set()
    k = 0
    while k < len(L) and W(L[k]): k += 1
    if i == 0: corta |= set(range(1, k + 1))
    ult = max((j for j, l in enumerate(L) if "reveal" in l or "card summary" in l), default=len(L) - 1)
    j = len(L) - 1
    while j > ult and W(L[j]): corta.add(j + 1); j -= 1
    for j, l in enumerate(L):
        if "[qr]" in l and i > 0:
            corta.add(j + 1)
            if j + 1 < len(L) and W(L[j + 1]) and re.search(r"camera|open|rush|Got it|take your time|link", L[j + 1], re.I): corta.add(j + 2)
        if "[quadro]" in l and i != 1:
            corta.add(j + 1)
            if j > 0 and "card guide" in L[j - 1] and W(L[j - 1]): corta.add(j)
    for n in sorted(corta):
        l = L[n - 1]
        if re.search(r"\[a:", l) or re.search(r"promis|number|minute|fix|pile|sign|now,", re.sub(r"\[[^\]]*\]", "", l), re.I):
            spec["_revisar"].append(f"v{v}:{n} {l[:140]}")
    p = {"v": v, "cortar": sorted(corta)}
    if i > 0: p["antes"] = [f"[w: NOVA] Part {ORD[i]}. TODO"]
    spec["partes"].append(p)
print(json.dumps(spec, ensure_ascii=False, indent=1))
