#!/usr/bin/env python3
"""Narração do Walt na CPU (grátis): Qwen3-TTS Base clonando vozes/walt-c + 50% de vozes/walt-b.
Grava LINHAS/fala-NNN.wav (crua, 0,25 s de silêncio antes e depois; tom e ritmo entram no montar_b.py).
Pula linhas prontas e as que o montagem.json troca por clipe do Walt. Gera em LOTE (16 linhas de tamanho parecido por vez):
na CPU rende ~2,5x mais que uma linha por vez.
  LINHAS=pasta DTYPE=bf16 LOTE=16 PARTE=0/2 python narrar_cpu.py 64 [linhas a refazer...]     SEMENTE=1 muda a tentativa"""
import json, os, re, sys, time
from pathlib import Path
import numpy as np, soundfile as sf, torch
from huggingface_hub import snapshot_download
import transformers.tokenization_utils_base as _tub
if hasattr(_tub, "is_base_mistral"): _tub.is_base_mistral = lambda *a, **k: False
from qwen_tts import Qwen3TTSModel
W = Path(__file__).resolve().parent.parent; V = sys.argv[1]; refazer = [int(x) for x in sys.argv[2:]]
OUT = Path(os.environ["LINHAS"]); OUT.mkdir(parents=True, exist_ok=True)
torch.set_num_threads(int(os.environ.get("NT", "4"))); SEM = int(os.environ.get("SEMENTE", "0"))
L = [l for l in (W / f"video{V}/roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
pj = W / f"video{V}/montagem.json"
fora = {int(k) for k in json.loads(pj.read_text())["no_lugar"]} if pj.exists() else set()
dt = torch.bfloat16 if os.environ.get("DTYPE", "f32") == "bf16" else torch.float32
m = Qwen3TTSModel.from_pretrained(snapshot_download("Qwen/Qwen3-TTS-12Hz-1.7B-Base", local_files_only=True), dtype=dt, device_map="cpu")
def pr(v): return m.create_voice_clone_prompt(ref_audio=str(W.parent / f"vozes/{v}.wav"), ref_text=(W.parent / f"vozes/{v}.txt").read_text().strip())
P, B = pr("walt-c"), pr("walt-b"); a, b = P[0].ref_spk_embedding, B[0].ref_spk_embedding
e = 0.5 * a + 0.5 * b; P[0].ref_spk_embedding = e * (a.norm() / e.norm())
N = [n for n in (refazer or range(1, len(L) + 1)) if refazer or (n not in fora and not (OUT / f"fala-{n:03d}.wav").exists())]
T = {n: re.sub(r"\[[^\]]*\]", "", L[n - 1]).strip() for n in N}
N = sorted((n for n in N if T[n]), key=lambda n: len(T[n])); LOTE = int(os.environ.get("LOTE", "16"))
# o começo do vídeo primeiro: o lote que tem a menor linha sai antes
lotes = sorted((N[i:i + LOTE] for i in range(0, len(N), LOTE)), key=min)
PARTE, PARTES = map(int, os.environ.get("PARTE", "0/1").split("/")); lotes = lotes[PARTE::PARTES]   # dois processos: 0/2 e 1/2
for g in lotes:
    torch.manual_seed(1000 * g[0] + SEM); t = time.time()
    # teto de tamanho: uma fala que não termina prenderia o lote inteiro (12,5 quadros por segundo)
    teto = int((max(len(T[n].split()) for n in g) * 0.5 + 2.5) * 12.5)
    ws, sr = m.generate_voice_clone(text=[T[n] for n in g], language=["English"] * len(g), voice_clone_prompt=P * len(g), max_new_tokens=teto)
    z = np.zeros(int(sr * 0.25), np.float32)
    for n, w in zip(g, ws):
        if len(w) / sr > len(T[n].split()) * 0.5 + 2.4: print("longa demais, refazer:", n, flush=True); continue
        tmp = OUT / f"tmp-{n}.wav"; sf.write(tmp, np.concatenate([z, w.astype(np.float32), z]), sr); os.replace(tmp, OUT / f"fala-{n:03d}.wav")
    print(g, f"{sum(map(len, ws)) / sr:.0f}s de voz em {time.time() - t:.0f}s", flush=True)
