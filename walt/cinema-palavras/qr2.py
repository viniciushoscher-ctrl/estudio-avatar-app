"""python qr2.py NN ini fim: põe o cartão do QR também perto dos 2 minutos (regra do canal), sem mexer na narração.
Tira as cenas cobertas e encurta o começo da seguinte. Escolher um respiro da fala, nunca um passo de ajuste."""
from comum import *
import shutil
a, b = round(float(sys.argv[2]) * 25) / 25, round(float(sys.argv[3]) * 25) / 25; f = D / "shots.json"; S = json.loads(f.read_text())
assert not any(s["tipo"] == "qr" and s["ini"] < 200 for s in S), "já tem"; assert 6 <= b - a <= 8 and any(abs(s["ini"] - a) < .001 for s in S)
shutil.copy(f, D / "shots-antes-qr2.json"); N, novo = [], None
for s in S:
    if s["fim"] <= a + .001 or s["ini"] >= b - .001: N.append(s); continue
    if novo is None: novo = dict(ini=a, txt=[], tipo="qr", ate=b, fim=b, n=s.get("n"), id=s["id"]); N.append(novo)
    if s["fim"] > b + .001:
        assert s["tipo"] in ("walt", "img") and s["fim"] - b > 1, "a cena seguinte não pode ser cortada"; d = b - s["ini"]; s["ini"] = b
        for x in s["txt"]: x["at"] = max(.08, round(x["at"] - d, 2))
        N.append(s)
f.write_text(json.dumps(N, ensure_ascii=False)); print(novo, N[N.index(novo) + 1])
