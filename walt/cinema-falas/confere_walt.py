"""confere_walt.py NN: cenas do Walt que passam do fim do clipe (a imagem congelaria). Mostra só as que param mais de 0,3 s."""
from comum import *
import subprocess
S = json.loads((T / "shots.json").read_text())
for s in S:
    if s["tipo"] != "walt": continue
    d = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", str(CLIPES / f"{s['clipe']}-4k.mp4")], capture_output=True, text=True).stdout.split()[0].strip(","))
    f = s["src"] + s["fim"] - s["base"]
    if f > d + .3: print(f"cena {s['id']} linha {s['n']} {s['clipe']}: para {f - d:.2f} s antes do corte (termina em {s['fim'] - (f - d):.2f})")
