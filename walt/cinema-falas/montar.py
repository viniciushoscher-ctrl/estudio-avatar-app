"""montar.py NN ALTURA saida.mp4 [id0 id1]: cenas em tela cheia (shots.json + graf*.json) -> vídeo sem som.
FOTOS=pasta: em vez de vídeo, um jpg do meio (80% do tempo) de cada cena, para conferir. CRF, TETO (kb/s), PRE ajustam o x264."""
from comum import *
import subprocess, numpy as np, cv2
H = int(sys.argv[2]); LW = H * 16 // 9; SAI = sys.argv[3]; FPS = 25; K = H / 2160; os.chdir(T)
L = json.loads(Path("shots.json").read_text()); a, b = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, len(L) - 1)
GF = {}
for f in Path(".").glob("graf[0-9]*.json"): GF.update({int(k): v for k, v in json.loads(f.read_text()).items()})
cv2.setNumThreads(1); ez = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
rng = np.random.default_rng(1)
GR = [cv2.resize(rng.normal(0, 1, (H // 2, LW // 2)).astype(np.float32), (LW, H)) for _ in range(5)]; G3 = lambda x: np.clip(x, 0, 255).astype(np.uint8)[..., None].repeat(3, 2)
GP = [G3(g * 2.6) for g in GR]; GN = [G3(-g * 2.6) for g in GR]; del GR
yy, xx = np.mgrid[0:H // 4, 0:LW // 4].astype(np.float32); rr = ((xx / (LW / 4) - .5) ** 2 * 1.1 + (yy / (H / 4) - .5) ** 2 * 1.3)
VG8 = G3(cv2.resize(np.clip(1.04 - .62 * rr, .55, 1), (LW, H)) * 255)
def fin(f, n, vin=True):
    if vin: f = cv2.multiply(f, VG8, scale=1 / 255)
    return cv2.subtract(cv2.add(f, GP[n % 5]), GN[n % 5])
def guarda(d, k, faz, n):
    if k not in d:
        while len(d) >= n: d.pop(next(iter(d)))
        d[k] = faz()
    return d[k]
_f, _p, _g, _b = {}, {}, {}, {}
def foto(nome):
    def faz():
        im = cv2.imread(f"img/{nome}.png")
        if im is None: im = cv2.imread(str(AMOSTRA / f"imagens-v74/{nome}.png"))
        if im is None: im = np.full((768, 1344, 3), 90, np.uint8)
        M = int(H * 1.10); im = cv2.resize(im, (M * im.shape[1] // im.shape[0], M), interpolation=cv2.INTER_LANCZOS4 if M > im.shape[0] else cv2.INTER_AREA)
        s = cv2.GaussianBlur(im, (0, 0), 1.6 * K * 1.4 + .3); im = cv2.addWeighted(im, 1.45, s, -.45, 0)
        d = cv2.imread(f"prof/{nome}.png", 0); d = np.full(im.shape[:2], 128, np.uint8) if d is None else d; return im, d.astype(np.float32) / 255
    return guarda(_f, nome, faz, 3)
MV = {"in": (0, 0, 1.0, 0, 0, 1.085), "lento": (0, 0, 1.03, .004, 0, 1.085), "dir": (-.016, 0, 1.07, .016, -.003, 1.09), "esq": (.018, 0, 1.07, -.018, 0, 1.09)}
def camera(nome, mov, p, t, z0=1.0, par=.011):
    im, d = foto(nome); h, w = im.shape[:2]; m = MV[mov]; e = p * .75 + .25 * (p * p * (3 - 2 * p))
    x = m[0] + (m[3] - m[0]) * e; y = m[1] + (m[4] - m[1]) * e; z = (m[2] + (m[5] - m[2]) * e) * z0
    x += .0016 * np.sin(t * 1.7 + .4) + .0009 * np.sin(t * 3.9); y += .0014 * np.sin(t * 2.1 + 1) + .0008 * np.sin(t * 4.3)   # mão na câmera
    qh, qw = H // 12, LW // 12; v, u = np.mgrid[0:qh, 0:qw].astype(np.float32); u = (u + .5) / qw - .5; v = (v + .5) / qh - .5
    dd = cv2.resize(d, (qw, qh), interpolation=cv2.INTER_AREA); dd = cv2.GaussianBlur(dd, (0, 0), 1.6) - .5
    zz = z * (1 + (e - .5) * par * 5 * dd); px = (m[3] - m[0]) * (e - .5) * 1.3 * dd      # perto cresce mais que o fundo
    U = ((u / zz + x * .6 + px + .5) * w).astype(np.float32); Vv = ((v / zz) * w * 9 / 16 + (y + .5) * h).astype(np.float32)
    return cv2.remap(im, cv2.resize(U, (LW, H), interpolation=cv2.INTER_LINEAR), cv2.resize(Vv, (LW, H), interpolation=cv2.INTER_LINEAR), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
pre = lambda im: np.dstack([cv2.multiply(im[..., :3], im[..., 3:].repeat(3, 2), scale=1 / 255), im[..., 3]])
def camada(f):
    """letreiro/placar de tela cheia: recorte já pré-multiplicado e a posição dele"""
    def faz():
        im = cv2.imread(f, cv2.IMREAD_UNCHANGED); im = im if H == 2160 else cv2.resize(im, (LW, H), interpolation=cv2.INTER_AREA)
        x, y, w, h = cv2.boundingRect(im[..., 3]); w, h = max(w, 1), max(h, 1); return pre(im[y:y + h, x:x + w]).copy(), x, y
    return guarda(_g, f, faz, 8)
def cola(f, c, op=1.0, dy=0, z=1.0):
    s, x, y = c
    if s.size == 0: return f
    if z != 1.0: h0, w0 = s.shape[:2]; s = cv2.resize(s, None, fx=z, fy=z, interpolation=cv2.INTER_LINEAR); x -= int((s.shape[1] - w0) / 2); y -= int((s.shape[0] - h0) / 2)
    y += int(dy); x0, y0 = max(0, -x), max(0, -y); s = s[y0:, x0:]; x, y = max(0, x), max(0, y); s = s[:H - y, :LW - x]
    if s.size == 0: return f
    if op < 1: s = cv2.convertScaleAbs(s, alpha=op)
    r = f[y:y + s.shape[0], x:x + s.shape[1]]
    f[y:y + s.shape[0], x:x + s.shape[1]] = cv2.add(cv2.multiply(r, cv2.bitwise_not(cv2.cvtColor(s[..., 3], cv2.COLOR_GRAY2BGR)), scale=1 / 255), s[..., :3]); return f
# câmera do celular: centro x,y (fração da tela), escala (1 = 2660 px em 4K), giro em y e z (graus): início -> fim
CAM = {"L": ((.27, .59, .95, -13, -2), (.27, .57, 1.02, -6, -1)), "R": ((.73, .59, .95, 13, 2), (.73, .57, 1.02, 6, 1)),
       "alvo": ((.27, .5, 1.18, 11, 2), (.27, .5, 1.30, 5, 1)), "alvoR": ((.73, .5, 1.18, -11, -2), (.73, .5, 1.30, -5, -1)),
       "C": ((.5, .58, .98, -11, -1.5), (.5, .56, 1.08, -4, -.5)), "C2": ((.5, .56, 1.16, 10, 1.5), (.5, .58, 1.05, 4, .5)), "Q": ((.5, .87, 1.34, -9, -1.2), (.5, .85, 1.46, -3, -.4)), "papel": ((.29, .56, 1.0, -12, -4), (.29, .54, 1.09, -6, -2))}
def fone(f, q, cam, p, t, alvo=None):
    c0, c1 = CAM[cam]; e = ez(p * 1.15) * .7 + p * .3; x, y, s, ry, rz = [u + (v - u) * e for u, v in zip(c0, c1)]; h, w = q.shape[:2]
    if alvo is not None:
        ya = (alvo + 67 - h / 2) * s / 2160                   # onde o item marcado cai, contado do centro
        if cam.startswith("alvo"): y = min(max(.5 - ya, 1 - h * s / 4320 - .02), h * s / 4320 + .02)
        elif y + ya > .84: y = .84 - ya
        elif y + ya < .14: y = .14 - ya
    x += .0012 * np.sin(t * 1.5); y += .002 * np.sin(t * 1.9 + 1); ry += .5 * np.sin(t * 1.1); ay, az = np.radians(ry), np.radians(rz); f0 = 7000.
    pts = np.array([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]], np.float64); X = pts[:, 0] * np.cos(ay); Z = pts[:, 0] * np.sin(ay); Y = pts[:, 1]; k = f0 / (f0 + Z); X, Y = X * k, Y * k
    X, Y = X * np.cos(az) - Y * np.sin(az), X * np.sin(az) + Y * np.cos(az); D = np.stack([X * s * K + x * LW, Y * s * K + y * H], 1).astype(np.float32); S = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    im = q; sc = s * K
    if sc < .6: im = cv2.resize(q, None, fx=sc * 1.15, fy=sc * 1.15, interpolation=cv2.INTER_AREA); S = S * (sc * 1.15)
    M = cv2.getPerspectiveTransform(S, D); R = 8; m8 = np.diag([1 / R, 1 / R, 1.]) @ np.array([[1, 0, 46 * K], [0, 1, 70 * K], [0, 0, 1.]]) @ M      # sombra em 1/8
    sh = cv2.warpPerspective(im[..., 3], m8, (LW // R, H // R), flags=cv2.INTER_AREA); sh = cv2.GaussianBlur(sh, (0, 0), 64 * K / R + .5)
    f = cv2.multiply(f, 255 - cv2.convertScaleAbs(cv2.resize(sh, (LW, H)), alpha=.72)[..., None].repeat(3, 2), scale=1 / 255)
    x0, y0 = np.maximum(np.floor(D.min(0)).astype(int) - 2, 0); x1, y1 = np.ceil(D.max(0)).astype(int) + 2; x1, y1 = min(LW, x1), min(H, y1)
    o = cv2.warpPerspective(im, np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1.]]) @ M, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR)
    r = f[y0:y1, x0:x1]; f[y0:y1, x0:x1] = cv2.add(cv2.multiply(r, cv2.cvtColor(255 - o[..., 3], cv2.COLOR_GRAY2BGR), scale=1 / 255), o[..., :3]); return f
def fundo(nome, p, esc=.72, sig=8):
    def faz(): im, _ = foto(nome); s = cv2.resize(im, (LW // 4, int(LW // 4 * im.shape[0] / im.shape[1])), interpolation=cv2.INTER_AREA); return cv2.convertScaleAbs(cv2.GaussianBlur(s, (0, 0), sig * K + .1), alpha=esc)
    im = guarda(_b, (nome, sig, esc), faz, 4); h, w = im.shape[:2]; z = 4.35 + .22 * p; M = np.float32([[z, 0, LW / 2 - w / 2 * z - 22 * K * 4 * (p - .5)], [0, z, H / 2 - h / 2 * z]])
    return cv2.warpAffine(im, M, (LW, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
ST = cv2.resize(np.clip((yy / (H / 4) - .42) / .58, 0, 1) * np.clip(1.25 - xx / (LW / 4) * .8, 0, 1) * .62, (LW, H))
def sombra_texto(f, op): return cv2.multiply(f, G3(255 * (1 - ST * op)), scale=1 / 255)
def pagina(n):
    def faz():
        o = f"pag{n}"; pg = CENA["paginas"][n]
        if not Path(o + ".png").exists(): subprocess.run(["pdftoppm", "-r", "200", "-f", str(pg), "-l", str(pg), "-singlefile", "-png", str(PF.parent / "ebook-walt/the-phone-security-guide-2026.pdf"), o], check=True)
        im = cv2.imread(o + ".png"); im = cv2.resize(im, (1500, 1500 * im.shape[0] // im.shape[1]), interpolation=cv2.INTER_AREA); return np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    return guarda(_p, f"pag{n}", faz, 8)
QR = None
def qr(f, t):
    global QR
    if QR is None:
        c = cv2.imread(str(PF / "qr-card-4k.png")); x, y, w, h = CENA.get("qr_corte", [0, 0, 3840, 2160]); c = c[y:y + h, x:x + w]; c = cv2.resize(c, (int(1560 * K), int(1560 * K * h / w)), interpolation=cv2.INTER_AREA)
        QR = np.dstack([c, np.full(c.shape[:2], 255, np.uint8)])
    e = ez((t - .5) / .4); return cola(f, (QR, int(LW * .985 - QR.shape[1]), (H - QR.shape[0]) // 2), e, (1 - e) * 80 * K) if e > 0 else f
def quadro(s, i, cap=None):
    N = max(1, round((s["fim"] - s["ini"]) * FPS)); p = i / max(1, N - 1); t = i / FPS; g = GF.get(s["id"], {}); k = s["tipo"]
    if k == "img": f = camera(s["src"], s["mov"], p, t + s["id"], s.get("z0", 1.0))
    elif k == "fone":
        q = g["q"][min(i, len(g["q"]) - 1)]; al = s.get("_al", 0)
        if al == 0: v = [x[1] for x in g["alvo"] if x]; al = s["_al"] = float(np.median(v)) if v else None
        cam = s["cam"] if al or not s["cam"].startswith("alvo") else {"alvo": "L", "alvoR": "R"}[s["cam"]]
        if cam in ("C", "C2") and (s.get("chat") or s.get("saldo")): cam = "Q"       # conversa e saldo: celular bem perto, letra grande
        f = fone(fundo(s["bg"], p), guarda(_p, q, lambda: pre(cv2.imread("fr/" + q, cv2.IMREAD_UNCHANGED)), 8), cam, p, t + s["id"], al)
    elif k == "papel": f = fone(fundo(s["bg"], p), pagina(s["pag"]), "papel", p, t + s["id"])
    elif k in ("placar", "trilha"):
        f = fundo(s["bg"], p, .5, 6); n = sum(t >= x for x in s["passo"]); u = max([x for x in s["passo"] if t >= x], default=-9)
        f = cola(f, camada("fr/" + g["est"][min(n, len(g["est"]) - 1)]), ez(t / .25), (1 - ez(t / .3)) * 60 * K, 1 + (.02 * max(0, 1 - (t - u) / .2) if k == "placar" else 0) + .02 * p)
    else:
        f = cap()
        if k == "sub": return f                               # clipe pronto, já com letreiro
        if k == "walt":
            z = s["z"] * (1 + .035 * p); dx = .19 * ez((t - .3 + s.get("qrd", 0)) / .5) if s["qr"] else 0
            if z > 1 or dx: ch, cw = H / z, LW / z; f = cv2.warpAffine(f, np.float32([[z, 0, -(LW - cw) / 2 * z - dx * LW], [0, z, -(H - ch) * .22 * z]]), (LW, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if s.get("qr"): f = qr(f, t + s.get("qrd", 0))      # qrd: adianta (+) ou atrasa (-) a entrada do QR; 9 = já entrou na cena anterior
    f = fin(f, i, k != "walt")
    for x, arq in zip(s.get("txt", []), g.get("txt", [])):
        q = (t - x["at"]) / .28
        if q > 0:
            if x["pos"] == "be": f = sombra_texto(f, ez(q))
            f = cola(f, camada("fr/" + arq), ez(q), (1 - ez(q)) * 46 * K, 1 + .012 * p)
    if s["id"] == L[-1]["id"] and N - i < 32 and not ENC: f = cv2.convertScaleAbs(f, alpha=max(0, (N - i - 3) / 29))   # o vídeo termina escurecendo
    return f
def leitor(s):
    if s["tipo"] == "sub": arq = INS / f"sub-{s['clipe']}.mp4"; de = s.get("de", 0); vf = f"scale={LW}:{H}:flags=area"
    elif s["tipo"] == "walt": arq = CLIPES / f"{s['clipe']}-4k.mp4"; de = s["src"] + s["ini"] - s["base"]; vf = f"fps=25,scale={LW}:{H}:flags=area"
    else: arq = PF / f"producao/cenas-arquivo/{s['arq']}.mp4"; de = s["de"]; vf = f"fps=25,crop='min(iw,ih*16/9*sar)':'min(ih,iw/16*9)',scale={LW}:{H}:flags=lanczos,setsar=1,unsharp=7:7:.6"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{max(0, de):.3f}", "-i", str(arq), "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); u = [None]
    def cap():
        x = p.stdout.read(LW * H * 3)
        if len(x) == LW * H * 3: u[0] = np.frombuffer(x, np.uint8).reshape(H, LW, 3)
        return u[0].copy()
    return cap, p
FOTOS = os.environ.get("FOTOS")
if FOTOS:
    Path(FOTOS).mkdir(exist_ok=True)
    for s in L[a:b + 1]:
        N = round((s["fim"] - s["ini"]) * FPS); i = int(N * .8); cap, pr = None, None
        if s["tipo"] in ("walt", "filme", "sub"): cap, pr = leitor(dict(s, src=s.get("src", 0) + i / FPS, de=s.get("de", 0) + i / FPS))
        cv2.imwrite(f"{FOTOS}/{s['id']:04d}.jpg", quadro(s, i, cap), [1, 85]); pr and pr.kill()
else:
    e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{LW}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", os.environ.get("PRE", "veryfast"), "-crf", os.environ.get("CRF", "20"),
        "-maxrate", os.environ.get("TETO", "9000") + "k", "-bufsize", "18000k", "-pix_fmt", "yuv420p", "-g", "50", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-threads", "3", SAI], stdin=subprocess.PIPE)
    for s in L[a:b + 1]:
        cap, pr = leitor(s) if s["tipo"] in ("walt", "filme", "sub") else (None, None)
        for i in range(round((s["fim"] - s["ini"]) * FPS)): e.stdin.write(quadro(s, i, cap).tobytes())
        pr and pr.kill(); print(s["id"], flush=True)
    e.stdin.close(); sys.exit(e.wait())
