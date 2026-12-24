"""Cenas extras (Mixkit) para linhas sem [b:] fora das telas: lê cenas_busca de walt/videoNN/montagem.json,
# NÃO USAR (22/12/2026): os termos da Mixkit (item 9.10) proíbem baixar em massa por script. Mantido só como registro.
baixa 1 clipe por linha (licença videoFree conferida, sem repetir os do broll.json) e grava em cenas_extra."""
import json, subprocess, sys
from pathlib import Path
sys.argv = sys.argv[:2]
import broll as B
v = sys.argv[1]; R = B.W / f"video{v}"
M = json.loads((R / "montagem.json").read_text()); usados = set()
if (R / "broll.json").exists():
    for c in json.loads((R / "broll.json").read_text()):
        usados |= {k["id"] for k in c["clipes"]}
(R / "broll").mkdir(exist_ok=True)
for n, q in M["cenas_busca"].items():
    if M["cenas_extra"].get(n): continue
    for cid, nome in B.busca(q):
        if cid in usados: continue
        lic, pag = B.licenca(cid, nome)
        if lic != "videoFree": continue
        for res in ("2160", "1080", "720"):
            url = f"https://assets.mixkit.co/videos/{cid}/{cid}-{res}.mp4"
            if B.head_ok(url):
                dst = R / "broll" / f"{cid}.mp4"
                if not dst.exists(): subprocess.run(["curl", "-s", "-m", "300", "-o", str(dst), url])
                M["cenas_extra"][n] = [f"broll/{cid}.mp4"]; usados.add(cid); break
        if M["cenas_extra"].get(n): break
    print(n, q, M["cenas_extra"].get(n), flush=True)
    (R / "montagem.json").write_text(json.dumps(M, ensure_ascii=False, indent=1))
