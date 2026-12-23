"""python creditos.py NN: põe no youtube.md o crédito das músicas usadas ([musicas] do cenas.txt), obrigatório pela licença CC BY,
tira o crédito de filmes antigos (a montagem nova não usa) e avisa se a descrição passa de 5.000 letras."""
import sys, re
from pathlib import Path
V = Path(__file__).resolve().parent.parent / f"video{sys.argv[1]}"; p = V / "youtube.md"; s = p.read_text(encoding="utf-8")
m = [l.split()[0].replace("_", " ") for l in (V / "cenas.txt").read_text(encoding="utf-8").split("[musicas]")[1].split("\n[")[0].splitlines() if l.strip()]
T = "🎵 Music: " + ", ".join(f'"{x}"' for x in m[:-1]) + f' and "{m[-1]}" by Kevin MacLeod (incompetech.com)\nLicensed under Creative Commons: By Attribution 4.0\nhttp://creativecommons.org/licenses/by/4.0/\n'
s = re.sub(r"🎵 Music:.*\n.*\n.*\n", "", s); s = re.sub(r"🎞️ Vintage scenes:.*\n", "", s); s = re.sub(r"Archive footage:[^.]*\. ", "", s)
s, n = re.subn(r"(?m)^(Walt's stories)", lambda _: T + "Walt's stories", s, count=1); assert n, "sem a linha do apresentador"
p.write_text(s, encoding="utf-8"); d = s.split("## Descrição")[1].split("\n## ")[0].strip() if "## Descrição" in s else s
print(V.name, len(d), "letras" + (" PASSA DE 5000" if len(d) > 5000 else ""))
