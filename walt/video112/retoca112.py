"""Retoques das imagens do 112: python retoca112.py pasta_img [nomes]. Guarda o original em img_orig e parte sempre dele.
st_*: clareia (a noite do Stan saía preta). Luz azul da caixinha atrás da TV do Stan (st_sala_luz), luzinhas no móvel (st_luzinhas), quatro estrelas e meia, letras tortas apagadas."""
import cv2, numpy as np, sys, shutil
from pathlib import Path
I = Path(sys.argv[1]); O = I.parent / "img_orig"; O.mkdir(exist_ok=True); so = sys.argv[2:]
def luz(im, x, y, r, cor, halo=6):
    h, w = im.shape[:2]; m = np.zeros((h, w), np.float32); cv2.circle(m, (x, y), r, 1, -1, cv2.LINE_AA)
    g = cv2.GaussianBlur(m, (0, 0), r * halo) * 28 + cv2.GaussianBlur(m, (0, 0), r * 1.2) * 1.5; f = im.astype(np.float32) + g[..., None] * np.array(cor, np.float32) + cv2.GaussianBlur(m, (0, 0), .8)[..., None] * 200
    return f.clip(0, 255).astype(np.uint8)
def apaga(im, x0, y0, x1, y1):
    m = np.zeros(im.shape[:2], np.uint8); m[y0:y1, x0:x1] = 255; return cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
def borra(im, x0, y0, x1, y1):
    o = im.copy(); o[y0:y1, x0:x1] = cv2.GaussianBlur(im, (0, 0), 16)[y0:y1, x0:x1]; m = np.zeros(im.shape[:2], np.float32); m[y0 + 12:y1 - 12, x0 + 12:x1 - 12] = 1; m = cv2.GaussianBlur(m, (0, 0), 5)[..., None]; return (im * (1 - m) + o * m).astype(np.uint8)
def estrelas(im):
    h, w = im.shape[:2]; f = np.zeros_like(im); f[:] = (62, 30, 20); yy, xx = np.mgrid[0:h, 0:w]; f = (f * (1.35 - .8 * np.hypot((xx - w / 2) / w, (yy - h / 2) / h))[..., None]).clip(0, 255).astype(np.uint8)
    for k in range(5):
        cx, cy, R = w * (.14 + .18 * k), h * .46, w * .082
        for j in range(10):
            p = lambda q: (cx + (R if q % 2 == 0 else R * .4) * np.sin(q * np.pi / 5), cy - (R if q % 2 == 0 else R * .4) * np.cos(q * np.pi / 5)); a, b = p(j), p(j + 1)
            c = (40, 176, 250) if j % 2 else (22, 128, 205)
            if k == 4 and j < 5: c = (74, 46, 38) if j % 2 else (66, 40, 32)
            cv2.fillConvexPoly(f, np.int32(np.array([(cx, cy), a, b]) * 16), c, cv2.LINE_AA, 4)
    return cv2.add(f, np.random.default_rng(1).integers(0, 7, f.shape, np.uint8))
M = {}
def r(nome): return lambda fn: M.setdefault(nome, fn)
r("st_sala_luz")(lambda im: luz(im, 806, 446, 4, (255, 130, 30)))
r("st_luzinhas")(lambda im: luz(luz(luz(luz(im, 800, 392, 3, (60, 230, 60)), 905, 398, 3, (60, 60, 255)), 990, 396, 3, (60, 230, 60)), 700, 395, 2, (60, 160, 255)))
r("estrelas")(estrelas)
r("caixa_cabo")(lambda im: apaga(im, 596, 256, 668, 282)); r("beisebol")(lambda im: apaga(im, 598, 114, 642, 150)); r("ladrao_longe")(lambda im: borra(im, 120, 30, 340, 390))
def note(im):   # a foto do joelho na tela do notebook
    j = cv2.imread(str(I / "joelho.png")); h, w = j.shape[:2]; P = np.float32([[333, 144], [822, 144], [828, 424], [334, 418]]); T = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), P)
    a = cv2.warpPerspective(np.full((h, w), 255, np.uint8), T, im.shape[1::-1], flags=cv2.INTER_AREA)[..., None] / 255; return (im * (1 - a) + cv2.warpPerspective(j, T, im.shape[1::-1], flags=cv2.INTER_AREA) * a).astype(np.uint8)
r("celular_note")(lambda im: apaga(note(im), 546, 434, 602, 449))
def biscoitos(im):   # sete, um por dia: copia dois para as pontas
    f = im.copy()
    for x0, x1 in ((427, 100), (753, 1078)):
        R = 84; y = 312; c = im[y - R:y + R, x0 - R:x0 + R].astype(np.float32); d = f[y - R:y + R, x1 - R:x1 + R].astype(np.float32); m = np.zeros((2 * R, 2 * R), np.float32); cv2.circle(m, (R, R), 77, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]
        f[y - R:y + R, x1 - R:x1 + R] = (c[:, ::-1] * m + d * (1 - m)).astype(np.uint8)
    return f
r("semana_biscoitos")(biscoitos)
def fio(im):   # fone sem fio
    m = np.zeros(im.shape[:2], np.uint8); cv2.polylines(m, [np.int32([[616, 300], [613, 345], [608, 400], [603, 450], [598, 520], [594, 600], [590, 656]])], False, 255, 17); cv2.line(m, (607, 435), (604, 505), 255, 30); return cv2.inpaint(im, m, 4, cv2.INPAINT_TELEA)
r("casal_fones")(fio)
for f in sorted(I.glob("*.png")):
    k = f.stem
    if so and k not in so or not (k in M or k.startswith("st_")): continue
    o = O / f.name
    if not o.exists(): shutil.copy2(f, o)
    im = cv2.imread(str(o))
    if k.startswith("st_"): im = cv2.LUT(im, np.array([255 * (.88 * (i / 255) ** .62 + .12 * (i / 255)) for i in range(256)]).clip(0, 255).astype(np.uint8))
    if k in M: im = M[k](im)
    cv2.imwrite(str(f), im); print(k)
