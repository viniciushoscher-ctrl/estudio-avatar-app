"""python mix.py NN: voz + ambiente + efeitos reais (FSD50K, só CC0) + música (Kevin MacLeod, CC BY 4.0), tudo preso às cenas. -> D/mix.wav e D/creditos-musica.txt"""
from comum import *
import subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
from functools import lru_cache
S = json.loads((D / "shots.json").read_text()); X = json.loads((AQUI / f"v{V}/sons.json").read_text()); C = json.loads((AQUI / f"v{V}/musica.json").read_text()); IT = json.loads((D / "itens.json").read_text())["itens"]
v, _ = sf.read(D / "voz.wav", dtype="float32"); N = int(S[-1]["fim"] * SR); v = np.pad(v, (0, max(0, N - len(v))))[:N]
db = lambda x: 10 ** (x / 20)
@lru_cache(None)
def ler(p, ini=0, d=None):
    f = REC / ("mus" if p.endswith(".mp3") else "sfx") / (p if "." in p else p + ".wav")
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-ss", str(ini)] + (["-t", str(d)] if d else []) + ["-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2)
def filt(x, lo=None, hi=None):
    if lo: x = sosfilt(butter(2, lo, "high", fs=SR, output="sos"), x, axis=0)
    if hi: x = sosfilt(butter(2, hi, "low", fs=SR, output="sos"), x, axis=0)
    return x.astype(np.float32)
def env(x, a=.004, r=.05):
    n, m = min(len(x) // 2, int(a * SR)), min(len(x) // 2, int(r * SR)); x = x.copy(); x[:n] *= np.linspace(0, 1, n)[:, None]; x[len(x) - m:] *= np.linspace(1, 0, m)[:, None]; return x
rng = np.random.default_rng(3); ir = np.exp(-np.linspace(0, 7, int(1.1 * SR)))[:, None] * rng.normal(0, 1, (int(1.1 * SR), 2)); ir = filt(ir, 200, 5000); ir /= np.sqrt((ir ** 2).sum(0))
def rev(x, q=.25): y = np.pad(x, ((0, len(ir)), (0, 0))).copy(); y += q * np.stack([fftconvolve(x[:, c], ir[:, c]) for c in (0, 1)], 1)[:len(y)] if 0 else q * np.pad(np.stack([fftconvolve(x[:, c], ir[:, c]) for c in (0, 1)], 1), ((0, 1), (0, 0)))[:len(y)]; return y.astype(np.float32)
fx, am = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); LOG = []
def poe(x, t, d, nome="", bus=None):
    bus = fx if bus is None else bus; x = x * (db(d) / (np.abs(x).max() + 1e-9)); a = int(t * SR)
    if a < 0: x = x[-a:]; a = 0
    x = x[: max(0, N - a)]; bus[a:a + len(x)] += x; LOG.append((round(t, 2), d, nome))
def grave(t, d, f0=62, dur=1.1):
    n = int(dur * SR); x = np.linspace(0, dur, n); w = np.sin(2 * np.pi * np.cumsum(f0 * np.exp(-x * 1.6) + 30) / SR) * np.exp(-x * 4.2); y = np.stack([w, w], 1).astype(np.float32); h = filt(ler("332668"), None, 900); h = h * (db(-7) / np.abs(h).max()); y[:len(h)] += h[:n]; poe(rev(env(y), .18), t, d, "impacto")
def riser(fim, dur, d):
    c = filt(ler("153404", 0, dur)[::-1].copy(), 250, 9000); n = len(c); c *= np.linspace(0, 1, n)[:, None] ** 1.6; c[-240:] *= np.linspace(1, 0, 240)[:, None]; poe(c, fim - n / SR, d, "subida")
TP = ler("428634"); toques, e2 = [], np.abs(TP).max(1).copy()
for _ in range(9): i = int(np.argmax(e2)); toques.append(env(filt(TP[max(0, i - 240):i + 3600], 250, 8000), .002, .04)); e2[max(0, i - 24000):i + 24000] = 0
WH = ["402238", "402204", "402203", "402209", "402262", "394103"]; nw = nt = 0
def whoosh(t, d):
    global nw
    x = ler(WH[nw % 6]); nw += 1; j = np.argmax(np.abs(x).max(1)) / SR; poe(filt(x, 140, 9000), t - j + .03, d, "vento")
def toque(t, d):
    global nt
    poe(toques[nt % 9], t, d - nt % 3, "toque"); nt += 1
def sino(t, d, notas=((783.99, .8, 0), (1174.66, 1, .11))):
    n = int(1.6 * SR); x = np.arange(n) / SR; y = np.zeros(n)
    for f0, a, at in notas: m = int(at * SR); q = x[:n - m]; y[m:] += a * (np.sin(2 * np.pi * f0 * q) * np.exp(-q * 4.5) + .22 * np.sin(2 * np.pi * f0 * 3.93 * q) * np.exp(-q * 14))
    poe(rev(env(np.stack([y, y], 1).astype(np.float32), .003, .2), .22), t, d, "sino")
AMB = {"rua": ("425077", 90, 6000, -39), "bar": ("260123", 120, 6500, -40), "passaros": ("passaros", 400, 9000, -41), "passaros2": ("passaros2", 400, 9000, -41), "chuva": ("chuva", 150, 8000, -37), "chuvacarro": ("chuvacarro", 100, 7000, -36), "estacao": ("estacao", 120, 7000, -38), "grilos": ("grilos", 500, 9000, -43), "vento": ("vento", 90, 5000, -40)}
def ambiente(nome, t0, t1, fi=.35, fo=.5):
    p, lo, hi, d = AMB[nome]; x = filt(ler(p), lo, hi); n = int((t1 - t0 + fo) * SR); r = np.sqrt((x ** 2).mean()) + 1e-9; h = SR // 2; k = int(np.ceil(n / max(1, len(x) - h))) + 1; y = np.zeros((k * len(x), 2), np.float32); q = 0; x = env(x, .5, .5)
    for _ in range(k): y[q:q + len(x)] += x; q += len(x) - h
    y = env(y[:n], fi, fo) * (db(d) / r); a = int(t0 * SR); y = y[: max(0, N - a)]; am[a:a + len(y)] += y
# --- cenas: ambiente, efeito da imagem, troca de cena
corte_musica, ant = [], None
for i, s in enumerate(S):
    t, tp = s["ini"], s["tipo"]
    if tp == "img":
        a = X["ambiente"].get(s["src"]); novo = not (ant and ant.get("src") == s["src"])
        if a: ambiente(a, t, s["fim"])
        e = X["efeito"].get(s["src"])
        if e and novo: poe(env(filt(ler(e[0], e[1], e[2]), 120, 9000), .01, .25), t + e[4], e[3], e[0])
        elif novo and i % 3 == 0: whoosh(t, -25)
    if tp == "fone":
        for q in json.loads((D / f"fo/s{s['id']}.json").read_text())["toques"]: toque(t + q / FPS + .08, -21)
    if tp in ("fone", "graf") and s.get("graf"):
        k = s["graf"]["k"]
        for j, at in enumerate(s["passos"]):
            if k == "placar": sino(t + at, -20)
            elif k == "conta":
                if 0 < j < len(s["passos"]) - 1: toque(t + at, -27)
                elif j: sino(t + at, -24, ((880, 1, 0),))
            elif k == "mosaico": whoosh(t + at, -23)
            elif k == "grande": grave(t + at, -15)
            elif k == "seta": sino(t + at, -23)
            elif k == "lista": toque(t + at, -21)
            elif k == "caminho": toque(t + at, -26)
    ant = s
for i, a in enumerate(S[:-1]):                                 # fim da lista de recapitulação: foto da tela
    if a.get("graf", {}).get("k") == "lista" and S[i + 1].get("graf", {}).get("k") != "lista": poe(filt(ler("398412"), 200), a["fim"] - .5, -23, "foto da tela")
# --- viradas do modelo Foco, marcadas no roteiro com [sfx: ...]
for it in IT:
    if it["tipo"] == "inscr": poe(np.stack([sf.read(REC / f"inscr/{it['k']}-clique.wav", dtype="float32", always_2d=True)[0].mean(1)] * 2, 1), it["ini"], -13, "clique"); continue
    if it["tipo"] == "walt" and it["n"] not in LUGAR: continue
    m = re.search(r"\[sfx:\s*([\w-]+)", L[it["n"] - 1]); t = it["ini"]
    if not m: continue
    m = m.group(1)
    if m == "hit": grave(t - .05, -14)
    elif m == "whoosh": whoosh(t, -19)
    elif m == "riser": riser(t - .1, 1.9, -20); grave(t, -12, 56, 1.4); corte_musica.append(t)
    elif m == "swell": riser(t, 1.6, -23)
    elif m == "ding": sino(t - .1, -20)
    elif m == "tick": grave(t - .05, -20, 74, .8)
    elif m == "cash": poe(filt(ler("400115"), 300), t, -23, "moedas")
# --- música: uma por trecho, some nas viradas fortes e abaixa sob a voz
mus = np.zeros((N, 2), np.float32); cred = []
ini_linha = {}
for it in IT:
    if it["tipo"] != "inscr": ini_linha.setdefault(it["n"], it["ini"])
for j, (n, arq, tit, ganho) in enumerate(C):
    a = 0 if j == 0 else ini_linha[n]; b = ini_linha[C[j + 1][0]] if j + 1 < len(C) else N / SR; x = filt(ler(arq), 45); r = np.sqrt((x ** 2).mean()); x = x * (db(-33 + ganho) / r); n_ = int((b - a + 1.5) * SR); y = np.zeros((n_ + len(x), 2), np.float32); q = 0; h = int(2.5 * SR); x = env(x, .6 if j == 0 else 2.5, 2.5)
    while q < n_: y[q:q + len(x)] += x; q += len(x) - h
    y = env(y[:n_], .4 if j == 0 else 2.0, 1.5); i0 = int(a * SR); y = y[: N - i0]; mus[i0:i0 + len(y)] += y; cred.append(tit)
g = np.ones(N, np.float32)
for t in corte_musica:
    p, q, r_, u = (int(max(0, x) * SR) for x in (t - .4, t - .05, t + 1.0, t + 2.4)); g[p:q] *= np.linspace(1, 0, q - p); g[q:r_] = 0; g[r_:u] *= np.linspace(0, 1, u - r_)
g[-int(1.4 * SR):] *= np.linspace(1, 0, int(1.4 * SR)); q = np.sqrt(np.convolve(v ** 2, np.ones(9600) / 9600, "same") if N < 1 else np.maximum(0, fftconvolve(v ** 2, np.ones(9600) / 9600, "same")))
duck = 1 - .45 * np.clip(q / db(-24), 0, 1); duck = fftconvolve(duck, np.ones(9600) / 9600, "same"); mus *= (g * duck)[:, None].astype(np.float32)
mix = np.stack([v, v], 1) + fx + am + mus; niv = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1); print("voz", niv(v), "| música", niv(mus), "| ambiente", niv(am), "| efeitos", niv(fx), "| pico", round(float(np.abs(mix).max()), 2), "|", len(LOG), "efeitos")
sf.write(D / "mix_cru.wav", mix, SR, subtype="FLOAT")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(D / "mix_cru.wav"), "-af", "volume=4.2dB,alimiter=limit=0.84:level=0:attack=5:release=80", "-ar", str(SR), str(D / "mix.wav")], check=True)
print(subprocess.run(f"ffmpeg -i {D}/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:|LRA:|Peak:' | tail -3", shell=True, capture_output=True, text=True).stdout)
(D / "creditos-musica.txt").write_text("\n".join(f'"{t}" Kevin MacLeod (incompetech.com)\nLicensed under Creative Commons: By Attribution 4.0\nhttp://creativecommons.org/licenses/by/4.0/' for t in dict.fromkeys(cred)) + "\n"); (D / "sons.log").write_text("\n".join(map(str, sorted(LOG))))
