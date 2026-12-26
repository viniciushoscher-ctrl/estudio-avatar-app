#!/usr/bin/env python3
"""Escolhe a melhor tentativa de cada linha da narração e diz quais refazer.
Mede cada tentativa DEPOIS do tom -0,7 e do ritmo 0,88 (é assim que vai ao ar; medir a crua dá ~0,2 a menos no ECAPA):
transcrição (faster-whisper) contra o roteiro, semelhança com a voz aprovada (ECAPA) e tom mediano contra o alvo.
  BASE=.../producao/video64 python escolher_takes.py 64     guarda BASE/takes/, deixa a melhor em BASE/linhas/, imprime "refazer:"
  PARTES=4 mede em 4 processos (só quando a narração NÃO está rodando: a memória não dá para os dois).
Depois: SEMENTE=2 python narrar_cpu.py 64 <linhas> e rode este de novo. Resultado em BASE/confere.json."""
import difflib, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path
import librosa, numpy as np, torch
from faster_whisper import WhisperModel
from speechbrain.inference.speaker import EncoderClassifier
W = Path(__file__).resolve().parent.parent; V = sys.argv[1]; BASE = Path(os.environ["BASE"])
LIN, TK = BASE / "linhas", BASE / "takes"; TK.mkdir(exist_ok=True)
L = [l for l in (W / f"video{V}/roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
PARTES, PARTE = int(os.environ.get("PARTES", "1")), os.environ.get("PARTE")
arq = BASE / "confere.json"; res = json.loads(arq.read_text()) if arq.exists() else {}
def fecha():
    esc = {n: min(t.values(), key=nota) for n, t in res.items() if t}
    (BASE / "tons.json").write_text(json.dumps({n: m["tom"] for n, m in esc.items()}))
    print("refazer:", *sorted(int(n) for n, m in esc.items() if not ok(m)))
def vozmin(m): return 0.72 if m["palavras"] >= 12 else 0.68 if m["palavras"] >= 8 else 0.58      # frase curta mede menos (menos de 2 s de voz)
def ok(m): return m["texto"] >= 0.9 and m["voz"] >= vozmin(m) and abs(m["tom"]) <= 3 and m["buraco"] <= float(os.environ.get("BURACO", 1))   # no cinema-falas pode ser 1.5: a trilha.py encurta os silêncios
def nota(m): return 20 * (1 - m["texto"]) + 30 * max(0, 0.80 - m["voz"]) + 0.6 * max(0, abs(m["tom"]) - 1) + 4 * max(0, m["buraco"] - 0.7)
if PARTES > 1 and PARTE is None:     # reparte as linhas, junta os resultados
    fs = [subprocess.Popen([sys.executable, *sys.argv], env={**os.environ, "PARTE": str(i), "NT": "1", "OMP_NUM_THREADS": "1"}) for i in range(PARTES)]
    erro = any([f.wait() for f in fs])
    for i in range(PARTES):
        a = BASE / f"confere-p{i}.json"
        if a.exists(): res.update({n: t for n, t in json.loads(a.read_text()).items() if int(n) % PARTES == i})
    arq.write_text(json.dumps(res, ensure_ascii=False, indent=1)); fecha(); sys.exit(1 if erro else 0)
if PARTE is not None:
    arq = BASE / f"confere-p{PARTE}.json"
    if arq.exists(): res.update(json.loads(arq.read_text()))
    res = {n: t for n, t in res.items() if int(n) % PARTES == int(PARTE)}
NT = int(os.environ.get("NT", "2")); torch.set_num_threads(NT)
wm = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=NT)
ec = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="/tmp/ecapa", run_opts={"device": "cpu"})
def emb(y):
    with torch.no_grad(): v = ec.encode_batch(torch.tensor(y)[None]).squeeze().numpy()
    return v / np.linalg.norm(v)
R = emb(librosa.load(os.environ.get("REF", "/mnt/project-files/canal-walt/producao/vozes/walt-aprovada-longa.wav"), sr=16000)[0])
ALVO = 145.4 * 2 ** (-0.7 / 12)      # tom mediano aprovado, já com o -0,7
UN = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
DZ = "twenty thirty forty fifty sixty seventy eighty ninety".split()
NUM = {w: str(i) for i, w in enumerate(UN)} | {w: str(20 + 10 * i) for i, w in enumerate(DZ)}   # o whisper escreve "Part 2", o roteiro "Part two"
def norm(t):
    o = []
    for w in re.sub(r"[^a-z0-9 ]", "", t.lower().replace("-", " ")).split():
        w = NUM.get(w, w)
        if w != "number" and o and w in "123456789" and re.fullmatch(r"[2-9]0", o[-1]): o[-1] = str(int(o[-1]) + int(w))
        elif w != "number": o.append(w)
    return o
AF = f"rubberband=pitch={2 ** (-0.7 / 12)}:tempo=0.88:formant=preserved:pitchq=quality:window=standard"
def mede(f, n):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(f), "-af", AF, "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32).copy(); txt = re.sub(r"\[[^\]]*\]", "", L[n - 1]).strip()
    ouv = " ".join(s.text for s in wm.transcribe(y, beam_size=1, language="en")[0]).strip()
    f0 = librosa.yin(y, fmin=60, fmax=300, sr=16000, frame_length=1024, hop_length=320); e = librosa.feature.rms(y=y, frame_length=1024, hop_length=320)[0]
    voz = e > np.percentile(e, 40); hz = float(np.median(f0[voz])); on = np.where(e > 0.1 * e.max())[0]
    return dict(texto=round(difflib.SequenceMatcher(None, norm(txt), norm(ouv)).ratio(), 3), voz=round(float(emb(y) @ R), 3),
                tom=round(12 * np.log2(hz / ALVO), 1), buraco=round(float(np.diff(on).max() * 0.02) if len(on) > 1 else 0, 2), palavras=len(norm(txt)), ouvido=ouv)
for f in sorted(LIN.glob("fala-*.wav")):
    n = int(f.stem[5:])
    if PARTE is not None and n % PARTES != int(PARTE): continue
    feitos = res.setdefault(str(n), {}); tam = hashlib.md5(f.read_bytes()).hexdigest()
    if any(m.get("id") == tam for m in feitos.values()): continue
    k = f"t{len(feitos) + 1}"; shutil.copy2(f, TK / f"fala-{n:03d}-{k}.wav"); feitos[k] = dict(mede(f, n), id=tam)
    melhor = min(feitos, key=lambda x: nota(feitos[x]))
    if melhor != k: shutil.copy2(TK / f"fala-{n:03d}-{melhor}.wav", f)
    arq.write_text(json.dumps(res, ensure_ascii=False, indent=1)); m = feitos[k]
    print(n, k, "ok" if ok(m) else "RUIM", m["texto"], m["voz"], m["tom"], m["buraco"], flush=True)
if PARTE is None: fecha()
