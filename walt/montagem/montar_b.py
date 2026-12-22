#!/usr/bin/env python3
"""Montagem 4K de um vídeo do Walt SEM gerar Walt novo (regra do Vinicius, 22/12/2026):
narração em todas as linhas + clipes genéricos prontos do Walt + cenas em vídeo (Mixkit) + telas do iPhone + efeitos sonoros.

Entradas
  walt/videoNN/roteiro.txt           linhas (tags [b:], [a:], [p:], [sfx:], [pausa:])
  walt/videoNN/montagem.json         plano: clipes do Walt (antes da linha / no lugar da linha), cenas extras, QR
  walt/videoNN/broll.json            cenas escolhidas pelo walt/broll/broll.py (arquivos em walt/videoNN/broll/)
  LINHAS/fala-NNN.wav                narração crua (Qwen3-TTS), uma por linha
  CLIPES/vXX/fala-NNN-4k.mp4         clipes do Walt (canal-walt/walt-clipes-videos-4-a-8)
  SFX/nome.wav                       efeitos (canal-walt/sfx)

Passos (cada um pula o que já existe, para retomar se a máquina parar):
  python montar_b.py 74 audio     -> pós-processo da voz (tom -0,7, ritmo 0,88), linha do tempo, pecas.json, trilha.wav, legenda .srt
  python montar_b.py 74 painel    -> telas do iPhone só nos trechos em que aparecem (painel.py --pecas, Playwright)
  python montar_b.py 74 video     -> segmentos 4K e o MP4 final
"""
import json, os, re, subprocess, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np, soundfile as sf

W = Path(__file__).resolve().parent.parent
V, ETAPA = sys.argv[1], sys.argv[2]
PJ = Path(os.environ.get("PROJ", "/mnt/project-files/canal-walt"))
LINHAS = Path(os.environ.get("LINHAS", Path(os.environ.get("BASE", PJ / f"narracao/v{V}")) / "linhas"))
CLIPES = PJ / "walt-clipes-videos-4-a-8"; SFX = PJ / "sfx"
TMP = Path(os.environ.get("TMP_MONT", f"/home/user/mont{V}")); TMP.mkdir(parents=True, exist_ok=True)
OUT = Path(os.environ.get("BASE", PJ / f"narracao/v{V}"))
SR, FPS, GAP = 48000, 30, 0.45
R = W / f"video{V}"
L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
if os.environ.get("ATE"): L = L[: int(os.environ["ATE"])]   # teste curto
PLANO = json.loads((R / "montagem.json").read_text(encoding="utf-8"))
sh = lambda *a: subprocess.run(a, check=True)

def ff(*a): sh("ffmpeg", "-loglevel", "error", "-y", *a)

def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                        capture_output=True, text=True).stdout)

def voz(n):
    """fala-NNN.wav crua -> 48 kHz, tom -0,7 st, ritmo 0,88 (como no canal)."""
    o = TMP / "voz" / f"{n:03d}.wav"; o.parent.mkdir(exist_ok=True)
    if not o.exists():
        P = 2 ** (-0.7 / 12)
        ff("-i", str(LINHAS / f"fala-{n:03d}.wav"), "-af", f"rubberband=pitch={P}:tempo=0.88:formant=preserved:pitchq=quality:window=standard",
           "-ar", str(SR), "-ac", "1", str(o))
    return o

def clipe(c):
    v, f = c.split("/"); return CLIPES / v / f"{f}-4k.mp4"

def audio():
    antes = {int(k): v for k, v in PLANO.get("antes", {}).items()}      # linha -> [clipes] tocados antes dela
    lugar = {int(k): v for k, v in PLANO.get("no_lugar", {}).items()}   # linha -> [clipes] que substituem a linha
    t, tl, frases = 0.0, [], []
    for n, l in enumerate(L, 1):
        ini_linha = t
        for c in antes.get(n, []) + lugar.get(n, []):
            d = dur(clipe(c)); tl.append(dict(tipo="walt", clipe=c, ini=round(t, 3), dur=round(d, 3), linha=n)); t += d + 0.25
        pz = sum(float(x) for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
        if n in lugar:
            frases.append(dict(n=n, ini=round(ini_linha, 3), fim=round(t, 3))); continue
        d = dur(voz(n))
        s = re.search(r"\[sfx:\s*([\w-]+)", l)
        tl.append(dict(tipo="linha", linha=n, ini=round(t, 3), dur=round(d + GAP + pz, 3), voz=round(d, 3), sfx=s.group(1) if s else None))
        frases.append(dict(n=n, ini=round(t, 3), fim=round(t + d, 3))); t += d + GAP + pz
    total = t + 1.0
    (R / "pecas.json").write_text(json.dumps(dict(frases=frases, duracao=round(total, 3)), indent=0))
    (TMP / "linha_do_tempo.json").write_text(json.dumps(tl, indent=0))
    # trilha: voz -16 LUFS aprox. (pico), Walt igualado, efeitos -20 dB
    y = np.zeros(int(total * SR) + SR, dtype=np.float32)
    def por(arr, ini, ganho=1.0):
        i = int(ini * SR); y[i:i + len(arr)] += arr[: len(y) - i] * ganho
    def rms(a): return float(np.sqrt(np.mean(a[np.abs(a) > 0.01] ** 2))) if np.any(np.abs(a) > 0.01) else 0.1
    alvo = 0.08
    for p in tl:
        if p["tipo"] == "linha":
            a, _ = sf.read(voz(p["linha"]), dtype="float32"); por(a, p["ini"], alvo / rms(a))
            if p["sfx"]:
                e, sr = sf.read(SFX / f"{p['sfx']}.wav", dtype="float32")
                if e.ndim > 1: e = e.mean(1)
                por(e, max(0, p["ini"] - 0.15), 0.35)
        else:
            w = TMP / "walt" / (p["clipe"].replace("/", "-") + ".wav"); w.parent.mkdir(exist_ok=True)
            if not w.exists(): ff("-i", str(clipe(p["clipe"])), "-vn", "-ac", "1", "-ar", str(SR), str(w))
            a, _ = sf.read(w, dtype="float32"); por(a, p["ini"], alvo / rms(a))
    pk = np.max(np.abs(y)); y = y / pk * 0.89 if pk > 0.89 else y
    sf.write(OUT / f"trilha-v{V}.wav", y, SR)
    # legenda (inglês)
    def ts(x): return f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x * 1000 % 1000):03d}"
    txt = {}
    for row in (CLIPES / "falas-texto.tsv").read_text(encoding="utf-8").splitlines():
        a = row.split("\t")
        if len(a) == 3: txt[f"{a[0]}/{a[1]}"] = a[2]
    srt, k = [], 1
    for p in tl:
        frase = re.sub(r"\[[^\]]*\]", "", L[p["linha"] - 1]).strip() if p["tipo"] == "linha" else txt.get(p["clipe"], "")
        if not frase: continue
        fim = p["ini"] + (p["voz"] if p["tipo"] == "linha" else p["dur"])
        srt.append(f"{k}\n{ts(p['ini'])} --> {ts(fim)}\n{frase}\n"); k += 1
    (OUT / f"v{V}.srt").write_text("\n".join(srt), encoding="utf-8")
    print(f"trilha {total / 60:.1f} min, {len(tl)} peças, pecas.json gravado")

def visual_de(n, eventos_palco):
    l = L[n - 1]
    if re.search(r"\[b:", l): return "broll"
    if n in PLANO.get("cenas_extra", {}): return "extra"
    a, b = eventos_palco
    return "painel" if a <= n <= b else "extra"

def palco_linhas():
    com_a = [i for i, l in enumerate(L, 1) if "[a:" in l]
    return com_a[0], com_a[-1]

def painel():
    tl = json.loads((TMP / "linha_do_tempo.json").read_text()); pl = palco_linhas()
    trechos = []
    for p in tl:
        if p["tipo"] == "linha" and visual_de(p["linha"], pl) == "painel":
            if trechos and abs(trechos[-1][1] - p["ini"]) < 0.5: trechos[-1][1] = p["ini"] + p["dur"]
            else: trechos.append([p["ini"], p["ini"] + p["dur"]])
    for i, (a, b) in enumerate(trechos):
        s = TMP / f"painel-{i:02d}.mp4"
        if s.exists(): continue
        sh(sys.executable, str(W / "motor-iphone/painel.py"), V, "--pecas", str(R / "pecas.json"), "--render", "--de", f"{a - 0.2:.2f}",
           "--ate", f"{b + 0.2:.2f}", "--partes", os.environ.get("PARTES", "2"), "--fps", str(FPS), "--saida", str(s))
    (TMP / "painel.json").write_text(json.dumps(trechos))

def video():
    tl = json.loads((TMP / "linha_do_tempo.json").read_text()); pl = palco_linhas()
    trechos = json.loads((TMP / "painel.json").read_text()) if (TMP / "painel.json").exists() else []
    broll = {c["linha"]: c for c in json.loads((R / "broll.json").read_text())}
    extra = {int(k): v for k, v in PLANO.get("cenas_extra", {}).items()}
    seg_dir = TMP / "seg"; seg_dir.mkdir(exist_ok=True); lista = []
    ENC = ["-c:v", "libx264", "-preset", os.environ.get("PRESET", "veryfast"), "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]
    FULL = "scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,setsar=1"
    zoom = 0
    usados = {}
    for i, p in enumerate(tl):
        s = seg_dir / f"{i:04d}.mp4"; lista.append(s); d = p["dur"] if p["tipo"] == "walt" else p["dur"]
        if p["tipo"] == "walt": d = p["dur"] + 0.25
        if s.exists(): continue
        titulo = None
        if p["tipo"] == "walt":
            if p["clipe"] in PLANO.get("qr_em", []):
                ff("-loop", "1", "-t", f"{d:.3f}", "-i", str(PJ / "qr-card-4k.png"), "-vf", "setsar=1", *ENC, str(s)); continue
            zoom ^= 1
            vf = FULL if not zoom else "scale=4300:-2:flags=lanczos,crop=3840:2160:(iw-3840)/2:(ih-2160)/3,setsar=1"
            ff("-i", str(clipe(p["clipe"])), "-t", f"{d:.3f}", "-vf", vf + ",tpad=stop_mode=clone:stop_duration=1", *ENC, "-t", f"{d:.3f}", str(s)); continue
        n = p["linha"]; l = L[n - 1]; tipo = visual_de(n, pl)
        m = re.search(r"\[p:\s*(PART[^\]]*)\]", l)
        if m: titulo = re.sub(r"\s{2,}", " · ", m.group(1).strip())
        if tipo in ("broll", "extra"):
            cand = (broll.get(n, {}).get("clipes", []) if tipo == "broll" else []) + [dict(arquivo=a) for a in extra.get(n, [])]
            cand = [c for c in cand if c.get("arquivo") and (R / c["arquivo"]).exists()]
            if not cand:   # sem cena: repete a cena anterior mais usada ainda não esgotada
                cand = [dict(arquivo=a) for a in sorted(usados, key=usados.get)][:1]
            src = [str(R / c["arquivo"]) for c in cand[:2]]
            for x in src: usados[os.path.relpath(x, R)] = usados.get(os.path.relpath(x, R), 0) + 1
            ins = []; [ins.extend(["-stream_loop", "-1", "-i", x]) for x in src[:1]]
            vf = FULL + ",eq=saturation=0.92"
            if titulo:
                tf = seg_dir / f"{i:04d}.txt"; tf.write_text(titulo.upper(), encoding="utf-8")
                vf += (f",drawbox=x=0:y=1720:w=iw:h=280:color=black@0.6:t=fill:enable='lt(t,4)',"
                       f"drawtext=fontfile=/root/.fonts/ArchivoBlack-Regular.ttf:textfile={tf}:"
                       f"fontcolor=white:fontsize=110:x=160:y=1800:enable='lt(t,4)'")
            ff(*ins, "-t", f"{d:.3f}", "-vf", vf, *ENC, str(s))
        else:   # painel 1920x2160 no meio, fundo da cor do vídeo
            k = next(j for j, (a, b) in enumerate(trechos) if a - 0.01 <= p["ini"] <= b)
            off = p["ini"] - (trechos[k][0] - 0.2)
            # laterais = continuação da borda do próprio painel (sem emenda de cor entre o fundo e o painel)
            lados = ("[0]split=3[a][b][c];[b]crop=8:2160:0:0,boxblur=2:1:cr=0:ar=0,scale=960:2160:flags=neighbor[l];"
                     "[c]crop=8:2160:1912:0,boxblur=2:1:cr=0:ar=0,scale=960:2160:flags=neighbor[r];[l][a][r]hstack=3,setsar=1")
            ff("-ss", f"{off:.3f}", "-i", str(TMP / f"painel-{k:02d}.mp4"), "-filter_complex", lados, "-t", f"{d:.3f}", *ENC, str(s))
    (TMP / "lista.txt").write_text("".join(f"file '{x}'\n" for x in lista))
    final = OUT / f"walt-v{V}-4k.mp4"
    ff("-f", "concat", "-safe", "0", "-i", str(TMP / "lista.txt"), "-i", str(OUT / f"trilha-v{V}.wav"),
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-shortest", "-movflags", "+faststart", str(final))
    print("pronto:", final, f"{dur(final) / 60:.1f} min")

{"audio": audio, "painel": painel, "video": video}[ETAPA]()
