"""Vídeo 63: abertura no modelo Foco e público 65+, clipes prontos do Walt, QR perto dos 2 min e filmes antigos
de domínio público nas histórias. Fórmula: conselho invertido ("não volte para o antigo")."""
import json, re
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "video63"; R = D / "roteiro.txt"
L = [re.sub(r"\[w: fala-\d+\] ?|\[quadro\] ?", "", l) for l in R.read_text().rstrip("\n").split("\n")]
def acha(t):
    k = [i for i, l in enumerate(L) if t in l]; assert len(k) == 1, (t, k); return k[0]
i = acha("#1  The see-through glass look")
ABRE = """[sfx: hit] [virada: promessa do título | seis ajustes do iOS 27 para desligar já] [a: go display] If your iPhone updated itself last night, turn off these six iOS 27 settings now.
[sfx: whoosh] [virada: cold open 1 | a lista de lugares no Mapas] [a: go maps-loc] [a: hl Visited Places] There's a new list in Maps of the places you've been.
[sfx: whoosh] [virada: cold open 2 | o resumo que troca o sentido] [a: card summarywrong] Your phone rewrites your daughter's messages, and sometimes it gets them wrong.
[sfx: whoosh] [virada: cold open 3 | a Siri aprende com o app do banco] [a: go siriapp-bank] Siri is quietly learning from your bank app, and nobody asked you first.
[sfx: whoosh] [virada: cold open 4 | botões de vidro] [a: go liquidglass] And the buttons look like wet glass. Who on earth can read that?
[sfx: riser] [virada: conselho invertido | não volte: a atualização é a parte segura] [a: card goback] So can you go back to the old one? I asked at the store. And here's my answer. Don't. The update closes security holes. It's the good part. The problem is six new habits that came along with it.
[pausa: 0.5] [a: card two] Number two is the one that got me. My phone knew about my barber. I'll show you exactly where that list hides.
[sfx: swell] [virada: quem fala e a premissa | escolher os hábitos que ficam] [a: card walt] I'm Walt. We're not undoing anything today. We're choosing which new habits get to stay. One screen at a time, and you can switch any of them back.
[sfx: whoosh] [virada: promessa extra | depois dos 6, o que vale a pena manter] [a: card map] And after the six, the good part. What's worth keeping. A week with Apple Intelligence, ten quick tricks, quiet nights, and easier typing. The chapters are in the description.""".split("\n")
L = ABRE + L[i:]
k = acha("Want to go all the way?")
L.insert(k + 1, "[sfx: tick] [virada: placar | quantos dos seis estavam ligados] [a: card score] Now, keep a tally with me. Six settings today. Every time you find one already switched on, count it. I had five out of six, and I thought I was careful. We'll compare at the end.")
k = acha("There it is, hiding in plain sight.")
L[k] = "[sfx: hit] [virada: contraintuitivo | o mapa não esquece quando você vai embora] [a: go maps-loc] You'd think a map forgets a place once you've left it. It doesn't. There it is. Visited Places. When it's on, Maps keeps a list of the restaurants, stores, and offices you've been to, so it can suggest them later."
k = acha("That's all six. Your phone has the new software")
L[k] = "That's all six. So, how many were switched on? Write your number in the comments. And if it was six, you're in good company."
for t in ("[qr] All six of these", "Take your time with the camera. It's in the description too.", "A quick word, while we're on the subject", "A quick word, while we're halfway"): del L[acha(t)]
for t, c in (("That's everything. The new settings", "final"), ("Every step from today is in my printable", "guide"), ("What surprised you most after the update", "ask")):
    L[acha(t)] = f"[a: card {c}] " + L[acha(t)]
R.write_text("\n".join(L) + "\n")
n = lambda t: str(acha(t) + 1)
P = {"_doc": "Clipes prontos do Walt (vídeos 4-8), variando em relação ao 74 e ao 61. filmes = Prelinger/archive.org, domínio público.",
 "antes": {n("#1  The see-through glass look"): ["v05/fala-030"], n("#2  Visited Places in Maps"): ["v08/fala-096", "v08/fala-097"],
           n("If you like the idea of Maps remembering"): ["v08/fala-101"], n("#5  Siri learning from your bank"): ["v04/fala-012"], n("Saturday, I tried something"): []},
 "no_lugar": {n("That one alone made my phone feel"): ["v05/fala-031"], n("My workbook, The Phone Security Guide, covers"): ["v05/fala-035"], n("[end] Talk soon"): ["v08/fala-113"]},
 "qr_em": ["v08/fala-097"],
 "filmes": {n(t): list(v) for t, v in {
  "read the full message before you call anybody": ("RelaxedW1957", 673), "for a year, I ignored it": ("Century21964", 394),
  "I made myself a deal. One week": ("RelaxedW1957", 172), "My wife saw it on the fridge": ("American1962_2", 368),
  "I've got a kitchen timer right here": ("American1962_2", 398), "My coffee's still warm": ("Nationat1951", 92),
  "Two in the morning. Your phone buzzes": ("RelaxedW1957", 48), "then you lie awake thinking": ("RelaxedW1957", 749),
  "So we sleep badly instead": ("RelaxedW1957", 366), "What about my kids?": ("DateWith1950", 352),
  "A salesman calls once": ("RelaxedW1957", 687), "the one I'd want on my mother's phone": ("Nationat1951", 527),
  "still be the first to know": ("RelaxedW1957", 343), "see you at crunch": ("American1962_2", 497),
  "with three laughing faces": ("American1962_2", 512), "So, is it for people like me?": ("Century21964", 350)}.items()},
 "fundo_painel": "#0f1a2e"}
P["antes"] = {k: v for k, v in P["antes"].items() if v}
(D / "montagem.json").write_text(json.dumps(P, indent=1, ensure_ascii=False) + "\n")
T = D.parent / "motor-iphone/telas/v63.json"; d = json.loads(T.read_text()); f = "radial-gradient(110% 90% at 50% 25%,#123f42,#04100f)"
d["cartoes"].update(
 goback=dict(titulo="Go back to the old one?", emo="↩️", corpo="<b>Don't.</b><br>The update closes security holes.", fundo=f),
 two=dict(titulo="Number 2", emo="🗺️", corpo="A list of <b>places you've been</b>", rod="I'll show you where it hides", fundo=f),
 walt=dict(titulo="Keep the update", emo="📱", corpo="Choose which <b>new habits</b> stay.<br>Change any of them back.", rod="Walter Harper Tips", fundo=f),
 map=dict(tipo="lista", titulo="Today, in five parts", itens=[["6 settings to turn off", "iOS 27"], ["A week with Apple Intelligence", ""], ["10 quick tricks", ""], ["Quiet nights", ""], ["Easier typing", ""]], fundo=f),
 score=dict(titulo="Keep a tally", emo="✏️", corpo="How many of the <b>6</b><br>were already switched on?", rod="We compare at the end", fundo=f),
 final=dict(titulo="Your phone, your way", emo="👏", corpo="6 settings · Apple Intelligence · 10 tricks<br>quiet nights · easier typing", fundo=f),
 ask=dict(titulo="Tell me below", emo="💬", corpo="What <b>surprised you most</b><br>after the update?", fundo=f))
T.write_text(json.dumps(d, ensure_ascii=False, indent=1))
