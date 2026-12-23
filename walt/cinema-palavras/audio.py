"""python audio.py NN: junta as falas e os clipes do Walt, encurta silêncios longos, põe tudo na grade de quadros.
Saídas em D: voz.wav, itens.json (o que toca quando, com o tempo de cada palavra), pecas.json (para o painel.py), vNN.srt"""
from comum import *
import numpy as np, soundfile as sf
T = json.loads((D / "palavras.json").read_text()); MAXS, GAP = .36, M.get("intervalo", .36)
def rms(x, h=480): n = len(x) // h; return np.sqrt((x[: n * h].reshape(n, h) ** 2).mean(1) + 1e-12)
def trecho(k, i=0, j=None, encurta=True):
    x, _ = sf.read(D / f"voz/{k}.wav", dtype="float32"); w = T[k]["pal"]; r = rms(x); lim = max(np.percentile(r, 98) * .045, .0025); on = np.where(r > lim)[0]
    j = len(w) if j is None else j
    def quieto(t): a = max(0, int((t - .2) * 100)); b = int((t + .12) * 100); return (a + int(np.argmin(np.convolve(r[a:b], np.ones(3) / 3, "same")))) / 100
    t0 = max(0, on[0] / 100 - .06) if i == 0 else quieto(w[i][1]); t1 = min(len(x) / SR, on[-1] / 100 + .14) if j >= len(w) else quieto(w[j][1])
    a, b = int(t0 * 100), min(int(t1 * 100), len(r)); fica = np.ones(b - a, bool); q = r[a:b] <= lim; s = None
    for n in range(b - a + 1):
        l = n < b - a and q[n]
        if l and s is None: s = n
        if not l and s is not None:
            if encurta and (n - s) / 100 > MAXS: m = int(MAXS * 50); fica[s + m: n - m] = False
            s = None
    out, mp, cur, n = [], [], 0, 0
    while n < b - a:
        if not fica[n]: mp.append(cur / SR); n += 1; continue
        m = n
        while m < b - a and fica[m]: m += 1
        g = x[(a + n) * 480:(a + m) * 480].copy(); f = 240
        if len(g) > 2 * f: g[:f] *= np.linspace(0, 1, f); g[-f:] *= np.linspace(1, 0, f)
        mp += [cur / SR + (z - n) / 100 for z in range(n, m)]; out.append(g); cur += len(g); n = m
    return np.concatenate(out), [[p, mp[min(len(mp) - 1, max(0, int(t * 100) - a))]] for p, t in w[i:j]], t0
def inscricao(c):
    """clipe pronto de pedido de inscrição: voz inteira (o clipe já tem as pausas), no volume das outras falas."""
    x, _ = sf.read(REC / f"inscr/{c}-voz.wav", dtype="float32"); x = x if x.ndim == 1 else x.mean(1); on = np.abs(x) > .01
    return x * (.115 / float(np.sqrt(np.mean(x[on] ** 2)))), [w[:2] for w in json.loads((REC / "inscr/palavras.json").read_text())[f"{int(c.split('-')[1]):03d}"]["p"]]
t, itens, pe = .0, [], []; Q = lambda s: np.ceil(s * FPS - 1e-6) / FPS
def poe(tipo, k, n, y, pw, extra=0, **m):
    global t
    d = len(y) / SR; itens.append(dict(tipo=tipo, k=k, n=n, ini=round(t, 3), fim=round(t + d, 3), pal=[[p, round(t + x, 3)] for p, x in pw], **m)); pe.append((t, y)); t = float(Q(t + d + extra))
CI = {int(k): v for k, v in M.get("corta_inicio", {}).items()}; frases = []
for n, l in enumerate(L, 1):
    tg = tags(l); nova = any(k == "p" and "  " in v for k, v in tg); ini0 = t
    if nova and n > 1: t = float(Q(t + .35))                    # respiro antes de cada parte
    if n in INS: y, pw = inscricao(INS[n]); poe("inscr", INS[n], n, y, pw); ini0 = t      # pedido de inscrição, antes desta linha
    ini0 = t
    for c in ANTES.get(n, []) + LUGAR.get(n, []):
        nome, pal = parte(c); y, pw, src = trecho(chave(c), *(pal or (0, None)), encurta=False)
        poe("walt", nome, n, y, pw, .16, src=round(src, 3), qr=nome in QR)
    if n in LUGAR: frases.append(dict(n=n, ini=ini0, fim=itens[-1]["fim"])); continue
    y, pw, _ = trecho(f"n{n:03d}", CI.get(n, 0)); pz = sum(float(v) for k, v in tg if k == "pausa")
    poe("fala", f"n{n:03d}", n, y, pw, GAP + pz, pausa=pz); frases.append(dict(n=n, ini=itens[-1]["ini"], fim=itens[-1]["fim"]))
dur = float(Q(t + 1.2)); v = np.zeros(int(dur * SR) + SR, np.float32)
for a, y in pe: i = int(a * SR); v[i:i + len(y)] += y
v = v[: int(dur * SR)]; sf.write(D / "voz.wav", v, SR, subtype="FLOAT")
(D / "itens.json").write_text(json.dumps(dict(dur=dur, itens=itens))); (D / "pecas.json").write_text(json.dumps(dict(frases=frases, duracao=dur)))
ts = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x * 1000 % 1000):03d}"; leg = []
for it in itens:                                              # legenda: até ~80 letras, no tempo real das palavras
    at, a = [], None
    def fecha(f):
        global at
        if at: leg.append((at[0][1], f, " ".join(p for p, _ in at))); at = []
    for i, (p, x) in enumerate(it["pal"]):
        if at and (len(" ".join(q for q, _ in at)) + len(p) > 80 or (re.search(r"[.?!]$", at[-1][0]) and len(" ".join(q for q, _ in at)) > 34)): fecha(x - .02)
        at.append([p, x])
    fecha(it["fim"])
(D / f"v{V}.srt").write_text("\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{x}\n" for i, (a, b, x) in enumerate(leg, 1)), encoding="utf-8")
wa = sum(i["fim"] - i["ini"] for i in itens if i["tipo"] == "walt")
print(f"{dur / 60:.2f} min; Walt {wa:.0f} s em {sum(i['tipo'] == 'walt' for i in itens)} entradas; {len(leg)} legendas" + ("  AVISO: menos de 30 min" if dur < 1800 else ""))
