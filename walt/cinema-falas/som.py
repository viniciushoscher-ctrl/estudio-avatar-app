"""som.py NN: voz + efeitos reais (FSD50K, CC0) + música (Kevin MacLeod, CC BY 4.0) -> mix.wav
Os efeitos saem das próprias cenas: toque a cada toque na tela do iPhone, sino a cada item do placar, impacto e varrida no começo de cada parte."""
from comum import *
import subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; L = json.loads((T / "shots.json").read_text()); S = json.loads((T / "tempos.json").read_text()); EV = json.loads((W / f"motor-iphone/eventos-v{V}.json").read_text())["eventos"]
v, _ = sf.read(T / "voz.wav", dtype="float32"); N = int(L[-1]["fim"] * SR); v = np.pad(v, (0, max(0, N - len(v))))[:N]; rng = np.random.default_rng(3)
def ler(p, ini=0, d=None):
    c = ["ffmpeg", "-v", "quiet", "-ss", str(ini)] + (["-t", str(d)] if d else []) + ["-i", str(p), "-ac", "2", "-ar", "48000", "-f", "f32le", "-"]; return np.frombuffer(subprocess.run(c, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
db = lambda x: 10 ** (x / 20)
def filt(x, lo=None, hi=None):
    if lo: x = sosfilt(butter(2, lo, "high", fs=SR, output="sos"), x, axis=0)
    if hi: x = sosfilt(butter(2, hi, "low", fs=SR, output="sos"), x, axis=0)
    return x.astype(np.float32)
pico = lambda x, d: x * (db(d) / (np.abs(x).max() + 1e-9))
def env(x, a=.004, r=.05): n, m = int(a * SR), int(r * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n)[:, None]; x[-m:] *= np.linspace(1, 0, m)[:, None]; return x
ir = np.exp(-np.linspace(0, 7, int(1.1 * SR)))[:, None] * rng.normal(0, 1, (int(1.1 * SR), 2)); ir = filt(ir, 200, 5000); ir /= np.sqrt((ir ** 2).sum(0))
def rev(x, q=.25):
    y = np.pad(x, ((0, int(1.1 * SR)), (0, 0))); w = np.stack([fftconvolve(x[:, c], ir[:, c]) for c in (0, 1)], 1)[:len(y)]; y[:len(w)] += q * w; return y.astype(np.float32)
fx = np.zeros((N, 2), np.float32)
def poe(x, t, d):
    x = pico(x, d); a = int(t * SR)
    if a < 0: x = x[-a:]; a = 0
    x = x[:max(0, N - a)]; fx[a:a + len(x)] += x
F = lambda i, ini=0, d=None: ler(AMOSTRA / f"sfx/{i}.wav", ini, d)
GRV = pico(filt(F(332668), None, 900), -7)
def grave(t, d, f0=62, dur=1.1):
    n = int(dur * SR); x = np.linspace(0, dur, n); w = np.sin(2 * np.pi * np.cumsum(f0 * np.exp(-x * 1.6) + 30) / SR) * np.exp(-x * 4.2); y = np.stack([w, w], 1).astype(np.float32); y[:len(GRV)] += GRV[:n]; poe(rev(env(y), .18), t, d)
def riser(fim, dur, d):
    c = filt(F(153404, 0, dur)[::-1].copy(), 250, 9000); n = len(c); c *= np.linspace(0, 1, n)[:, None] ** 1.6; c[-240:] *= np.linspace(1, 0, 240)[:, None]; poe(c, fim - n / SR, d)
TP = F(428634); tq = []; e2 = np.abs(TP).max(1)
for _ in range(9): i = int(np.argmax(e2)); tq.append(env(filt(TP[max(0, i - 240):i + 3600], 250, 8000), .002, .04)); e2[max(0, i - 24000):i + 24000] = 0
WH = [filt(F(q), 140, 9000) for q in ("402238", "402204", "402203", "402209", "402262", "394103")]
def whoosh(t, q, d): x = WH[q % 6]; poe(x, t - np.argmax(np.abs(x).max(1)) / SR + .03, d)
def sino(t, d, k=0):
    n = int(1.6 * SR); x = np.arange(n) / SR; y = np.zeros(n); b = 2 ** (k * 2 / 12)
    for f0, a, at in ((783.99 * b, .8, 0), (1174.66 * b, 1, .11)): m = int(at * SR); q = x[:n - m]; y[m:] += a * (np.sin(2 * np.pi * f0 * q) * np.exp(-q * 4.5) + .22 * np.sin(2 * np.pi * f0 * 3.93 * q) * np.exp(-q * 14))
    poe(rev(env(np.stack([y, y], 1).astype(np.float32), .003, .2), .22), t, d)
g = np.ones(N, np.float32); ABERT = next(s["ini"] for s in L if s["n"] >= CENA.get("fim_abertura", 8)); PARTES = [next(s["ini"] for s in L if s["n"] >= int(k) and s["tipo"] != "walt") for k in CENA["partes"] if int(k) > 1]
def vol(t0, t1, a, b): p, q = max(0, int(t0 * SR)), min(N, int(t1 * SR)); g[p:q] *= np.linspace(a, b, q - p) if q > p else 1
def cala(t0, t1, volta=.8): vol(t0 - .35, t0, 1, 0); vol(t0, t1, 0, 0); vol(t1, t1 + volta, 0, 1)
z = 0; ult = -9
for i, s in enumerate(L):
    t = s["ini"]
    if s["tipo"] == "sub": x = ler(INS / f"som/sub-{s['clipe']}-clique.wav"); a = int(t * SR); fx[a:a + len(x)] += x
    if s["tipo"] == "fone":
        for e in EV:
            if e["op"] == "tap" and t <= e["t"] + .1 < s["fim"]: poe(tq[z % 9], e["t"] + .1, -21 - z % 3); z += 1
            if e["op"] == "tog" and e["v"] and t <= e["t"] < s["fim"]: sino(e["t"] + .3, -25)
    elif s["tipo"] == "placar":
        for x in s["passo"]: sino(t + x, -17, min(s["n0"], 6)); poe(tq[2], t + x, -20)
        if not s["passo"]: whoosh(t, 0, -23)
    elif s["tipo"] == "trilha":
        for j, x in enumerate(s["passo"]): poe(tq[(j * 2) % 9], t + x, -21)
    elif s["tipo"] in ("img", "filme") and s.get("txt") and t - ult > (4 if t < ABERT else 14): whoosh(t, i, -21 if t < ABERT else -26); ult = t
    if any("<i>" in x["html"] for x in s.get("txt", [])): grave(t + .15, -16, 52)
for n, tipo in CENA.get("golpes", {}).items():       # linhas em que a música some e entra o impacto
    t = next(s["ini"] for s in S if s["n"] == int(n) and s["tipo"] == "fala"); riser(t - .1, 1.8, -20); grave(t + .02, -10, 58, 1.5); cala(t - .1, t + (.6 if tipo == "curto" else 1.4))
for t in PARTES: riser(t - .05, 1.4, -23); cala(t - .3, t + .1, 1.2)
# música por parte; baixa durante os passos no celular, sobe na abertura e nas viradas de parte
M = np.zeros((N, 2), np.float32); LIM = [0] + PARTES + [N / SR]
if ENC: LIM = [0, ENC["de"] + N / SR + 1]; M = np.zeros((int(LIM[1] * SR) + 1, 2), np.float32)      # música do vídeo original, para as duas emendas ficarem no mesmo compasso
for (a, b), f in zip(zip(LIM, LIM[1:]), CENA["musicas"]):
    n = int((b - a) * SR); y = np.zeros((n, 2), np.float32); q = i = 0; h = 3 * SR
    while q < n:                                      # faixas em fila, com 3 s de passagem
        p = f[i % len(f)]; i += 1; p = T / "mus" / p if (T / "mus" / p).exists() else AMOSTRA / "mus" / p; x = filt(ler(p), 45); x *= db(-18) / np.sqrt((x[np.abs(x).max(1) > .01] ** 2).mean())
        x[:SR // 2] *= np.linspace(0, 1, SR // 2)[:, None]; x[-h:] *= np.linspace(1, 0, h)[:, None]; m = min(len(x), n - q); y[q:q + m] += x[:m]; q += len(x) - h
    i0 = int(a * SR); y = y[:min(n, len(M) - i0)]; y[-SR:] *= np.linspace(1, 0, SR)[:, None]; M[i0:i0 + len(y)] += y
if ENC:
    a, x = int(ENC["de"] * SR), int(ENC["ate"] * SR) - N; k = int(ENC["troca"] * SR); h = 3 * SR; assert k + x >= 0, "troca cedo demais"
    p = np.clip((np.arange(N) - k) / h, 0, 1)[:, None]; i = np.arange(N); M = (M[a + i] * np.cos(p * np.pi / 2) + M[np.maximum(0, x + i)] * np.sin(p * np.pi / 2)).astype(np.float32)
base = np.full(N, db(-9.5), np.float32); base[:int(ABERT * SR)] = db(-4.5)
for t in PARTES: base[int(t * SR):int((t + 25) * SR)] = db(-6.5)
if ENC and "base" in ENC: base[:] = ENC["base"]
base = np.convolve(np.pad(base[::480], 100, "edge"), np.ones(200) / 200, "same")[100:-100]; base = np.interp(np.arange(N), np.arange(len(base)) * 480, base); base[:SR] = base[:SR] if ENC and "base" in ENC else db(-4.5)
e = np.sqrt(np.convolve(v[::16] ** 2, np.ones(600) / 600, "same")); duck = 1 - .42 * np.clip(e / db(-24), 0, 1); duck = np.convolve(duck, np.ones(450) / 450, "same"); duck = np.interp(np.arange(N), np.arange(len(duck)) * 16, duck)
ENC or vol(N / SR - 2, N / SR, 1, 0); mus = M * (g * duck * base)[:, None].astype(np.float32)
mix = np.stack([v, v], 1) + fx + mus; niv = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1); print("voz", niv(v), "mus", niv(mus), "fx", niv(fx), "pico", round(float(np.abs(mix).max()), 2))
sf.write(T / "mix_cru.wav", mix, SR); sf.write(T / "fundo.wav", fx + mus, SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(T / "mix_cru.wav"), "-af", "alimiter=limit=0.84:level=0:attack=3:release=60,volume=0.2dB,alimiter=limit=0.84:level=0", "-ar", "48000", str(T / "mix.wav")], check=True)
if ENC:                                              # nas pontas (sem fala) o som passa aos poucos para o do original: nenhuma das emendas estala
    ORI = T.parent / f"am{ENC['video']}/mix.wav"; x, _ = sf.read(T / "mix.wav", dtype="float32")
    if ENC["de"]: n = int(.1 * SR); o, _ = sf.read(ORI, start=int(ENC["de"] * SR), frames=n, dtype="float32"); r = np.linspace(1, 0, n)[:, None]; x[:n] = x[:n] * (1 - r) + o * r
    n = int(.2 * SR); o, _ = sf.read(ORI, start=int(ENC["ate"] * SR) - n, frames=n, dtype="float32"); r = np.linspace(0, 1, n)[:, None]; x[-n:] = x[-n:] * (1 - r) + o * r
    sf.write(T / "mix.wav", x.astype(np.float32), SR)
