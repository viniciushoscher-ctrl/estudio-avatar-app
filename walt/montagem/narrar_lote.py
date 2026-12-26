"""Narração do Walt na CPU em LOTE (Qwen3-TTS 1.7B-Base, mesma voz do voz_hiroshi.py: walt-c + 50% walt-b).

Gera várias linhas ao mesmo tempo em bfloat16. Em Xeon com AMX (grep amx_bf16 /proc/cpuinfo) mede ~1,6x o tempo
do áudio, contra ~6x uma linha por vez em float32. Já confere cada linha (transcrição e voz) e refaz as ruins.

  python walt/montagem/narrar_lote.py 69                     # todas as que faltam
  LINHAS="3 17" python walt/montagem/narrar_lote.py 69       # refaz só essas
Variáveis: SAIDA (pasta), LOTE (12), TENTATIVAS (3), PULA="94 95" (linhas trocadas por clipe do Walt).
Saída: fala-NNN.wav crua (tom e ritmo entram no montar_b.py) e confere.json ao lado da pasta.
A voz é medida DEPOIS do tom/ritmo do canal: crua ela dá ~0,60 de semelhança e reprovaria tudo.
"""
import difflib, json, os, re, subprocess, sys, tempfile, time, warnings
from pathlib import Path
import librosa, numpy as np, soundfile as sf, torch
warnings.filterwarnings("ignore")
import transformers.tokenization_utils_base as tub
if hasattr(tub, "is_base_mistral"): tub.is_base_mistral = lambda *a, **k: False
from qwen_tts import Qwen3TTSModel
from huggingface_hub import snapshot_download
from faster_whisper import WhisperModel
from speechbrain.inference.speaker import EncoderClassifier

REPO = Path(__file__).resolve().parents[2]; V = sys.argv[1]
SAIDA = Path(os.environ.get("SAIDA", f"/mnt/project-files/canal-walt/producao/video{V}/linhas")); SAIDA.mkdir(parents=True, exist_ok=True)
LOTE, TENT = int(os.environ.get("LOTE", "12")), int(os.environ.get("TENTATIVAS", "3"))
L = [l for l in (REPO / f"walt/video{V}/roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
falas = {n: re.sub(r"\[[^\]]*\]", "", l).strip() for n, l in enumerate(L, 1)}
num = lambda s: [int(x) for x in os.environ.get(s, "").replace(",", " ").split()]
pedidas = num("LINHAS")
fila = pedidas or [n for n in falas if n not in num("PULA") and not (SAIDA / f"fala-{n:03d}.wav").exists()]

p = snapshot_download("Qwen/Qwen3-TTS-12Hz-1.7B-Base")
LENTA = "bf16" not in open("/proc/cpuinfo").read()
m = Qwen3TTSModel.from_pretrained(p, dtype=torch.float32 if LENTA else torch.bfloat16, device_map="cpu")
if LENTA:
    # máquina sem AMX/bf16: em bfloat16 as contas são emuladas (as convoluções do decodificador de áudio tomam quase todo o tempo). Tudo em
    # float32 e lote maior (LOTE=20): um passo com 24 falas custa quase o mesmo que com 8. Em int8 dinâmico ele não sabe a hora de parar de falar.
    m.model.speech_tokenizer.model.float(); m.model.speech_tokenizer.dtype = torch.float32
    dec, PULO = m.model.speech_tokenizer.decode, []       # áudio decodificado uma fala por vez (menos memória) e sem refazer a referência
    def um(x, *a, **k):
        if not isinstance(x, list): return dec(x, *a, **k)
        o, sr = [], 0
        for y in x:
            c = y["audio_codes"]; n = max(0, PULO[0] - 25) if PULO else 0          # 25 quadros (2 s, o contexto do próprio decodificador) de contexto antes da fala
            w, sr = dec([{"audio_codes": c[n:]}], *a, **k); w = w[0]
            o.append(np.concatenate([np.zeros(round(n * len(w) / (len(c) - n)), w.dtype), w]))
        return o, sr
    m.model.speech_tokenizer.decode = um
def voz(n): return m.create_voice_clone_prompt(ref_audio=str(REPO / f"vozes/{n}.wav"), ref_text=(REPO / f"vozes/{n}.txt").read_text().strip())
P, O = voz("walt-c"), voz("walt-b"); a, b = P[0].ref_spk_embedding, O[0].ref_spk_embedding
e = 0.5 * a + 0.5 * b; P[0].ref_spk_embedding = e * (a.norm() / e.norm())
if "PULO" in globals(): PULO.append(int(P[0].ref_code.shape[0])); print("referência:", PULO, "quadros", flush=True)
asr = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=os.cpu_count())
ec = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="/tmp/ecapa", run_opts={"device": "cpu"})
def emb(y):
    with torch.no_grad(): v = ec.encode_batch(torch.tensor(y)[None]).squeeze().numpy()
    return v / np.linalg.norm(v)
REF = emb(librosa.load(str(REPO / "vozes/walt-aprovada-longa.wav"), sr=16000)[0])
NUMEROS = set("zero oh one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion percent dollars dollar and point dot".split())
norm = lambda t: [w for w in re.sub(r"[^a-z0-9 ]", "", re.sub(r"[-/.]", " ", t.lower().replace("'", ""))).split() if w not in NUMEROS and not re.search(r"\d", w)]

def nota(wav, sr, alvo):
    """Problemas da tomada: palavras, voz, ritmo e buraco. Menor é melhor; 0 = aprovada."""
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/a.wav", wav, sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{d}/a.wav", "-af",
                        f"rubberband=pitch={2 ** (-0.7 / 12)}:tempo=0.88:formant=preserved:pitchq=quality:window=standard", "-ar", "16000", "-ac", "1", f"{d}/b.wav"], check=True)
        y = librosa.load(f"{d}/b.wav", sr=16000)[0]
    ouvido = " ".join(s.text for s in asr.transcribe(y, beam_size=1, language="en")[0]).strip()
    A, B = norm(alvo), norm(ouvido)
    texto = difflib.SequenceMatcher(None, A, B, autojunk=False).ratio() if A else 1.0
    sim = float(emb(y) @ REF)
    r = librosa.feature.rms(y=y, frame_length=1024, hop_length=320)[0]; on = np.where(r > 0.06 * r.max())[0]
    buraco = float(np.diff(on).max() * 0.02) if len(on) > 1 else 9.0
    ritmo = len(y) / 16000 / max(len(alvo.split()), 1)
    prob = max(0, 0.93 - texto) * 10 + max(0, 0.72 - sim) * 10 + max(0, buraco - 1.3) * 2
    if len(alvo.split()) > 8: prob += max(0, ritmo - 0.50) * 10 + max(0, 0.26 - ritmo) * 20
    return prob, dict(texto=round(texto, 3), voz=round(sim, 3), buraco=round(buraco, 2), seg_palavra=round(ritmo, 3), ouvido=ouvido)

rel = SAIDA.parent / "confere.json"; res = json.loads(rel.read_text()) if rel.exists() else {}
melhor = {}; t0 = time.time()
for tent in range(TENT):
    ordem = sorted(fila, key=lambda n: len(falas[n]))
    refazer = []
    for k in range(0, len(ordem), LOTE):
        g = ordem[k:k + LOTE]; torch.manual_seed(1 + 1000 * tent + (k if tent else 0) + (7 if pedidas else 0))
        wavs, sr = m.generate_voice_clone(text=[falas[n] for n in g], language=["English"] * len(g), voice_clone_prompt=P * len(g),
            max_new_tokens=int(12.5 * (4 + 0.55 * max(len(falas[n].split()) for n in g))))   # uma linha que não termina não prende o lote inteiro
        for n, w in zip(g, wavs):
            q = np.zeros(int(sr * 0.25), np.float32); w = np.concatenate([q, w.astype(np.float32), q])
            pr, d = nota(w, sr, falas[n])
            if n not in melhor or pr < melhor[n]:
                melhor[n] = pr; res[str(n)] = d; sf.write(SAIDA / f"fala-{n:03d}.wav", w, sr)
            if melhor[n] > 0: refazer.append(n)
        rel.write_text(json.dumps(res, indent=1, ensure_ascii=False))
        print(f"[{(time.time() - t0) / 60:.1f} min] tentativa {tent + 1}: {k + len(g)}/{len(ordem)}, a refazer {len(refazer)}", flush=True)
    fila = refazer
    if not fila: break
print("reprovadas depois das tentativas:", {n: (round(melhor[n], 2), res[str(n)]) for n in fila})
