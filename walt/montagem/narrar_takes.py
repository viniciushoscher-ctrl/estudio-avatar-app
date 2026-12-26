#!/usr/bin/env python3
"""Narração do Walt na CPU em lotes, com bfloat16 (AMX/AVX512): ~2x mais rápido que float32 linha a linha.
Mesma voz do canal (Qwen3-TTS 1.7B-Base, walt-c + 50% walt-b). Cada linha é conferida JÁ com o pós-processo
(tom -0,7, ritmo 0,88): transcrição, ECAPA contra a voz aprovada, tom, rouquidão e buracos. Reprovada = nova take
(até TAKES), fica a melhor. Retoma de onde parou: pula as linhas aprovadas cujo texto não mudou.

  python narrar_takes.py 61 [linhas...]       LOTE=8 TAKES=5
Saída: narracao/vNN/linhas/fala-NNN.wav (cru) e narracao/vNN/confere.json
"""
import difflib, hashlib, json, os, re, subprocess, sys, tempfile, time
from pathlib import Path
import librosa, numpy as np, soundfile as sf, torch
from faster_whisper import WhisperModel
from huggingface_hub import snapshot_download
from qwen_tts import Qwen3TTSModel
from speechbrain.inference.speaker import EncoderClassifier

W = Path(__file__).resolve().parent.parent; V = sys.argv[1]
PJ = Path(os.environ.get("PROJ", "/mnt/project-files/canal-walt")); VZ = Path(os.environ.get("VOZES", PJ / "producao/vozes"))
OUT = PJ / f"narracao/v{V}"; LIN = OUT / "linhas"; LIN.mkdir(parents=True, exist_ok=True)
LOTE, TAKES = int(os.environ.get("LOTE", "8")), int(os.environ.get("TAKES", "5"))
L = [l for l in (W / f"video{V}/roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
plano = W / f"video{V}/montagem.json"
fora = {int(k) for k in json.loads(plano.read_text())["no_lugar"]} if plano.exists() else set()
texto = lambda n: re.sub(r"\[[^\]]*\]", "", L[n - 1]).strip()
marca = lambda n: hashlib.md5(texto(n).encode()).hexdigest()[:10]
CONF = OUT / "confere.json"; res = json.loads(CONF.read_text()) if CONF.exists() else {}

REPO = snapshot_download("Qwen/Qwen3-TTS-12Hz-1.7B-Base")
m = Qwen3TTSModel.from_pretrained(REPO, dtype=torch.bfloat16, device_map="cpu")
def pr(v): return m.create_voice_clone_prompt(ref_audio=str(VZ / f"{v}.wav"), ref_text=(VZ / f"{v}.txt").read_text().strip())
P, _o = pr("walt-c"), pr("walt-b"); _a, _b = P[0].ref_spk_embedding, _o[0].ref_spk_embedding
_e = 0.5 * _a + 0.5 * _b; P[0].ref_spk_embedding = _e * (_a.norm() / _e.norm())

wm = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
ec = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="/tmp/ecapa", run_opts={"device": "cpu"})
def emb(y):
    with torch.no_grad(): v = ec.encode_batch(torch.tensor(y)[None]).squeeze().numpy()
    return v / np.linalg.norm(v)
REF = emb(librosa.load(str(VZ / "walt-aprovada-longa.wav"), sr=16000)[0])
NUM = {w: str(i) for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split())}
NUM |= {"thirty": "30", "forty": "40", "fifty": "50", "sixty": "60", "seventy": "70", "eighty": "80", "ninety": "90"}
def norm(t):
    t = re.sub(r"[^a-z0-9 ]", "", t.lower().replace("-", " ").replace("wi fi", "wifi").replace("%", " percent"))
    return "".join(NUM.get(p, p) for p in t.split())      # letras coladas: "Face Time" = "FaceTime", "13" = "thirteen"

def medir(w, sr, txt):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/a.wav", w, sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{d}/a.wav", "-af",
                        f"rubberband=pitch={2 ** (-0.7 / 12)}:tempo=0.88:formant=preserved:pitchq=quality:window=standard", "-ar", "16000", "-ac", "1", f"{d}/b.wav"], check=True)
        y = sf.read(f"{d}/b.wav", dtype="float32")[0]
    ouv = " ".join(s.text for s in wm.transcribe(y, beam_size=1, language="en")[0]).strip()
    ac = difflib.SequenceMatcher(None, norm(txt), norm(ouv), autojunk=False).ratio()
    sim = float(emb(y) @ REF)
    f0 = librosa.yin(y, fmin=60, fmax=300, sr=16000, frame_length=1024, hop_length=320)
    r = librosa.feature.rms(y=y, frame_length=1024, hop_length=320)[0]; v = r > np.percentile(r, 40)
    hz = float(np.median(f0[v])); fry = float(np.mean(f0[v] < 0.72 * hz))
    on = np.where(r > 0.1 * r.max())[0]; bur = float(np.diff(on).max() * 0.02) if len(on) > 1 else 0.0
    st = 12 * np.log2(hz / 138); pal = max(1, len(txt.split())); spp = len(y) / 16000 / pal
    curta = pal < 8; smin = 0.45 if pal < 5 else 0.60 if curta else 0.68 if pal < 14 else 0.72   # frase curta: medida de voz instável
    ruim = []
    if ac < 0.92: ruim.append("texto")
    if sim < smin: ruim.append("voz")
    if abs(st) > (4.0 if curta else 3.0): ruim.append("tom")
    if bur > 1.6: ruim.append("buraco")
    if fry > 0.30: ruim.append("rouca")
    nota = max(0, 0.97 - ac) * 20 + max(0, smin + 0.06 - sim) * 15 + max(0, abs(st) - 1.5) + max(0, bur - 1.0) * 3 + max(0, fry - 0.15) * 8 + 3 * len(ruim)
    return dict(texto=round(ac, 3), voz=round(sim, 3), st=round(float(st), 1), fry=round(fry, 2), buraco=round(bur, 2), spp=round(spp, 3),
                ruim=ruim, nota=round(float(nota), 2), ouvido=ouv, md5="")

def aparar(w, sr):   # tira silêncio das pontas e deixa 0,08 s antes e 0,15 s depois
    on = np.where(np.abs(w) > 0.012)[0]
    if len(on): w = w[max(0, on[0] - int(0.08 * sr)): on[-1] + int(0.15 * sr)]
    return w

so = [int(x) for x in sys.argv[2:]]
for n in so: res.pop(str(n), None)
def pend(k):   # linhas ainda sem áudio aprovado e com menos de k takes
    o = []
    for n in (so or range(1, len(L) + 1)):
        r = res.get(str(n))
        if n in fora or (r and r["md5"] == marca(n) and (not r["ruim"] or r["takes"] >= k) and (LIN / f"fala-{n:03d}.wav").exists()): continue
        o.append(n)
    return o
t0, feito = time.time(), 0.0
for k in range(1, TAKES + 1):
    fila = sorted(pend(k), key=lambda n: len(texto(n)))
    print(f"== take {k}: {len(fila)} linhas", flush=True)
    for i in range(0, len(fila), LOTE):
        ns = fila[i:i + LOTE]; T = [texto(n) for n in ns]
        torch.manual_seed(1000 * k + ns[0])
        ws, sr = m.generate_voice_clone(text=T, language=["English"] * len(T), voice_clone_prompt=P * len(T),
                                           max_new_tokens=int(max(len(t.split()) for t in T) * 6.5 + 40))   # 12,5 quadros/s: corta a take que não termina
        for n, w in zip(ns, ws):
            w = aparar(w.astype(np.float32), sr); d = medir(w, sr, texto(n)); d["md5"] = marca(n)
            ant = res.get(str(n)); ant = ant if ant and ant["md5"] == marca(n) else None
            d["takes"] = (ant["takes"] if ant else 0) + 1
            if ant is None or d["nota"] < ant["nota"]: sf.write(LIN / f"fala-{n:03d}.wav", w, sr); res[str(n)] = d
            else: ant["takes"] = d["takes"]
            feito += len(w) / sr / 0.88
            print(f"{n:3d} t{d['takes']} texto {d['texto']:.2f} voz {d['voz']:.2f} st {d['st']:+.1f} fry {d['fry']:.2f} {' '.join(d['ruim'])}{' | ' + d['ouvido'][:90] if 'texto' in d['ruim'] else ''}", flush=True)
        CONF.write_text(json.dumps(res, indent=1, ensure_ascii=False))
        print(f"-- {time.strftime('%H:%M')} {time.time() - t0:.0f} s de CPU, {feito:.0f} s de voz, faltam {len(fila) - i - len(ns)} nesta rodada", flush=True)
    if not pend(k + 1): break
print("reprovadas:", *[n for n, r in sorted(res.items(), key=lambda x: int(x[0])) if r["ruim"] and int(n) not in fora])
