"""voz.py NN: narração no tom e ritmo do canal + tempo de cada palavra do ROTEIRO (voz/*.wav, palavras.json). PARTES=4 em paralelo."""
from comum import *
import difflib, subprocess, numpy as np
TONS = json.loads((BASE / "tons.json").read_text()) if (BASE / "tons.json").exists() else {}
(T / "voz").mkdir(exist_ok=True)

def alinha(txt, ouvido):
    """tempo de cada palavra do roteiro a partir das ouvidas (as que o Whisper escreveu diferente são interpoladas)"""
    A = txt.split(); a = [norm(w) for w in A]; b = [norm(w[0]) for w in ouvido]; t = [None] * len(A)
    for i, j, k in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for x in range(k): t[i + x] = (ouvido[j + x][1], ouvido[j + x][2])
    ini, fim = ouvido[0][1], ouvido[-1][2]; i = 0
    while i < len(t):
        if t[i] is None:
            j = i
            while j < len(t) and t[j] is None: j += 1
            x0 = t[i - 1][1] if i else ini; x1 = t[j][0] if j < len(t) else fim; c = [len(w) + 1 for w in A[i:j]]; s = sum(c); u = x0
            for k in range(i, j): v = u + max(0, x1 - x0) * c[k - i] / s; t[k] = (u, v); u = v
            i = j
        else: i += 1
    return [[w, round(x, 2), round(y, 2)] for w, (x, y) in zip(A, t)]

def tarefas():
    R = {}
    for l in (CLIPES / "falas-texto.tsv").read_text(encoding="utf-8").splitlines():
        v, f, t = l.split("\t")[:3]; R[f"{v}/{f}"] = t
    J = []
    for s in sequencia():
        if s[0] == "sub": continue
        if s[0] == "fala":
            n = s[1]; k = float(TONS.get(str(n), 0)); p = 2 ** ((-0.7 - float(np.sign(k)) * min(1.5, max(0.0, abs(k) - 1.0))) / 12)   # mesma regra do montar_b.py
            J.append((f"n{n:03d}", f"rubberband=pitch={p}:tempo=0.88:formant=preserved:pitchq=quality:window=standard,", str(BASE / f"linhas/fala-{n:03d}.wav"), TEXTO[n - 1]))
        else:
            k, c, _, _ = clipe(s[1]); J.append((k, "", str(CLIPES / f"{c}-4k.mp4"), R[c]))
    return list({j[0]: j for j in J}.values())

def faz(J, sai):
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", compute_type="int8", cpu_threads=1); P = {}
    for k, f, p, txt in J:
        w = T / f"voz/{k}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-vn", "-af", f + "loudnorm=I=-17:TP=-2:LRA=7", "-ar", "48000", "-ac", "1", str(w)], check=True)
        a = subprocess.run(["ffmpeg", "-v", "error", "-i", str(w), "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout
        s, _ = m.transcribe(np.frombuffer(a, np.float32).copy(), word_timestamps=True, language="en", beam_size=1)
        o = [(x.word, x.start, x.end) for q in s for x in q.words]
        P[k] = alinha(txt, o or [("", 0.0, len(a) / 64000)])
    Path(sai).write_text(json.dumps(P))

if __name__ == "__main__":
    J = tarefas(); N = int(os.environ.get("PARTES", 4))
    if len(sys.argv) > 2: faz(J[int(sys.argv[2])::N], T / f"pal{sys.argv[2]}.json")
    else:
        ps = [subprocess.Popen([sys.executable, __file__, V, str(i)]) for i in range(N)]
        assert not any([p.wait() for p in ps]); P = {}
        for i in range(N): P.update(json.loads((T / f"pal{i}.json").read_text()))
        (T / "palavras.json").write_text(json.dumps(P)); print(len(P), "falas")
