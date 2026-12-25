"""trilha.py NN: junta falas e clipes do Walt na ordem, encurta silêncios > 0,34 s (nunca dentro dos clipes) -> voz.wav, tempos.json, pecas.json"""
from comum import *
import numpy as np, soundfile as sf
SR = 48000; P = json.loads((T / "palavras.json").read_text())
def rms(x, h=480): n = len(x) // h; return np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1) + 1e-12)
def quieto(x, t, jan=.22):
    a, b = max(0, int((t - jan) * 100)), int((t + jan) * 100); r = np.convolve(rms(x)[a:b], np.ones(3) / 3, "same"); return (a + int(np.argmin(r))) / 100
def trecho(k, i=0, j=None, maxs=.34):
    x, _ = sf.read(T / f"voz/{k}.wav", dtype="float32"); w = P[k]; j = len(w) - 1 if j is None else j
    r = rms(x); lim = max(r.max() * .02, 10 ** (-52 / 20)); fala = np.where(r > lim)[0]
    t0 = max(0, fala[0] / 100 - .05) if i == 0 else quieto(x, w[i][1])
    t1 = min(len(x) / SR, fala[-1] / 100 + .12) if j == len(w) - 1 else quieto(x, (w[j][2] + w[j + 1][1]) / 2)
    a, b = int(t0 * 100), min(int(t1 * 100), len(r)); keep = np.ones(b - a, bool); q = r[a:b] <= lim; s = None
    for n in range(b - a + 1):
        on = n < b - a and q[n]
        if on and s is None: s = n
        if not on and s is not None:
            if (n - s) / 100 > maxs: m = int(maxs * 50); keep[s + m:n - m] = False
            s = None
    out, mp, cur, n = [], [], 0, 0
    while n < b - a:
        if not keep[n]: mp.append(cur / SR); n += 1; continue
        m = n
        while m < b - a and keep[m]: m += 1
        seg = x[(a + n) * 480:(a + m) * 480].copy(); f = 240
        if len(seg) > 2 * f: seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        mp += [cur / SR + (z - n) / 100 for z in range(n, m)]; out.append(seg); cur += len(seg); n = m
    y = np.concatenate(out)
    return y, [(p[0], mp[min(len(mp) - 1, max(0, int(p[1] * 100) - a))]) for p in w[i:j + 1]], t0
def acha(k, w, padrao):
    if not w: return padrao
    w, _, q = w.partition("#"); return [i for i, x in enumerate(P[k]) if norm(x[0]) == norm(w)][int(q or 0)]      # "I'm#1" = a segunda vez
GAP, t, S, B = float(os.environ.get("GAP", .42)), (ENC or {}).get("inicio", 0.0), [], []
for s in sequencia():
    if s[0] == "sub":                                          # voz já no volume e no ritmo; começa num quadro
        y, r = sf.read(INS / f"som/sub-{s[1]}-voz.wav", dtype="float32"); assert r == SR; y = y.mean(1) if y.ndim > 1 else y; p = json.loads((INS / "codigo/palavras.json").read_text())[f"{s[1]:03d}"]["p"]
        t = round((t + GAP) * 25) / 25; B.append((t, y)); S.append(dict(tipo="sub", n=s[2], clipe=s[1], ini=round(t, 3), fim=round(t + len(y) / SR, 3), pal=[(w, round(t + x, 3)) for w, x, _ in p])); t += len(y) / SR; continue
    if s[0] == "fala":
        n = s[1]; k = f"n{n:03d}"; g = GAP + min(PAUSA[n - 1], 1.6) if S else 0; i = acha(k, s[2], 0); j = None; mx = .34; o = dict(tipo="fala", n=n)
    else:
        k, c, a, b = clipe(s[1]); n = s[2]; g = GAP if S else 0; i = acha(k, a, 0); j = acha(k, b, None); mx = 99; o = dict(tipo="walt", n=n, clipe=c, qr=c in CENA.get("qr_em", []))
    y, tw, t0 = trecho(k, i, j, mx); t += g
    if o["tipo"] == "walt" and S: t = round(t * 25) / 25      # boca presa ao quadro
    B.append((t, y)); S.append(dict(o, chave=k, ini=round(t, 3), fim=round(t + len(y) / SR, 3), src=round(t0, 3), pal=[(w, round(t + x, 3)) for w, x in tw])); t += len(y) / SR
v = np.zeros(int((t + 2.5) * SR), np.float32)
for a, y in B: v[int(a * SR):int(a * SR) + len(y)] += y
sf.write(T / "voz.wav", v, SR); (T / "tempos.json").write_text(json.dumps(S))
F = {s["n"]: (s["ini"], s["fim"]) for s in S if s["tipo"] == "fala"}; W1 = {}
for s in S:
    if s["tipo"] == "walt": W1.setdefault(s["n"], []).append((s["ini"], s["fim"]))
frases = [dict(n=n, ini=(F.get(n) or W1[n][0])[0], fim=(F.get(n) or W1[n][-1])[1]) for n in range(1, len(LINHAS) + 1)]
(T / "pecas.json").write_text(json.dumps(dict(frases=frases, duracao=round(t, 3)))); print(f"{t / 60:.2f} min, {len(S)} trechos")
