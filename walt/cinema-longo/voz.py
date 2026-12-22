"""python voz.py NN: tom e ritmo do canal em cada fala, volume igual, e o tempo de cada palavra do roteiro."""
from comum import *
import difflib, subprocess, numpy as np, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
(D / "voz").mkdir(exist_ok=True)
jobs = {f"n{n:03d}": (LINHAS / f"fala-{n:03d}.wav", f"rubberband=pitch={2**(-.7/12)}:tempo=0.88:formant=preserved:pitchq=quality:window=standard") for n in range(1, len(L) + 1) if n not in LUGAR}
for c in {c for x in (*ANTES.values(), *LUGAR.values()) for c in x}: jobs[chave(c)] = (clipe(parte(c)[0]), "anull")
def um(kv):
    k, (p, f) = kv; o = D / f"voz/{k}.wav"
    if o.exists() and o.stat().st_mtime > p.stat().st_mtime: return
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(p), "-vn", "-af", f, "-ar", str(SR), "-ac", "1", str(D / f"voz/{k}.t.wav")], check=True)
    a, _ = sf.read(D / f"voz/{k}.t.wav", dtype="float32"); on = np.abs(a) > .01
    sf.write(o, a * (.115 / float(np.sqrt(np.mean(a[on] ** 2)))) if on.any() else a, SR, subtype="FLOAT"); (D / f"voz/{k}.t.wav").unlink()
with ThreadPoolExecutor(4) as ex: list(ex.map(um, jobs.items()))
T = json.loads((D / "palavras.json").read_text()) if (D / "palavras.json").exists() else {}
def texto(k): return limpa(L[int(k[1:]) - 1]) if re.match(r"n\d", k) else FALAS[k.replace("_", "/")]
falta = [k for k in jobs if k not in T or T[k]["txt"] != texto(k) or (D / f"voz/{k}.wav").stat().st_mtime > (D / "palavras.json").stat().st_mtime]
print(len(jobs), "falas;", len(falta), "para medir", flush=True)
from faster_whisper import WhisperModel
m = WhisperModel("small.en", compute_type="int8", cpu_threads=int(os.environ.get("CPUS", "4"))) if falta else None
def grava():
    (D / "palavras.json").write_text(json.dumps(T))
lote, dur = [], 0
def r16(k):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(D / f"voz/{k}.wav"), "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.float32)
def fecha(lote):
    x, pos, t = [], [], 0.0
    for k, a in lote: x += [a, np.zeros(int(.7 * 16000), np.float32)]; pos.append((k, t, t + len(a) / 16000)); t += len(a) / 16000 + .7
    s, _ = m.transcribe(np.concatenate(x), word_timestamps=True, language="en", beam_size=1, condition_on_previous_text=False)
    W = [(w.word.strip(), w.start, w.end) for g in s for w in g.words]
    for k, a, b in pos:
        ou = [(w, i - a, f - a) for w, i, f in W if a - .3 <= (i + f) / 2 < b + .35]; alvo = texto(k).split(); d = b - a
        t0 = [None] * len(alvo)
        for tg, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [norm(w) for w in alvo], [norm(w[0]) for w in ou], autojunk=False).get_opcodes():
            if tg == "equal":
                for q in range(i2 - i1): t0[i1 + q] = max(0, ou[j1 + q][1])
        certas = sum(x is not None for x in t0) / len(alvo)
        kn = [(i, x) for i, x in enumerate(t0) if x is not None]           # as que faltam: entre as vizinhas, pelo tamanho do texto
        if not kn or kn[0][0] > 0: kn = [(0, 0.05)] + kn
        kn.append((len(alvo), d)); car = np.cumsum([0] + [len(w) + 1 for w in alvo])
        y = [float(np.interp(car[i], [car[p[0]] for p in kn], [p[1] for p in kn])) for i in range(len(alvo))]
        T[k] = dict(txt=texto(k), pal=[[w, round(z, 3)] for w, z in zip(alvo, y)], certas=round(certas, 2))
for k in falta:
    a = r16(k)
    if lote and dur + len(a) / 16000 > 27: fecha(lote); grava(); lote, dur = [], 0; print(len(T), end=" ", flush=True)
    lote.append((k, a)); dur += len(a) / 16000 + .7
if lote: fecha(lote); grava()
print("\nfracas:", [(k, v["certas"]) for k, v in T.items() if v["certas"] < .7])
