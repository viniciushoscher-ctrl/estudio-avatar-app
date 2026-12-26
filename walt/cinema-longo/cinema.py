"""Vídeo longo em tela cheia. python cinema.py pasta ALTURA saida.mp4 [id0 id1]
Com QUADROS=1: em vez do vídeo, grava em 'saida' (pasta) um quadro de cada cena, no meio dela (conferência)."""
import json, sys, subprocess, os, math
import numpy as np, cv2
from pathlib import Path
D = Path(sys.argv[1]); H = int(sys.argv[2]); W = H * 16 // 9; SAI = sys.argv[3]; FPS = 25; K = H / 2160
L = json.loads((D / "plano.json").read_text()); a, b = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, len(L) - 1)
CL = "/mnt/project-files/canal-walt/walt-clipes-videos-4-a-8/"; QR = "/mnt/project-files/canal-walt/qr-card-4k.png"
cv2.setNumThreads(1); ez = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
rng = np.random.default_rng(1); GR = [cv2.resize(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (W, H)) for _ in range(5)]
GP = [cv2.merge([np.clip(g * 2.6, 0, 255).astype(np.uint8)] * 3) for g in GR]; GN = [cv2.merge([np.clip(-g * 2.6, 0, 255).astype(np.uint8)] * 3) for g in GR]; del GR
yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32); rr = (xx / (W / 4) - .5) ** 2 * 1.1 + (yy / (H / 4) - .5) ** 2 * 1.3
VG8 = cv2.merge([(cv2.resize(np.clip(1.04 - .5 * rr, .6, 1), (W, H)) * 255).astype(np.uint8)] * 3)
def fin(f, n, vin=True):
    if vin: f = cv2.multiply(f, VG8, scale=1 / 255)
    return cv2.subtract(cv2.add(f, GP[n % 5]), GN[n % 5])
_c = {}
def foto(nome):
    """imagem e profundidade; "nome!" é a mesma imagem com a luz azul apagada (cena com "pisca")"""
    if nome[-1] == "!" and nome not in _c:
        im, d = foto(nome[:-1]); v = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); m = cv2.inRange(v, (92, 110, 70), (130, 255, 255)) | cv2.dilate(cv2.inRange(v, (80, 0, 235), (135, 255, 255)), np.ones((3, 3), np.uint8))
        m = cv2.GaussianBlur(cv2.dilate(cv2.resize(m, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), np.ones((5, 5), np.uint8)), (0, 0), 5 * K + .5); m = cv2.merge([255 - cv2.convertScaleAbs(cv2.resize(m, im.shape[1::-1]), alpha=.86)] * 3)
        _c[nome] = (cv2.multiply(im, m, scale=1 / 255), d)
    if nome not in _c:
        if len(_c) > 3: _c.pop(next(iter(_c)))
        im = cv2.imread(str(D / f"img/{nome}.png")); im = np.full((768, 1344, 3), 90, np.uint8) if im is None else im
        M = int(H * 1.10); im = cv2.resize(im, (M * im.shape[1] // im.shape[0], M), interpolation=cv2.INTER_LANCZOS4 if M > im.shape[0] else cv2.INTER_AREA)
        s = cv2.GaussianBlur(im, (0, 0), 2.24 * K + .3); im = cv2.addWeighted(im, 1.45, s, -.45, 0)
        d = cv2.imread(str(D / f"prof/{nome}.png"), 0); d = np.full(im.shape[:2], 128, np.uint8) if d is None else d
        _c[nome] = (im, d.astype(np.float32) / 255)
    return _c[nome]
MV = {"in": (0, 0, 1.0, 0, 0, 1.085), "lento": (0, 0, 1.03, .004, 0, 1.085), "dir": (-.016, 0, 1.07, .016, -.003, 1.09), "esq": (.018, 0, 1.07, -.018, 0, 1.09)}
def camera(nome, mov, p, t, z0=1.0, par=.011):
    im, d = foto(nome); h, w = im.shape[:2]; m = MV[mov]; e = p * .75 + .25 * (p * p * (3 - 2 * p))
    x = m[0] + (m[3] - m[0]) * e; y = m[1] + (m[4] - m[1]) * e; z = (m[2] + (m[5] - m[2]) * e) * z0
    x += .0016 * np.sin(t * 1.7 + .4) + .0009 * np.sin(t * 3.9); y += .0014 * np.sin(t * 2.1 + 1) + .0008 * np.sin(t * 4.3)   # mão na câmera
    qh, qw = H // 12, W // 12; v, u = np.mgrid[0:qh, 0:qw].astype(np.float32); u = (u + .5) / qw - .5; v = (v + .5) / qh - .5
    dd = cv2.resize(d, (qw, qh), interpolation=cv2.INTER_AREA); dd = cv2.GaussianBlur(dd, (0, 0), 1.6) - .5
    zz = z * (1 + (e - .5) * par * 5 * dd); px = (m[3] - m[0]) * (e - .5) * 1.3 * dd   # perto cresce mais que o fundo
    U = ((u / zz + x * .6 + px + .5) * w).astype(np.float32); V = ((v / zz) * w * 9 / 16 + (y + .5) * h).astype(np.float32)
    return cv2.remap(im, cv2.resize(U, (W, H)), cv2.resize(V, (W, H)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
_p = {}
def png(nome):
    if nome not in _p:
        if len(_p) > 5: _p.pop(next(iter(_p)))
        im = cv2.imread(str(D / f"fr/{nome}.png"), cv2.IMREAD_UNCHANGED); im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA) if H != 2160 else im
        im[..., :3] = cv2.multiply(im[..., :3], cv2.merge([im[..., 3]] * 3), scale=1 / 255); pt = cv2.findNonZero(im[::4, ::4, 3])
        x, y, w, h = cv2.boundingRect(pt) if pt is not None else (0, 0, 1, 1); x, y, w, h = x * 4, y * 4, w * 4 + 4, h * 4 + 4
        _p[nome] = (x, y, im[y:min(H, y + h), x:min(W, x + w)].copy())
    return _p[nome]
def cola(f, nome, op=1.0, dy=0, z=1.0):
    x, y, s = png(nome)
    if abs(z - 1) > .001:
        h0, w0 = s.shape[:2]; s = cv2.resize(s, None, fx=z, fy=z, interpolation=cv2.INTER_LINEAR); x -= int((s.shape[1] - w0) / 2); y -= int((s.shape[0] - h0) / 2)
    y += int(dy); x0, y0 = max(0, -x), max(0, -y); s = s[y0:, x0:]; x, y = max(0, x), max(0, y); s = s[:H - y, :W - x]
    if s.size == 0 or op <= 0: return f
    if op < 1: s = cv2.convertScaleAbs(s, alpha=op)
    r = f[y:y + s.shape[0], x:x + s.shape[1]]
    f[y:y + s.shape[0], x:x + s.shape[1]] = cv2.add(cv2.multiply(r, cv2.merge([cv2.bitwise_not(s[..., 3])] * 3), scale=1 / 255), s[..., :3]); return f
FW, FH = 1222, 2584; _m = None; _t = {}
def tela(id, k):
    """foto da tela do iPhone já recortada no formato do aparelho (RGBA pré-multiplicado)"""
    global _m
    if _m is None: _m = cv2.imread(str(D / "fr/molde.png"), cv2.IMREAD_UNCHANGED)[..., 3]
    if (id, k) not in _t:
        _t.clear(); im = cv2.imread(str(D / f"fr/f{id}_{k}.jpg")); _t[(id, k)] = cv2.merge([*cv2.split(cv2.multiply(im, cv2.merge([_m] * 3), scale=1 / 255)), _m])
    return _t[(id, k)]
def fone(f, q, cam, t):
    x, y, s, ry, rz = cam; x += .0012 * np.sin(t * 1.5); y += .002 * np.sin(t * 1.9 + 1); ry += .5 * np.sin(t * 1.1)
    ay, az = np.radians(ry), np.radians(rz); f0 = 7000.; w, h = FW, FH
    pts = np.array([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]], np.float64)
    X = pts[:, 0] * np.cos(ay); Z = pts[:, 0] * np.sin(ay); Y = pts[:, 1]; k = f0 / (f0 + Z); X, Y = X * k, Y * k
    X, Y = X * np.cos(az) - Y * np.sin(az), X * np.sin(az) + Y * np.cos(az)
    P = np.stack([X * s * K + x * W, Y * s * K + y * H], 1).astype(np.float32); S = np.float32([[0, 0], [w, 0], [w, h], [0, h]]); sc = s * K; im = q
    if sc < .6: im = cv2.resize(q, None, fx=sc * 1.15, fy=sc * 1.15, interpolation=cv2.INTER_AREA); S = S * (sc * 1.15)
    M = cv2.getPerspectiveTransform(S, P); R = 8
    m8 = np.diag([1 / R, 1 / R, 1.]) @ np.array([[1, 0, 46 * K], [0, 1, 70 * K], [0, 0, 1.]]) @ M   # sombra em 1/8
    sh = cv2.GaussianBlur(cv2.warpPerspective(im[..., 3], m8, (W // R, H // R), flags=cv2.INTER_AREA), (0, 0), 64 * K / R + .5)
    f = cv2.multiply(f, cv2.merge([255 - cv2.convertScaleAbs(cv2.resize(sh, (W, H)), alpha=.72)] * 3), scale=1 / 255)
    x0, y0 = np.maximum(np.floor(P.min(0)).astype(int) - 2, 0); x1, y1 = np.ceil(P.max(0)).astype(int) + 2; x1, y1 = min(W, x1), min(H, y1)
    o = cv2.warpPerspective(im, np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1.]]) @ M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
    r = f[y0:y1, x0:x1]; f[y0:y1, x0:x1] = cv2.add(cv2.multiply(r, cv2.merge([255 - o[..., 3]] * 3), scale=1 / 255), o[..., :3]); return f
_b = {}
def fundo(nome, p, esc=.62, sig=9):
    k = (nome, sig, esc)
    if k not in _b:
        if len(_b) > 6: _b.clear()
        im, _ = foto(nome); s = cv2.resize(im, (W // 4, int(W // 4 * im.shape[0] / im.shape[1])), interpolation=cv2.INTER_AREA); _b[k] = cv2.convertScaleAbs(cv2.GaussianBlur(s, (0, 0), sig * K + .1), alpha=esc)
    im = _b[k]; h, w = im.shape[:2]; z = (4.35 + .22 * p) / 2; M = np.float32([[z, 0, W / 4 - w / 2 * z - 44 * K * (p - .5)], [0, z, H / 4 - h / 2 * z]])   # já é borrado: calcula em meia resolução
    return cv2.resize(cv2.warpAffine(im, M, (W // 2, H // 2), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), (W, H), interpolation=cv2.INTER_LINEAR)
ST = cv2.resize(np.clip((yy / (H / 4) - .42) / .58, 0, 1) * np.clip(1.25 - xx / (W / 4) * .8, 0, 1) * .66, (W, H))
def sombra_texto(f, op): return cv2.multiply(f, cv2.merge([(255 * (1 - ST * op)).astype(np.uint8)] * 3), scale=1 / 255)
NV = [cv2.resize(rng.integers(0, 256, (240, 427), np.uint8), (W + W // 8, H + H // 8), interpolation=cv2.INTER_NEAREST) for _ in range(3)]
def neve(i):
    """chuvisco de televisão sem sinal, quadro i"""
    r = np.random.default_rng(i); a, b = int(r.integers(0, W // 8)), int(r.integers(0, H // 8)); f = NV[int(r.integers(3))][b:b + H, a:a + W][:, ::-1 if r.integers(2) else 1]
    f = cv2.convertScaleAbs(cv2.GaussianBlur(f, (0, 0), 1.6 * K + .1), alpha=.62, beta=18); y = (i * 23) % 260 * H // 200 - H // 5   # faixa clara que desce
    if y + H // 9 > 0: f[max(0, y):y + H // 9] = cv2.convertScaleAbs(f[max(0, y):y + H // 9], alpha=1.25, beta=22)
    return cv2.merge([cv2.convertScaleAbs(f, alpha=1.06), f, cv2.convertScaleAbs(f, alpha=.95)])
QRI = None
def quadro(c, i, cap=None):
    global QRI
    N = max(1, round((c["fim"] - c["ini"]) * FPS)); p = i / max(1, N - 1); t = i / FPS; tp = c["tipo"]; id = c["id"]
    if tp == "neve" or c.get("canal") and i < 9: f = neve(id * 1000 + i)
    elif tp == "img": f = camera(c["bg"] + ("!" if c.get("pisca") and t % 1.2 > .6 else ""), *(("dir" if c["mov"] != "dir" else "esq", (p - .5) * 2, t + id, c["z0"] * 1.24) if c.get("corta") and i >= N // 2 else (c["mov"], p, t + id, c["z0"])))
    elif tp == "fone": f = fone(fundo(c["bg"], (c["ini"] + t) % 30 / 30), tela(id, c["m"][min(i, len(c["m"]) - 1)]), c["cam"][min(i, len(c["cam"]) - 1)], c["ini"] + t)
    elif tp == "pausa":
        f = camera(c["bg"], "lento", p, t + id, 1.05); f = cv2.convertScaleAbs(f, alpha=.72); d = max(.5, c["fim"] - c["ini"] - 1.0); u = min(1, max(0, (t - .8) / d)); R = int(230 * K); ce = (int(W * .86), int(H * .76))
        cv2.circle(f, ce, R, (60, 60, 60), int(44 * K), cv2.LINE_AA); cv2.ellipse(f, ce, (R, R), -90, 0, 360 * (1 - u), (31, 210, 255), int(44 * K), cv2.LINE_AA)
        for s in (-1, 1): cv2.rectangle(f, (int(ce[0] + s * 48 * K - 22 * K), int(ce[1] - 80 * K)), (int(ce[0] + s * 48 * K + 22 * K), int(ce[1] + 80 * K)), (255, 255, 255), -1)
    elif tp in ("numero", "carimbo", "placar", "duelo", "mapa", "lista", "guia"): f = fundo(c["bg"], (c["ini"] + t) % 30 / 30, .5 if tp in ("mapa", "lista") else .58, 5)
    elif tp == "qr" and t >= .9:
        if QRI is None: QRI = cv2.resize(cv2.imread(QR), (W, H), interpolation=cv2.INTER_AREA)
        z = 1 + .035 * min(1, (t - .9) / 7) + .05 * (1 - ez((t - .9) / .4)); return cv2.warpAffine(QRI, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR)
    else:
        f = cap(i); corte = N > 105 and i > N * .52; z = 1 if tp == "sub" else (1.0 if id % 2 else 1.1) * (1.17 if corte else 1) * (1 + .03 * p)   # fala longa: corta para mais perto
        if z > 1: h, w = f.shape[:2]; f = cv2.warpAffine(f, np.float32([[z, 0, -(w - w / z) / 2 * z], [0, z, -(h - h / z) * .22 * z]]), (W, H), flags=cv2.INTER_LINEAR)
    if tp == "sub": return f
    f = fin(f, i, tp not in ("walt", "qr"))
    for x in c["letras"]:
        if t < x["at"] or (x.get("ate") and t >= x["ate"]): continue
        q = 1.0 if x["at"] < 0 or x.get("seco") else (t - x["at"]) / .28; e = ez(q); pos = x["pos"]
        if pos == "be": f = sombra_texto(f, e)
        f = cola(f, x["png"], e, (1 - e) * 46 * K, 1 + (.03 * max(0, 1 - (t - x["at"]) / .16) if x.get("seco") and pos == "p" else 0) + (.5 * (1 - e) if x.get("bate") else 0))
    return f
def walt(c):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, c['src']):.3f}", "-i", str(D / f"ins/{c['arg'][0]}.mp4") if c["tipo"] == "sub" else CL + c["arg"][0] + "-4k.mp4", "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); st = {"f": np.zeros((H, W, 3), np.uint8)}
    def cap(_):
        x = p.stdout.read(W * H * 3)
        if len(x) == W * H * 3: st["f"] = np.frombuffer(x, np.uint8).reshape(H, W, 3)
        return st["f"].copy()
    return cap, p
if os.environ.get("QUADROS"):
    os.makedirs(SAI, exist_ok=True)
    for c in L[a:b + 1]:
        N = round((c["fim"] - c["ini"]) * FPS); i = min(N - 1, int(N * float(os.environ["QUADROS"]))); cap, pr = walt(c) if c["tipo"] in ("walt", "qr", "sub") else (None, None)
        if cap:
            for _ in range(min(i, 40)): cap(0)
        cv2.imwrite(f"{SAI}/{c['id']:04d}.jpg", quadro(c, i, cap), [1, 88])
        if pr: pr.kill()
else:
    e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", os.environ.get("PRE", "veryfast"),
        "-crf", os.environ.get("CRF", "20"), "-maxrate", os.environ.get("TETO", "9M"), "-bufsize", "27M", "-pix_fmt", "yuv420p", "-threads", "3", SAI] + ([] if not os.environ.get("LEVE") else   # cópia leve 1080p para aprovação, junto com o 4K
        ["-vf", "scale=1920:-2:flags=area,hqdn3d=2:1.5:4:4", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "1750k", "-bufsize", "6M", "-pix_fmt", "yuv420p", os.environ["LEVE"]]), stdin=subprocess.PIPE)
    for c in L[a:b + 1]:
        cap, pr = walt(c) if c["tipo"] in ("walt", "qr", "sub") else (None, None)
        for i in range(round((c["fim"] - c["ini"]) * FPS)): e.stdin.write(quadro(c, i, cap).tobytes())
        if pr: pr.kill()
    e.stdin.close(); sys.exit(e.wait())
