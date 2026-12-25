"""Telas do iPhone do vídeo 112: python walt/video112/telas112.py. Grava motor-iphone/telas/v112.json e prende as ações às palavras do roteiro.
Lista de televisões com o mesmo nome (fala 66), AirPlay & Continuity (68) e a mensagem do golpe (81). Nomes inventados; nada de marca de filme."""
import json, re
from pathlib import Path
W = Path(__file__).resolve().parent.parent; A = W / "motor-iphone/telas/v112.json"; X = json.loads(A.read_text(encoding="utf-8")); T = X["telas"]
CS = "padding:0;height:2532px;position:relative;background:#000"
g = json.loads((W / "motor-iphone/telas/v75.json").read_text(encoding="utf-8"))["telas"]["general"]
T["gen112"] = dict(title="General", app="Settings", groups=[dict(rows=[{k: v for k, v in r.items() if k != "go"} for r in q["rows"]]) for q in g["groups"]])
T["air112"] = dict(title="AirPlay & Continuity", de=["gen112", "AirPlay & Continuity"], groups=[dict(rows=[dict(l="Automatically AirPlay", v="Ask")]), dict(rows=[dict(l="Transfer to HomePod", tog=1)]), dict(rows=[dict(l="Handoff", tog=1)]), dict(rows=[dict(l="Continuity Camera", tog=1)])])
TV = '<svg width="92" height="92" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4.500" width="20" height="12.500" rx="1.800"/><path d="M8 20h8"/></svg>'
FONE = '<svg width="92" height="92" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.7"><rect x="6.500" y="2" width="11" height="20" rx="2.600"/><path d="M10.500 4.500h3"/></svg>'
def lin(l, ic, i, ult, ok=0): return f'<div data-l="{l}{i}" style="height:188px;display:flex;align-items:center;gap:44px;padding:0 50px;font:500 64px Inter;{"" if ult else "border-bottom:2px solid #38383a"}">{ic}<span style="flex:1">{l}</span>{"<span style=color:#0A84FF;font-weight:700>✓</span>" if ok else ""}</div>'
def bloco(t, h): return f'<div style="font:600 48px Inter;color:#8e8e93;margin:0 90px 22px">{t}</div><div style="background:#1c1c1e;border-radius:56px;margin:0 40px 70px">{h}</div>'
def app(nome, html): return dict(nonav=True, abre="show", app=nome, cstyle=CS, html=html)
T["lista112"] = app("Photos", '<div style="position:absolute;left:0;right:0;top:200px"><div style="font:700 92px Inter;letter-spacing:-2px;margin:0 60px 60px">AirPlay</div>' + bloco("This phone", lin("iPhone", FONE, "", 1, 1)) + bloco("Speakers &amp; TVs", "".join(lin("55-inch TV", TV, f" {i}", i == 6) for i in range(1, 7))) + "</div>")
T["golpe112"] = app("Messages", '<div style="position:absolute;top:150px;left:150px;right:150px;text-align:center"><div style="width:170px;height:170px;border-radius:85px;background:#5b5b60;margin:0 auto;font:600 70px/170px Inter">?</div><div data-l="Sender" style="font:600 52px Inter;margin-top:14px">Unknown</div></div><div class="chat" style="position:absolute;left:0;right:0;top:470px"><div class="when">Today 6:12 PM</div>'
  '<div class="bub in" data-l="Fake text" style="font-size:66px;line-height:1.32;max-width:980px"><span style="display:block;background:#b3122a;color:#fff;font-weight:800;border-radius:34px;padding:26px 36px;margin:0 0 26px;text-align:center">MOVIE ACCOUNT</span><b>Your account has been suspended.</b> There is a problem with your card. <span data-l="Push here" style="color:#5aa9ff;text-decoration:underline">Push here to fix it</span></div></div>')
A.write_text(json.dumps(X, ensure_ascii=False, indent=1), encoding="utf-8")
R = W / "video112/roteiro.txt"; L = R.read_text(encoding="utf-8").splitlines()
for n, t in {66: "[a: go lista112] ", 81: "[a: go golpe112] [a: hl Push here @push] "}.items():
    if "[a: go" not in L[n - 1]: L[n - 1] = t + L[n - 1]
R.write_text("\n".join(L) + "\n", encoding="utf-8")
