"""Gera walt/videoNN/youtube.md de um vídeo longo: título, descrição, capítulos (pela voz real:
0,384 s/palavra + 0,45 s por linha + pausas) e fontes juntadas das partes.
Uso: python3 walt/longos/youtube_longo.py walt/longos/L01.json"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); num = spec["num"]
L = [l for l in (R / f"walt/video{num}/roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
partes = spec.get("nomes_partes", [])
INICIOS = set()
for a, b in zip(spec["partes"], spec["partes"][1:]):     # 1ª fala de cada parte: o "antes" dela, ou a ponte no fim da anterior
    x = (b.get("antes") or [None])[0] or (a.get("depois") or [None])[-1]
    if x: INICIOS.add(re.sub(r"^\[w: NOVA\]\s*", "", x))
t, caps, parte = 0.0, [(0, spec.get("cap0", "Start here"))], 0
for l in L:
    m = re.search(r"\[p:\s*([^\]]+)\]", l)
    if re.sub(r"^\[w: fala-\d+\]\s*", "", l) in INICIOS:
        parte += 1; caps.append((t, f"PART {parte+1}: {partes[parte] if parte < len(partes) else ''}".strip()))
    elif m and partes and len(caps) == 1:
        caps.append((t, f"PART 1: {partes[0]}"))
    if m and "›" not in m.group(1) and "  " in m.group(1) and "Phone Security Guide" not in m.group(1):
        nome = re.sub(r"\s{2,}", " ", m.group(1)).replace("→", "-").strip()
        if not caps or caps[-1][1] != nome: caps.append((t, nome))
    w = len(re.sub(r"\[[^\]]*\]", "", l).split()); p = sum(float(x) for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
    t += w * 0.384 + 0.45 + p
fontes = []
for p in spec["partes"]:
    y = (R / f"walt/video{p['v']}/youtube.md").read_text(encoding="utf-8")
    i = y.find("📚 Sources")
    if i < 0: continue
    for s in y[i:].splitlines()[1:]:
        if not s.startswith("- "):
            if s.strip(): break
            continue
        if s not in fontes: fontes.append(s)
fmt = lambda s: f"{int(s//60)}:{int(s%60):02d}" if s < 3600 else f"{int(s//3600)}:{int(s%3600//60):02d}:{int(s%60):02d}"
caps = sorted(caps, key=lambda c: c[0]); ok = []
for c in caps:                      # YouTube: capítulos com pelo menos 10 s; o de PART vence
    if ok and c[0] - ok[-1][0] < 10:
        if c[1].startswith("PART"): ok[-1] = (ok[-1][0], c[1])
        continue
    ok.append(c)
caps = ok
out = f"""# Vídeo {num} (longo, {fmt(t)}) — YouTube

Partes: {', '.join(str(p['v']) for p in spec['partes'])}. Montado por walt/longos/montar_longo.py ({Path(sys.argv[1]).name}).

## Título principal
{spec['titulo']}

## Thumbnail
{spec.get('thumb', '')}

## Descrição
{spec.get('descricao', '')}

📘 The Phone Security Guide, my printable workbook (big letters, a box to check for every step):
https://phonesecurityguide.gumroad.com/l/phone-security-guide

⏱️ Chapters
""" + "\n".join(f"{fmt(a)} {b}" for a, b in caps) + "\n\n📚 Sources\n" + "\n".join(fontes) + "\n"
(R / f"walt/video{num}/youtube.md").write_text(out, encoding="utf-8")
print(out[:300]); print(len(caps), "capítulos; total", fmt(t))
