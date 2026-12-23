"""python entrega.py NN pasta destino [4k]: confere o video.mp4 pronto (duração, volume, quadros pretos ou parados) e grava no destino
walt-vNN-1080p.mp4 e a legenda. Só com "4k" no fim (vídeo já aprovado) grava também walt-vNN-4k-parteK.mp4 (cada uma abaixo de 500 MB, limite da pasta do projeto; juntar com concat -c copy) e juntar.txt."""
import sys, json, subprocess, shutil, re
from pathlib import Path
nn, D, O = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]); O.mkdir(parents=True, exist_ok=True); V = D / "video.mp4"; T = D / "entrega"; T.mkdir(exist_ok=True)
sh = lambda *a: subprocess.run(a, capture_output=True, text=True, check=True); info = lambda f, s: [float(x) for x in sh("ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", str(f)).stdout.split()][0]
dv, da = info(V, "v:0"), info(V, "a:0"); print("duração vídeo", dv, "som", da); assert abs(dv - da) < .3, "imagem e som com tamanhos diferentes"
P = T / f"walt-v{nn}-1080p.mp4"
if not P.exists():
    t = T / "t.mp4"; L = D / "leve.mp4"; pronta = L.exists(); fonte = L if pronta else V      # leve.mp4 sai junto com o 4K no rende.py
    ve = "blackdetect=d=0.4:pix_th=0.08,freezedetect=n=-70dB:d=3"
    cmd = ["-vf", "scale=320:-2," + ve, "-af", "ebur128=peak=true", "-f", "null", "-"] if pronta else ["-vf", f"scale=1920:-2:flags=area,split[a][b];[b]scale=320:-2,{ve},nullsink;[a]hqdn3d=2:1.5:4:4", "-af", "ebur128=peak=true",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "1750k", "-bufsize", "6M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(t)]
    r = subprocess.run(["ffmpeg", "-hide_banner", "-y", "-i", str(fonte), *cmd], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-600:]
    e = r.stderr; print("pretos:", re.findall(r"black_start:\S+ black_end:\S+", e)[:9], "parados:", re.findall(r"freeze_start: \S+", e)[:9]); print(re.sub(r"\s+", " ", e[e.rindex("Integrated loudness"):][:500]))
    if pronta: assert abs(info(L, "v:0") - dv) < .1; shutil.copyfile(L, P)
    else: t.rename(P)
if "4k" not in sys.argv[4:]:
    for f in (P, D / f"v{nn}.srt"): shutil.copyfile(f, O / f.name); print(f.name, f.stat().st_size // 1_000_000, "MB")
    sys.exit()
n = -(-V.stat().st_size // 440_000_000); cortes = ",".join(f"{dv * k / n:.2f}" for k in range(1, n)); [f.unlink() for f in T.glob("*parte*")]
sh("ffmpeg", "-v", "error", "-y", "-i", str(V), "-c", "copy", "-map", "0", "-f", "segment", "-segment_times", cortes, "-segment_start_number", "1", "-reset_timestamps", "1", str(T / f"walt-v{nn}-4k-parte%d.mp4")) if n > 1 else shutil.copy(V, T / f"walt-v{nn}-4k-parte1.mp4")
F = sorted(T.glob("walt-*.mp4"), key=lambda f: f.name); assert all(f.stat().st_size < 499_000_000 for f in F), [(f.name, f.stat().st_size) for f in F]
(T / "juntar.txt").write_text("".join(f"file '{f.name}'\n" for f in F if "parte" in f.name) + f"# ffmpeg -f concat -safe 0 -i juntar.txt -c copy walt-v{nn}-4k.mp4\n")
for f in [*F, T / "juntar.txt", D / f"v{nn}.srt"]: shutil.copyfile(f, O / f.name); print(f.name, f.stat().st_size // 1_000_000, "MB", "ok" if (O / f.name).stat().st_size == f.stat().st_size else "TAMANHO DIFERENTE")
