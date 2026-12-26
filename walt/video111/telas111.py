"""Telas do iPhone do vídeo 111 (alarme das nove e contato da polícia): python walt/video111/telas111.py
Grava motor-iphone/telas/v111.json e prende as ações às palavras do roteiro.txt. O número de telefone é de mentira (555-01xx)."""
import json, re
from pathlib import Path
W = Path(__file__).resolve().parent.parent
A = W / "motor-iphone/telas/v111.json"; X = json.loads(A.read_text(encoding="utf-8")); T = X["telas"]
CINZA, CAIXA = "#8e8e93", "#1c1c1e"
def app(nome, html, **k): return dict(nonav=True, abre="show", app=nome, cstyle="padding:0;height:2532px;position:relative;background:#000", html=html, **k)
def bola(x, cor, tx, lado): return f'<div data-l="{tx}" style="position:absolute;top:0;{lado}:46px;width:132px;height:132px;border-radius:66px;background:{cor};display:flex;align-items:center;justify-content:center">{x}</div>'
XIS = '<svg width="62" height="62" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"><path d="M5 5l14 14M19 5L5 19"/></svg>'
CERTO = '<svg width="70" height="70" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4.500 13l5 5L19.500 7"/></svg>'
def topo(t, cor): return f'<div style="position:absolute;left:0;right:0;top:190px;height:132px">{bola(XIS, "#2c2c2e", "Cancel", "left")}<div style="font:600 58px/132px Inter;text-align:center">{t}</div>{bola(CERTO, cor, "Save", "right")}</div>'
def lin(l, v="", ult=0, cor="#fff"): return f'<div data-l="{l}" style="margin:0 -34px;padding:0 34px;min-height:176px;display:flex;align-items:center;justify-content:space-between;gap:40px;{"" if ult else "border-bottom:2px solid #38383a"}"><div style="font:500 58px Inter;color:{cor};white-space:nowrap">{l}</div><div style="font:500 54px/1.25 Inter;color:{CINZA};text-align:right">{v}</div></div>'
def cx(h, y): return f'<div style="position:absolute;left:44px;right:44px;top:{y}px;background:{CAIXA};border-radius:60px;padding:0 54px">{h}</div>'
def roda(tam):
    col = lambda x, vs: "".join(f'<div style="position:absolute;left:{x}px;width:260px;top:{330 + k * 122 - 62}px;height:124px;text-align:center;font:{600 if k == 0 else 500} {112 - abs(k) * 16}px/124px Inter;color:#fff;opacity:{(1, .42, .2)[abs(k)]}">{v}</div>' for k, v in vs)
    return f'<div data-l="Time" style="position:absolute;left:44px;right:44px;top:400px;height:660px"><div style="position:absolute;left:0;right:0;top:264px;height:132px;border-radius:40px;background:#2c2c2e"></div>' + col(150, [(-2, 7), (-1, 8), (0, 9), (1, 10), (2, 11)]) + col(410, [(-2, 58), (-1, 59), (0, "00"), (1, "01"), (2, "02")]) + col(670, [(-1, "AM"), (0, "PM")]) + "</div>"
def alarme(rep, rot): return app("Clock", topo("Add Alarm", "#ff9f0a") + roda(0) + cx(lin("Repeat", rep + " ›") + lin("Label", rot) + lin("Sound", "Radar ›") + lin("Snooze", '<span style="display:inline-block;width:150px;height:88px;border-radius:44px;background:#34c759;position:relative"><i style="position:absolute;right:6px;top:6px;width:86px;height:76px;border-radius:38px;background:#fff"></i></span>', 1), 1130))
T["rem111"] = alarme("Never", "Alarm")
T["rot111"] = alarme("Never", "Front door, kitchen door, sliding door, garage")
T["dia111"] = alarme("Every day", "Front door, kitchen door, sliding door, garage")
T["toca111"] = app("", '<style>#status .time{font-size:0!important}#status .time:after{content:"9:00";font-size:53px}</style><div style="position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 25%,#3c4a2c,#0a0d08)"></div><div style="position:absolute;left:0;right:0;top:420px;text-align:center"><div style="font:500 66px Inter;color:#d7dfc9">Friday, December 25</div><div style="font:700 330px Inter;letter-spacing:-10px;line-height:1.1">9:00</div></div>'
    '<div style="position:absolute;left:60px;right:60px;top:1180px;text-align:center"><div style="font:600 70px Inter;color:#ffb14a">Alarm</div><div data-l="Ring" style="font:700 88px/1.25 Inter;margin-top:24px">Front door, kitchen door, sliding door, garage</div></div>'
    '<div data-l="Snooze" style="position:absolute;left:110px;right:110px;top:1800px;height:210px;border-radius:105px;background:#ff9f0a;font:700 80px/210px Inter;text-align:center">Snooze</div><div data-l="Stop" style="position:absolute;left:110px;right:110px;top:2060px;height:210px;border-radius:105px;background:rgba(255,255,255,.2);font:700 80px/210px Inter;text-align:center">Stop</div>'); T["toca111"].pop("app")
PESSOA = '<svg width="250" height="250" viewBox="0 0 24 24" fill="#d5d9e2"><circle cx="12" cy="8.600" r="4.300"/><path d="M3.800 21c.6-5 4-7.300 8.200-7.300s7.600 2.300 8.200 7.300z"/></svg>'
def contato(nome, fone):
    campo = lambda r, v, u=0: f'<div data-l="{r}" style="margin:0 -34px;padding:0 34px;height:176px;{"" if u else "border-bottom:2px solid #38383a;"}font:500 62px/176px Inter;white-space:nowrap;color:{"#fff" if v else "#636366"}">{v or r}</div>'
    return app("Phone", topo("New Contact", "#0a84ff") + f'<div style="position:absolute;left:0;right:0;top:420px;text-align:center"><div style="width:400px;height:400px;border-radius:200px;background:#4b5468;margin:0 auto;display:flex;align-items:flex-end;justify-content:center;overflow:hidden">{PESSOA}</div><div style="font:500 52px Inter;color:#0a84ff;margin-top:34px">Add Photo</div></div>'
        + cx(campo("First name", nome) + campo("Last name", "") + campo("Company", "", 1), 1010) + cx(f'<div data-l="Phone number" style="margin:0 -34px;padding:0 34px;height:190px;display:flex;align-items:center;gap:44px;font:500 62px Inter;white-space:nowrap"><span style="color:#0a84ff">mobile ›</span><span style="color:{"#fff" if fone else "#636366"}">{fone or "Phone"}</span></div>', 1640))
T["con111"] = contato("", "")
T["con111n"] = contato("", "(555) 555-0142")
T["con111p"] = contato("Police, not emergency", "(555) 555-0142")
A.write_text(json.dumps(X, ensure_ascii=False, indent=1), encoding="utf-8")
TAGS = {62: "go rem111|hl Time @alarm|corta rot111 @Front|hl Label @kitchen|corta dia111 @every|hl Repeat @every|corta toca111 @ding", 80: "go con111|corta con111n @other|hl Phone number @number|corta con111p @name|hl First name @find"}
R = W / "video111/roteiro.txt"; L = [l for l in R.read_text(encoding="utf-8").splitlines() if l.strip()]
for n, t in TAGS.items():
    l = re.sub(r"\[a: (?!card)[^\]]*\]\s*", "", L[n - 1]); i = l.rfind("]") + 1 if l.startswith("[") else 0
    L[n - 1] = (l[:i] + " " if i else "") + " ".join(f"[a: {x}]" for x in t.split("|")) + " " + l[i:].strip()
R.write_text("\n".join(L) + "\n", encoding="utf-8")
