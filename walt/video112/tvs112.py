"""Telas de TV do vídeo 112 (menus, avisos, guia), desenhadas em HTML: python walt/video112/tvs112.py pasta/img [nomes]
Sem logotipo nem tela real: só os nomes dos ajustes que a fala diz. O pé da tela fica livre para o letreiro."""
import sys, json, subprocess, tempfile
from pathlib import Path
OUT = Path(sys.argv[1]).resolve(); SO = sys.argv[2].split(",") if len(sys.argv) > 2 else None
CORES = dict(azul=("#101b3a", "#0a1020", "#4d8dff"), rosa=("#2a1226", "#120a14", "#ff5c93"), roxo=("#34156b", "#180a35", "#c79bff"), cinza=("#1d2127", "#0b0d10", "#ffb84d"),
             laranja=("#1b2530", "#0b1016", "#ff9a3d"), verde=("#0f2b2b", "#07110f", "#4be08a"), vermelho=("#3a0a0a", "#140303", "#ff4d42"))
def marca(v): return "" if v is None else f'<i class="cx {"on" if v else ""}">{"✓" if v else ""}</i>' if isinstance(v, bool) else f'<i class="sw on"><b></b></i>' if v == "ON" else '<i class="sw"><b></b></i>' if v == "OFF" else f'<em>{v}</em>'
def menu(cor, onde, tit, linhas, quente, marcaTV=""):
    r = "".join(f'<div class="r {"q" if i == quente else ""}"><span>{l}</span>{marca(v)}</div>' for i, (l, v) in enumerate(linhas))
    return cor, f'<div class=topo><span>{onde}</span><span>{marcaTV}</span></div><h1>{tit}</h1><div class="lst n{len(linhas)}">{r}</div>'
def caixa(cor, tit, corpo, botoes, quente):
    b = "".join(f'<div class="bt {"q" if i == quente else ""}">{x}</div>' for i, x in enumerate(botoes))
    return cor, f'<div class=cxa><h1>{tit}</h1><p>{corpo}</p><div class=bts>{b}</div></div>'
CASA = '<svg viewBox="0 0 24 24"><path d="M3 11.500L12 4l9 7.500M5.500 10v10h13V10M10 20v-6h4v6" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>'
ENG = '<svg viewBox="0 0 24 24"><g fill="none" stroke="#fff" stroke-width="1.8"><circle cx="12" cy="12" r="3.4"/><circle cx="12" cy="12" r="7"/>' + "".join(f'<path d="M12 2.200v2.800" stroke-width="3.2" transform="rotate({a} 12 12)"/>' for a in range(0, 360, 45)) + "</g></svg>"
S, L, R = "Samsung TV", "LG TV", "Roku TV"
VIS = lambda v: menu("cinza", "Settings › Privacy", "Viewing", [("Viewing data", v), ("Voice", "ON"), ("Ads", "ON")], 0)
sam = lambda v, h=0, a=True: menu("azul", "Terms &amp; Privacy", "Privacy Choices", [("Viewing Information Services", v), ("Voice Recognition Services", a), ("Interest-Based Ads", a)], h, S)
T = {
 "tv_priv0": menu("cinza", "Home", "Settings", [("Picture", "›"), ("Sound", "›"), ("Network", "›"), ("Privacy", "›")], 3),
 "tv_priv1": menu("verde", "Streaming stick", "Settings", [("Display", "›"), ("Remotes", "›"), ("Privacy", "›")], 2),
 "tv_vis1": VIS(True), "tv_vis2": VIS(False),
 "tv_agree": ("azul", '<h1 style="margin-top:20px">Welcome to your new TV!</h1><div class=txt>' + "".join(f'<u style="width:{w}%"></u>' for w in (96, 91, 98, 87, 94, 60)) + '</div><div class=bts><div class="bt q" style="font-size:130px;padding:50px 130px">AGREE TO ALL</div></div><div style="text-align:center;font-size:54px;opacity:.6;margin-top:46px">Manage</div>'),
 "tv_agree2": ("azul", '<h1 style="margin-top:20px">Welcome to your new TV!</h1><div class=txt>' + "".join(f'<u style="width:{w}%"></u>' for w in (96, 91, 98)) + '</div><div class=bts><div class="bt" style="opacity:.45">AGREE TO ALL</div></div><div class=bts><div class="bt q" style="font-size:130px;padding:44px 130px">Manage</div></div>'),
 "tv_pergunta": caixa("azul", "May this TV keep track<br>of what you watch?", "You can change this at any time.", ["No, thank you", "Yes"], 0),
 "tv_dois": ("azul", f'<div class=dois><div>{CASA}<p>The front</p></div><div>{ENG}<p>The settings</p></div></div>'),
 "tv_sam0": menu("azul", "Home", "Settings", [("Picture", "›"), ("Sound", "›"), ("Terms &amp; Privacy", "›")], 2, S), "tv_sam1": menu("azul", "Settings", "Terms &amp; Privacy", [("Terms &amp; Conditions", "›"), ("Privacy Notice", "›"), ("Privacy Choices", "›")], 2, S),
 "tv_sam_sup": menu("azul", "Settings", "Support", [("Software Update", "›"), ("Device Care", "›"), ("Terms &amp; Privacy", "›")], 2, S),
 "tv_sam2": sam(True), "tv_sam3": sam(False), "tv_sam4": sam(False, 1), "tv_sam5": sam(False, 2, False),
 "tv_certeza": caixa("azul", "Are you sure?", "You’ll be missing so much!", ["Turn it off", "Keep it on"], 0),
 "tv_guia": ("azul", '<div class=topo><span>TV Guide</span><span>8:00 PM</span></div><div class=guia>' + "".join(f'<div><b>{c}</b><span style="flex:{f}">{a}</span><span style="flex:{g}">{b}</span></div>' for c, a, b, f, g in (("4", "The Evening News", "Weather", 2, 1), ("5", "The Doctor", "The Doctor", 1, 1), ("7", "Ball Game", "Ball Game, continued", 1, 1.6), ("9", "Cooking at Home", "Old Movie", 1, 2))) + "</div>"),
 "tv_lg0": menu("rosa", "All Settings › General", "System", [("Language", "›"), ("Location", "›"), ("Additional Settings", "›")], 2, L),
 "tv_lg1": menu("rosa", "General › System", "Additional Settings", [("Live Plus", "ON"), ("Home Settings", "›")], 0, L), "tv_lg2": menu("rosa", "General › System", "Additional Settings", [("Live Plus", "OFF"), ("Home Settings", "›")], 0, L),
 "tv_roku0": menu("roxo", "Settings", "Privacy", [("Advertising", "›"), ("Voice", "›"), ("Smart TV Experience", "›")], 2, R),
 "tv_roku1": menu("roxo", "Settings › Privacy", "Smart TV Experience", [("Use info from TV inputs", True)], 0, R), "tv_roku2": menu("roxo", "Settings › Privacy", "Smart TV Experience", [("Use info from TV inputs", False)], 0, R),
 "tv_vizio": menu("cinza", "Privacy", "Privacy settings", [("Viewing Data", "OFF"), ("Advertising", "›")], 0, "Vizio TV"), "tv_sony": menu("cinza", "Settings", "Privacy", [("Samba Interactive TV", "OFF"), ("Ads", "›")], 0, "Sony TV"),
 "tv_fire0": menu("laranja", "Settings › Preferences", "Privacy Settings", [("Device usage data", "ON"), ("App usage data", "ON"), ("Interest-based ads", "ON")], 0, "Fire TV"), "tv_fire1": menu("laranja", "Settings › Preferences", "Privacy Settings", [("Device usage data", "OFF"), ("App usage data", "OFF"), ("Interest-based ads", "OFF")], 2, "Fire TV"),
 "tv_marcas": menu("cinza", "Settings › About", "Privacy", [("Share what you watch", True), ("Share what you say", True), ("Share how you use it", True), ("Ads made for you", True)], 0),
 "tv_rede0": menu("cinza", "Settings", "Network", [("Harper Home", "Connected"), ("Forget this network", "›")], 0), "tv_rede1": menu("cinza", "Settings", "Network", [("Harper Home", "Forgotten"), ("Connect to a network", "›")], 0),
 "tv_update": ("azul", '<h1 style="text-align:center;margin-top:230px">Updating…</h1><div class=barra><b></b></div><p class=sub>3:00 AM</p>'),
 "tv_voz0": menu("cinza", "Settings", "Voice", [("Voice wake-up", "ON"), ("Hands-free", "ON")], 0), "tv_voz1": menu("cinza", "Settings", "Voice", [("Voice wake-up", "OFF"), ("Hands-free", "OFF")], 1),
 "tv_ouve": ("azul", '<div class=ondas>' + "".join(f'<b style="height:{h}px"></b>' for h in (120, 260, 420, 540, 420, 260, 120)) + '</div><h1 style="text-align:center">Yes? How can I help you?</h1>'),
 "tv_ads0": menu("rosa", "Settings › Privacy", "Advertising", [("Personalized ads", "ON"), ("Reset advertising ID", "›")], 0), "tv_ads1": menu("rosa", "Settings › Privacy", "Advertising", [("Personalized ads", "OFF"), ("Reset advertising ID", "›")], 0),
 "tv_reset0": menu("rosa", "Settings › Privacy", "Advertising", [("Personalized ads", "OFF"), ("Reset advertising ID", "›")], 1),
 "tv_pin": menu("rosa", "Settings › Account", "Buying", [("Ask for a PIN to buy", "ON"), ("Change your PIN", "• • • •")], 0),
 "tv_subs0": menu("rosa", "Settings › Account", "Subscriptions", [("Movies Every Day", "$14.99"), ("Westerns and More", "$8.99"), ("Drama Channel", "$13.99"), ("Garden Channel", "$14.99"), ("Quiz Channel", "$12.02")], 2),
 "tv_cancel": caixa("rosa", "Are you sure?", "Tell us why you’re leaving.", ["Cancel subscription", "Stay"], 0),
 "tv_auto0": menu("rosa", "App settings", "Playback", [("Autoplay previews", "ON"), ("Autoplay next episode", "ON")], 0), "tv_auto1": menu("rosa", "App settings", "Playback", [("Autoplay previews", "OFF"), ("Autoplay next episode", "ON")], 0),
 "tv_nome0": menu("verde", "Settings › About", "This TV", [("Device name", "55-inch TV"), ("Model", "›")], 0), "tv_nome1": menu("verde", "Settings › About", "This TV", [("Device name", "Not Yours, Kevin"), ("Model", "›")], 0),
 "tv_cast0": menu("verde", "Settings", "AirPlay and screen sharing", [("Who can play here?", "Everyone"), ("Ask for a code", "Never")], 0), "tv_cast1": menu("verde", "Settings", "AirPlay and screen sharing", [("Who can play here?", "Only my house"), ("Ask for a code", "Every time")], 1),
 "tv_codigo": ("verde", '<p class=sub style="margin-top:60px">Type this code on your phone</p><div class=cod><b>4</b><b>8</b><b>2</b><b>7</b></div>'),
 "tv_conta": menu("azul", "Movies", "Your account", [("Signed in", "Walt"), ("Sign out", "›")], 0), "tv_sair": menu("azul", "Movies", "Your account", [("Signed in", "Walt"), ("Sign out", "›")], 1),
 "tv_fabrica": menu("cinza", "Settings › System", "Reset", [("Restart", "›"), ("Factory reset", "›")], 1),
 "tv_trava": ("vermelho", '<div class=trava><h1>YOUR TV HAS BEEN LOCKED!</h1><p>There is a problem with your account.</p><p style="font-size:120px;font-weight:900;color:#ffd21f">CALL NOW: 1-800-555-0142</p><p style="font-size:190px;font-weight:900;margin-top:6px">04:59</p></div>'),
 "tv_ativa": ("azul", '<h1 style="margin-top:30px">Finish setting up</h1><p class=sub style="text-align:left">1. On your phone or computer, go to the page<br>on this screen, letter by letter.<br>2. Type in this code:</p><div class=cod style="margin-top:40px"><b>K</b><b>7</b><b>P</b><b>4</b><b>X</b></div>'),
 "tv_mov0": menu("cinza", "Settings", "Picture", [("Motion smoothing", "ON"), ("Picture mode", "Vivid")], 0), "tv_mov1": menu("cinza", "Settings", "Picture", [("Motion smoothing", "OFF"), ("Picture mode", "Vivid")], 0),
 "tv_modo": menu("cinza", "Settings › Picture", "Picture mode", [("Vivid", None), ("Standard", None), ("Movie, or Filmmaker", "✓")], 2), "tv_viv0": menu("cinza", "Settings › Picture", "Picture mode", [("Vivid, or Store", "✓"), ("Standard", None), ("Movie, or Filmmaker", None)], 0),
 "tv_som0": menu("cinza", "Settings", "Sound", [("Clear voice", "OFF"), ("Bass", "5")], 0), "tv_som1": menu("cinza", "Settings", "Sound", [("Clear voice", "ON"), ("Bass", "5")], 0),
 "tv_leg0": menu("cinza", "Settings › Accessibility", "Captions", [("Captions", "ON"), ("Size", "Medium"), ("Color", "White")], 0),
 "tv_leg1": ("filme", '<div class="leg b">Meet me at the old mill.</div>'), "tv_leg2": ("filme", '<div class="leg a">Meet me at<br>the old mill.</div>'),
 "tv_aud0": menu("cinza", "Settings", "Accessibility", [("Captions", "ON"), ("Audio description", "ON")], 1), "tv_aud1": menu("cinza", "Settings", "Accessibility", [("Captions", "ON"), ("Audio description", "OFF")], 1),
 "tv_pow0": menu("cinza", "Settings", "Energy saving", [("Auto power off", "4 hours")], 0), "tv_pow1": menu("cinza", "Settings", "Energy saving", [("Auto power off", "8 hours")], 0),
 "tv_sinal": ("noite", '<div class=sinal>No signal</div>'),
 "tv_fonte0": menu("azul", "Input", "Source", [("HDMI 1", "No signal"), ("HDMI 2", "Cable box"), ("HDMI 3", "No signal"), ("Antenna", "TV")], 0), "tv_fonte1": menu("azul", "Input", "Source", [("HDMI 1", "No signal"), ("HDMI 2", "Cable box"), ("HDMI 3", "No signal"), ("Antenna", "TV")], 1),
 "tv_timer": menu("noite", "Settings", "Sleep timer", [("Off", None), ("30 minutes", "✓"), ("1 hour", None)], 1),
 "alerta_banco": ("tela", '<div class=jan><h1>Harbor Bank</h1><p class=al>⚠ We can’t sign you in</p><p>There’s been unusual activity<br>from your location.</p></div>'),
 "alerta_loja": ("tela", '<div class=jan><h1>Hardware Store</h1><p class=al>Your order could not be placed</p><p><i class=cx></i>&nbsp; I’m not a robot</p></div>'),
}
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{width:2688px;height:1536px;overflow:hidden;font-family:'Inter Display',Inter,'DejaVu Sans';color:#fff;background:#05070c}
.par{position:absolute;inset:0;background:radial-gradient(70% 80% at 85% 60%,#4a3120,transparent 70%),radial-gradient(90% 90% at 40% 40%,#1b2350,#070914)}
.tv{position:absolute;left:96px;right:96px;top:66px;bottom:70px;border-radius:34px;border:20px solid #07080a;box-shadow:0 0 0 4px #2c3038,0 30px 160px VAR80;background:linear-gradient(160deg,V0,V1);overflow:hidden;padding:56px 110px}
.topo{display:flex;justify-content:space-between;font:600 70px Inter;opacity:.8}h1{font-weight:850;font-size:128px;letter-spacing:-3px;line-height:1.08;margin:8px 0 34px}
.r{display:flex;align-items:center;justify-content:space-between;height:186px;padding:0 60px;border-radius:40px;margin-bottom:18px;background:rgba(255,255,255,.07);font-weight:700;font-size:106px;letter-spacing:-2px}.n4 .r{height:132px;font-size:80px;margin-bottom:12px}.n5 .r{height:118px;font-size:72px;margin-bottom:10px}
.r.q{background:#fff;color:#10131a;box-shadow:0 0 0 10px VAR,0 16px 60px rgba(0,0,0,.5)}.r em{font-style:normal;font-weight:700;opacity:.75}.r.q em{opacity:1}
.cx{display:inline-block;width:100px;height:100px;border-radius:22px;border:9px solid currentColor;font:900 84px/78px 'DejaVu Sans';text-align:center;font-style:normal;vertical-align:middle}.cx.on{background:#22a455;border-color:#22a455;color:#fff}
.sw{display:block;width:190px;height:100px;border-radius:50px;background:#777d88;position:relative}.sw b{position:absolute;left:9px;top:9px;width:82px;height:82px;border-radius:50%;background:#fff}.sw.on{background:#22a455}.sw.on b{left:99px}
.cxa{margin:40px auto 0;width:2000px;background:rgba(255,255,255,.1);border-radius:60px;padding:80px;text-align:center}.cxa p{font:500 84px Inter;opacity:.85}.bts{display:flex;gap:50px;justify-content:center;margin-top:60px}.bt{padding:38px 90px;border-radius:90px;background:rgba(255,255,255,.16);font-weight:800;font-size:88px}.bt.q{background:#fff;color:#10131a;box-shadow:0 0 0 10px VAR}
.txt u{display:block;height:26px;border-radius:13px;background:rgba(255,255,255,.28);margin-bottom:26px}.dois{display:flex;justify-content:center;gap:260px;margin-top:70px;text-align:center}.dois svg{width:640px;height:640px;background:rgba(255,255,255,.1);border-radius:120px;padding:90px}.dois p{font-weight:800;font-size:110px;margin-top:30px}
.guia div{display:flex;gap:18px;margin-top:22px}.guia b,.guia span{background:rgba(255,255,255,.12);border-radius:24px;height:200px;padding:0 40px;display:flex;align-items:center;font-size:76px;font-weight:700;white-space:nowrap;overflow:hidden}.guia b{width:180px;justify-content:center;background:rgba(77,141,255,.5)}
.barra{margin:70px auto;width:1700px;height:70px;border-radius:35px;background:rgba(255,255,255,.16)}.barra b{display:block;width:62%;height:70px;border-radius:35px;background:VAR}.sub{font:600 80px/1.35 Inter;text-align:center;opacity:.88}
.cod{display:flex;gap:44px;justify-content:center;margin-top:80px}.cod b{width:300px;height:380px;border-radius:44px;background:#fff;color:#10131a;font-weight:900;font-size:280px;line-height:380px;text-align:center}
.ondas{display:flex;gap:44px;justify-content:center;align-items:center;height:640px}.ondas b{width:70px;border-radius:35px;background:VAR}
.trava{border:26px solid #ff3b30;border-radius:40px;margin:-10px -60px;padding:50px;text-align:center}.trava h1{font-size:150px;color:#ff6a60}.trava p{font-size:84px;font-weight:700}
.sinal{position:absolute;left:50%;top:40%;transform:translate(-50%,-50%);font-weight:800;font-size:170px;padding:50px 110px;border:6px solid rgba(255,255,255,.5);border-radius:40px}
.leg{position:absolute;left:0;right:0;text-align:center;font-weight:800}.leg.b{bottom:90px;font-size:88px}.leg.a{bottom:80px;font-size:210px;line-height:1.1;color:#ffe03a;-webkit-text-stroke:3px #000}.leg{text-shadow:0 0 20px #000,0 4px 10px #000}
.jan{background:#f4f6fa;color:#15181f;margin:20px auto;width:2150px;height:880px;border-radius:44px;padding:70px 90px}.jan p{font:600 96px/1.3 Inter;margin-top:30px}.jan .al{color:#c62a20;font-weight:800;font-size:110px}"""
CORES.update(noite=("#0a1440", "#060a1c", "#ffb84d"), tela=("#28407a", "#101c3c", "#4d8dff"))
tmp = Path(tempfile.mkdtemp()); fila = []
for k, (cor, h) in T.items():
    if SO and k not in SO: continue
    extra = ""
    if cor == "filme": a, b, c = "#222", "#000", "#ddd"; extra = f'<style>.tv{{background:url(file://{OUT}/cn_sussurro.png) center/cover}}</style>'
    else: a, b, c = CORES[cor]
    (tmp / f"{k}.html").write_text(f"<!doctype html><meta charset=utf-8><style>{CSS.replace('VAR80', c + '55').replace('VAR', c).replace('V0', a).replace('V1', b)}</style>{extra}<div class=par></div><div class=tv>{h}</div>", encoding="utf-8"); fila.append(k)
(tmp / "f.js").write_text("""const {chromium}=require('playwright');(async()=>{const [d,o,...n]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:2688,height:1536}});for(const k of n){await p.goto('file://'+d+'/'+k+'.html');await p.evaluate(()=>document.fonts.ready);const x=await p.evaluate(()=>[...document.querySelectorAll('.r,h1,.guia span,.bt')].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>e.textContent));if(x.length)console.log('NÃO CABE',k,x);await p.screenshot({path:o+'/'+k+'.png'})}await b.close()})()""")
subprocess.run(["node", str(tmp / "f.js"), str(tmp), str(OUT), *fila], check=True); print(len(fila), "telas de TV")
