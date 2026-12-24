"""python exporta.py NN: junta as cenas prontas com a trilha, sem recodificar a imagem.
D/final/walt-vNN-4k.mp4 (inteiro), partes de até 480 MB para a pasta do projeto e uma cópia 720p para aprovar no celular. Só junta se não faltar nenhuma cena."""
from comum import *
import subprocess
ARGS = sys.argv[1:]  # "partes" no fim: corta o 4K para a pasta
sys.argv = [sys.argv[0], V, "video", "2160"]
from cinema import S, assina, H
O, F = D / f"seg{H}", D / "final"; F.mkdir(exist_ok=True); falta = [s["id"] for s in S if not (O / f"{assina(s)}.mp4").exists()]
if falta: sys.exit(f"faltam {len(falta)} cenas: {falta[:20]}")
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)
def dura(f, st): return float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", st, "-show_entries", "stream=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip().split(",")[0])
(F / "lista.txt").write_text("".join(f"file '{O / (assina(s) + '.mp4')}'\n" for s in S)); saida = F / f"walt-v{V}-4k.mp4"
ff("-f", "concat", "-safe", "0", "-i", F / "lista.txt", "-i", D / "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", saida)
v, a, esp = dura(saida, "v:0"), dura(saida, "a:0"), S[-1]["fim"]; print(f"vídeo {v:.2f} s | som {a:.2f} s | plano {esp:.2f} s | {saida.stat().st_size / 1e6:.0f} MB")
assert abs(v - esp) < .1 and abs(a - esp) < .1 and v >= 1800, "duração errada"
P = D / "seg720"; pq = F / f"walt-v{V}-720p.mp4"
if all((P / f"{assina(s)}.mp4").exists() for s in S):          # as cópias 720p saíram junto com o render
    (F / "lista720.txt").write_text("".join(f"file '{P / (assina(s) + '.mp4')}'\n" for s in S))
    ff("-f", "concat", "-safe", "0", "-i", F / "lista720.txt", "-i", D / "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", pq)
else: ff("-i", saida, "-vf", "scale=1280:720:flags=area", "-c:v", "libx264", "-preset", "veryfast", "-crf", "25", "-maxrate", "1600k", "-bufsize", "3200k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", pq)
for p in F.glob(f"walt-v{V}-4k.mp4.parte*"): p.unlink()
if "partes" in ARGS: subprocess.run(["split", "-b", "480M", "-d", "-a", "2", str(saida), str(saida) + ".parte"], check=True)
print("\n".join(f"{p.name} {p.stat().st_size / 1e6:.0f} MB" for p in sorted(F.iterdir())))
