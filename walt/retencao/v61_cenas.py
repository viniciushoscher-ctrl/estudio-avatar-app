"""Vídeo 61: cenas das histórias com filmes antigos de domínio público (Prelinger, archive.org), sem Mixkit.
Grava "filmes" no montagem.json: {linha: [filme, segundo de início]}. As demais histórias ficam nas telas."""
import json, re
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "video61"; R = D / "roteiro.txt"
L = [re.sub(r"\[b:[^\]]*\] ?", "", l) for l in R.read_text().rstrip("\n").split("\n")]
F = {"My wife set hers so big": ("DateWith1950", 176), "Somewhere in your kitchen there's a drawer": ("Nationat1951", 512),
 "So today we count down seven": ("American1962_2", 622), "argued with his wife for years about a bush": ("American1962_2", 216),
 "the waiter answered so fast": ("American1962_2", 591), "old pound cake recipe": ("DateWith1950", 20),
 "Before number one, a word about paper": ("Nationat1951", 540), "Prescriptions, warranties": ("Nationat1951", 276),
 "I once sent a text meant for my doctor": ("DateWith1950", 244), "I thought my life was over": ("RelaxedW1957", 296),
 "Nobody told me. Not the store": ("RelaxedW1957", 404), "Two minutes. That's all I needed": ("American1962_2", 398),
 "I write all my birthday texts": ("DinnerPa1945", 797), "I found my old neighbor's phone number": ("Nationat1951", 32),
 "I used to run my whole day on sticky notes": ("RelaxedW1957", 717), "Now my phone remembers for me": ("RelaxedW1957", 673),
 "you're spending one whole day with me": ("American1962_2", 155), "her chocolate shows up like magic": ("Shopping1957", 190),
 "That's my day. No sticky notes": ("RelaxedW1957", 343), "Seeing the grandkids' faces": ("DateWith1950", 233),
 "calling Grandma meant a long-distance bill": ("Nationat1951", 154), "calls me from her school bus": ("American1962_2", 512),
 "I do this every Sunday at five": ("DateWith1950", 295), "Same family, same love": ("American1962_2", 245)}
def acha(t): return next(k for k, l in enumerate(L) if t in l)
for t, c in (("You did the whole thing", "final"), ("Every step from today is in my printable workbook", "guide"), ("Which one will you use first", "ask")):
    k = acha(t)
    if "[a:" not in L[k]: L[k] = f"[a: card {c}] " + L[k]
R.write_text("\n".join(L) + "\n")
P = json.loads((D / "montagem.json").read_text())
P["filmes"] = {str(acha(t) + 1): list(v) for t, v in F.items()}
(D / "montagem.json").write_text(json.dumps(P, indent=1, ensure_ascii=False) + "\n")
T = D.parent / "motor-iphone/telas/v61.json"; d = json.loads(T.read_text()); f = d["cartoes"]["walt"]["fundo"]
d["cartoes"]["final"] = dict(titulo="You did the whole thing", emo="👏", corpo="13 settings · free tools · Messages<br>a day with your phone · FaceTime", fundo=f)
d["cartoes"]["ask"] = dict(titulo="Tell me below", emo="💬", corpo="Which one will you use <b>first</b>?<br>And what was your <b>score</b>?", fundo=f)
T.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(P["filmes"])
