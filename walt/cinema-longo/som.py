"""Voz do vídeo longo no padrão cinema: python som.py NN pasta
Pega a narração já tratada (tom e ritmo) de /home/user/montNN/voz, encurta silêncios, encaixa os clipes do Walt e grava
pasta/voz.wav, pasta/tempos.json (hora de cada palavra de cada fala), pasta/cenas.json (cenas com início e fim) e a legenda."""
import sys, json, re, subprocess, difflib, os, textwrap
from pathlib import Path
import numpy as np, soundfile as sf
from plano import roteiro, limpa, tags, cenas, indice, norm
nn, D = sys.argv[1], Path(sys.argv[2]); (D / "clipes").mkdir(parents=True, exist_ok=True)
SR = 48000; VOZ = Path(os.environ.get("VOZ", f"/home/user/mont{nn}/voz")); CL = Path("/mnt/project-files/canal-walt/walt-clipes-videos-4-a-8")
L = roteiro(nn); C = cenas(nn)
TX = {a[0] + "/" + a[1]: a[2] for a in (r.split("\t") for r in (CL / "falas-texto.tsv").read_text(encoding="utf-8").splitlines()) if len(a) == 3}
clips = sorted({c["arg"][0] for c in C if c["tipo"] in ("walt", "qr")})
arq = D / "palavras.json"; PAL = json.loads(arq.read_text()) if arq.exists() else {}
def som_de(k):
    if "/" not in k: return VOZ / f"{k}.wav"
    w = D / "clipes" / (k.replace("/", "-") + ".wav")
    if not w.exists(): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CL / f"{k}-4k.mp4"), "-vn", "-ac", "1", "-ar", str(SR), str(w)], check=True)
    return w
def texto(k): return TX[k] if "/" in k else limpa(L[int(k) - 1])
chaves = [f"{n:03d}" for n in range(1, len(L) + 1)] + clips
falta = [k for k in chaves if k not in PAL or PAL[k]["txt"] != texto(k)]
if falta:
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", compute_type="int8", cpu_threads=int(os.environ.get("CPU", 4)))
    def ler16(k): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(som_de(k)), "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()
    grupos, cur, tot = [], [], 0.0   # o whisper sempre processa 30 s: junta falas curtas para render mais
    for k in falta:
        a = ler16(k); d = len(a) / 16000
        if cur and tot + d > 27: grupos.append(cur); cur, tot = [], 0.0
        cur.append((k, a, tot)); tot += d + .5
    if cur: grupos.append(cur)
    def casa(k, a16, ouv):
        P = texto(k).split(); T = [None] * len(P)   # palavras do roteiro com o tempo do que foi ouvido
        for b in difflib.SequenceMatcher(None, [norm(p) for p in P], [norm(o[0]) for o in ouv], autojunk=False).get_matching_blocks():
            for j in range(b.size): T[b.a + j] = [ouv[b.b + j][1], ouv[b.b + j][2]]
        fim = len(a16) / 16000; ks = [i for i, t in enumerate(T) if t]
        for i2, t in enumerate(T):
            if t is None:
                a_ = max([q for q in ks if q < i2], default=None); b_ = min([q for q in ks if q > i2], default=None)
                t0 = T[a_][1] if a_ is not None else (ouv[0][1] if ouv else 0); t1 = T[b_][0] if b_ is not None else (ouv[-1][2] if ouv else fim)
                n0 = a_ if a_ is not None else -1; n1 = b_ if b_ is not None else len(T); u = max(0, t1 - t0) / (n1 - n0 - 1 or 1)
                T[i2] = [t0 + u * (i2 - n0 - 1), t0 + u * (i2 - n0)]
        PAL[k] = dict(txt=texto(k), ok=round(len(ks) / len(P), 2), t=[[round(float(a), 3), round(float(b), 3)] for a, b in T])
    for i, g in enumerate(grupos):
        y = np.zeros(int((g[-1][2] + 1) * 16000) + len(g[-1][1]), np.float32)
        for k, a, t0 in g: y[int(t0 * 16000):int(t0 * 16000) + len(a)] = a
        s, _ = m.transcribe(y, word_timestamps=True, language="en", beam_size=1); ouv = [(w.word, w.start, w.end) for q in s for w in q.words]
        for k, a, t0 in g: d = len(a) / 16000; casa(k, a, [(w, max(0, p - t0), min(d, q - t0)) for w, p, q in ouv if t0 - .15 <= (p + q) / 2 < t0 + d + .25])
        arq.write_text(json.dumps(PAL)); print(i + 1, "/", len(grupos), min(PAL[k]["ok"] for k, _, _ in g), flush=True)
    arq.write_text(json.dumps(PAL))
def rms(x, h=480): n = len(x) // h; return np.sqrt((x[: n * h].reshape(n, h) ** 2).mean(1) + 1e-12)
def quieto(x, t, jan=.2):
    a = max(0, int((t - jan) * 100)); r = np.convolve(rms(x)[a:int((t + jan) * 100)], np.ones(3) / 3, "same"); return (a + int(np.argmin(r))) / 100
def trecho(k, i, j, maxs):
    """palavras i..j-1, silêncios encurtados; devolve som, [(palavra, tempo)], início no arquivo"""
    x, _ = sf.read(som_de(k), dtype="float32"); w = PAL[k]["t"]; P = PAL[k]["txt"].split(); r = rms(x); lim = max(r.max() * .02, 10 ** (-52 / 20)); fala = np.where(r > lim)[0]
    t0 = max(0, fala[0] / 100 - .05) if i == 0 else quieto(x, (w[i - 1][1] + w[i][0]) / 2)
    t1 = min(len(x) / SR, fala[-1] / 100 + .14) if j == len(w) else quieto(x, (w[j - 1][1] + w[j][0]) / 2)
    a, b = int(t0 * 100), int(t1 * 100); keep = np.ones(b - a, bool); s = None
    for n in range(b - a + 1):
        on = n < b - a and a + n < len(r) and r[a + n] <= lim
        if on and s is None: s = n
        if not on and s is not None:
            if (n - s) / 100 > maxs: m = int(maxs * 50); keep[s + m:n - m] = False
            s = None
    out, mp, cur, n = [], [], 0, 0
    while n < b - a:
        if not keep[n]: mp.append(cur / SR); n += 1; continue
        m = n
        while m < b - a and keep[m]: m += 1
        seg = x[(a + n) * 480:(a + m) * 480].copy(); f = min(240, len(seg) // 2)
        seg[:f] *= np.linspace(0, 1, f); seg[len(seg) - f:] *= np.linspace(1, 0, f)
        mp += [cur / SR + (z - n) / 100 for z in range(n, m)]; out.append(seg); cur += len(seg); n = m
    y = np.concatenate(out); y *= .08 / np.sqrt(np.mean(y[np.abs(y) > .01] ** 2))
    return y, [(P[q], round(mp[min(len(mp) - 1, max(0, int(w[q][0] * 100) - a))], 3)) for q in range(i, j)], t0
pedacos, CEN, LEG, INI, t = [], [], [], {}, 0.0
def poe(k, i, j, maxs, folga):
    global t
    t += folga; y, w, src = trecho(k, i, j, maxs); pedacos.append((t, y)); ini = t; t += len(y) / SR
    w = [(p, round(ini + q, 3)) for p, q in w]; LEG.append((t, w)); return ini, w, src
def clipe(c, folga):
    k = c["arg"][0]; P = PAL[k]["txt"].split(); i, j = 0, len(P)
    if len(c["arg"]) > 1:
        alvo = [norm(z) for z in c["arg"][1:]]; i = next(q for q in range(len(P)) if [norm(z) for z in P[q:q + len(alvo)]] == alvo); j = i + len(alvo)
    ini, w, src = poe(k, i, j, 9, folga); CEN.append(dict(c, ini=ini, src=src)); return ini
def inscricao(c):
    """pedido de inscrição pronto (pasta/ins/NOME.mp4, NOME.srt, NOME-voz.wav, NOME-clique.wav): entra inteiro, num quadro exato"""
    global t
    k = D / "ins" / c["arg"][0]; x, _ = sf.read(f"{k}-voz.wav", dtype="float32"); x = x * (.08 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))
    t = np.ceil((t + .35) * 25) / 25; pedacos.append((t, x)); CEN.append(dict(c, ini=t + .02, src=0))
    s = lambda h: sum(float(a) * b for a, b in zip(h.replace(",", ".").split(":"), (3600, 60, 1))); w = []
    for b in Path(f"{k}.srt").read_text().strip().split("\n\n"):
        _, h, *tx = b.splitlines(); a, z = map(s, h.split(" --> ")); p = " ".join(tx).split(); w += [(q, round(t + a + (z - a) * i / len(p), 3)) for i, q in enumerate(p)]
    t += len(x) / SR; LEG.append((t, w))
for n, l in enumerate(L, 1):
    cs = [c for c in C if c["linha"] == n and not c["mais"]]; P = limpa(l).split(); k = f"{n:03d}"
    pt = tags(l, "p"); cab = bool(pt) and "  " in pt[0]
    folga = 0 if n == 1 else .62 if cab else .3
    if "[pausa" in l and cs[0]["tipo"] != "pausa": pz = float(tags(l, "pausa")[0]); folga = max(folga, .75 if pz < 1 else pz if pz < 4 else 1.3)
    pos = [indice(P, c["gat"]) for c in cs] + [len(P)]; q = 0
    while q < len(cs):
        if cs[q]["tipo"] == "sub": t += folga; inscricao(cs[q]); INI.setdefault(n, CEN[-1]["ini"]); q += 1; folga = .3; continue   # o pedido pronto no lugar da fala
        if cs[q]["tipo"] == "walt": INI.setdefault(n, clipe(cs[q], folga)); q += 1; folga = .22; continue
        z = q
        while z < len(cs) and cs[z]["tipo"] != "walt": z += 1
        ini, w, _ = poe(k, pos[q], pos[z], .36, folga); INI.setdefault(n, ini)
        for u in range(q, z): CEN.append(dict(cs[u], ini=ini if u == q else w[pos[u] - pos[q]][1] - .1, pal=w[pos[u] - pos[q]:pos[u + 1] - pos[q]]))
        if cs[z - 1]["tipo"] == "pausa": t += 3.2
        q = z; folga = .22
    for c in [c for c in C if c["linha"] == n and c["mais"]]:
        if c["tipo"] == "sub": inscricao(c); continue
        if c["tipo"] in ("placar", "numero", "carimbo"): t += .3; CEN.append(dict(c, ini=t)); t += 2.3; continue   # respiro sem fala: o placar entra sozinho
        q0 = clipe(c, .35)
        if c["tipo"] == "qr": t = max(t + .6, min(t + 2.6, q0 + 7.8))   # QR de 6 a 8 s na tela
fim = t + 1.6; v = np.zeros(int(fim * SR) + SR, np.float32)
for a, y in pedacos: v[int(a * SR):int(a * SR) + len(y)] += y
v = v[: int(fim * SR)]; sf.write(D / "voz.wav", v, SR)
CEN.sort(key=lambda c: c["ini"]); CEN[0]["ini"] = 0.0
FPS = 25
for i, c in enumerate(CEN):   # a cena entra um pouco antes da palavra; quadros exatos
    ant = .12 if i and c["linha"] != CEN[i - 1]["linha"] and c["tipo"] not in ("walt", "qr") else .02 if i else 0
    c["id"] = i; c["ini"] = round((c["ini"] - ant) * FPS) / FPS
HORA = {}
for c in CEN: HORA.setdefault(c["linha"], []).extend(c.get("pal", []))
for c in CEN:   # letreiro preso a uma palavra ("@:palavra#k") vira atraso em segundos
    c["txt"] = [list(x) for x in c["txt"]]
    for x in c["txt"]:
        if isinstance(x[1], str): w = HORA[c["linha"]]; x[1] = round(max(.05, w[indice([p for p, _ in w], x[1])][1] - .06 - c["ini"]), 2)
for i, c in enumerate(CEN): c["fim"] = CEN[i + 1]["ini"] if i + 1 < len(CEN) else round(fim * FPS) / FPS
json.dump(CEN, open(D / "cenas.json", "w"), ensure_ascii=False, indent=0); json.dump(INI, open(D / "tempos.json", "w"))
def ts(x): return f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x * 1000 % 1000):03d}"
BL = []       # legenda: blocos de até 2 linhas de 42 letras, cortados na pontuação, com o tempo de cada palavra
for f, w in LEG:
    at = []
    for i, (p, q) in enumerate(w):
        at.append((p, q)); x = " ".join(z for z, _ in at); prox = w[i + 1][0] if i + 1 < len(w) else None
        if prox is None or (p[-1] in ".?!" and len(x) > 12) or (p[-1] in ",:" and len(x) > 45) or len(textwrap.wrap(x + " " + prox, 42)) > 2:
            BL.append([at[0][1], w[i + 1][1] if prox else f, x]); at = []
(D / f"v{nn}.srt").write_text("\n".join(f"{i}\n{ts(a)} --> {ts(max(b - .04, a + .3))}\n" + "\n".join(textwrap.wrap(x, 42)) + "\n" for i, (a, b, x) in enumerate(BL, 1)), encoding="utf-8")
curtas = [(c["linha"], round(c["fim"] - c["ini"], 2)) for c in CEN if c["fim"] - c["ini"] < .9]; longas = [(c["linha"], c["tipo"], round(c["fim"] - c["ini"], 1)) for c in CEN if c["fim"] - c["ini"] > (9 if c["tipo"] != "fone" else 14)]
print(f"{fim / 60:.2f} min, {len(CEN)} cenas; curtas {curtas}; longas {longas}")
