"""python mix.py NN pasta kit: voz + ambiente + efeitos reais (FSD50K, CC0) + músicas (Kevin MacLeod, CC BY 4.0, crédito na descrição).
Sons por imagem e músicas: blocos [sons] e [musicas] do cenas.txt. O resto é automático: toque na tela, placar, listas, números, partes."""
import sys, json, re, subprocess, numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import butter, sosfilt, fftconvolve
from plano import roteiro, tags, limpa
nn, D, KIT = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]); SR = 48000; W = Path(__file__).resolve().parent.parent
def lufs(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
C = json.loads((D / "plano.json").read_text()); L = roteiro(nn); v, _ = sf.read(D / "voz.wav", dtype="float32"); v = v * 10 ** ((-17.8 - lufs(D / "voz.wav")) / 20); N = int(round(C[-1]["fim"] * SR)); v = np.pad(v, (0, max(0, N - len(v))))[:N]
arq = (W / f"video{nn}/cenas.txt").read_text(encoding="utf-8")
def bloco(k): return [l.strip() for l in arq.split(f"[{k}]")[1].split("\n[")[0].splitlines() if l.strip() and not l.startswith("#")] if f"[{k}]" in arq else []
SONS = {a: b.split() for a, b in (l.split(" = ", 1) for l in bloco("sons"))}
def ler(p, ini=0, d=None):
    r = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", str(ini)] + (["-t", str(d)] if d else []) + ["-i", str(p), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout; return np.frombuffer(r, np.float32).reshape(-1, 2).copy()
db = lambda x: 10 ** (x / 20)
def filt(x, lo=None, hi=None):
    if lo: x = sosfilt(butter(2, lo, "high", fs=SR, output="sos"), x, axis=0)
    if hi: x = sosfilt(butter(2, hi, "low", fs=SR, output="sos"), x, axis=0)
    return x.astype(np.float32)
pico = lambda x, d: x * (db(d) / (np.abs(x).max() + 1e-9))
def env(x, a=.004, r=.05):
    n, m = min(len(x) // 2, int(a * SR)), min(len(x) // 2, int(r * SR)); x = x.copy(); x[:n] *= np.linspace(0, 1, n)[:, None]; x[-m:] *= np.linspace(1, 0, m)[:, None]; return x
rng = np.random.default_rng(3); ir = np.exp(-np.linspace(0, 7, int(1.1 * SR)))[:, None] * rng.normal(0, 1, (int(1.1 * SR), 2)); ir = filt(ir, 200, 5000); ir /= np.sqrt((ir ** 2).sum(0))
def rev(x, q=.25): y = np.pad(x, ((0, int(1.1 * SR)), (0, 0))); w = np.stack([fftconvolve(x[:, c], ir[:, c]) for c in (0, 1)], 1)[:len(y)]; y[:len(w)] += q * w; return y
fx = np.zeros((N, 2), np.float32); am = np.zeros((N, 2), np.float32); LOG = []; _f = {}
def F(k):
    if k not in _f: _f[k] = ler(KIT / f"sfx/{k}.wav")
    return _f[k]
def poe(x, t, d, nome):
    x = pico(x, d); a = int(t * SR)
    if a < 0: x = x[-a:]; a = 0
    x = x[:max(0, N - a)]; fx[a:a + len(x)] += x; LOG.append((round(t, 2), d, nome))
def amb(x, t0, t1, d, fi=.3, fo=.4):
    n = int((t1 - t0 + fo) * SR); r = np.sqrt((x ** 2).mean()) + 1e-9; h = min(SR // 2, len(x) // 4); x = env(x, h / SR, h / SR); y = np.zeros((n + len(x) + SR, 2), np.float32); p = 0
    while p < n: y[p:p + len(x)] += x; p += len(x) - h
    y = env(y[:n], fi, fo) * min(db(d) / r, db(d + 15) / (np.abs(y[:n]).max() + 1e-9)); a = int(t0 * SR); y = y[:max(0, N - a)]; am[a:a + len(y)] += y; LOG.append((round(t0, 2), d, "ambiente"))
def grave(t, d, f0=60, dur=1.3):
    n = int(dur * SR); x = np.linspace(0, dur, n); f = f0 * np.exp(-x * 1.6) + 30; w = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 4.2)
    y = np.stack([w, w], 1).astype(np.float32); h = pico(filt(F("332668"), None, 900), -7)[:n]; y[:len(h)] += h; poe(rev(env(y), .18), t, d, "impacto")
def riser(fim, dur, d):
    c = filt(F("153404")[:int(dur * SR)][::-1].copy(), 250, 9000); n = len(c); c *= np.linspace(0, 1, n)[:, None] ** 1.6; poe(env(c, .01, .005), fim - n / SR, d, "riser")
TP = F("428634"); e2 = np.abs(TP).max(1); TOQ = []
for _ in range(9): i = int(np.argmax(e2)); TOQ.append(env(filt(TP[max(0, i - 240):i + 3600], 250, 8000), .002, .04)); e2[max(0, i - 24000):i + 24000] = 0
z = 0
def toque(t, d, nome="toque"):
    global z
    poe(TOQ[z % 9], t, d - z % 3, nome); z += 1
WH = ["402238", "402204", "402203", "402209", "402262", "394103"]; wq = 0
def whoosh(t, d):
    global wq
    x = F(WH[wq % 6]); wq += 1; poe(filt(x, 140, 9000), t - np.argmax(np.abs(x).max(1)) / SR + .03, d, "whoosh")
def sino(t, d):
    n = int(1.6 * SR); x = np.arange(n) / SR; y = np.zeros(n)
    for f0, a, at in ((783.99, .8, 0), (1174.66, 1, .11)): m = int(at * SR); q = x[:n - m]; y[m:] += a * (np.sin(2 * np.pi * f0 * q) * np.exp(-q * 4.5) + .22 * np.sin(2 * np.pi * f0 * 3.93 * q) * np.exp(-q * 14))
    poe(rev(env(np.stack([y, y], 1).astype(np.float32), .003, .2), .22), t, d, "sino")
CHU = filt(rng.normal(0, .2, (int(12 * SR), 2)), 500, 7000)   # chuvisco de TV
def campainha_jogo(t, d):   # campainha de programa de auditório
    n = int(.7 * SR); x = np.arange(n) / SR; y = np.sign(np.sin(2 * np.pi * 146 * x)) * .5 + np.sign(np.sin(2 * np.pi * 110 * x)) * .4; poe(env(filt(np.stack([y, y], 1).astype(np.float32), 90, 2600), .004, .06), t, d, "campainha de programa")
ult, corta, sobe = {}, [], []; ganhou = -99
for i, c in enumerate(C):
    t, d, n, tp = c["ini"], c["fim"] - c["ini"], c["linha"], c["tipo"]; prim = c["gat"] == "." and not c["mais"]; txt = c["txt"][0][0] if c["txt"] else ""; l = L[n - 1]
    if c.get("canal"): poe(env(CHU[:int((d if tp == "neve" else .4) * SR)], .003, .05), t, -21 if tp == "neve" else -17, "chuvisco"); poe(F("interruptor")[:int(.3 * SR)], t - .06, -18, "troca de canal")
    if tp in ("img", "pausa") and c["bg"] in SONS:
        k, dd, *r = SONS[c["bg"]]
        if k == "programa": campainha_jogo(t + .1, float(dd)) if t - ult.get(c["bg"], -99) > 45 else None
        elif "amb" in r: amb(F(k)[:int(25 * SR)], t, c["fim"], float(dd))
        elif t - ult.get(c["bg"], -99) > 45: x = F(k)[:int(min(3.2, d + .6) * SR)]; poe(env(filt(x, 80), .005, .3), t + .1, float(dd), k)
        ult[c["bg"]] = t
    if tp == "fone":
        u = 0
        for k, q in enumerate(c["toque"]):
            if q and not u:
                toque(t + k / 25, -20)
                if prim and re.search(r"\[a: (on|off|check) ", l) and t - ganhou > 6: sino(t + k / 25 + .22, -23); ganhou = t
            u = q
        if prim and re.search(r"\[p: #", l): whoosh(t, -23)
    elif c.get("canal"): pass
    elif prim and ("<i>" in txt or re.search(r"\[p: #", l)) and tp == "img": whoosh(t, -22)
    elif i and tp == "img" and i % 5 == 0: whoosh(t, -28)
    if "<i>PART" in txt: riser(t - .05, 1.6, -23); grave(t + .02, -14)
    if tp == "numero":
        if t < 60: riser(t - .1, 2.1, -18); corta.append((t - .1, t + 1.0))
        grave(t + .04, -10 if t < 60 else -15, 58, 1.5)
    if tp in ("placar", "duelo", "lista", "mapa"):
        for x in c["letras"]:
            if x.get("seco") or tp == "mapa": toque(t + max(0, x["at"]), -22, "marca")
    if prim and "Take a picture" in l: poe(F("398412"), c["fim"] - .5, -21, "obturador")
    if tp == "pausa": sobe.append((c["fim"] - 3.2, c["fim"]))
    if tp == "qr": poe(F("398412") * .0 + F("398412"), t + 1.3, -26, "qr")
    if tp == "sub": poe(ler(D / f"ins/{c['arg'][0]}-clique.wav"), t, -12, "clique inscrição")
    if tp == "carimbo": poe(rev(filt(F("332668"), 60, 3500), .1), t + .12, -15, "carimbo")
# músicas em sequência, com passagem de 4 s
mus = np.zeros((N, 2), np.float32); p, k, M = 0, 0, [x.split() for x in bloco("musicas")]
while p < N and M:
    nome, g = M[k % len(M)]; x = filt(ler(KIT / f"mus/{nome}.mp3"), 45); r = np.sqrt((x ** 2).mean()); x = env(x * (db(-20) / r), .05 if p == 0 else 4, 5) * db(float(g) + 5); m = min(len(x), N - p); mus[p:p + m] += x[:m]; LOG.append((round(p / SR, 1), float(g), "música " + nome)); p += len(x) - 4 * SR; k += 1
g = np.ones(N)
def rampa(t0, t1, a, b): p, q = max(0, int(t0 * SR)), min(N, int(t1 * SR)); g[p:q] *= np.linspace(a, b, q - p)
for a, b in corta: rampa(a - .35, a, 1, 0); g[int(a * SR):int(b * SR)] = 0; rampa(b, b + .8, 0, 1)
for a, b in sobe: rampa(a, a + .5, 1, 1.5); g[int((a + .5) * SR):int((b - .5) * SR)] *= 1.5; rampa(b - .5, b, 1.5, 1)
rampa(N / SR - 2.5, N / SR, 1, 0)
q = np.cumsum(np.concatenate([[0], v.astype(np.float64) ** 2])); j = 4800; e = np.sqrt((q[np.minimum(N, np.arange(N) + j)] - q[np.maximum(0, np.arange(N) - j)]) / (2 * j)); duck = 1 - .45 * np.clip(e / db(-24), 0, 1)
q = np.cumsum(np.concatenate([[0], duck])); j = 3600; duck = (q[np.minimum(N, np.arange(N) + j)] - q[np.maximum(0, np.arange(N) - j)]) / (2 * j)
mus *= (g * duck)[:, None].astype(np.float32); nivel = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1)
mix = np.stack([v, v], 1) + fx + am + mus; print("voz", nivel(v), "música", nivel(mus), "ambiente", nivel(am), "efeitos", nivel(fx), "pico", round(float(np.abs(mix).max()), 2))
sf.write(D / "mix_cru.wav", mix, SR); (D / "sons.log").write_text("\n".join(f"{a}\t{b}\t{c}" for a, b, c in sorted(LOG, key=lambda x: x[0])))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(D / "mix_cru.wav"), "-af", "volume=0.5dB,aresample=192000,alimiter=limit=0.82:level=0:attack=3:release=60", "-ar", "48000", str(D / "mix.wav")], check=True)
print(subprocess.run(f"ffmpeg -i {D}/mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|LRA:|Peak:'", shell=True, capture_output=True, text=True).stdout)
