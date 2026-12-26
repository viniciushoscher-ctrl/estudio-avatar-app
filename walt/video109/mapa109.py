"""Desenha o mapa do estacionamento na caixa de pizza (vídeo 109): python walt/video109/mapa109.py pasta_img
Um PNG por etapa: caixa vazia, tampinhas, cada vaga aberta, a linha vermelha que volta para a loja.
O quadrado STORE fica vazio até a revelação (é a pista). Fonte: Gochi Hand (OFL)."""
import sys, math, random
from pathlib import Path
from playwright.sync_api import sync_playwright
O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); AQ = Path(__file__).resolve().parent
NOMES = ["windshield", "mechanic", "the map", "collection", "gold chain", "blessing", "the twenty", "the pump", "the bump", "the bumper"]
CORES = ["#c8372d", "#2f6fb0", "#e0a92c", "#3c8a4e", "#7a4ba0", "#d9702a", "#1f8f94", "#b23a6b", "#5b6b2f", "#444c58"]
X0, LV, Y1, Y2, AV = 1010, 312, 610, 1085, 330          # vagas: primeira coluna, largura, fileiras, altura
vaga = lambda k: (X0 + ((k - 1) % 5) * LV, Y1 if k <= 5 else Y2)
LOJA = (1330, 70, 920, 330); PRETO, VERM = "#23201c", "#d3170f"
rnd = random.Random(9)
def linha(pts, cor=PRETO, w=11, extra=""):               # traço de canetinha: levemente torto
    d = f"M{pts[0][0]} {pts[0][1]}"
    for (a, b), (c, e) in zip(pts, pts[1:]):
        q = lambda: rnd.uniform(-6, 6); d += f" C{a + (c - a) / 3 + q():.0f} {b + (e - b) / 3 + q():.0f} {a + 2 * (c - a) / 3 + q():.0f} {b + 2 * (e - b) / 3 + q():.0f} {c} {e}"
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def txt(x, y, s, t, cor=PRETO, anc="middle", rot=0): return f'<text x="{x}" y="{y}" font-size="{t}" fill="{cor}" text-anchor="{anc}" transform="rotate({rot} {x} {y})">{s}</text>'
def tampa(x, y, cor, r=84):
    p = " ".join(f"{x + (r + (7 if i % 2 else -3)) * math.cos(i * math.pi / 21):.1f},{y + (r + (7 if i % 2 else -3)) * math.sin(i * math.pi / 21):.1f}" for i in range(42))
    return f'<g filter="url(#sombra)"><polygon points="{p}" fill="{cor}"/><polygon points="{p}" fill="url(#aro)"/><circle cx="{x}" cy="{y}" r="{r * .74}" fill="{cor}"/><circle cx="{x}" cy="{y}" r="{r * .74}" fill="url(#brilho)"/></g>'
def carro(x, y, ang=0, s=1.0):
    return f'''<g transform="translate({x} {y}) rotate({ang}) scale({s})" filter="url(#sombra)"><g fill="#20252b"><rect x="-74" y="-92" width="20" height="48" rx="8"/><rect x="54" y="-92" width="20" height="48" rx="8"/><rect x="-74" y="48" width="20" height="48" rx="8"/><rect x="54" y="48" width="20" height="48" rx="8"/></g>
<rect x="-66" y="-132" width="132" height="264" rx="48" fill="#6fb7e6"/><rect x="-66" y="-132" width="132" height="264" rx="48" fill="url(#lat)"/><path d="M-48-52Q0-84 48-52L42-14H-42z" fill="#243746"/><rect x="-44" y="-10" width="88" height="70" rx="12" fill="#8ccaf0"/><path d="M-42 64H42L48 94Q0 112-48 94z" fill="#243746"/><circle cx="-42" cy="-116" r="11" fill="#fff6cf"/><circle cx="42" cy="-116" r="11" fill="#fff6cf"/></g>'''
def boneco(x, y, cor, s=1.0): return f'<g transform="translate({x} {y}) scale({s})" stroke="{cor}" stroke-width="11" fill="none" stroke-linecap="round"><circle cy="-62" r="24"/><path d="M0-38V30M0 30L-24 76M0 30L24 76M-32-4L0-16L32-4"/></g>'
def base():
    x, y, w, h = LOJA; s = linha([(x, y), (x + w, y + 4), (x + w - 5, y + h), (x + 530, y + h)], w=15) + linha([(x + 390, y + h), (x + 3, y + h - 3), (x, y)], w=15)
    s += txt(x + w / 2, y + 92, "STORE", 118)
    for yy in (Y1, Y2):
        for i in range(6): s += linha([(X0 + i * LV, yy), (X0 + i * LV + rnd.uniform(-5, 5), yy + AV)])
        s += linha([(X0, yy + (0 if yy == Y2 else AV)), (X0 + 5 * LV, yy + (3 if yy == Y2 else AV - 3))]) if yy == Y1 else linha([(X0, yy + AV), (X0 + 5 * LV, yy + AV - 4)])
    return s
def numeros(): return "".join(txt(vaga(k)[0] + 46, vaga(k)[1] + 66, k, 62) for k in range(1, 11))
def vagas(abertas, atual=None):
    s = ""
    for k in range(1, 11):
        x, y = vaga(k); cx = x + LV / 2
        if k in abertas: s += txt(cx + 4, y + (296 if k != atual else 296), NOMES[k - 1], 51, VERM if k == atual else PRETO, rot=-3)
        if k not in abertas: s += tampa(cx + 6, y + 180, CORES[k - 1])
    return s
PORTA = (LOJA[0] + 460, LOJA[1] + LOJA[3]); RUA = 1010                       # RUA: corredor entre as fileiras
E = {}
E["mapa_vazio"] = base()
E["mapa_tampas"] = base() + numeros() + vagas([])
E["mapa_carro"] = E["mapa_tampas"] + carro(PORTA[0] + 5, 500, 90, .82) + txt(PORTA[0] + 150, 525, "Helen", 84, "#1d5f8f", "start", -4)
for k in range(1, 11):
    x, y = vaga(k); E[f"mapa_{k}"] = base() + numeros() + vagas(range(1, k + 1), k) + carro(x + LV / 2 + 20, y + 142, 0 if k > 5 else 180, .78)
FIM = (X0 + 5 * LV + 20, 1012)
def todas(car=True): return base() + numeros() + vagas(range(1, 11)) + (carro(2420, RUA, 90, .62) if car else "")
E["mapa_todas"] = todas()
E["mapa_volta"] = todas(False) + linha([(PORTA[0], 480), (980, 520), (960, 1010), (2600, 1012), (2610, 520), (1900, 500), (960, 560), (985, 1470), (2590, 1460), (2600, 1030), (2440, 1012)], "#1d5f8f", 9, 'stroke-dasharray="34 26"') + carro(2420, RUA, 90, .62)
arco = f'<ellipse cx="2420" cy="{RUA}" rx="125" ry="82" fill="none" stroke="{VERM}" stroke-width="15" transform="rotate(-4 2420 {RUA})"/>'
seta = lambda x, y, a: f'<path d="M-34-44L0 0L-44 26" transform="translate({x} {y}) rotate({a})" fill="none" stroke="{VERM}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>'
rua = [(2300, RUA + 4), (1700, RUA - 4), (984, RUA)]; sobe = rua + [(975, 520), (1500, 490), (PORTA[0], 480)]; entra = sobe + [(PORTA[0], 330)]
V = lambda p: linha(p, VERM, 17)
E["mapa_linha1"] = todas() + arco + V([(2300, RUA + 4), (2060, RUA)]) + seta(2050, RUA, 180)
E["mapa_linha2"] = todas() + arco + V(sobe) + seta(PORTA[0] - 6, 482, 0)
E["mapa_linha3"] = todas() + arco + V(entra) + seta(PORTA[0], 322, -90)
x, y = LOJA[0], LOJA[1]
caixa = linha([(x + 520, y + 205), (x + 840, y + 205), (x + 840, y + 265), (x + 520, y + 265), (x + 520, y + 205)], VERM, 11) + txt(x + 680, y + 190, "register 4", 66, VERM) + boneco(x + 330, y + 215, VERM, .92) + boneco(x + 225, y + 218, "#b07a00", .92)
E["mapa_caixa4"] = todas() + arco + V(sobe + [(PORTA[0], 420)]) + caixa
E["mapa_loja_perto"] = todas()
VB = {"mapa_loja_perto": "1120 30 1470 840", "mapa_caixa4": "1120 30 1470 840"}
def pagina(nome):
    return f'''<style>@font-face{{font-family:H;src:url("file://{AQ / 'hand.ttf'}")}}*{{margin:0}}body{{width:2688px;height:1536px;overflow:hidden;background:#3a2a1c}}text{{font-family:H}}</style>
<svg width="2688" height="1536" viewBox="{VB.get(nome, "0 0 2688 1536")}" xmlns="http://www.w3.org/2000/svg"><defs>
<filter id="papel" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .35" numOctaves="4" seed="4"/><feColorMatrix values="0 0 0 0 .32  0 0 0 0 .2  0 0 0 0 .1  .55 0 0 0 -.12"/></filter>
<filter id="fibra" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="8"/><feColorMatrix values="0 0 0 0 .25  0 0 0 0 .15  0 0 0 0 .08  0 .5 0 0 -.16"/></filter>
<filter id="sombra" x="-40%" y="-40%" width="190%" height="190%"><feDropShadow dx="12" dy="18" stdDeviation="11" flood-color="#2a1605" flood-opacity=".55"/></filter>
<filter id="tinta" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9"/></filter>
<radialGradient id="brilho" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".45" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></radialGradient>
<radialGradient id="aro"><stop offset=".7" stop-color="#000" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity=".35"/></radialGradient>
<linearGradient id="lat"><stop offset="0" stop-color="#000" stop-opacity=".25"/><stop offset=".3" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
<radialGradient id="luz" cx=".62" cy=".35" r=".85"><stop offset="0" stop-color="#fff3d6" stop-opacity=".30"/><stop offset=".6" stop-color="#fff3d6" stop-opacity="0"/><stop offset="1" stop-color="#1d0f04" stop-opacity=".5"/></radialGradient>
<radialGradient id="gordura"><stop offset="0" stop-color="#7a4a1c" stop-opacity=".34"/><stop offset=".8" stop-color="#7a4a1c" stop-opacity=".26"/><stop offset="1" stop-color="#7a4a1c" stop-opacity="0"/></radialGradient></defs>
<rect width="2688" height="1536" fill="#c89f70"/><rect width="2688" height="1536" filter="url(#papel)"/><rect width="2688" height="1536" filter="url(#fibra)"/>
<path d="M0 34H2688M0 1506H2688" stroke="#8d6238" stroke-width="9" opacity=".55"/><path d="M640 0V1536" stroke="#a57a4a" stroke-width="7" opacity=".5"/>
<ellipse cx="350" cy="420" rx="250" ry="215" fill="url(#gordura)"/><ellipse cx="560" cy="760" rx="95" ry="80" fill="url(#gordura)"/><ellipse cx="2500" cy="260" rx="120" ry="100" fill="url(#gordura)"/>
<g transform="translate(350 120) scale(.84)" filter="url(#tinta)">{E[nome]}</g><rect width="2688" height="1536" fill="url(#luz)"/></svg>'''
if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium"); g = b.new_page(viewport=dict(width=2688, height=1536))
        T = O / "_mapa.html"
        for nome in (sys.argv[2].split(",") if len(sys.argv) > 2 else E):
            T.write_text(pagina(nome)); g.goto(f"file://{T.resolve()}"); g.evaluate("document.fonts.load('60px H')"); g.wait_for_timeout(120); g.screenshot(path=str(O / f"{nome}.png")); print(nome)
        T.unlink(); b.close()
