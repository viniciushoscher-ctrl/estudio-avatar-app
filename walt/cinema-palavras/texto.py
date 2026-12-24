"""python texto.py NN: põe no youtube.md do vídeo os capítulos com o tempo real, a duração e os créditos (música e fotos)."""
from comum import *
J = json.loads((D / "itens.json").read_text()); ini = {}
for x in J["itens"]: ini.setdefault(x["n"], x["ini"])
y = R / "youtube.md"; s = y.read_text(encoding="utf-8"); velho = [x.split(" ", 1)[1] for x in re.search(r"Chapters\n+(.*?)\n\n", s, re.S).group(1).splitlines()]
cap = {int(k): v for k, v in M.get("capitulos", {}).items()}
for n, l in enumerate(L, 1):
    m = re.search(r"\[p:\s*([^\]]*)\]", l)
    if m and "›" not in m.group(1).split("  ")[0] and n not in cap: cap[n] = re.sub(r"  +", " ", m.group(1)).strip().replace("→", "-")
if "capitulos" not in M: cap[1] = velho[0]
ok = []
for n, t in sorted(cap.items()):
    i = ini[n] if ok else 0
    if t and (not ok or i - ok[-1][0] >= 10): ok.append((i, t))      # o YouTube exige 10 s por capítulo
txt = "\n".join(f"{int(i // 60)}:{int(i % 60):02d} {t}" for i, t in ok)
s = re.sub(r"(Chapters\n+).*?(\n\n)", lambda m: m.group(1) + txt + m.group(2), s, count=1, flags=re.S)
d = J["dur"]; s = re.sub(r"\(longo, [\d:]+\)", f"(longo, {int(d // 60)}:{int(d % 60):02d})", s, count=1)
mus = list(dict.fromkeys(x[2] for x in json.loads((AQUI / f"v{V}/musica.json").read_text())))
s = re.sub(r"\n*(🎞️|🎵|📷)[^\n]*", "", s).rstrip() + "\n\n🎵 Music by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0, http://creativecommons.org/licenses/by/4.0/ : " + "; ".join(mus) + ".\n"
fo = AQUI / f"v{V}/creditos-fotos.json"
if fo.exists(): s += "\n📷 Whale photos: iNaturalist contributors, public domain (CC0): " + ", ".join(v.split(" ")[0] for v in json.loads(fo.read_text()).values()) + "\n"
y.write_text(s, encoding="utf-8"); print(txt)
