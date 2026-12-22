"""68: abertura no modelo Foco + público 65+, sem fala nova do Walt na câmera (clipes prontos + cenas Coverr).
Parte do roteiro do commit 663816a. Uso: python3 v68_foco.py && python3 viradas.py 68"""
import json, re, subprocess
from pathlib import Path
W = Path(__file__).resolve().parents[1]; P = W / "video68/roteiro.txt"
L = subprocess.run(["git", "-C", str(W), "show", "663816a:walt/video68/roteiro.txt"], capture_output=True, text=True, check=True).stdout.rstrip("\n").split("\n")
L = [re.sub(r"\[(w: fala-\d+|quadro|end)\] ", "", l) for l in L]
CENAS = []   # (trecho da linha, cena)
def ix(s):
    k = [i for i, l in enumerate(L) if s in l]; assert len(k) == 1, (s, k); return k[0]
def sub(s, a, b): k = ix(s); assert a in L[k], (a, L[k]); L[k] = L[k].replace(a, b)
def troca(s, novo): L[ix(s)] = novo
def dep(s, *n): k = ix(s) + 1; L[k:k] = list(n)
def cena(s, *c): k = ix(s); L[k] = re.sub(r"^((?:\[(?:sfx|virada)[^\]]*\] )*)", r"\1[b: " + c[0].replace("-", " ") + "] ", L[k]); CENAS.append((s, c))
CL = lambda c, t, a="": f"[w: {c}] {a}{t}"

i0 = ix("That move is a squeeze"); L[:i0] = [
 "[sfx: hit] [virada: promessa do título | se cair agora, o iPhone chama ajuda?] If you fell right now, all alone, would your iPhone get you help in time? By the end of this video, it will.",
 "[sfx: whoosh] [virada: cold open 1 | ligar sem desbloquear e sem discar] [a: go sos] [a: hl Call with Hold and Release] You can call for help without unlocking it, and without dialing a single number.",
 "[sfx: whoosh] [virada: cold open 2 | o cadeado não prova que o site é do banco] [a: card round2] That little lock on a bank website? Thieves can have one, too.",
 "[sfx: whoosh] [virada: cold open 3 | 21 dólares por mês esquecidos] [a: go subs] And this phone was charging twenty-one dollars a month. Most of it, for things nobody used.",
 "[sfx: riser] [virada: a cena | terça de manhã, sozinho em casa] But let's start on a quiet Tuesday morning. Your slipper catches the edge of the rug, and down you go. Your hip hurts. You can't get up. The phone is in your robe pocket. Surely it knows you fell?",
 "[sfx: hit] [virada: mito derrubado | o iPhone não sente a queda sozinho] [pausa: 0.6] It doesn't. Your iPhone can't feel a fall by itself. Not even the newest one. It needs one move from you, and today your hands are going to learn it.",
 "And that call isn't even the best part. The best part is what your phone does by itself, the moment the call ends. Most people have never set it up. We'll get there in a few minutes, so stay with me.",
 "[sfx: swell] [virada: quem fala e o caminho | queda, site falso, conta do mês, botão escondido] I'm Walt. First, we get your phone ready for that Tuesday. Then a fake bank website, what your iPhone really costs each month, and a hidden button on the back. The chapters are in the description.",
]
troca("Take a moment and jot that down", "[p: Settings › Emergency SOS] I'll stop for a few seconds, so you can jot that down.")
sub("That move is a squeeze", "[sfx: whoosh @0:55]", "[sfx: whoosh]")
# QR perto dos 2 min, com clipe pronto; placar de cinco dedos
k = ix("Everything we set up this morning is in a workbook"); L[k:k + 2] = [
 "[sfx: tick] [virada: placar | cinco dedos até o fim da primeira parte] [a: hl Call with 5 Button Presses] So, keep score on your fingers. Five things have to be ready before that morning comes. Hold and Release is one. Five presses is two. Three to go.",
 "And if you like having things on paper, I made a workbook. Forty-five methods for your phone, with boxes to tick.",
 CL("v04/fala-007", "If you'd like that printable guide, point your camera at this code. The link pops right up.", "[qr] "),
 "Now, back on the floor. The countdown has started. Let's talk about the next ten seconds."]
sub("Why both? Because", "[sfx: tick @2:07]", "[sfx: ding]")
sub("During the countdown, your phone", "[sfx: riser @2:41] [virada: contagem regressiva | o alarme alto que ninguém espera]", "[sfx: hit] [virada: contraintuitivo | o alarme alto ajuda, a ligação silenciosa atrapalha]")
sub("During the countdown, your phone", "During the countdown", "You'd think a quiet call is the safer one. After a fall, it's the other way around. During the countdown")
# contagem dos cinco dedos
sub("Add two or three people.", "[a: tap Done]", "[a: tap Done] That's finger number three.")
sub("We filled in that Medical ID together", "We filled in that Medical ID together in my earlier video. The link to it is in the description.", "And if your Medical ID is still empty, take five minutes tonight. Your medicines, your allergies, your doctor's name. That little page can speak for you when you can't.")
sub("I like this for anyone who lives alone", "I like this", "That's finger number four. I like this")
sub("It works whether you're driving or riding along", "It works", "That's finger number five. It works")
sub("Hold and Release, five presses, emergency contacts", "That's what made it work.", "Five fingers. That's what made it work.")
# jogo do site falso
sub("Take all the time you need. Then grab", "Take all the time you need. Then grab your fingers again.", "Ready to go on? Keep counting your right answers.")
dep("And notice how we got there", CL("v07/fala-088", "Real companies don't text you a link to fix your account. Open their app, or call them yourself."))
dep("Some websites can recognize your phone from tiny details", CL("v04/fala-012", "Let me catch my breath for a second. You're doing great. Most people never look at these screens."))
k = ix("That's why I made The Phone Security Guide"); L[k:k + 2] = [
 CL("v04/fala-014", "The Phone Security Guide is a workbook you print at home. Every step has a little box to tick."),
 CL("v04/fala-015", "So next month, you take it out, grab a pen, and check that nothing switched back on.")]
troca("And if you ever did type a password", CL("v07/fala-086", "If you did type something, call your bank using the number on your card. And change that password."))
sub("Then call your bank, using the phone number", "Then call your bank, using the phone number printed on the back of your card. Not a number", "The number printed on the back of your card is the one to trust. Not a number")
# conta do mês, batida atrás
del L[ix("Before we visit the third place, a quick word")]
troca("Watch my hand", "[a: home] Picture this. No button to press. Nothing to touch on the screen. You just knock on the back of the phone. Twice.")
troca("Every step from today is in my printable workbook", "[a: card summary] If you like having things on paper, my printable workbook has forty-five methods for your phone, with boxes to tick. The link is at the top of the description.")
troca("That's everything. Help when you fall", "[a: card summary] That's everything. Help when you fall, fake websites, your real monthly cost, and a secret button. You did the whole thing.")
sub("Tell me below. Did you set up", "Tell me below.", "[a: home] Tell me below.")
# cenas em vídeo
cena("If you fell right now, all alone", "old-man-making-a-cup-of-coffee")
cena("quiet Tuesday morning. Your slipper", "old-man-sipping-coffee")
cena("It doesn't. Your iPhone can't feel", "close-up-of-an-old-mans-face")
cena("And that call isn't even the best part", "old-man-making-a-call")
cena("First, we get your phone ready", "old-man-using-his-mobile-phone")
cena("Your daughter's phone buzzes at work", "working-in-the-office")
cena("A good neighbor belongs on that list", "old-man-greeting-and-waving-to-his-neighbor")
cena("So that's the morning at home", "old-man-entering-his-apartment")
cena("That's finger number four. I like this", "old-man-walking-in-a-park")
cena("Nobody will be cross with you", "hand-on-a-steering-wheel")
cena("Two bank websites. Same logo", "old-man-looking-at-a-laptop-screen")
cena("Could you tell which one is which", "fast-typing-on-a-black-keyboard")
cena("Grab a pen and an old envelope", "elderly-man-writing-in-a-notebook")
cena("Not a guess. A real number", "calculating-expenses-with-cash-and")
cena("That's a little over eighteen dollars", "close-up-of-stack-of-us-dollars")
cena("Apple doesn't say yes to every request", "old-man-concentrating")
cena("Moment number three. A dark parking lot", "blurred-car-lights-at-night")
cena("Groceries in both arms", "grocery-store")
cena("Talk soon. I'm Walt", "old-man-waving-to-his-neighbor")
L = [l for l in L if l.strip()]
P.write_text("\n".join(L) + "\n")
fundo = "radial-gradient(60% 85% at 50% 42%,#4a2640,#150a14) center/3840px 2160px"
(W / "video68/montagem.json").write_text(json.dumps({"_doc": "Vídeo 68: clipes genéricos do Walt no lugar da linha; cenas em broll.json; o resto é narração sobre a tela.",
 "no_lugar": {str(i): [re.search(r"\[w: (v\d+/fala-\d+)\]", l).group(1)] for i, l in enumerate(L, 1) if "[w: v" in l},
 "qr_em": ["v04/fala-007"], "laterais": {}, "gamma_cenas": 1.18, "fundo_painel": fundo}, indent=1))
(W / "video68/cenas.json").write_text(json.dumps({str(ix(s) + 1): list(c) for s, c in CENAS}, indent=1))
T = W / "motor-iphone/telas/v68.json"; D = json.loads(T.read_text()); D["fundo"], D["liso"] = fundo, 1
for c in D["cartoes"].values(): c["fundo"] = fundo
T.write_text(json.dumps(D, ensure_ascii=False, indent=1))
n = [l for l in L if "[w: v" not in l]; w = sum(len(re.sub(r"\[[^\]]*\]", "", l).split()) for l in n); pz = sum(float(x) for l in n for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
print(len(L), "linhas", w, "palavras; estimado", round((w * .354 + .45 * len(n) + pz + 40) / 60, 1), "min")
