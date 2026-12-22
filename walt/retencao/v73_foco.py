"""73: abertura no modelo Foco + público 65+, sem fala nova do Walt na câmera (clipes prontos), iOS 27 (Ajustes › Siri).
Parte do roteiro do commit 663816a. Uso: python3 v73_foco.py"""
import json, re, subprocess
from pathlib import Path
W = Path(__file__).resolve().parents[1]; P = W / "video73/roteiro.txt"
L = subprocess.run(["git", "-C", str(W), "show", "663816a:walt/video73/roteiro.txt"], capture_output=True, text=True, check=True).stdout.rstrip("\n").split("\n")
def ix(s):
    k = [i for i, l in enumerate(L) if s in l]; assert len(k) == 1, (s, k); return k[0]
def sub(s, a, b): k = ix(s); assert a in L[k], (a, L[k]); L[k] = L[k].replace(a, b)
def dep(s, *n): k = ix(s) + 1; L[k:k] = list(n)
CL = lambda c, t, a="": f"[w: {c}] {a}{t}"
i0 = ix("[p: Settings tour"); L[:i0] = [
 "[sfx: hit] [virada: promessa do título | todos os ajustes, do topo ao fim] [a: root] Every iPhone setting, in plain English. What to change, and what to leave alone.",
 "[sfx: whoosh] [virada: cold open 1 | o aviãozinho que cala o telefone] [a: hl Airplane Mode] Your phone suddenly stopped ringing? It might be this little airplane.",
 "[sfx: whoosh] [virada: cold open 2 | o app de cupom com microfone] [a: go mic] [a: hl Coupon Hub] And why would a coupon app need your microphone?",
 "[sfx: whoosh] [virada: cold open 3 | o botão que apaga tudo] [a: go transferreset] [a: hl Erase All Content and Settings] This one erases your whole phone. Never let a caller talk you into tapping it.",
 "[sfx: riser] [virada: confissão | ele também fechou a tela com medo] [a: root] [a: hl Privacy & Security] The first time I opened this app, I scrolled, and I scrolled, and I closed it. I didn't open it again for a year. I thought every one of those rows was something I was supposed to know.",
 "[sfx: hit] [virada: permissão para ignorar | de toda a lista, só uns dez pedem ação hoje] [pausa: 0.6] [a: root] It isn't. Of this whole long list, only about ten need you to do anything today. The rest, you can safely ignore. I'll tell you which is which, so you never have to wonder again.",
 "[a: root] And one of those ten is the most important switch in the entire phone. Most people have never checked it, because it isn't where you'd think. We'll get there near the end, so stay with me.",
 "[sfx: swell] [virada: quem fala e para quem | uma volta completa, sem pressa] [a: root] I'm Walt. We're going from the very top to the very bottom, about half an hour, with chapters in the description. If your list looks a little different from mine, don't worry. Apple moves things around, but the big ones stay put.",
 CL("v04/fala-005", "I'll go slow, I'll repeat every step, and I'll stop so you can write it down."),
 "[sfx: whoosh] [virada: o sistema de etiquetas | ajuste / confira / deixe] [a: card labels] Every setting gets one of three labels. Set it, means do something today. Check it, means just look. And leave it, means don't give it another thought.",
]
# placar + contraintuitivo + QR perto dos 2 min
k = ix("[a: hl Airplane Mode] And a little secret."); 
sub("Here we are. Settings, the gray icon", "Here we are.", "So, here we are.")
dep("And one trick before we start",
 "[sfx: tick] [virada: placar | dez marcas de Set it até o fim] [a: card labels] Now, keep score with me. Every time you hear me say, set it, hold up a finger. If you run out of fingers, you've done the ones that matter. At the end, they all fit on one screen you can take a picture of.",
 "[a: card labels] And if you like having things on paper, I made a printable workbook. Forty-five methods for your phone, with boxes to tick.",
 CL("v08/fala-097", "Point your camera at the code, and you'll get the link. Take your time.", "[qr] "),
 "[sfx: hit] [virada: contraintuitivo | desligar tudo não deixa o celular mais seguro] [a: root] One warning before we touch anything. You'd think the safest phone is the one with everything turned off. It's the other way around. Some of these switches are quietly protecting you right now. That's why, leave it, is a real answer.")
del L[ix("[w: fala-7305]")]
# falas de câmera restantes
k = ix("[w: fala-7306]"); L[k:k + 2] = [CL("v08/fala-104", "That's why I made The Phone Security Guide. It's a workbook you print at home, for iPhone and for Android."), CL("v08/fala-106", "So in a few months, you take it out, grab a pen, and check that nothing came back on.")]
L.insert(k, "[a: root] We're halfway down the list. This is a good spot to pause, and get a glass of water. And while you're up, grab a pen. I'm a paper person myself.")
# miolo novo: 65+
dep("If you sometimes don't hear the phone", "[a: off Change with Buttons] And here's one that fixes a mystery for a lot of people. Change with Buttons. When it's on, squeezing the volume button in your pocket can turn your ringer all the way down, and you'd never know. Turn it off, and the ringer stays exactly as loud as you set it. Label: set it.")
dep("Look down the list. Does a game", "[a: back] [a: hl AutoFill & Passwords] AutoFill and Passwords is the one that types your passwords for you, so you don't have to remember them all. Leave it on. It has a hidden benefit, too. If you land on a fake bank website, your phone won't fill in the password, because it knows the address is wrong. When that happens, stop, and take it as a warning.")
sub("Date and Time should be on", "[a: back] ", "")
dep("Then you can say, take me home", "[a: hl Requests] One thing to know. If Siri ever answers when nobody called, it isn't broken, and it isn't haunted. It heard a word that sounded like its name. Mine once joined a conversation about my cousin Sherry.")
sub("[a: root] [a: hl Apple Intelligence & Siri] On the newest iPhones", "[a: root] [a: hl Apple Intelligence & Siri]", "[a: go siri]")
sub("Shared Albums lets you share", "And Shared Albums", "And Shared Albums")
dep("Labels for" if any("Labels for" in l for l in L) else "Pick the one you'll actually use", CL("v08/fala-103", "Let me pause here. A lot of people tell me they never knew this screen existed."))
dep("Choose Larger Text. It's a big help", CL("v05/fala-031", "There you go. That one switch already makes a big difference. Let's keep going."))
dep("A trick for remembering a new passcode", CL("v05/fala-043", "And remember. Your bank won't call you asking for a code, or for a gift card. Not ever."))
dep("This is where you decide which apps know what about you", CL("v08/fala-101", "Now, I don't want to scare you. These features have a purpose. You just get to choose."))
sub("This is the most important switch in the whole tour", "This is the most important switch in the whole tour.", "And this is the one I promised you at the beginning. The most important switch in the entire phone, and it hides behind your own name.")
sub("I saved it for last, because it holds", "I saved it for last, because it holds", "I saved it for the end, because it holds")
sub("You know, when I first opened this app", "You know, when I first opened this app, I closed it right away. It looked like the cockpit of an airplane. But it's really just a long hallway, with a lot of doors. Now you've peeked into every one.", "So that's the screen I was afraid of. It looked like the cockpit of an airplane. But it's really just a long hallway, with a lot of doors, and now you've peeked into every one.")
sub("Twenty-three stops, and a few bonus ones", "Most of them, you can now ignore with a clear conscience, because you know what they do.", "How many fingers did you hold up?")
k = ix("[w: fala-7313]"); L[k:k + 1] = [CL("v08/fala-112", "Which of these surprised you the most? Let me know below. I read every comment."), "[a: card summary] Mine was Text Replacement. I'd been typing out my email address for ten years."]
k = ix("[w: fala-7314]"); L[k:k + 1] = [CL("v04/fala-022", "If this helped, show it to someone you love. I'm Walt. I'll see you next time.")]
L = [re.sub(r"\[w: fala-\d+\] ", "", l) for l in L]
L = [l.replace("Apple Intelligence & Siri", "Siri") for l in L]
for i, l in enumerate(L):
    if re.search(r"\[p: (\d+|Bonus) · ", l) and "sfx:" not in l: L[i] = "[sfx: ding] " + l
for s in ("So that's the screen I was afraid of", "And that's it. The whole Settings app", "My suggestion. Don't do it all", "Let me put the ones that matter"):
    k = ix(s)
    if "[a:" not in L[k]: L[k] = "[a: root] " + L[k]
def letreiro(s, t): k = ix(s); L[k] = re.sub(r"^((?:\[(?:sfx|virada)[^\]]*\] )*)", lambda m: m.group(1) + f"[t: {t}] ", L[k])
for a, b in [("Every iPhone setting, in plain English", "Every iPhone setting | In plain English | Top to bottom"), ("Your phone suddenly stopped ringing", "Phone stopped ringing? | Look here first"),
 ("And why would a coupon app", "A coupon app | Why the microphone?"), ("This one erases your whole phone", "Careful | This erases everything"), ("The first time I opened this app", "The first time | I closed it for a year"),
 ("Only about ten" if any("Only about ten" in l for l in L) else "only about ten need you", "Good news | Only about 10 matter today | Ignore the rest"), ("is the most important switch in the entire phone. Most people", "Coming up | The most important switch | Near the end"),
 ("We're going from the very top", "The plan | Top to bottom, no rush | 23 stops")]: letreiro(a, b)
sub("If you'd like this whole tour on paper", "If you'd like this whole tour on paper, every setting with a box to check, it's in my printable workbook. The link is at the top of the description.", "[a: card summary] If you like having things on paper, my printable workbook has forty-five methods for your phone, with boxes to tick. The link is at the top of the description.")
P.write_text("\n".join(L) + "\n")
(W / "video73/montagem.json").write_text(json.dumps({"_doc": "Vídeo 73: clipes genéricos do Walt no lugar da linha; o resto é narração sobre a tela.",
 "no_lugar": {str(i): [re.search(r"\[w: (v\d+/fala-\d+)\]", l).group(1)] for i, l in enumerate(L, 1) if "[w: v" in l},
 "qr_em": ["v08/fala-097"], "laterais": {"total": 23}, "fundo_painel": "radial-gradient(60% 85% at 50% 42%,#21406b,#0a1220) center/3840px 2160px"}, indent=1))
# telas
T = W / "motor-iphone/telas/v73.json"; D = json.loads(T.read_text()); f = json.loads((W / "video73/montagem.json").read_text())["fundo_painel"]
D["fundo"], D["liso"] = f, 1
D["remendos"] = {**D.get("remendos", {}), "settings": {"Apple Intelligence & Siri": {"l": "Siri"}}}
cor = lambda c, t, d: f'<div style="margin:0 130px 70px;height:400px;border-radius:70px;background:rgba(255,255,255,.08);display:flex;align-items:center;gap:70px;padding:0 70px"><div style="flex:none;width:560px;height:190px;border-radius:95px;background:{c};color:#111;font:800 92px/190px Inter;text-align:center">{t}</div><div style="font:600 74px/1.25 Inter;color:#fff">{d}</div></div>'
D["cartoes"]["labels"] = {"tipo": "html", "html": "<h3>Three labels</h3><div style=\"position:absolute;left:0;right:0;top:360px\">" + cor("#34C759", "SET IT", "Do something<br>today") + cor("#FFD60A", "CHECK IT", "Just take<br>a look") + cor("#B8BCC6", "LEAVE IT", "Don't give it<br>another thought") + "</div>"}
for c in D["cartoes"].values(): c["fundo"] = f
T.write_text(json.dumps(D, ensure_ascii=False, indent=1))
n = [l for l in L if "[w: v" not in l]; w = sum(len(re.sub(r"\[[^\]]*\]", "", l).split()) for l in n); pz = sum(float(x) for l in n for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
print(len(L), "linhas", w, "palavras; estimado", round((w * .354 + .45 * len(n) + pz + 52) / 60, 1), "min")
