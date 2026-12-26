"""Confere o MP4 pronto: formato, duração, volume, silêncios longos, fala certa na hora certa e uma folha de quadros.
Uso (no venv da voz): python walt/montagem/conferir_final.py NN pasta_de_saida"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
v, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
N = Path(os.environ.get("PROJ", "/mnt/project-files/canal-walt")) / f"narracao/v{v}"; F = N / f"walt-v{v}-4k.mp4"
run = lambda *a: subprocess.run(a, capture_output=True, text=True)
J = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(F)).stdout)
D = float(J["format"]["duration"])
for s in J["streams"]: print(s["codec_type"], s["codec_name"], s.get("width"), s.get("height"), s.get("r_frame_rate"), f"{float(s['duration']):.2f}s")
print(f"duração {D / 60:.2f} min, {int(J['format']['size']) / 1e9:.2f} GB", "" if D >= 1800 else "AVISO: menos de 30 min")
r = run("ffmpeg", "-i", str(F), "-vn", "-af", "silencedetect=n=-45dB:d=1.6,ebur128", "-f", "null", "-").stderr
print("silêncios > 1,6 s:", [(round(float(a) / 60, 2), float(b)) for a, b in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", r)])
print("volume:", re.findall(r"I:\s+(-[\d.]+ LUFS)", r)[-1])
S = [(b.split("\n")[1], " ".join(b.split("\n")[2:])) for b in (N / f"v{v}.srt").read_text(encoding="utf-8").strip().split("\n\n")]
seg = lambda x: sum(float(a) * k for a, k in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
from faster_whisper import WhisperModel
W = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
norma = lambda s: re.sub(r"[^a-z ]", "", s.lower()).split()
for k in range(0, len(S), max(1, len(S) // 12)):
    t, txt = S[k]; a, b = map(seg, t.split(" --> ")); w = out / "x.wav"
    run("ffmpeg", "-y", "-ss", str(a), "-t", str(b - a), "-i", str(F), "-vn", "-ac", "1", "-ar", "16000", str(w))
    ouv = " ".join(s.text for s in W.transcribe(str(w), language="en")[0]); x, y = set(norma(txt)), set(norma(ouv))
    print(f"{a:7.1f}s {len(x & y) / max(1, len(x)):.2f} {txt[:50]!r} / {ouv[:50]!r}")
def foto(i):
    t = D * (i + 0.5) / 60; o = out / f"q{i:02d}.jpg"
    run("ffmpeg", "-y", "-ss", f"{t:.2f}", "-i", str(F), "-frames:v", "1", "-vf", f"scale=480:-1,drawtext=text='{int(t // 60)}m{int(t % 60):02d}':fontcolor=yellow:fontsize=30", str(o)); return str(o)
with ThreadPoolExecutor(4) as ex: q = list(ex.map(foto, range(60)))
for j in range(3): run("montage", *q[j * 20: j * 20 + 20], "-tile", "4x", "-geometry", "+3+3", str(out / f"folha{j}.jpg"))
