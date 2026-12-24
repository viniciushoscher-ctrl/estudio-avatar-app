"""Desenha as cenas em tela cheia, uma peça de vídeo por cena (a mesma cena não é refeita).
python cinema.py NN video [ALTURA] [parte/total]  |  python cinema.py NN fotos [ids]   -> D/fotos/<id>.jpg em 540p, 1 ou 2 quadros por cena"""
from comum import *
import hashlib, subprocess, numpy as np, cv2
MODO = sys.argv[2]; H = 540 if MODO == "fotos" else int(sys.argv[3]) if len(sys.argv) > 3 else 2160; W = H * 16 // 9; K = H / 2160
cv2.setNumThreads(1); S = json.loads((D / "shots.json").read_text())
ez = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
rng = np.random.default_rng(1); GR = [cv2.resize(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (W, H)) for _ in range(5)]
GP = [np.clip(g * 1.9, 0, 255).astype(np.uint8)[..., None].repeat(3, 2) for g in GR]; GN = [np.clip(-g * 1.9, 0, 255).astype(np.uint8)[..., None].repeat(3, 2) for g in GR]; del GR
yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32); rr = ((xx / (W / 4) - .5) ** 2 * 1.1 + (yy / (H / 4) - .5) ** 2 * 1.3)
VG8 = (cv2.resize(np.clip(1.04 - .5 * rr, .55, 1), (W, H)) * 255).astype(np.uint8)[..., None].repeat(3, 2)
def fin(f, n, vin=True):
    if vin: f = cv2.multiply(f, VG8, scale=1 / 255)
    return cv2.subtract(cv2.add(f, GP[n % 5]), GN[n % 5])
def cache(d, k, n, faz):
    if k not in d:
        while len(d) >= n: d.pop(next(iter(d)))
        d[k] = faz()
    return d[k]
_f, _b, _p, _j = {}, {}, {}, {}
def foto(nome):
    def faz():
        im = cv2.imread(str(D / f"img/{nome}.png")); im = np.full((768, 1344, 3), 90, np.uint8) if im is None else im; A = int(H * 1.10)
        im = cv2.resize(im, (A * im.shape[1] // im.shape[0], A), interpolation=cv2.INTER_LANCZOS4 if A > im.shape[0] else cv2.INTER_AREA); s = cv2.GaussianBlur(im, (0, 0), 2.2 * K + .3); im = cv2.addWeighted(im, 1.45, s, -.45, 0)
        d = cv2.imread(str(D / f"prof/{nome}.png"), 0); return im, (np.full(im.shape[:2], 128, np.uint8) if d is None else d).astype(np.float32) / 255
    return cache(_f, nome, 2, faz)
MV = {"in": (0, 0, 1.0, 0, 0, 1.085), "lento": (0, 0, 1.03, .004, 0, 1.085), "dir": (-.016, 0, 1.07, .016, -.003, 1.09), "esq": (.018, 0, 1.07, -.018, 0, 1.09)}
def camera(nome, mov, p, t, z0=1.0, par=.011):
    im, d = foto(nome); h, w = im.shape[:2]; m = MV[mov]; e = p * .75 + .25 * (p * p * (3 - 2 * p))
    x = m[0] + (m[3] - m[0]) * e; y = m[1] + (m[4] - m[1]) * e; z = (m[2] + (m[5] - m[2]) * e) * z0
    x += .0016 * np.sin(t * 1.7 + .4) + .0009 * np.sin(t * 3.9); y += .0014 * np.sin(t * 2.1 + 1) + .0008 * np.sin(t * 4.3)
    if z0 > 1.1: y -= .03 * (z0 - 1) / .22
    qh, qw = H // 12, W // 12; v, u = np.mgrid[0:qh, 0:qw].astype(np.float32); u = (u + .5) / qw - .5; v = (v + .5) / qh - .5
    dd = cv2.GaussianBlur(cv2.resize(d, (qw, qh), interpolation=cv2.INTER_AREA), (0, 0), 1.6) - .5
    zz = z * (1 + (e - .5) * par * 5 * dd); px = (m[3] - m[0]) * (e - .5) * 1.3 * dd
    U = ((u / zz + x * .6 + px + .5) * w).astype(np.float32); V_ = ((v / zz) * w * 9 / 16 + (y + .5) * h).astype(np.float32)
    return cv2.remap(im, cv2.resize(U, (W, H)), cv2.resize(V_, (W, H)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def png(f):
    def faz():
        im = cv2.imread(f, cv2.IMREAD_UNCHANGED); im = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA) if im.shape[2] == 3 else im; im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA) if im.shape[0] != H else im
        im[..., :3] = cv2.multiply(im[..., :3], im[..., 3:].repeat(3, 2), scale=1 / 255); a = im[::4, ::4, 3]
        x, y, w, h = cv2.boundingRect(cv2.findNonZero(a)) if a.any() else (0, 0, 1, 1); x, y = max(0, x * 4 - 4), max(0, y * 4 - 4); return im[y:min(H, y + h * 4 + 8), x:min(W, x + w * 4 + 8)].copy(), x, y
    return cache(_p, f, 6, faz)
def cola(f, c, op=1.0, dy=0, z=1.0):
    s, x, y = c
    if abs(z - 1) > 1e-4:
        h0, w0 = s.shape[:2]; cx, cy = x + w0 / 2, y + h0 / 2; w1, h1 = int(np.ceil(w0 * z)) + 2, int(np.ceil(h0 * z)) + 2; X, Y = cx - w0 * z / 2, cy - h0 * z / 2; x, y = int(np.floor(X)), int(np.floor(Y))
        s = cv2.warpAffine(s, np.float32([[z, 0, X - x], [0, z, Y - y]]), (w1, h1), flags=cv2.INTER_LINEAR)
    y += int(dy); x0, y0 = max(0, -x), max(0, -y); s = s[y0:, x0:]; x, y = max(0, x), max(0, y); s = s[:H - y, :W - x]
    if s.size == 0: return f
    if op < 1: s = cv2.convertScaleAbs(s, alpha=op)
    r = f[y:y + s.shape[0], x:x + s.shape[1]]
    f[y:y + s.shape[0], x:x + s.shape[1]] = cv2.add(cv2.multiply(r, cv2.bitwise_not(cv2.cvtColor(s[..., 3], cv2.COLOR_GRAY2BGR)), scale=1 / 255), s[..., :3]); return f
# câmera do celular: centro x, escala (1 = 2660 px de altura em 4K) e giro, do início ao fim da cena; na vertical ela segue o destaque da tela
CAM = {"lado": (.285, 1.10, 1.20, -11, -5, -1.5, -.6), "ladoT": (.29, 1.21, 1.29, 9, 4, 1.4, .5), "perto": (.5, 1.42, 1.55, 8, 3, 1.2, .4), "perto2": (.5, 1.50, 1.42, -7, -3, -1, -.3), "perto3": (.5, 1.36, 1.50, 6, -3, 1, -.4),
       "ladoE": (.655, 1.26, 1.36, 10, 5, 1.4, .6), "ladoD": (.355, 1.26, 1.34, -10, -5, -1.4, -.6)}
FH, FW, ESC = 2584, 1222, 1.5; MASC = np.zeros((int(FH * ESC), int(FW * ESC)), np.uint8); r_ = int(190 * ESC)
cv2.rectangle(MASC, (r_, 0), (MASC.shape[1] - r_, MASC.shape[0]), 255, -1); cv2.rectangle(MASC, (0, r_), (MASC.shape[1], MASC.shape[0] - r_), 255, -1)
for a in (r_, MASC.shape[1] - r_ - 1):
    for b in (r_, MASC.shape[0] - r_ - 1): cv2.circle(MASC, (a, b), r_, 255, -1, cv2.LINE_AA)
MASC = cv2.erode(MASC, np.ones((3, 3), np.uint8))
ANEL = cv2.subtract(MASC, cv2.erode(MASC, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))); ANEL = cv2.GaussianBlur(ANEL, (0, 0), 1.2).astype(np.float32)[..., None] / 255
def jpg(n, red):
    def faz():
        im = cv2.imread(str(D / f"fo/{n}.jpg")); im = np.clip(im + ANEL * np.float32([150, 146, 142]), 0, 255).astype(np.uint8); im = np.dstack([im, MASC])   # aro de metal em volta do aparelho
        return cv2.resize(im, None, fx=red, fy=red, interpolation=cv2.INTER_AREA) if red < 1 else im
    return cache(_j, (n, red), 4, faz)
def segue(y, n):
    """altura do ponto em foco, suave: espera o destaque, vai até ele e fica."""
    pr = next((v for v in y[:30] if v is not None), None); a = pr if pr is not None else .36; alvo, o, vel, sem = a, [], 0.0, 0
    for i in range(n):
        v = y[min(i, len(y) - 1)]
        if v is not None: alvo, sem = v, 0
        else:
            sem += 1
            if sem > 24: alvo = .36              # tela nova, sem destaque: volta para o alto da página
        vel += ((alvo - a) * 26 - vel * 10.2) / FPS; a += vel / FPS; o.append(a)
    return o
def fone(f, s, i, p, t):
    m = s.setdefault("_m", json.loads((D / f"fo/s{s['id']}.json").read_text())); n = len(m["q"]); ys = s.setdefault("_y", segue(m["y"], n + 5)); c = CAM[s["cam"]]; e = ez(p * 1.15) * .7 + p * .3
    sc = (c[1] + (c[2] - c[1]) * e) * 2660 / FH; ry = c[3] + (c[4] - c[3]) * e + .5 * np.sin(t * 1.1); rz = c[5] + (c[6] - c[5]) * e; alt = FH * sc / 2160
    foco = ys[min(i, len(ys) - 1)]; cy = .5 - (foco - .5) * alt * .85; lim = max(0, alt / 2 - .5 + .075); cy = float(np.clip(cy, .5 - lim, .5 + lim)) + .002 * np.sin(t * 1.9 + 1); cx = c[0] + .0012 * np.sin(t * 1.5)
    ent = 1 - ez(i / FPS / .38) if s.get("entra") else 0; cy += .12 * ent
    ay, az = np.radians(ry), np.radians(rz); f0 = 7000.; pts = np.array([[-FW / 2, -FH / 2], [FW / 2, -FH / 2], [FW / 2, FH / 2], [-FW / 2, FH / 2]], np.float64)
    X = pts[:, 0] * np.cos(ay); Z = pts[:, 0] * np.sin(ay); Y = pts[:, 1]; k = f0 / (f0 + Z); X, Y = X * k, Y * k; X, Y = X * np.cos(az) - Y * np.sin(az), X * np.sin(az) + Y * np.cos(az)
    Dp = np.stack([X * sc * K + cx * W, Y * sc * K + cy * H], 1).astype(np.float32); red = 1.0 if H > 1500 else round(min(1, sc * K / ESC * 1.2), 2); im = jpg(m["q"][min(i, n - 1)], red); h, w = im.shape[:2]
    T = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), Dp); R_ = 16; m8 = np.diag([1 / R_, 1 / R_, 1.]) @ np.array([[1, 0, 46 * K], [0, 1, 70 * K], [0, 0, 1.]]) @ T
    sm = cv2.resize(MASC, (w // 8, h // 8), interpolation=cv2.INTER_AREA); sh = cv2.warpPerspective(sm, m8 @ np.diag([w / (w // 8), h / (h // 8), 1.]), (W // R_, H // R_)); sh = cv2.resize(cv2.GaussianBlur(sh, (0, 0), 64 * K / R_ + .5), (W, H))
    f = cv2.multiply(f, cv2.cvtColor(255 - cv2.convertScaleAbs(sh, alpha=.72), cv2.COLOR_GRAY2BGR), scale=1 / 255)
    x0, y0 = np.maximum(np.floor(Dp.min(0)).astype(int) - 2, 0); x1, y1 = np.ceil(Dp.max(0)).astype(int) + 2; x1, y1 = min(W, x1), min(H, y1)
    o = cv2.warpPerspective(im, np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1.]]) @ T, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR); r = f[y0:y1, x0:x1]
    f[y0:y1, x0:x1] = cv2.add(cv2.multiply(r, cv2.cvtColor(255 - o[..., 3], cv2.COLOR_GRAY2BGR), scale=1 / 255), cv2.multiply(o[..., :3], cv2.cvtColor(o[..., 3], cv2.COLOR_GRAY2BGR), scale=1 / 255)); return f
def fundo(nome, p, esc=.72, sig=8):
    def faz():
        im = cv2.imread(str(D / f"img/{nome}.png")); im = np.full((768, 1344, 3), 90, np.uint8) if im is None else im
        s = cv2.resize(im, (W // 4, int(W // 4 * im.shape[0] / im.shape[1])), interpolation=cv2.INTER_AREA); g = min(2.8, max(1, 74 / max(1, s.mean()))); s = cv2.GaussianBlur(s, (0, 0), sig * K + .1); return cv2.convertScaleAbs(s, alpha=esc * g)   # foto noturna: clareia para não parecer tela vazia
    im = cache(_b, (nome, sig, esc), 3, faz); h, w = im.shape[:2]; z = 4.35 + .22 * p
    # fundo já desfocado: meia resolução e ampliação dão a mesma imagem na metade do tempo
    return cv2.resize(cv2.warpAffine(im, np.float32([[z / 2, 0, (W / 2 - w / 2 * z - 88 * K * (p - .5)) / 2], [0, z / 2, (H / 2 - h / 2 * z) / 2]]), (W // 2, H // 2), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), (W, H))
SB = cv2.resize((np.clip((yy / (H / 4) - .42) / .58, 0, 1) * np.clip(1.25 - xx / (W / 4) * .8, 0, 1) * .66), (W, H))
_s = {}
def sombra(f, op):
    m = lambda: cv2.cvtColor((255 * (1 - SB * op)).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    return cv2.multiply(f, cache(_s, 1, 1, m) if op >= 1 else m(), scale=1 / 255)
def quadro(s, i, cap=None):
    N = max(1, round((s["fim"] - s["ini"]) * FPS)); p = i / max(1, N - 1); t = i / FPS; tp = s["tipo"]
    if tp == "img": f = camera(s["src"], s["mov"], p, t + s["id"], s.get("z0", 1.0))
    elif tp == "fone": f = fone(fundo(s["bg"], p), s, i, p, t + s["id"])
    elif tp == "graf": f = fundo(s["bg"], p, .5, 6)
    elif tp == "qr":
        q = cache(_p, "qr", 6, lambda: cv2.resize(cv2.imread(str(PJ / "qr-card-4k.png")), (W, H), interpolation=cv2.INTER_AREA)); z = 1 + .03 * p; f = cv2.warpAffine(q, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR)
    elif tp == "inscr": return cap(i)
    else:
        f = cap(i); z = s["z"] * (1 + .035 * p); h, w = f.shape[:2]; ch, cw = h / z, w / z; f = cv2.warpAffine(f, np.float32([[z, 0, -(w - cw) / 2 * z], [0, z, -(h - ch) * .22 * z]]), (W, H), flags=cv2.INTER_LINEAR)
    if s.get("graf"):
        n = sum(t >= x for x in s["passos"]); u = max([x for x in s["passos"] if t >= x], default=-9); cheio = s["graf"]["k"] == "mosaico"; e = 1 if cheio or s.get("n0") else ez(t / .3)
        f = cola(f, png(str(D / f"gr/g{s['id']}_{n}.png")), e, (1 - e) * 60 * K, 1 + (0 if cheio else .012 * max(0, 1 - (t - u) / .2)))
    f = fin(f, i, tp not in ("walt", "qr", "inscr"))
    for k, x in enumerate(s.get("txt", [])):
        q = (t - x["at"]) / .28; so = s["txt"][k + 1]["at"] if k + 1 < len(s["txt"]) and s["txt"][k + 1]["pos"] == x["pos"] else 1e9
        if q > 0 and t < so:
            if x["pos"] == "be": f = sombra(f, ez(q))
            f = cola(f, png(str(D / f"gr/t{s['id']}_{k}.png")), ez(q), (1 - ez(q)) * 46 * K, 1 + .012 * p)
    return f
def walt(s, i0=0):
    ini, arq = (i0 / FPS, REC / f"inscr/{s['src']}.mp4") if s["tipo"] == "inscr" else (s["src"] + (s["ini"] - s["t0"]) + i0 / FPS, clipe(s["nome"])); pr = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, ini):.3f}", "-i", str(arq), "-vf", f"fps={FPS},scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-threads", "1", "-"], stdout=subprocess.PIPE); st = {}
    def cap(i):
        x = pr.stdout.read(W * H * 3)
        if len(x) == W * H * 3: st["f"] = np.frombuffer(x, np.uint8).reshape(H, W, 3)
        return st["f"].copy()
    return cap, pr
def assina(s):
    x = {k: v for k, v in s.items() if k not in ("id", "fim", "ini", "n", "t0") and k[0] != "_"}; x["dur"] = round(s["fim"] - s["ini"], 2); x["H"] = H; x["v"] = 1
    if s.get("graf", {}).get("k") == "mosaico": x["v"] = 2
    if s["tipo"] == "walt": x["src"] = round(s["src"] + s["ini"] - s["t0"], 3)
    if s["tipo"] == "fone": x["ini"] = s["ini"]
    for a in (s.get("src") if s["tipo"] == "img" else None, s.get("bg")):
        if a: x["m_" + a] = int((D / f"img/{a}.png").stat().st_mtime) if (D / f"img/{a}.png").exists() else 0
    return hashlib.md5(json.dumps(x, sort_keys=True).encode()).hexdigest()[:12]
if __name__ == "__main__":
    if MODO == "fotos":
        so = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 and "/" not in sys.argv[3] else None; a, b = map(int, sys.argv[3].split("/")) if len(sys.argv) > 3 and "/" in sys.argv[3] else (0, 1); (D / "fotos").mkdir(exist_ok=True)
        for s in S[a::b]:
            if so and s["id"] not in so: continue
            N = round((s["fim"] - s["ini"]) * FPS); i = min(N - 1, int(N * .8)); cap, pr = walt(s, i) if s["tipo"] in ("walt", "inscr") else (None, None); cv2.imwrite(str(D / f"fotos/{s['id']:03d}.jpg"), quadro(s, i, cap), [1, 86]); pr and pr.kill()
    else:
        a, b = map(int, sys.argv[4].split("/")) if len(sys.argv) > 4 else (0, 1); O = D / f"seg{H}"; O.mkdir(exist_ok=True); fila = [s for s in S if not (O / f"{assina(s)}.mp4").exists()]; tot = len(fila)
        for j, s in enumerate(fila):
            o = O / f"{assina(s)}.mp4"; tr = o.with_suffix(".trava")
            if o.exists(): continue                                   # outro processo já fez esta
            try: os.close(os.open(tr, os.O_CREAT | os.O_EXCL))         # cada processo pega a próxima cena livre
            except FileExistsError: continue
            N = round((s["fim"] - s["ini"]) * FPS); tmp = o.with_suffix(".parcial.mp4"); P = D / "seg720" / o.name; P.parent.mkdir(exist_ok=True)   # cópia 720p sai junto
            e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", os.environ.get("PRE", "veryfast"), "-crf", os.environ.get("CRF", "21"), "-pix_fmt", "yuv420p", "-g", "50", "-threads", "2", "-video_track_timescale", "12800", str(tmp), "-vf", "scale=1280:720:flags=area", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-pix_fmt", "yuv420p", "-g", "50", "-threads", "1", "-video_track_timescale", "12800", str(P)], stdin=subprocess.PIPE)
            cap, pr = walt(s) if s["tipo"] in ("walt", "inscr") else (None, None)
            for i in range(N): e.stdin.write(cv2.cvtColor(quadro(s, i, cap), cv2.COLOR_BGR2YUV_I420).data)
            e.stdin.close(); assert e.wait() == 0; pr and pr.kill(); tmp.rename(o); tr.unlink(); print(f"{j + 1}/{tot} cena {s['id']} {s['tipo']} {N}q", flush=True)
