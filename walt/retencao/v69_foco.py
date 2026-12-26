"""69 no modelo Foco (22/12): promessa, cold open, loop da segunda lista, placar que paga no fim, virada contraintuitiva.
Também: nenhuma fala nova do Walt na câmera (as [w:] viram narração com cena) e o passo 5 volta para antes do 6. Rodar uma vez."""
import re, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "video69", "roteiro.txt")
L = [l for l in open(P).read().split("\n") if l.strip()]
assert "fala-1905" in L[0], "já aplicado"
def i(txt): 
    k = [n for n, l in enumerate(L) if txt in l]; assert len(k) == 1, (txt, k); return k[0]
def poe(txt, *novas):  L[i(txt) + 1:i(txt) + 1] = novas
def cena(txt, b):  k = i(txt); L[k] = re.sub(r"\[w:[^\]]*\]\s*(\[qr\]\s*|\[quadro\]\s*)?", f"[b: {b}] ", L[k])
def fala(txt, nova): k = i(txt); L[k] = re.match(r"^((?:\[[^\]]*\]\s*)*)", L[k]).group(1) + nova

# ordem dos passos 5 e 6
a = i("Step six. Watch out"); b5 = i("Step five, and this"); cinco = L[b5:b5 + 2]; del L[b5:b5 + 2]; L[a:a] = cinco
# abertura
L[:4] = [
 "[sfx: hit] [virada: promessa do título | como escolhem a próxima vítima] [b: dark call center | call center] This is how scammers pick their next victim, and how to make sure it isn't you.",
 "[sfx: whoosh] [virada: cold open 1 | seu nome vendido por centavos] [b: list of names | list, paper] Your name, your age, and your phone number. Sold, for a few cents.",
 "[sfx: whoosh] [virada: cold open 2 | o golpe do neto] [b: phone at night | phone, night] Grandma? It's me. Please don't tell Mom.",
 "[sfx: whoosh] [virada: cold open 3 | apertar um não tira você da lista] [b: keypad | keypad, finger] Pressing one doesn't take you off their list. It tells them somebody's home.",
 "[sfx: whoosh] [virada: cold open 4 | o nome na tela pode ser falso] [b: incoming call | phone, call] And that bank name on your caller ID? It can be faked.",
 "[sfx: riser] [virada: você foi comprado | seu nome foi vendido por centavos] [b: young man with headset | headset, office] Right now, in an office with a hundred desks, a polite young man in a headset is working down a list. Names, ages, towns. He didn't pick you at random. Your name was bought.",
 "[pausa: 0.5] [b: old man worried | old man, phone] And there's a second list. A worse one. It sells for more, and the people on it have no idea they're on it. Hold on to that. I'll show you how a name gets on that second list, and how to get it off.",
 "[sfx: swell] [virada: quem fala e o que você ganha | três muros, um passo por vez] [b: old man at home with a phone | old man, home] I'm Walt. Today we go inside a scam office, and then we build three walls on your iPhone to keep these people out. One step at a time, big and clear on the screen. About half an hour, and the chapters are in the description.",
]
fala("Quick thing before we go further", "Quick thing before we go further. Everything in this video, the settings, the phone numbers, the first hour checklist, is in a workbook you print at home.")
cena("Quick thing before we go further", "papers and a pen on a table | paper, pen")
# placar logo depois do quadro de vendas; contraintuitiva antes do "How big?"
poe("They work long shifts", "[sfx: tick] [virada: placar | conte quantas dessas ligações você já recebeu] [b: hand counting, notebook | notebook, counting] They keep score, so let's keep ours. Every time I describe a call you've already gotten, put a mark on a piece of paper. At the end, I'll tell you what your number means.")
poe("Some of these offices are overseas", "[sfx: hit] [virada: contraintuitivo | os mais novos perdem com mais frequência] [b: young person on a phone | young, smartphone] You'd think the easiest person to fool is the oldest person in the room. No. The Federal Trade Commission says younger adults generally report losing money to scams more often than we do. But when it happens to one of us, the loss is usually much bigger. That's why they keep calling us.")
# falas da câmera que viram narração
cena("Now, the list. Because", "stack of paper files | files, office")
cena("So, how do you get off the list?", "brick wall | wall, door")
cena("One down. Now let's talk", "hand holding a phone | phone, hand")
cena("So here's my rule", "hand writing in a notebook | writing, notebook")
cena("I know some of you are thinking", "tired old man on a couch | old man, couch")
cena("Two walls up", "dollar bills | money, dollars")
cena("So here's the money rule", "wallet and cash | wallet, cash")
cena("If you'd like these rules on paper", "printer | printer, paper")
cena("It's printed at home in big letters", "papers | paper, desk")
cena("Three walls. Now, part four", "photo album | photos, family")
cena("So that's the list, the buttons", "old man thinking by a window | old man, window")
cena("Before the first hour, let's practice", "phone on a table | phone, table")
cena("Did you notice something?", "hang up phone | phone, call")
cena("And you don't have to be polite", "old woman smiling | old woman, smiling")
cena("Now the part I hope you never need", "clock | clock, time")
cena("And if you're watching this for your mom", "daughter and father | family, father")
cena("Let's put the whole thing on one screen", "notebook on table | notebook, table")
cena("That's it. You now know more", "old man relaxed | old man, coffee")
cena("If you'd like all of it on paper", "printer paper | paper, home")
cena("Tell me below", "phone | phone")
cena("Talk soon", "sunset | sunset")
# conteúdo novo: duração real >= 30 min (0,354 s por palavra)
poe("When a store, a hospital", "[b: woman reading her mail | mail, letter] That's why a caller may already know your address, or the last four numbers of an old card. It sounds like proof that he's from your bank. It isn't. It only proves he bought the same file as everybody else.")
poe("Notice that. She gave him the name", "[b: old woman on the phone | woman, phone call] If you ever hear, Grandma, it's me, don't offer a name. Ask, which one? Then wait. A real grandson says his own name without thinking. A caller reading from a script has to guess.")
poe("Real companies don't ask you to pay through a text link", "[a: go junklist] And don't write back, not even the word stop. With a text from a stranger, an answer tells them the same thing as pressing one. This number works, and somebody reads it.")
poe("Then they say they accidentally refunded you", "[b: bank app or laptop | laptop, banking] So here's a rule that never fails. Nobody who calls you needs to see your screen. Not your bank, not Microsoft, not a refund department. If a stranger asks you to install anything while you're on the phone, the call is over.")
poe("And they don't take gift cards. The sentence: I'll call the number on my bill", "[b: kitchen light, lamp | lamp, home] And look around the room. If the lights are on, and you've paid your bill like you always do, you have plenty of time to check. Thirty minutes is their deadline, not yours.")
poe("Here's a little trick for security questions", "[b: old man using a smartphone | old man, smartphone] And on your voicemail greeting, you don't need to say your full name, or that you're away. A simple, please leave a message, is enough. The people who love you already know whose phone it is.")
poe("You now know more about how these people work", "[sfx: ding] [virada: placar pago | o que o seu número significa] [b: notebook with marks | notebook, pen] Now, the marks on your paper. If you have one or two, you're like most people I talk to. If you have four or more, your number is most likely on a list that's still being passed around. So don't wait for the weekend. Put up all three walls today, and stop answering numbers you don't know. And if you have zero, show this video to someone who has five.",
    "[b: family phone call | family, phone] And that second list, the worse one? It runs on silence. It only works while the person is too embarrassed to tell anybody. The day you say it out loud to someone you trust, the next caller has a much harder job.")
open(P, "w").write("\n".join(L) + "\n")
