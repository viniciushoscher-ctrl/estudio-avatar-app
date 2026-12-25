"""Prepara o celular: python telas.py NN pasta. Usa walt/motor-iphone/painel.py com os tempos do som.py; as ações da fala começam
quando o celular entra em cena. Grava pasta/eventos.json (para telas.js)."""
import sys, json, re, shutil, subprocess
from pathlib import Path
from plano import roteiro, limpa
nn, D = sys.argv[1], Path(sys.argv[2]); W = Path(__file__).resolve().parent.parent
C = json.loads((D / "cenas.json").read_text()); INI = {int(k): v for k, v in json.loads((D / "tempos.json").read_text()).items()}; L = roteiro(nn); fr = []
for n in range(1, len(L) + 1):
    cs = [c for c in C if c["linha"] == n and not c["mais"]]; f = [c for c in cs if c["tipo"] == "fone"]
    a = f[0]["ini"] if f else INI[n]; b = max([c["fim"] for c in f] or [cs[-1]["fim"]])
    fr.append(dict(n=n, ini=round(a, 3), fim=round(max(a + .5, b - .25), 3), pal=[p for c in C if c["linha"] == n for p in c.get("pal", [])],
        cenas=[c["ini"] for c in f], corte=bool(f) and (f[0]["id"] == 0 or C[f[0]["id"] - 1]["tipo"] != "fone")))
P = D / "pecas.json"; P.write_text(json.dumps(dict(frases=fr, duracao=C[-1]["fim"])))
r = subprocess.run([sys.executable, "painel.py", nn, "--pecas", str(P.resolve())], cwd=W / "motor-iphone", capture_output=True, text=True); print(r.stdout[-1500:], r.stderr[-800:])
E = json.loads((W / f"motor-iphone/eventos-v{nn}.json").read_text())
E["eventos"] = [e for e in E["eventos"] if e["op"] not in ("card", "reveal", "stamp", "pill", "crumb", "focus")]
A = (W / f"video{nn}/cenas.txt").read_text(encoding="utf-8")   # [fotos]: troca os desenhos da tela (rostos do FaceTime, foto aberta) por imagens
E["fotos"] = {k.strip(): f"img/{v.strip()}.png" for k, v in (l.split(" = ") for l in A.split("[fotos]")[1].split("\n[")[0].splitlines() if " = " in l)} if "[fotos]" in A else {}
(D / "eventos.json").write_text(json.dumps(E, ensure_ascii=False).replace("FOTOS/", f"file://{(D / 'img').resolve()}/"))   # "FOTOS/nome.png" nas telas: imagens do vídeo
