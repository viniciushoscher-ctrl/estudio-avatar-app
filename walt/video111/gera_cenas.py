"""Gera cenas.txt do vídeo 111 (volta no quarteirão com prancheta): python walt/video111/gera_cenas.py. Personagens e casa repetidos ficam em um lugar só."""
from pathlib import Path
A = Path(__file__).resolve().parent
M = {"DUTCH": "a lean man in his seventies with a deeply lined face, gray stubble, a flat brown cap and a tan corduroy jacket",
     "DOLORES": "a lively woman in her late seventies with curly white hair and a lavender cardigan",
     "CASA": "a cream one-story American house with a dark green front door and brick steps",
     "LADRAO": "a man in his thirties with a plain gray hooded sweatshirt and a baseball cap without logo",
     "COLETE": "a man in his forties with a plain white hard hat and a plain orange safety vest",
     "ELA": "a woman in her seventies with short silver hair and a mustard yellow sweater",
     "NING": "Nobody in the picture."}
t = (A / "cenas-fonte.txt").read_text(encoding="utf-8")
for k, v in M.items(): t = t.replace("{" + k + "}", v)
assert "{" not in t, t[t.index("{") - 60:][:120]
(A / "cenas.txt").write_text(t, encoding="utf-8")
