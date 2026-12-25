"""Desenha o extrato inventado da Dorothy (imagens ext_*): python walt/video104/extrato104.py PASTA_IMG FUNDO.png FONTES [nomes]
FUNDO: foto de mesa de madeira gerada (folha_branca do 101). FONTES: pasta com os pacotes npm @fontsource/kalam (letra de mão, OFL). Sem logotipo de governo."""
import sys, base64, subprocess, json, tempfile
from pathlib import Path
out, fundo, fontes = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); so = sys.argv[4].split(",") if len(sys.argv) > 4 else None
from PIL import Image, ImageFilter
im = Image.open(fundo).convert("RGB").crop((110, 250, 340, 420)).resize((1500, 1100), Image.BICUBIC).filter(ImageFilter.GaussianBlur(5)); t = tempfile.mkdtemp(); im.save(t + "/w.jpg", quality=90)
K = next(fontes.glob("*kalam*/files/kalam-latin-700-normal.woff2")).resolve()
V, R = "#1d8a4e", "#d3261f"
L = [("Oct 6", "Doctor’s visit", "Dr. Patel", "", 1), ("Oct 6", "Laboratory", "A lab in another town", "", 1), ("Oct 14", "Back brace", "Sunny Supply", "$1,180", 0),
     ("Jul–Sep", "Catheters", "Three months", "$19,000", 0), ("Oct 16", "Genetic test", "Swab at a table", "$8,600", 0), ("Oct 14", "Video visit", "A doctor in another state", "$140", 0),
     ("Oct 19", "Supplies by mail", "One box", "$960", 0), ("October", "Nurse at home", "11 visits", "$5,400", 0), ("October", "Skin bandages", "“Large wound”", "$61,000", 0), ("October", "Hospice", "", "", 0)]
SOMA = {3: "$1,180", 4: "$20,180", 5: "$28,780", 6: "$28,920", 7: "$29,880", 8: "$35,280", 9: "$96,280"}
CSS = f"""@font-face{{font-family:Mao;src:url(file://{K})}}*{{box-sizing:border-box;margin:0}}body{{width:1344px;height:768px;overflow:hidden;position:relative;background:url(file://{t}/w.jpg) center/cover;font-family:Inter}}
.p{{position:absolute;background:linear-gradient(115deg,#fffef9,#f5f1e6);color:#1d2a24;box-shadow:0 2px 3px #0005,0 24px 60px #0009}}
.r{{display:flex;align-items:center;border-bottom:3px solid #cfd6cf}}.r>div{{flex:none}}.mao{{font-family:Mao}}.hl{{background:#fff27a}}.box{{border:5px solid #1d2a24;border-radius:8px;position:relative;background:#fff}}svg.m{{position:absolute;overflow:visible}}"""
def marca(ok, s): d = "M8 52 L36 84 L98 -6" if ok else "M4 4 C40 34 60 60 96 98 M96 2 C66 30 34 62 2 96"; return f'<svg class="m" style="left:-8%;top:-14%" width="{s}" height="{s}" viewBox="0 0 100 100"><path d="{d}" fill="none" stroke="{V if ok else R}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def circ(w, h, c=R): return f'<svg class="m" style="left:-24px;top:-14px" width="{w}" height="{h}" viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M52 3 C16 2 1 28 2 54 C4 86 32 98 60 96 C90 93 99 70 97 44 C94 14 66 2 34 9" fill="none" stroke="{c}" stroke-width="9" vector-effect="non-scaling-stroke" stroke-linecap="round"/></svg>'
def linha(k, m=None, hl=0, tapa=0, h=190, cega=0):
    d, a, b, v, ok = L[k - 1]
    if tapa: meio = '<div style="flex:1;height:110px;margin-right:50px;background:repeating-linear-gradient(-45deg,#1d2a24 0 30px,#2f4339 30px 60px);border-radius:10px;color:#fff;font:800 74px/110px Inter;text-align:center">?</div>'
    elif cega: meio = '<div style="width:120px;height:26px;border-radius:13px;background:#aebab2;margin-right:70px"></div><div style="width:360px;height:34px;border-radius:17px;background:#aebab2"></div>'
    else: meio = f'<div style="width:190px;font:600 44px Inter;color:#4a5a52">{d}</div><div style="flex:1"><span style="position:relative;font:800 {(84 if len(a) < 13 else 72) if hl else 66}px Inter;letter-spacing:-2px;white-space:nowrap">{a}</span><div style="font:500 42px Inter;color:#4a5a52">{b}</div></div><div style="width:290px;text-align:right;padding-right:40px;font:800 {66 if hl else 56}px Inter;letter-spacing:-2px">{v}</div>'
    return f'<div class="r" style="height:{h}px;{"background:#fff6b0;" if hl else "opacity:.62;"}"><div style="width:150px;padding-left:36px"><div class="box" style="width:84px;height:84px">{marca(m, 100) if m is not None else ""}</div></div>{meio}</div>'
def papel(html, x=60, y=-40, w=1224, h=900, rot=-1.4): return f'<div class="p" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">{html}</div>'
def nota(s, x=930, y=560): return f'<div class="mao" style="position:absolute;left:{x}px;top:{y}px;width:350px;height:180px;background:#ffe45c;transform:rotate(3deg);box-shadow:0 12px 30px #0007;text-align:center;padding-top:22px;color:#222"><div style="font-size:40px;line-height:1">So far</div><div style="font-size:84px;line-height:1.25;color:{R}">{s}</div></div>'
def perto(k, feito, tapa=0, nt=1):
    """linha k em destaque, com a de cima e a de baixo; feito = já marcada"""
    c = f'<div style="height:{250 if k == 1 else 90}px;padding:{130 if k == 1 else 0}px 36px 0;font:700 40px Inter;color:#4a5a52">{"Dorothy’s statement (made up)" if k == 1 else ""}</div>'
    if k > 1: c += linha(k - 1, L[k - 2][4])
    c += linha(k, L[k - 1][4] if feito else None, 1, tapa, 230)
    c += linha(k + 1, tapa=k + 1 == 10, cega=1) if k < 10 else '<div style="padding:40px 36px;font:600 40px Inter;color:#4a5a52">End of the statement</div>'
    s = SOMA.get(k if feito else k - 1)
    return papel(c, rot=[-1.4, 1.1, -.7, 1.6][k % 4]) + (nota(s) if s and nt else "")
def cheia(m=0, nomes=1, ult=0, circ2=0, titulo="Dorothy’s statement"):
    c = f'<div style="padding:30px 40px 18px;display:flex;justify-content:space-between;align-items:baseline"><b style="font:800 50px Inter;letter-spacing:-1px">{titulo}</b><span style="font:700 30px Inter;color:#4a5a52">THIS IS NOT A BILL</span></div>'
    for k, (d, a, b, v, ok) in enumerate(L, 1):
        tx = f'<span style="position:relative;font:700 36px Inter">{a}</span>' if nomes and not (k == 10 and ult != 2) else f'<div style="height:22px;border-radius:11px;width:{[320,240,290,250,330,270,360,300,310,190][k-1]}px;background:#aebab2"></div>'
        if k == 10 and ult == 1: tx = f'<div style="width:330px;height:46px;border-radius:8px;background:#1d2a24;color:#fff;font:800 38px/46px Inter;text-align:center;position:relative">?{circ(400, 74)}</div>'
        vv = v if nomes else ""; q = marca(ok, 48) if k <= m else ""
        c += f'<div class="r" style="height:59px;padding:0 40px;border-width:2px;{"background:#d9f5df;" if circ2 and ok else ""}"><div class="box" style="width:38px;height:38px;border-width:3px;margin-right:30px">{q}</div><div style="width:170px;font:500 30px Inter;color:#4a5a52">{d}</div><div style="flex:1">{tx}</div><div style="font:700 36px Inter">{vv}</div></div>'
    return papel(c, 130, 16, 1084, 736, -1)
def colunas(q):
    cs = [("Date", "Oct 6"), ("Who billed", "Dr. Patel"), ("What for", "Doctor’s visit"), ("Approved?", "Yes"), ("You may<br>be billed", "$0.00")]; w = [170, 235, 330, 215, 214]
    c = '<div style="height:150px"></div><div style="display:flex;padding:0 30px">' + "".join(f'<div style="width:{w[i]}px;height:480px;border-right:3px solid #cfd6cf;padding:34px 16px;{"background:#fff27a;outline:7px solid " + R + ";border-radius:10px;" if i == q else "opacity:.45;"}"><div style="font:700 36px/1.15 Inter;color:#4a5a52;height:120px">{a}</div><div style="font:800 {50 if i == q else 42}px/1.15 Inter;letter-spacing:-1px">{b}</div></div>' for i, (a, b) in enumerate(cs)) + "</div>"
    return papel(c, rot=-.8) + f'<div class="mao" style="position:absolute;left:{[70,235,470,790,1000][q]}px;top:470px;font-size:150px;color:{R};width:240px;text-align:center">{q + 1}</div>'
def topo(q): return papel('<div style="padding:120px 70px"><div style="font:800 82px Inter;letter-spacing:-3px">Dorothy’s statement</div>' + f'<div style="font:800 58px Inter;margin:26px 0 44px;color:{R if q == 0 else "#4a5a52"}">THIS IS NOT A BILL</div>' + "".join(f'<div style="font:600 56px Inter;padding:26px 24px;border-top:3px solid #cfd6cf;{"background:#fff27a" if q == i + 1 else ""}"><span style="color:#4a5a52;font-weight:500">{a}</span> <b style="position:relative;margin-left:26px">{b}{circ(290, 100) if q == i + 1 else ""}</b></div>' for i, (a, b) in enumerate([("Name:", "Dorothy"), ("Card number ends in:", "MK73")])) + '<div style="font:500 38px Inter;color:#4a5a52;margin-top:30px">Dorothy is made up. So are the amounts.</div></div>', rot=1)
def cal(dest, livro):
    c = '<div style="font:800 60px Inter;padding:30px 40px 16px;color:#1f6b4a">OCTOBER</div><div style="display:grid;grid-template-columns:repeat(7,1fr);border-top:4px solid #1f6b4a">'
    c += "".join(f'<div style="font:700 30px Inter;text-align:center;padding:10px;color:#4a5a52">{x}</div>' for x in ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"))
    for i in range(35):
        n = i - 3; tx = {6: "Dr. Patel<br>10:30<br><b style='color:#d3261f'>blood test</b>", 14: "Library<br>2:00", 9: "Hair", 20: "Sister"}.get(n, ""); on = n == dest
        c += f'<div style="height:{222 if i // 7 == (dest + 3) // 7 else 150}px;border:2px solid #cfd6cf;padding:8px 12px;position:relative;{"background:#fff27a;" if on else ""}"><div style="font:700 34px Inter;color:#4a5a52">{n if n > 0 else ""}</div><div class="mao" style="font-size:{38 if on else 32}px;line-height:1.1;color:#1b3f9c;white-space:nowrap;letter-spacing:-1px">{tx}</div>{f"<div style=position:absolute;left:0;top:0;width:100%;height:100%>{circ(222, 250)}</div>" if on else ""}</div>'
    return papel(c + "</div>", 24, 0 if dest == 6 else -120, 1296, 1000, -1)
def linhas_txt(tit, ls, rot=-1): return papel(f'<div style="padding:110px 70px"><div style="font:800 76px Inter;letter-spacing:-2px;margin-bottom:36px">{tit}</div>' + "".join(ls) + "</div>", rot=rot)
par = lambda a, b, on=0: f'<div style="display:flex;justify-content:space-between;font:600 56px Inter;padding:30px 24px;border-top:3px solid #cfd6cf;{"background:#fff27a" if on else ""}"><span>{a}</span><b style="position:relative">{b}{circ(int(60 + 36 * len(b)), 100) if on else ""}</b></div>'
barra = lambda w: f'<div style="height:20px;width:{w}%;border-radius:10px;background:#c4ccc6;margin:22px 0"></div>'
def caixa(ok): return papel(f'<div style="display:flex;align-items:center;justify-content:center;gap:90px;height:760px;padding-top:40px"><div class="box" style="width:330px;height:330px;border-width:14px;border-radius:30px">{marca(ok, 400)}</div><div style="font:800 {150 if ok else 124}px/1 Inter;letter-spacing:-5px;color:{V if ok else R}">{"Mine" if ok else "Not<br>mine"}</div></div>', rot=1 if ok else -1)
D = dict(ext_pagina=cheia(0, 0), ext_fim=cheia(0, 0, 1), ext_topo=topo(9), ext_nb=papel(f'<div style="padding:230px 40px;text-align:center;font:900 150px/1.05 Inter;letter-spacing:-6px">THIS IS<br><span style="color:{R}">NOT A BILL</span></div>'), ext_nome=topo(1), ext_quatro=topo(2),
    ext_marca_ok=caixa(1), ext_marca_x=caixa(0), ext_cal6=cal(6, 0), ext_cal14=cal(14, 1), ext_l10v=perto(10, 0, 1), ext_l10=perto(10, 0, nt=0), ext_final=cheia(10, 1, 2), ext_duas=cheia(9, 1, 1, 1),
    ext_datas=linhas_txt("Same day", [par("Doctor’s visit", "Oct 6", 1), par("Laboratory", "Oct 6", 1), par("Back brace", "Oct 14")]),
    ext_dup=linhas_txt("Twice, on the same day", [par("Oct 6 · Doctor’s visit", "Dr. Patel", 1), par("Oct 6 · Doctor’s visit", "Dr. Patel", 1), par("Oct 6 · Laboratory", "")], 1),
    ext_nao=linhas_txt("Doctor’s visit", [par("Date", "Oct 6"), par("Approved?", "No", 1), par("You may be billed", "$140.00")]),
    ext_apelo=linhas_txt("Last page: how to appeal", [f'<div style="font:600 54px/1.3 Inter;padding:24px 0;border-top:3px solid #cfd6cf"><b style="color:{V}">{i}.</b> {x}</div>' for i, x in enumerate(("Circle the line you disagree with", "Say why, and sign it", "Mail it before the date shown"), 1)], 1),
    ext_zero=linhas_txt("Catheters", [par("Amount billed", "$19,000"), par("Approved?", "Yes"), par("You may be billed", "$0.00", 1)]), ext_paraque=linhas_txt("Look at what it’s <span style='position:relative'>for</span>", [par("What for", "Catheters", 1), par("Amount billed", "$19,000", 1), par("You may be billed", "$0.00")], 1),
    ext_conta=linhas_txt("Count them", [par("On your calendar", "4 visits", 1), par("On the statement", "11 visits", 1)]),
    ext_folha=linhas_txt("Visits this month", [par("Monday, Oct 5", "1 hour")] + [par("&nbsp;", "blank" if i == 1 else "") for i in range(3)], 1), ext_terceira=linhas_txt("Page 3", [barra(96), barra(88), barra(92), f'<div style="font:600 40px Inter;margin:24px 0">I choose <b style="position:relative;font-size:64px;margin:0 26px">hospice{circ(330, 110)}</b> &nbsp;care.</div>', barra(90), barra(70)]),
    ext_ok10=perto(10, 0, nt=0).replace('<div class="box" style="width:84px;height:84px"></div>', f'<div class="box" style="width:84px;height:84px">{marca(1, 100)}</div>'))
for q in range(5): D[f"ext_col{q + 1}"] = colunas(q)
for k in range(1, 10): D[f"ext_l{k}"] = perto(k, 0); D[f"ext_m{k}"] = perto(k, 1)
D["ext_l10"] = D["ext_l10"].replace(">Hospice</span>", f">Hospice{circ(420, 130)}</span>")
if so: D = {k: v for k, v in D.items() if k in so}
for k, v in D.items(): Path(t, k + ".html").write_text(f"<meta charset=utf-8><style>{CSS}</style>{v}", encoding="utf-8")
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1344,height:768},deviceScaleFactor:2});for(const k of %s){await p.goto('file://%s/'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/'+k+'.png'})}await b.close()})()" % (json.dumps(list(D)), t, out.resolve())
subprocess.run(["node", "-e", js], check=True); print(len(D), "imagens")
