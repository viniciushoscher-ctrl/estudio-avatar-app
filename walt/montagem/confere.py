"""Confere a narração linha a linha: transcrição (faster-whisper) contra o roteiro e semelhança de voz (ECAPA)
com a referência aprovada. Escreve confere.json e imprime as linhas a refazer.
  python confere.py 74 [linhas...]"""
import json, os, re, sys, difflib
from pathlib import Path
import numpy as np, librosa, torch
from faster_whisper import WhisperModel
from speechbrain.inference.speaker import EncoderClassifier
W = Path(__file__).resolve().parent.parent; V = sys.argv[1]
PJ = Path("/mnt/project-files/canal-walt"); LIN = Path(os.environ.get("LINHAS_DIR", PJ / f"narracao/v{V}/linhas"))
L = [l for l in (W / f"video{V}/roteiro.txt").read_text().splitlines() if l.strip()]
so = [int(x) for x in sys.argv[2:]] or range(1, len(L) + 1)
wm = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("NT", "2")))
ec = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="/tmp/ecapa", run_opts={"device": "cpu"})
def emb(y):
    with torch.no_grad(): v = ec.encode_batch(torch.tensor(y)[None]).squeeze().numpy()
    return v / np.linalg.norm(v)
ref = emb(librosa.load(os.environ.get("REF", "/mnt/project-files/canal-walt/producao/vozes/walt-aprovada-longa.wav"), sr=16000)[0])
norm = lambda t: re.sub(r"[^a-z0-9 ]", "", t.lower().replace("-", " ")).split()
saida = Path(os.environ.get("CONFERE", PJ / f"narracao/v{V}/confere.json"))
res = json.loads(saida.read_text()) if saida.exists() else {}
for n in so:
    f = LIN / f"fala-{n:03d}.wav"
    if not f.exists(): continue
    # mede DEPOIS do pós-processo do canal (tom -0,7, ritmo 0,88): na voz crua a ECAPA dá ~0,15 a menos
    tmp = "/tmp/confere-pos.wav"
    import subprocess
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(f), "-af", f"rubberband=pitch={2 ** (-0.7 / 12)}:tempo=0.88:formant=preserved",
                    "-ar", "16000", "-ac", "1", tmp], check=True)
    y = librosa.load(tmp, sr=16000)[0]
    txt = " ".join(s.text for s in wm.transcribe(y, beam_size=1, language="en")[0])
    alvo = re.sub(r"\[[^\]]*\]", "", L[n - 1]).strip()
    ac = difflib.SequenceMatcher(None, norm(alvo), norm(txt)).ratio()
    sim = float(emb(y) @ ref)
    res[str(n)] = dict(texto=round(ac, 3), voz=round(sim, 3), ouvido=txt.strip())
    print(n, round(ac, 3), round(sim, 3), flush=True)
    saida.write_text(json.dumps(res, indent=1, ensure_ascii=False))
ruins = [int(k) for k, v in res.items() if v["texto"] < 0.9 or v["voz"] < 0.72]
print("refazer:", " ".join(map(str, sorted(ruins))))
