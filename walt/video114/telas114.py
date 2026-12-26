"""Telas do iPhone do vídeo 114 (mensagem falsa, Wi-Fi do hotel, página de entrada): python walt/video114/telas114.py  (grava motor-iphone/telas/v114.json)
Hotel, mensagem e endereço são inventados."""
import json
from pathlib import Path
W = Path(__file__).resolve().parent.parent
A = W / "motor-iphone/telas/v114.json"; X = json.loads(A.read_text(encoding="utf-8")); T = X["telas"]
CS = "padding:0;height:2532px;position:relative;background:#000"
def app(nome, html, **k): return dict(nonav=True, abre="show", app=nome, cstyle=CS, html=html, **k)
def corpo(html, top=170): return f'<div style="position:absolute;left:0;right:0;top:{top}px">{html}</div>'
LUPA = '<svg width="56" height="56" viewBox="0 0 24 24" style="flex:none"><circle cx="10" cy="10" r="6.6" fill="none" stroke="#8e8e93" stroke-width="2.4"/><path d="M15 15l6 6" stroke="#8e8e93" stroke-width="2.6" stroke-linecap="round"/></svg>'
def pagina(html, q): return app("Safari", corpo(f'<div data-l="Address bar" style="margin:0 46px 44px;height:140px;border-radius:70px;background:#2c2c2e;display:flex;align-items:center;padding:0 46px;font:600 60px Inter;gap:26px">{LUPA}<span>{q}</span></div><div style="background:#f8f3ea;color:#3a2118;height:2178px;padding:90px 60px 0">{html}</div>'))
def campo(l, v=""): return f'<div style="font:600 54px Inter;margin-bottom:22px">{l}</div><div data-l="{l}" style="height:170px;border-radius:30px;border:5px solid #b99c84;background:#fff;font:600 66px/160px Inter;padding:0 44px;margin-bottom:60px">{v}</div>'
def bot(l, cor="#7a2630"): return f'<div data-l="{l}" style="height:180px;border-radius:40px;background:{cor};color:#fff;font:700 66px/180px Inter;text-align:center;margin-top:30px">{l}</div>'
def tit(t, s): return f'<div style="font:800 100px/1.1 Inter;letter-spacing:-3px">{t}</div><div style="font:500 56px/1.35 Inter;color:#7d6455;margin:26px 0 80px">{s}</div>'
def bolha(x): return f'<div style="margin:0 150px 26px 46px;background:#262629;border-radius:56px;padding:42px 50px;font:500 64px/1.34 Inter">{x}</div>'
T["msg114"] = app("Messages", '<div style="position:absolute;left:0;right:0;top:150px;height:330px;background:#161618;text-align:center;border-bottom:2px solid #2c2c2e"><div style="width:150px;height:150px;border-radius:75px;background:#8e8e93;margin:26px auto 14px;font:600 84px/150px Inter;color:#fff">?</div><div style="font:600 48px Inter">Unknown number</div></div>'
    + corpo('<div style="text-align:center;font:500 44px Inter;color:#8e8e93;margin-bottom:40px">Today 4:12 PM</div>' + bolha("Hello Dot! About your stay, <b>October 9 to 12</b>.") + bolha("There is a <b>problem with your card</b>.") + bolha('We will <b>give your room away</b> in 2 hours. Fix it here:<br><span data-l="Fake link" style="color:#4aa3ff;text-decoration:underline">my-stay-confirm…</span>'), 540)
    + '<div style="position:absolute;left:46px;right:46px;bottom:110px;height:130px;border-radius:65px;border:3px solid #3a3a3c;font:400 56px/124px Inter;color:#6e6e73;padding:0 50px">Text Message</div>')
T["portal114"] = pagina(tit("Welcome", "Guests, please sign in.") + campo("Room number", "412") + campo("Last name", "Harper") + bot("Connect"), "guest sign-in")
T["pago114"] = pagina(tit("Free internet!", "We only need to check your card.") + campo("Card number") + campo("Name on the card") + bot("Get it free", "#c0392b"), "free-hotel-internet")
T["wifi114"] = {"title": "Wi-Fi", "app": "Settings", "groups": [{"rows": [{"l": "Wi-Fi", "tog": 1}]}, {"h": "Networks", "rows": [{"l": "Hotel Guest"}, {"l": "Hotel Guest, Free"}, {"l": "Hotel Lobby Fast"}]}]}
A.write_text(json.dumps(X, ensure_ascii=False, indent=1), encoding="utf-8")
p = W / "video114/roteiro.txt"; L = p.read_text(encoding="utf-8").splitlines(); import re
AC = {10: "[a: go msg114] [a: hl Fake link @fix]", 14: "[a: go con114] [a: hl Name @phone]", 86: "[a: go wifi114]", 87: "[a: go wifi114]", 88: "[a: go portal114] [a: hl Room number @room] [a: corta pago114 @card] [a: hl Card number @card]",
      89: "[a: go wifi114] [a: hl Wi-Fi @turn]", 90: "[a: go wifi114] [a: off Wi-Fi @switch]", 132: "[a: go con114] [a: hl Name @phone]"}
for n, a in AC.items():
    l = re.sub(r"\[a: (go|hl|off|corta)[^\]]*\] ?", "", L[n - 1]); L[n - 1] = a + " " + l
p.write_text("\n".join(L) + "\n", encoding="utf-8")
