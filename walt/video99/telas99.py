"""Gera motor-iphone/telas/v99.json (telas do iPhone do vídeo 99) e põe as ações [a: ...] nas falas do roteiro.
Uso: python telas99.py   (depois: python ../motor-iphone/painel.py 99, que não pode dar AVISO)"""
import json, re
from pathlib import Path
A = Path(__file__).resolve().parent; TL = A.parent / "motor-iphone/telas"
V = lambda n: json.loads((TL / f"v{n}.json").read_text(encoding="utf-8"))["telas"]
comum = json.loads((TL / "comum.json").read_text(encoding="utf-8"))["telas"]
T = {}
s = V("63b")["settings27"]; s["app"] = "Settings"
for g in s["groups"]:
    for r in g["rows"]: r.pop("go", None)
T["settings"] = s
T["apps"] = {**V(64)["apps@28"], "de": ["settings", "Apps"]}
for g in T["apps"]["groups"]:
    for r in g["rows"]: r.pop("go", None)
T["general"] = comum["general"]
for k in ("notifications", "previews"): T[k] = V(65)[k]
for g in T["notifications"]["groups"]:
    for r in g["rows"]:
        if r["l"] != "Show Previews": r.pop("go", None)
for k in ("appleacct", "signin", "facepass"): T[k] = {"title": ""}      # tira do caminho as telas comuns de mesmo nome
T["safetycheck"] = V(66)["safetycheck"]

def conta(aparelhos):
    return {"title": "Apple Account", "acct": True, "groups": [
        {"rows": [{"l": "Personal Information", "ic": "person"}, {"l": "Sign-In & Security", "ic": "key"}, {"l": "Payment & Shipping", "ic": "card"}, {"l": "Subscriptions", "ic": "subs"}]},
        {"rows": [{"l": "iCloud", "ic": "icloud", "v": "50 GB"}, {"l": "Family", "ic": "family", "v": "Set Up"}, {"l": "Find My", "ic": "findmy"}, {"l": "Media & Purchases", "ic": "media"}, {"l": "Sign in with Apple", "ic": "siwa"}]},
        {"h": "Devices", "rows": aparelhos}, {"rows": [{"l": "Sign Out", "red": 1, "ctr": 1}]}]}
IP, PAD, MAC, REL = "iphone", "L:iP:#48484A", "L:Mc:#48484A", "L:W:#48484A"
eu = {"l": "Walt’s iPhone", "ic": IP, "sub": "This iPhone 17"}; pad = {"l": "Old iPad", "ic": PAD, "sub": "iPad"}
mac = {"l": "Den Computer", "ic": MAC, "sub": "MacBook Air"}; rel = {"l": "Walt’s Watch", "ic": REL, "sub": "Apple Watch"}
T["apple99"] = {**conta([eu, pad, mac, rel]), "de": ["settings", "Walt Harper"]}
T["nomes99"] = conta([{**eu}, {"l": "iPhone", "ic": IP}, {"l": "iPhone\u200b", "ic": IP}, {"l": "iPhone\u200b\u200b", "ic": IP}])
T["relog99"] = conta([eu, rel, {"l": "Walt’s Old Watch", "ic": REL, "sub": "Apple Watch"}])
T["estranho99"] = conta([eu, rel, {"l": "Skyler’s iPhone", "ic": IP, "sub": "iPhone 13"}])
def aparelho(nome, modelo, de, versao, svg):
    return {"title": nome.replace("\u200b", ""), "de": de, "html": f"<div style='text-align:center;margin:10px 0 60px'>{svg}<div style='font:700 76px Inter;margin-top:26px'>{nome}</div><div style='font:400 48px Inter;color:#8E8E93;margin-top:8px'>{modelo}</div></div>",
            "groups": [{"rows": [{"l": "Model", "v": modelo, "nochev": 1}, {"l": "Version", "v": versao, "nochev": 1}]},
                       {"l": "Codes note", "rows": [{"l": "Remove from Account", "red": 1, "ctr": 1}], "f": "<span style='font-size:46px;color:#C7C7CC'>This device is trusted and can receive Apple Account verification codes.</span>"}],
            "tapa": {"Remove from Account": {"alert": {"t": f"Remove “{nome}”?", "m": "It will no longer show your verification codes, or have access to your account until you sign in on it again.", "b": ["!Remove", "Cancel"]}}}}
fone = "<svg width='190' height='330' viewBox='0 0 40 72'><rect x='2' y='2' width='36' height='68' rx='8' fill='#1C1C1E' stroke='#8E8E93' stroke-width='2'/><rect x='14' y='6' width='12' height='3' rx='1.5' fill='#8E8E93'/></svg>"
tab = "<svg width='270' height='330' viewBox='0 0 54 68'><rect x='2' y='2' width='50' height='64' rx='5' fill='#1C1C1E' stroke='#8E8E93' stroke-width='2'/><circle cx='27' cy='61' r='2.4' fill='none' stroke='#8E8E93'/></svg>"
rl = "<svg width='240' height='330' viewBox='0 0 48 66'><path d='M14 14l3-12h14l3 12M14 52l3 12h14l3-12' fill='#2c2c2e' stroke='#8E8E93' stroke-width='1.6'/><rect x='9' y='13' width='30' height='40' rx='9' fill='#1C1C1E' stroke='#8E8E93' stroke-width='2'/></svg>"
T["ipad99"] = aparelho("Old iPad", "iPad", ["apple99", "Old iPad"], "12.5", tab)
T["qual99"] = aparelho("iPhone\u200b", "iPhone 15", ["nomes99", "iPhone\u200b"], "26.1", fone)
T["velho99"] = aparelho("Walt’s Old Watch", "Apple Watch", ["relog99", "Walt’s Old Watch"], "10.6", rl)
tr = V(64)["transferreset"]; tr["de"] = ["general", "Transfer or Reset iPhone"]
for g in tr["groups"]:
    for r in g["rows"]: r.pop("go", None)
T["reset99"] = tr
T["signin99"] = {"title": "Sign-In & Security", "de": ["apple99", "Sign-In & Security"], "groups": [{"rows": [{"l": "Email & Phone Numbers", "sub": "walt@example.com"}]}, {"rows": [{"l": "Change Password", "blue": 1}]},
    {"h": "Account Security", "rows": [{"l": "Two-Factor Authentication", "v": "On"}, {"l": "Recovery Contacts"}, {"l": "Legacy Contact"}]}]}
T["tfa99"] = {"title": "Two-Factor Authentication", "de": ["signin99", "Two-Factor Authentication"], "groups": [{"rows": [{"l": "Two-Factor Authentication", "v": "On", "nochev": 1}], "f": "Your trusted devices and phone numbers are used to verify your identity when signing in."},
    {"h": "Trusted Phone Number", "rows": [{"l": "+1 (555) 010-0117", "nochev": 1}, {"l": "+1 (555) 010-0186", "nochev": 1}, {"l": "Add a Trusted Phone Number", "blue": 1}], "f": "Trusted phone numbers can receive verification codes by text message or phone call."}]}

msg = lambda ap: {"title": "Messages", "de": ["apps", "Messages"], "groups": [{"rows": [{"l": "iMessage", "tog": 1}, {"l": "Send & Receive", "v": "3 Addresses"}, {"l": "Text Message Forwarding"}]},
    {"h": "Message History", "rows": [{"l": "Keep Messages", "v": "Forever"}]}]}
T["msg99"] = msg(0)
T["fwd99"] = {"title": "Text Message Forwarding", "de": ["msg99", "Text Message Forwarding"], "groups": [{"rows": [{"l": "Old iPad", "tog": 1}, {"l": "Den Computer", "tog": 1}],
    "f": "Allow these devices to send and receive text messages from this iPhone."}]}
def sr(eu_, ha, dono="(555) 010-0117", outro="harold@example.com"):
    return {"title": "Send & Receive", "groups": [{"h": "You can receive iMessages to and reply from", "l": "Addresses", "rows": [{"l": dono, "ck": 1}, {"l": "walt@example.com" if eu_ else "harold@example.com", "ck": 1}, {"l": outro, "ck": ha}]},
        {"h": "Start new conversations from", "rows": [{"l": dono + "\u200b", "ck": 1}]}]}
T["sr99"] = {**sr(1, 1), "de": ["msg99", "Send & Receive"]}; T["sr99b"] = sr(1, 0)
T["srdele99"] = sr(0, 1, "(555) 010-0164", "(555) 010-0117")
T["keep99"] = {"title": "Keep Messages", "de": ["msg99", "Keep Messages"], "groups": [{"rows": [{"l": "30 Days", "ck": 0}, {"l": "1 Year", "ck": 0}, {"l": "Forever", "ck": 1}]}]}

T["mir99"] = {"title": "AirPlay & Continuity", "de": ["general", "AirPlay & Continuity"], "groups": [{"rows": [{"l": "Automatically AirPlay", "v": "Ask"}]}, {"rows": [{"l": "Handoff", "tog": 1}]}, {"rows": [{"l": "Continuity Camera", "tog": 1}]}, {"rows": [{"l": "iPhone Mirroring"}]}]}
T["mirl99"] = {"title": "iPhone Mirroring", "de": ["mir99", "iPhone Mirroring"], "groups": [{"h": "Mac Computers", "rows": [{"l": "Den Computer", "ic": MAC, "sub": "MacBook Air"}]},
    {"h": "Recent Use", "l": "Recent Use", "rows": [{"l": "Den Computer\u200b", "sub": "Today, 8:12 AM", "v": "14 min", "nochev": 1}, {"l": "Den Computer\u200b\u200b", "sub": "Yesterday, 9:47 PM", "v": "31 min", "nochev": 1}]}]}
T["bt99"] = {"title": "Bluetooth", "de": ["settings", "Bluetooth"], "groups": [{"rows": [{"l": "Bluetooth", "tog": 1}]}, {"h": "My Devices", "rows": [{"l": n, "v": v} for n, v in (("Hearing Aids", "Connected"), ("MY CAR", "Not Connected"), ("RENTAL SUV", "Not Connected"), ("OLD PICKUP", "Not Connected"))]}]}
T["btinfo99"] = {"title": "RENTAL SUV", "de": ["bt99", "RENTAL SUV"], "groups": [{"rows": [{"l": "Name", "v": "RENTAL SUV"}]}, {"rows": [{"l": "Sync Contacts", "tog": 1}]}, {"rows": [{"l": "Forget This Device", "blue": 1}]}]}
T["privacy"] = comum["privacy"]
T["focus99"] = {"title": "Focus", "de": ["settings", "Focus"], "hero": {"ic": "focus", "t": "Focus", "d": "Focus lets you silence alerts and notifications."}, "groups": [{"rows": [{"l": "Do Not Disturb", "ic": "focus", "tog": 0}, {"l": "Personal", "ic": "person"}, {"l": "Sleep", "ic": "standby"}]}]}

def preso(html, app=None, bg="#000"):   # tela de app inteira
    d = {"nonav": True, "abre": "show", "bg": bg, "cstyle": "padding:0;height:2532px;position:relative", "html": html}
    return d
av = lambda ini, cor="#9aa3b5,#5b6478": f"<div style='width:210px;height:210px;border-radius:105px;margin:0 auto;background:linear-gradient(160deg,{cor});font:600 84px/210px Inter;color:#fff'>{ini}</div>"
def conversa(ini, nome, tipo, bols, cor="#9aa3b5,#5b6478", quando="Today 9:41 AM"):
    b = "".join(f"<div data-l='bolha{i}' style='align-self:flex-{'end' if l == 'out' else 'start'};max-width:900px;border-radius:64px;padding:44px 56px;font:500 70px/1.27 Inter;color:#fff;background:{ {'out': '#0A84FF', 'verde': '#30B94D', 'in': '#26262a'}[l]}'>{t}</div>" for i, (l, t) in enumerate(bols))
    return preso(f"<div style='position:absolute;left:0;right:0;top:180px;text-align:center;color:#fff'>{av(ini, cor)}<div style='font:600 60px Inter;margin-top:22px'>{nome} ›</div></div>"
        f"<div style='position:absolute;left:0;right:0;top:570px;text-align:center;font:500 42px Inter;color:#8E8E93'>{tipo}<br>{quando}</div><div style='position:absolute;left:50px;right:50px;top:710px;display:flex;flex-direction:column;gap:30px'>{b}</div>"
        f"<div style='position:absolute;left:50px;right:50px;bottom:110px;height:130px;border-radius:65px;border:4px solid #3a3a3e;font:400 52px/122px Inter;color:#8b8b90;padding-left:56px'>{tipo}</div>")
T["chat99"] = conversa("DH", "Dottie", "iMessage", [("in", "See you at noon?"), ("in", "And don’t tell the minister what I said 😄"), ("out", "My lips are sealed.")], "#f0a6b8,#b4546f")
T["azul99"] = conversa("DH", "Dottie", "iMessage", [("in", "Testing! Did it ring?"), ("out", "In three rooms.")], "#f0a6b8,#b4546f")
T["verde99"] = conversa("TB", "Tom", "Text Message", [("in", "Here’s your test text, Walt."), ("verde", "Got it. One room.")])
T["banco99t"] = conversa("$", "Bank Alerts", "Text Message", [("in", "Your code is 417 902. Do not share it with anyone."), ("in", "Your code is 206 338. Do not share it with anyone.")], "#3f7fd0,#1c4a86")
T["barco99"] = conversa("R", "Ray · Boat", "Text Message", [("in", "Is the boat still for sale?"), ("verde", "Yes. She floats, mostly."), ("in", "I’ll come by Saturday.")], "#5aa6a0,#2c625e", "Sat, May 6, 2017, 4:12 PM")
T["falsa99"] = conversa("WH", "Walt Harper", "iMessage", [("in", "Hi, it’s me. Are you home?")], "#9aa3b5,#5b6478")
linha = lambda ini, n, q, t, cor="#636366": f"<div data-l='{n}' style='display:flex;gap:34px;padding:34px 0;border-bottom:2px solid #2c2c2e'><div style='flex:none;width:140px;height:140px;border-radius:70px;background:{cor};text-align:center;font:600 54px/140px Inter;color:#fff'>{ini}</div><div style='flex:1;min-width:0;color:#fff'><div style='display:flex;justify-content:space-between'><b style='font:600 56px Inter'>{n}</b><span style='font:400 42px Inter;color:#8E8E93'>{q}</span></div><div style='font:400 50px/1.25 Inter;color:#b5b5ba;margin-top:8px'>{t}</div></div></div>"
T["busca99"] = preso("<div style='position:absolute;left:55px;right:55px;top:180px;color:#fff'><div style='font:700 96px Inter'>Messages</div><div data-l='Search' style='height:130px;border-radius:65px;background:#1C1C1E;margin:36px 0 20px;padding:0 50px;font:400 60px/130px Inter;color:#fff'>🔍 password<span style='color:#0A84FF'>|</span></div>"
    + linha("LH", "Linda", "Mar 3", "The <b style='color:#FFD60A'>password</b> is taped under the lamp", "#7a5cf5") + linha("MH", "Mary", "Jan 18", "Dad, what’s the Wi-Fi <b style='color:#FFD60A'>password</b>?", "#b4546f") + linha("TB", "Tom", "11/9/24", "Same <b style='color:#FFD60A'>password</b> as always 😄", "#2c625e") + "</div>")
T["apagadas99"] = preso("<div style='position:absolute;left:55px;right:55px;top:180px;color:#fff'><div style='font:700 84px Inter'>Recently Deleted</div><div data-l='Days' style='font:400 46px/1.35 Inter;color:#8E8E93;margin:20px 0'>Messages show the days left before they are deleted for good. This may take up to 30 days.</div>"
    + linha("$", "Bank Alerts", "29 days", "2 messages", "#1c4a86") + linha("R", "Ray · Boat", "27 days", "14 messages", "#2c625e") + linha("?", "(555) 010-8841", "12 days", "1 message")
    + "</div><div style='position:absolute;left:55px;right:55px;bottom:130px;display:flex;justify-content:space-between;font:500 60px Inter'><span data-l='Delete All' style='color:#FF453A;padding:20px 30px'>Delete All</span><span style='color:#0A84FF;padding:20px 30px'>Recover All</span></div>")
T["butch99"] = {"title": "", "navR": "Edit", "abre": "show", "html": f"<div style='text-align:center;padding-top:30px'>{av('B', '#d9a05b,#8a5a22')}<div style='font:700 100px Inter;margin-top:34px'>Butch</div><div style='font:400 50px Inter;color:#8E8E93;margin-top:8px'>Golf</div></div><div class='gap'></div>",
    "groups": [{"rows": [{"l": "mobile", "v": "(555) 010-0139", "nochev": 1}]}, {"rows": [{"l": "Notes", "sub": "Owes me a sleeve of balls", "nochev": 1}]}, {"rows": [{"l": "Send Message", "blue": 1}, {"l": "Share Contact", "blue": 1}]}]}

def bloqueio(nots, fundo=None):   # tela bloqueada com avisos em letra grande
    n = "".join(f"<div data-l='{t}' style='background:rgba(50,50,62,.78);border-radius:60px;padding:42px 46px;display:flex;gap:36px;margin-bottom:26px'><img src='apps/messages.png' style='flex:none;width:130px;height:130px;border-radius:30px'><div style='flex:1;color:#fff'><div style='display:flex;justify-content:space-between;align-items:baseline'><b style='font:700 56px Inter'>{t}</b><span style='font:400 40px Inter;color:rgba(255,255,255,.65)'>now</span></div><div style='font:500 62px/1.25 Inter;margin-top:10px'>{m}</div></div></div>" for t, m in nots)
    bg = fundo or "radial-gradient(90% 60% at 30% 20%,#3b5bb5,#1d2550 55%,#0b0d1e)"
    return preso(f"<div style='position:absolute;inset:0;background:{bg}'></div><div style='position:absolute;left:0;right:0;top:290px;text-align:center;font:600 62px Inter;color:rgba(255,255,255,.9)'>Thursday, January 14</div><div style='position:absolute;left:0;right:0;top:350px;text-align:center;font:700 320px Inter;letter-spacing:-12px;color:#fff'>9:41</div><div style='position:absolute;left:40px;right:40px;top:920px'>{n}</div>")
T["codigo99"] = bloqueio([("Bank Alerts", "Your code is 417 902. Do not share it with anyone.")])
T["meiodia99"] = bloqueio([("Dottie", "See you at noon!")])
T["exame99"] = bloqueio([("Dr. Patel’s Office", "Mr. Harper, your prostate results are in. Please call us today.")])
T["oculta99"] = bloqueio([("Dottie", "iMessage")]); T["ocultab99"] = bloqueio([("Bank Alerts", "Text Message")])
T["linda99"] = preso("<div style='position:absolute;inset:0;background:url(FOTOS/vert_lago.png) center/cover'></div><div data-l='Dottie' style='position:absolute;left:40px;right:40px;top:180px;background:rgba(50,50,62,.9);border-radius:60px;padding:42px 46px;display:flex;gap:36px'><img src='apps/messages.png' style='flex:none;width:130px;height:130px;border-radius:30px'><div style='color:#fff'><b style='font:700 58px Inter'>Dottie</b><div style='font:500 68px/1.25 Inter;margin-top:8px'>Don’t tell Linda, but…</div></div></div>")

def alerta(cidade):
    mapa = "<svg data-l='Map' width='100%' height='520' viewBox='0 0 800 520' preserveAspectRatio='xMidYMid slice' style='border-radius:40px;display:block'><rect width='800' height='520' fill='#E9E5DA'/><path d='M0 0H800V120C620 190 520 110 380 170S120 190 0 230z' fill='#8CC4EA'/><path d='M0 380L800 270M260 170L340 520M560 130L520 520M0 460L800 420' stroke='#fff' stroke-width='16'/><path d='M0 330L800 340' stroke='#F7CB55' stroke-width='14'/><circle cx='400' cy='285' r='90' fill='#0A84FF' opacity='.22'/><circle cx='400' cy='285' r='26' fill='#0A84FF' stroke='#fff' stroke-width='8'/><text x='430' y='372' font-family='Inter' font-weight='700' font-size='50' fill='#333'>Cleveland</text></svg>"
    b = lambda t, c="rgba(120,120,128,.32)": f"<div data-l='{t}' style='flex:1;height:150px;border-radius:75px;background:{c};font:600 54px/150px Inter;text-align:center'>{t}</div>"
    return preso(f"<div style='position:absolute;inset:0;background:radial-gradient(90% 60% at 30% 20%,#3b5bb5,#1d2550 55%,#0b0d1e)'></div><div style='position:absolute;left:70px;right:70px;top:560px;background:rgba(44,44,46,.97);border-radius:80px;padding:64px 56px 56px;color:#fff;text-align:center'><div style='font:700 66px/1.2 Inter'>Apple Account<br>Sign In Requested</div><div style='font:400 52px/1.32 Inter;margin:26px 0 40px;color:#EBEBF5'>Your Apple Account is being used to sign in to a new device near Cleveland, OH.</div>{mapa}<div style='display:flex;gap:26px;margin-top:44px'>{b('Don’t Allow')}{b('Allow')}</div></div>")
T["alerta99"] = alerta("Cleveland")

T["casa99"] = {"title": "", "abre": "show", "cstyle": "padding:0;height:2532px;position:relative", "nonav": True, "bg": "#1b2a3d", "html": "<div style='position:absolute;inset:0;background:linear-gradient(#3f6f95,#1a2636)'></div><div style='position:absolute;left:55px;right:55px;top:190px;color:#fff'><div style='font:700 104px Inter'>My Home</div><div style='font:600 60px Inter;margin:60px 0 30px'>Kitchen ›</div><div style='display:grid;grid-template-columns:1fr 1fr;gap:30px'>"
    + "".join(f"<div data-l='{n}'{x} style='height:260px;border-radius:56px;background:{c};color:{k};padding:44px 40px;font:600 54px/1.2 Inter'>{n}<div style='font:400 46px Inter;opacity:.7;margin-top:10px'>{e}</div></div>" for n, e, c, k, x in (("Kitchen Speaker", "Not Playing", "#fff", "#111", " data-go='fala99'"), ("Kitchen Light", "Off", "rgba(20,30,45,.55)", "#fff", ""), ("Porch Light", "Off", "rgba(20,30,45,.55)", "#fff", ""), ("Front Door", "Locked", "rgba(20,30,45,.55)", "#fff", ""))) + "</div></div>"}
T["fala99"] = {"title": "Kitchen Speaker", "de": ["casa99", "Kitchen Speaker"], "groups": [{"rows": [{"l": "Room", "v": "Kitchen"}]}, {"h": "Siri", "rows": [{"l": "Listen for “Siri”", "tog": 1}, {"l": "Personal Requests", "tog": 1}, {"l": "Recognize My Voice", "tog": 1}],
    "f": "Personal Requests let this speaker read and send messages, and use reminders, for you."}, {"h": "Music", "rows": [{"l": "Default Account", "v": "Walt Harper"}]}]}
FT = "<div style='position:absolute;left:0;right:0;top:420px;height:1500px;background:url(FOTOS/vert_lago.png) center/cover'></div>"
cx = lambda t, x: f"<div data-l='{t}' style='text-align:center;font:500 44px Inter;color:#fff'>{x}<div style='margin-top:16px'>{t}</div></div>"
SH = "<svg width='110' height='110' viewBox='0 0 24 24' fill='none' stroke='#0A84FF' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M12 15V3M8 6.5L12 3l4 3.5M7 10H5v11h14V10h-2'/></svg>"
T["foto99"] = preso(f"<div style='position:absolute;left:0;right:0;top:210px;text-align:center;color:#fff;font:600 56px Inter'>The Lake<div style='font:400 42px Inter;color:#8E8E93'>June 21, 6:40 PM</div></div>{FT}<div data-l='Share' style='position:absolute;left:90px;bottom:170px;width:170px;height:170px;border-radius:85px;background:#1c1c1e;display:flex;align-items:center;justify-content:center'>{SH}</div>")
q = lambda c, s: f"<div style='width:190px;height:190px;border-radius:44px;background:{c};display:flex;align-items:center;justify-content:center;margin:0 auto'>{s}</div>"
T["folha99"] = preso(FT.replace("420px", "200px") + "<div style='position:absolute;left:0;right:0;bottom:0;height:1560px;background:#1C1C1E;border-radius:80px 80px 0 0;padding:70px 60px'><div style='font:600 60px Inter;color:#fff'>1 Photo Selected</div><div style='display:flex;justify-content:space-between;margin-top:70px'>"
    + cx("Messages", "<img src='apps/messages.png' style='width:190px;border-radius:44px'>") + cx("Mail", "<img src='apps/mail.png' style='width:190px;border-radius:44px'>") + cx("Notes", "<img src='apps/notes.png' style='width:190px;border-radius:44px'>") + cx("Reminders", q("#fff", "<svg width='110' viewBox='0 0 24 24' stroke='#FF9F0A' stroke-width='3' stroke-linecap='round'><path d='M5 6h.1M10 6h9M5 12h.1M10 12h9M5 18h.1M10 18h9'/></svg>"))
    + "</div><div style='background:#2c2c2e;border-radius:56px;margin-top:80px;color:#fff;font:400 60px/176px Inter'>" + "".join(f"<div data-l='{t}' style='display:flex;justify-content:space-between;padding:0 54px;border-bottom:2px solid #3a3a3c'><span>{t}</span>{i}</div>" for t, i in (("Copy Photo", ""), ("AirPlay", "<svg width='90' height='176' viewBox='0 0 24 47' fill='none' stroke='#fff' stroke-width='1.8'><path d='M6 29H3V15h18v14h-3'/><path d='M12 25l5 7H7z' fill='#fff'/></svg>"), ("Use as Wallpaper", ""), ("Print", ""))) + "</div></div>")
T["folha99"]["html"] = T["folha99"]["html"]
ant = json.loads((TL / "v99.json").read_text(encoding="utf-8"))
(TL / "v99.json").write_text(json.dumps({"telas": T, "cartoes": ant.get("cartoes", {})}, ensure_ascii=False, indent=1), encoding="utf-8")

# ações por fala: a 1ª abre a tela quando o celular entra em cena; as outras ficam presas à palavra dita
AC = {1: ["go chat99"], 2: ["go codigo99"], 3: ["go apple99", "desce Walt’s Watch"], 7: ["go apple99", "desce Sign Out"], 10: ["go meiodia99"],
 13: ["go settings", "hl Walt Harper", "tap Walt Harper @top", "desce Walt’s Watch @down", "hl Old iPad @bottom"],
 16: ["go nomes99", "desce iPhone\u200b\u200b", "tap iPhone\u200b @Tap", "hl Model @tell"], 17: ["go apple99", "hl Old iPad", "tap Old iPad @tap", "hl Codes note @underneath", "hl Remove from Account @Remove", "tap Remove from Account @tap#1"],
 21: ["go settings", "tap General @General", "desce Transfer or Reset iPhone @bottom", "tap Transfer or Reset iPhone @Reset", "hl Erase All Content and Settings @Erase"],
 25: ["go settings", "tap Apps @Apps", "tap Messages @Messages", "hl Text Message Forwarding @Forwarding"], 26: ["go fwd99", "hl Den Computer @Den"], 27: ["go fwd99", "off Den Computer @switch"],
 31: ["go azul99", "corta verde99 @without"], 32: ["go apple99", "hl Den Computer"], 34: ["go azul99", "corta banco99t @green"], 39: ["go butch99"],
 41: ["go msg99", "tap Send & Receive @Send", "hl Addresses @Every", "hl harold@example.com @somebody", "corta sr99b @tap#1"], 42: ["go srdele99", "hl (555) 010-0117"],
 43: ["go signin99", "hl Two-Factor Authentication @Two-Factor", "corta tfa99 @That's", "hl +1 (555) 010-0186 @locked"], 47: ["go exame99"],
 49: ["go settings", "tap Notifications @Notifications", "tap Show Previews @Show", "check When Unlocked @When", "corta oculta99 @message"], 50: ["go ocultab99"],
 56: ["go alerta99", "hl Don’t Allow @If"], 57: ["go alerta99", "hl Map", "corta alerta99 @No", "hl Don’t Allow @don't#1"],
 60: ["go relog99", "desce Walt’s Old Watch", "hl Walt’s Watch", "hl Walt’s Old Watch @two", "tap Walt’s Old Watch @Tap", "hl Remove from Account @remove"], 64: ["go barco99"],
 65: ["go msg99", "tap Keep Messages @Keep", "hl Forever @Forever", "hl 1 Year @one"], 66: ["go keep99", "hl Forever"], 67: ["go apagadas99", "hl Days @thirty", "hl Delete All @embarrassed"], 68: ["go banco99t", "corta busca99 @Look", "hl Search @search"],
 73: ["go general", "tap AirPlay & Continuity @AirPlay", "tap iPhone Mirroring @iPhone", "hl Den Computer @name", "hl Recent Use @when"], 80: ["go casa99", "tap Kitchen Speaker @speaker", "hl Personal Requests @Personal", "off Personal Requests @turn"],
 85: ["go linda99", "hl Dottie @tell"], 87: ["go foto99", "tap Share @share", "hl AirPlay @AirPlay"], 89: ["go focus99", "on Do Not Disturb"], 91: ["go azul99"], 99: ["go estranho99", "hl Skyler’s iPhone"],
 104: ["go settings", "tap Privacy & Security @Privacy", "tap Safety Check @Safety", "hl Manage Sharing & Access @Manage"], 105: ["go safetycheck", "hl Emergency Reset"], 107: ["go apple99", "desce Sign Out"],
 115: ["go settings", "tap Bluetooth @Bluetooth", "hl RENTAL SUV @every", "tap RENTAL SUV @Tap", "hl Forget This Device @Forget"], 121: ["go falsa99"]}
T["foto99"]["html"] = T["foto99"]["html"].replace("data-l='Share'", 'data-l="Share" data-go="folha99"')
R = A / "roteiro.txt"; L = R.read_text(encoding="utf-8").splitlines(); n = 0
for i, l in enumerate(L):
    if not l.strip(): continue
    n += 1; l = re.sub(r"\[a:[^\]]*\]\s*", "", l); L[i] = "".join(f"[a: {a}] " for a in AC.get(n, [])) + l
R.write_text("\n".join(L) + "\n", encoding="utf-8")
# as marcas data-l precisam de aspas duplas para o painel achar os rótulos
J = json.loads((TL / "v99.json").read_text(encoding="utf-8"))
for k, t in T.items():
    if "html" in t: J["telas"][k] = {**t, "html": re.sub(r"data-(l|go)='([^']*)'", r'data-\1="\2"', t["html"])}
(TL / "v99.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")
