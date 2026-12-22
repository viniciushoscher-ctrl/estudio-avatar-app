"""72 no modelo Foco (22/12): promessa, cold open, loop do caderninho de um dólar, placar de seis passos, virada contraintuitiva.
Nenhuma fala nova do Walt na câmera: as [w:] viram narração com cena. Rodar uma vez."""
import re, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "video72", "roteiro.txt")
L = [l for l in open(P).read().split("\n") if l.strip()]
assert "fala-7200" in L[0], "já aplicado"
def i(txt):
    k = [n for n, l in enumerate(L) if txt in l]; assert len(k) == 1, (txt, k); return k[0]
def poe(txt, *novas): L[i(txt) + 1:i(txt) + 1] = novas
def fala(txt, nova): k = i(txt); L[k] = re.match(r"^((?:\[[^\]]*\]\s*)*)", L[k]).group(1) + nova

ipad = L.pop(i("And it's not only the phone. Many of us")); android = L.pop(i("And if someone in your family uses an Android"))
qr = L.pop(i("So before we go further. Everything"))
L[:4] = [
 "[sfx: hit] [virada: promessa do título | o que acontece com celular, fotos e contas] [b: phone on nightstand | phone, night] This is what happens to your iPhone, your photos, and your accounts when you die. And how to set it all up now.",
 "[sfx: whoosh] [virada: cold open 1 | ninguém abre o celular] [b: phone store | phone, store] Nobody can open your phone. Not the store. Not even Apple.",
 "[sfx: whoosh] [virada: cold open 2 | chutar a senha piora] [b: finger on a phone | phone, finger] Every wrong guess makes it wait longer. Too many, and it can lock for good.",
 "[sfx: whoosh] [virada: cold open 3 | golpistas leem obituários] [b: man reading at night | reading, night] Criminals read obituaries.",
 "[sfx: whoosh] [virada: cold open 4 | cancelar a linha tranca o banco] [b: phone call | phone, call] Cancel the phone line too soon, and you can lock the family out of the bank.",
 "[sfx: riser] [virada: ninguém abre | quarenta anos de fotos atrás de seis números] [b: old photos | photos, family] If something happened to you tonight, could your family get to your pictures? Forty years of birthdays and weddings, behind six numbers nobody else knows. It happened in my own family. My wife's phone stayed shut for months.",
 "[pausa: 0.5] [b: old man by the window | old man, window] But there's one thing she left behind that saved us. It wasn't on her phone, and it cost her about a dollar. Hold on to that. I'll tell you what it was near the end.",
 "[sfx: swell] [virada: quem fala e o que você ganha | quinze minutos que poupam a família] [b: old man at home | old man, home] I'm Walt. Today, one step at a time, what really happens to a phone, a photo library, an email and a bank app. And the fifteen minutes of setup that spares your family all of it. Big and clear on the screen, about half an hour, chapters in the description.",
]
a = i("If it's locked, the album is locked.") + 1
L[a:a] = [
 "[b: notebook | notebook, paper] So before we go further. Everything in this video, every step, plus a page to write down what your family will need, is in a workbook you print at home.",
 "[sfx: tick] [virada: placar | seis pontos possíveis, quase todo mundo começa no zero] [b: notebook counting | notebook, counting] And let's keep score. There are five steps on your iPhone today, and one envelope. Six points. Give yourself one for each thing you've already done. Most people start at zero. I did. By the end, you'll know exactly how to get all six.",
 "[sfx: hit] [virada: contraintuitivo | esconder demais a senha também tranca a família] [b: envelope on a desk | envelope, desk] You'd think writing your passcode on paper is the most careless thing you can do. It isn't. Hiding it so well that nobody ever finds it can be worse. We'll get to the right way to do it, because that's where one of your six points comes from.",
 ipad, android]
# falas da câmera que viram narração
cenas = {
 "When my wife passed, her phone was exactly": "old man alone at home | old man, window", "Now, the good news. Apple built a key": "key and lock | key, door",
 "One thing to remember. If your contact": "printer paper | printer, paper", "Now, Legacy Contact is for after": "old man using a phone | old man, phone",
 "And one more switch, because a key": "phone charging | phone, charging", "My advice. Charge the old ones": "rainy window | rain, window",
 "Four steps. Legacy Contact": "old man with laptop | old man, laptop", "My wife's Facebook kept wishing": "social media on a phone | social media, phone",
 "My list fits on one page": "coffee and a notebook | coffee, notebook", "If you'd like a page that's already laid out": "papers | paper, printer",
 "You print it at home, fill it in by hand": "hand writing | writing, paper", "I'm not a lawyer, and this isn't": "office | office, meeting",
 "We kept my wife's number": "old man on the phone | old man, phone", "I've recorded eleven so far": "grandfather and granddaughter | grandfather, granddaughter",
 "A man called me two weeks after": "old man answering | old man, phone", "It turned out to be one of the nicest dinners": "family dinner | family, dinner",
 "Before we get to the family": "clock | clock, time", "I updated mine after my knee surgery": "doctor | doctor, hospital",
 "Let me tell you exactly what mine looks like": "old man at a desk | old man, notebook", "The envelope is in a fireproof box": "closet door | door, home",
 "Let me put the whole thing on one screen": "notebook | notebook, table", "You know, my wife used to keep a little notebook": "notebook pages | notebook, pages",
 "I know this wasn't the cheeriest": "old man relaxed | old man, coffee", "If you'd like it all on paper, with a page": "printer | printer, paper",
 "Tell me below. Have you set up": "phone | phone, typing", "Do one step this week": "old man on balcony | old man, balcony",
 "And maybe tonight, call the person": "phone call | phone, call", "Talk soon. I'm Walt": "sunset | sunset"}
for t, b in cenas.items():
    k = i(t); L[k] = re.sub(r"\[w:[^\]]*\]\s*(\[qr\]\s*|\[quadro\]\s*)?", f"[b: {b}] ", L[k])
fala("Let me put the whole thing on one screen", "So, what's your score out of six? Whatever it is, let me put the whole thing on one screen, so you can take a picture.")
fala("You know, my wife used to keep a little notebook", "Now, the thing my wife left behind. It was a little notebook, the one-dollar kind, in the kitchen drawer, with every phone number and account she had. I teased her about it. Old-fashioned, I said. When she passed, that notebook was the only thing that made sense. She'd done her envelope without calling it that.")
# conteúdo novo: duração real >= 30 min (0,354 s por palavra)
poe("They can download your photos, your messages", "[b: hand holding a phone | phone, hand] There's one more thing it does, and hardly anybody mentions it. Once Apple approves the request, the lock that ties the devices to that account comes off. So the iPhone or the iPad can be erased, and used again by someone in the family, instead of turning into a paperweight.")
poe("Your email is more important than you think", "[b: old man writing | old man, writing] So if you do only one thing from this part, do this. Write down which email address you really use, and which phone number it's tied to. A lot of us have two or three old ones. Your family shouldn't have to guess which one the bank writes to.")
poe("So tell one person. Just one.", "[b: old man closing a door | door, home] And one place to avoid. Don't put the only copy in a safe deposit box that only you can open. In many cases the family needs paperwork before the bank will let them in, and what's inside is exactly what they needed on day one. Keep it at home, where the person you chose can reach it.")
poe("They keep charging the card until someone cancels them", "[b: bank statement | paper, reading] An easy way to find them is your last two bank statements. Go down the page with a pen, and circle everything that comes out by itself. That's your list. While you're at it, you may find one you forgot about, and that's money back in your pocket this month.")
poe("Criminals read obituaries. And they show up", "[b: writing a note | writing, note] So when you write the obituary, keep it warm, but keep it short on facts. You can say her age without the full date of birth. You can name the town without the street address. And leave out her maiden name, because banks still use it as a security question.")
poe("Mom, I set up a Legacy Contact on my phone", "[b: old man and neighbor | old man, neighbor] And if you don't have children, or they live far away, this still works. It can be a niece, an old friend, a neighbor you've known for thirty years. Apple doesn't ask for a relative. It asks for someone you trust.")
poe("If you don't know it, don't guess too many times", "[b: papers | paper, documents] And ask the funeral home for several certified copies of the death certificate, not just one. Almost everyone on this list will want to see it, and ordering them all at once is a lot easier than going back for more.")
open(P, "w").write("\n".join(L) + "\n")
