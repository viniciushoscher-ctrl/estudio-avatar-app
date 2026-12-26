"""Vídeo 61: abertura no modelo Foco (22/12) e público 65+. Troca as linhas da abertura, põe placar, virada
contraintuitiva e o pagamento do placar. Fórmula: "nunca fui eu" (culpa trocada) com cold open de quatro telas reais."""
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "video61/roteiro.txt"
L = R.read_text().rstrip("\n").split("\n")
i = next(k for k, l in enumerate(L) if "#1  Bold Text" in l)
ABRE = """[sfx: hit] [virada: promessa do título | os 13 ajustes que valem depois dos 65] [a: go display] These are the thirteen iPhone settings you should change now. Especially after sixty-five.
[sfx: whoosh] [virada: cold open 1 | a bochecha desliga a ligação] [a: go touch] [a: hl Prevent Lock to End Call] Your cheek keeps hanging up on people. There's a switch for that.
[sfx: whoosh] [virada: cold open 2 | dois toques atrás do celular] [a: go backtap] [a: hl Double Tap] Two taps on the back of your phone, and it takes a picture of the screen.
[sfx: whoosh] [virada: cold open 3 | o socorrista lê sem a senha] [a: go medicalid] A paramedic can read your allergies without your passcode.
[sfx: whoosh] [virada: cold open 4 | você já tem o scanner] [a: go scanner] And people are still paying for a scanner they already own.
[sfx: riser] [virada: culpa trocada | não é a idade, é a configuração de fábrica] [a: card factory] For years, I blamed my eyes, my thumbs, and my age. It was never me. It was thirteen settings, chosen for somebody with perfect eyes and tiny thumbs.
[pausa: 0.5] [a: card eleven] Number eleven is the cheek one. I hung up on my own sister for two years before I found it. Hold on, we'll get there.
[sfx: swell] [virada: quem fala e o que você ganha | treze ajustes, um por vez] [a: card walt] I'm Walt. Thirteen settings, one at a time, big and clear on the screen. Nothing gets deleted, and you can change any of them back.
[sfx: whoosh] [virada: promessa extra | depois dos 13 vêm 4 partes bônus] [a: card map] After the thirteen, the video keeps going. Seven things people pay for, that your iPhone does for free. Messages tricks. A whole day with my phone. And FaceTime with the grandkids. The chapters are in the description. Grab your phone, and let's start with your eyes.""".split("\n")
L = ABRE + L[i:]
def acha(t): return next(k for k, l in enumerate(L) if t in l)
k = acha("look at Display Zoom")
L.insert(k + 1, "[sfx: tick] [virada: placar | um ponto por ajuste que você já tinha] [a: card score] Now, keep score with me. Give yourself one point for every setting you had already changed before today. My wife got four. I'll tell you my score at the end, and it's embarrassing.")
k = acha("It's probably set to thirty seconds")
L[k] = "[sfx: hit] [virada: contraintuitivo | a tela não está com defeito, é um timer] [a: check 2 minutes] You'd think something is wrong when the screen goes dark in the middle of a recipe. Nothing is wrong. It's a timer, and it's probably set to thirty seconds. Pick two minutes."
k = acha("That's all thirteen. Your phone just")
L[k] = "That's all thirteen. So, how many points did you have? I had one. Just one. The battery number. And I'd owned that phone for three years. Write your score in the comments. No shame here."
R.write_text("\n".join(L) + "\n")

# ---------- montagem sem Walt novo: clipes prontos, QR perto dos 2 min e cenas em vídeo nas histórias ----------
import json
L = R.read_text().rstrip("\n").split("\n")
import re
def acha(t): return next(k for k, l in enumerate(L) if t in l)
for t in ("[qr] All thirteen, with a box", "Take your time with the camera.", "A quick word, since we're talking about the people you love."): del L[acha(t)]
L = [re.sub(r"\[w: fala-\d+\] ?|\[quadro\] ?", "", l) for l in L]
CENAS = {
 "I need my reading glasses to read my phone": "older person putting on reading glasses | glasses, senior",
 "My wife set hers so big": "senior woman in kitchen looking at phone | grandmother, kitchen",
 "Robots usually just hang up": "senior man talking on the phone, smiling | old man, phone",
 "like a free sandwich at the bus stop": "people waiting at the airport with phones | airport, phone",
 "Somewhere in your kitchen there's a drawer": "pile of papers and documents on a table | papers, documents",
 "the phone in your hand can scan": "senior hands holding a smartphone | hands, phone",
 "So today we count down seven": "older couple looking at a phone together | senior couple, phone",
 "argued with his wife for years about a bush": "flowers and bushes in a garden | garden, flowers",
 "the waiter answered so fast": "waiter at a restaurant table | restaurant, waiter",
 "Think of a medicine": "medicine bottle and pills on a table | medicine, pills",
 "old pound cake recipe": "homemade cake baking in a kitchen | cake, baking",
 "Never scan your Medicare card": "worried older person on a phone call | worried, senior phone",
 "Before number one, a word about paper": "person writing on paper with a pen | writing, paper",
 "Prescriptions, warranties": "hands sorting documents in folders | documents, papers",
 "I once sent a text meant for my doctor": "senior man typing on a smartphone | old man, texting",
 "I thought my life was over": "older man surprised looking at phone | old man, worried",
 "Nobody told me. Not the store": "senior man thinking by a window | old man, home",
 "Two minutes. That's all I needed": "clock ticking close-up | clock, time",
 "My grandson sends voice messages": "teenage boy recording a voice message on phone | teenager, phone",
 "I write all my birthday texts": "birthday cake with candles | birthday, candles",
 "I found my old neighbor's phone number": "quiet suburban street with houses | neighborhood, house",
 "I used to run my whole day on sticky notes": "sticky notes on a wall | sticky notes, reminder",
 "Now my phone remembers for me": "senior man drinking coffee in the morning | old man, coffee",
 "you're spending one whole day with me": "sunrise morning light in a house | sunrise, morning",
 "her chocolate shows up like magic": "older man shopping in a supermarket | supermarket, shopping",
 "That's my day. No sticky notes": "cat on a kitchen counter | cat, home",
 "Seeing the grandkids' faces": "grandparents with grandchildren | grandchildren, family",
 "calling Grandma meant a long-distance bill": "old rotary telephone | vintage telephone, retro",
 "calls me from her school bus": "young girl making a video call | girl, video call",
 "I do this every Sunday at five": "family having dinner at a table | family, dinner",
 "Same family, same love": "family hugging and laughing | family, laughing",
 "You did the whole thing": "senior woman smiling holding a phone | senior woman, smiling",
 "Every step from today is in my printable workbook": "printer printing pages at home | printer, paper",
 "Which one will you use first": "senior couple smiling on a sofa | senior couple, home",
}
for t, d in CENAS.items():
    k = acha(t); L[k] = f"[b: {d}] " + re.sub(r"\[a: card guide\] ?", "", L[k])
R.write_text("\n".join(L) + "\n")
n = lambda t: acha(t) + 1
P = {"_doc": "Clipes prontos do Walt (vídeos 4-8), diferentes dos usados no 74. antes = toca antes da linha; no_lugar = substitui a narração da linha.",
 "antes": {n("#1  Bold Text"): ["v08/fala-095"], n("#3  Auto-Lock"): ["v04/fala-006", "v04/fala-007"], n("#7  Screen Unknown Callers"): ["v05/fala-033"],
           n("#13  Back Tap"): ["v08/fala-103"], n("Recap  13 settings to change"): ["v08/fala-111"], n("Part three is about Messages"): ["v06/fala-059"]},
 "no_lugar": {n("So I made The Phone Security Guide"): ["v06/fala-060"], n("Every path is written out"): ["v06/fala-061"],
              n("You'll find the link in the first comment"): ["v06/fala-062"], n("[end] Talk soon"): ["v04/fala-022"]},
 "qr_em": ["v04/fala-007"], "fundo_painel": "#0f1a2e"}
(R.parent / "montagem.json").write_text(json.dumps(P, indent=1, ensure_ascii=False) + "\n")
