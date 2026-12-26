"""Montagem em 4K por pedaços: python rende.py pasta [processos] [cenas por pedaço]. Pode parar e rodar de novo: continua dos pedaços que faltam.
No fim junta tudo com mix.wav em pasta/video.mp4 (4K) e pasta/leve.mp4 (1080p), sem recodificar a imagem."""
import sys, json, subprocess, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D = Path(sys.argv[1]).resolve(); J = int(sys.argv[2]) if len(sys.argv) > 2 else 4; N = int(sys.argv[3]) if len(sys.argv) > 3 else 12
L = json.loads((D / "plano.json").read_text()); P = D / "pedacos"; P.mkdir(exist_ok=True); C = Path(__file__).resolve().parent / "cinema.py"
F = [(P / f"{a:04d}.mp4", a, min(a + N, len(L)) - 1) for a in range(0, len(L), N)]
def faz(x):
    f, a, b = x
    if f.exists(): return
    t = f.with_name("t" + f.name); r = subprocess.run([sys.executable, str(C), str(D), os.environ.get("ALTURA", "2160"), str(t), str(a), str(b)], capture_output=True, text=True, env={**os.environ, "LEVE": str(P / f"leve{a:04d}.mp4")})
    if r.returncode: print("ERRO", a, r.stderr[-400:], flush=True)
    else: t.rename(f); print(a, b, round(f.stat().st_size / 1e6), "MB", flush=True)
with ThreadPoolExecutor(J) as e: list(e.map(faz, F))
if all(f.exists() for f, *_ in F):
    for nome, arqs, abr in (("leve", [P / f"leve{a:04d}.mp4" for _, a, _ in F], "160k"), ("video", [f for f, *_ in F], "256k")):
        if not all(f.exists() for f in arqs): continue
        (P / f"lista-{nome}.txt").write_text("".join(f"file '{f}'\n" for f in arqs))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(P / f"lista-{nome}.txt"), "-i", str(D / "mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", abr, "-ar", "48000", "-movflags", "+faststart", str(D / f"{nome}.mp4")], check=True)
    print("pronto")
