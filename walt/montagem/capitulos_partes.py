"""Capítulos do youtube.md com o tempo REAL da montagem (pecas.json), achando cada capítulo pela etiqueta [p: ...] do roteiro.
Uso: python3 walt/montagem/capitulos.py NN        (mostra AVISO para capítulo que não achou linha)"""
import json, os, re, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent; v = sys.argv[1]; R = W / f"video{v}"
L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
P = json.loads((R / "pecas.json").read_text()); ini = {f["n"]: f["ini"] for f in P["frases"]}
if "TEMPOS" in os.environ:  # montagem do cinema-longo: TEMPOS=pasta/tempos.json DURACAO=segundos
    ini = {int(k): v for k, v in json.loads(Path(os.environ["TEMPOS"]).read_text()).items()}; P["duracao"] = float(os.environ["DURACAO"])
norma = lambda s: re.sub(r"[^a-z0-9#]+", " ", s.lower()).strip()
etiqueta = [(n, norma(m)) for n, l in enumerate(L, 1) for m in re.findall(r"\[p:\s*([^\]]*)\]", l)]
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
PARTES = json.loads((R / "montagem.json").read_text(encoding="utf-8")).get("partes", {})
ult = 0
def troca(m):
    global ult
    nome = norma(m.group(2))
    if m.group(1) == "0:00": return m.group(0)
    parte = re.match(r"part (\d)", nome)      # abertura de cada parte: linha dada em montagem.json ("partes")
    achou = PARTES.get(parte.group(1)) if parte else next((n for n, e in etiqueta if n > ult and e and (e == nome or nome.startswith(e) or e.startswith(nome))), None)
    if not achou: print("  AVISO sem linha:", m.group(0)); return m.group(0)
    ult = achou - (1 if parte else 0); return f"{fmt(ini[achou])} {m.group(2)}"
p = R / "youtube.md"; s = p.read_text(encoding="utf-8")
s = re.sub(r"(?m)^(\d+:\d\d) (.+)$", troca, s)
s = re.sub(r"\(longo, [\d:]+\)", f"(longo, {fmt(P['duracao'])})", s)
if "--gravar" in sys.argv: p.write_text(s, encoding="utf-8")
print("\n".join(re.findall(r"(?m)^\d+:\d\d .+$", s)[:200]) if "-v" in sys.argv else f"v{v} {fmt(P['duracao'])}")
