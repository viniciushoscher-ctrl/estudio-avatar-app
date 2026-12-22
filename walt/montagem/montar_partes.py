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
  python montar_partes.py 74 audio     -> pós-processo da voz (tom -0,7, ritmo 0,88), linha do tempo, pecas.json, trilha.wav, legenda .srt
  python montar_partes.py 74 painel    -> telas do iPhone só nos trechos em que aparecem (painel.py --pecas, Playwright)
  python montar_partes.py 74 video     -> segmentos 4K e o MP4 final
"""
import json, os, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf

W = Path(__file__).resolve().parent.parent
V, ETAPA = sys.argv[1], sys.argv[2]
PJ = Path(os.environ.get("PROJ", "/mnt/project-files/canal-walt"))
LINHAS = Path(os.environ.get("LINHAS", PJ / f"narracao/v{V}/linhas"))
CLIPES = PJ / "walt-clipes-videos-4-a-8"; SFX = PJ / "sfx"
TMP = Path(os.environ.get("TMP_MONT", f"/home/user/mont{V}")); TMP.mkdir(parents=True, exist_ok=True)
OUT = PJ / f"narracao/v{V}"
SR, FPS, GAP = 48000, 30, 0.45
R = W / f"video{V}"
L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
if os.environ.get("ATE"): L = L[: int(os.environ["ATE"])]   # teste curto
PLANO = json.loads((R / "montagem.json").read_text(encoding="utf-8"))
CONFERE = json.loads((OUT / "confere.json").read_text()) if (OUT / "confere.json").exists() else {}
sh = lambda *a: subprocess.run(a, check=True)

def ff(*a): sh("ffmpeg", "-loglevel", "error", "-y", *a)

def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                        capture_output=True, text=True).stdout)

def voz(n):
    """fala-NNN.wav crua -> 48 kHz, tom -0,7 st, ritmo 0,88 (como no canal). Linha que saiu mais de 1 st fora do tom do Walt
    (confere.json do narrar_lote) volta para perto dele, no máximo 1,5 st, para a voz não oscilar de uma frase para outra."""
    o = TMP / "voz" / f"{n:03d}.wav"; o.parent.mkdir(exist_ok=True)
    cru = LINHAS / f"fala-{n:03d}.wav"
    if not o.exists() or o.stat().st_mtime < cru.stat().st_mtime:
        st = CONFERE.get(str(n), {}).get("st", 0.0); acerto = -np.sign(st) * min(1.5, max(0.0, abs(st) - 1.0))
        P = 2 ** ((-0.7 + acerto) / 12)
        ff("-i", str(cru), "-af", f"rubberband=pitch={P}:tempo=0.88:formant=preserved:pitchq=quality:window=standard",
           "-ar", str(SR), "-ac", "1", str(o))
    return o

def clipe(c):
    v, f = c.split("/"); return CLIPES / v / f"{f}-4k.mp4"

def aparo(c):
    """(início, duração) da fala dentro do clipe: os clipes nascem parados ~0,7 s; entra 0,08 s antes da 1ª palavra."""
    a = wav_walt(c); y, _ = sf.read(a, dtype="float32")
    q = int(0.01 * SR); e = np.sqrt(np.mean(y[: len(y) // q * q].reshape(-1, q) ** 2, axis=1)); on = np.where(e > 0.06 * e.max())[0]
    i = max(0.0, on[0] * 0.01 - 0.08); f = min(len(y) / SR, on[-1] * 0.01 + 0.22)
    vd = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", str(clipe(c))], capture_output=True, text=True).stdout)
    return round(i, 3), round(min(f, vd) - i, 3)

def wav_walt(c):
    w = TMP / "walt" / (c.replace("/", "-") + ".wav"); w.parent.mkdir(exist_ok=True)
    if not w.exists(): ff("-i", str(clipe(c)), "-vn", "-ac", "1", "-ar", str(SR), str(w))
    return w

def audio():
    antes = {int(k): v for k, v in PLANO.get("antes", {}).items()}      # linha -> [clipes] tocados antes dela
    lugar = {int(k): v for k, v in PLANO.get("no_lugar", {}).items()}   # linha -> [clipes] que substituem a linha
    t, tl, frases = 0.0, [], []
    for n, l in enumerate(L, 1):
        ini_linha = t
        for c in antes.get(n, []) + lugar.get(n, []):
            i0, d = aparo(c); tl.append(dict(tipo="walt", clipe=c, ini=round(t, 3), dur=round(d, 3), de=i0, linha=n)); t += d + 0.12
        pz = sum(float(x) for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
        if n in lugar:
            frases.append(dict(n=n, ini=round(ini_linha, 3), fim=round(t, 3))); continue
        d = dur(voz(n))
        s = re.search(r"\[sfx:\s*([\w-]+)", l)
        # a pausa vem antes da fala (dá tempo de fazer o que a linha anterior mandou), menos em "Pause here / Take your time"
        antes_pz = 0.0 if re.match(r"(\[[^\]]*\]\s*)*(Pause here|Take your time)", l) else pz
        tl.append(dict(tipo="linha", linha=n, ini=round(t, 3), fala=round(t + antes_pz, 3), dur=round(d + GAP + pz, 3), voz=round(d, 3), sfx=s.group(1) if s else None))
        frases.append(dict(n=n, ini=round(t + antes_pz, 3), fim=round(t + antes_pz + d, 3))); t += d + GAP + pz
    total = t + 1.0
    if os.environ.get("ATE"):   # teste curto: o painel exige o roteiro inteiro, o resto entra com tempo de mentira
        todas = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
        frases += [dict(n=n, ini=total + 5 * (n - len(L)), fim=total + 5 * (n - len(L)) + 4) for n in range(len(L) + 1, len(todas) + 1)]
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
            a, _ = sf.read(voz(p["linha"]), dtype="float32"); a = a.copy()
            g = int(0.015 * SR); a[:g] *= np.linspace(0, 1, g); a[-3 * g:] *= np.linspace(1, 0, 3 * g); por(a, p["fala"], alvo / rms(a))
            if p["sfx"]:
                e, sr = sf.read(SFX / f"{p['sfx']}.wav", dtype="float32")
                if e.ndim > 1: e = e.mean(1)
                por(e, max(0, p["fala"] - 0.15), 0.35)
        else:
            a, _ = sf.read(wav_walt(p["clipe"]), dtype="float32"); a = a[int(p["de"] * SR): int((p["de"] + p["dur"]) * SR)].copy()
            g = int(0.02 * SR); a[:g] *= np.linspace(0, 1, g); a[-g:] *= np.linspace(1, 0, g); por(a, p["ini"], alvo / rms(a))
    # ar da sala bem baixo o vídeo inteiro: sem ele, cada pausa vira silêncio digital e a voz parece cortada
    ruido = np.random.default_rng(7).standard_normal(20 * SR).astype(np.float32); f = np.fft.rfft(ruido); hz = np.fft.rfftfreq(len(ruido), 1 / SR)
    f *= 1 / np.sqrt(1 + (hz / 250) ** 2) * (hz > 40); ruido = np.fft.irfft(f).astype(np.float32); ruido *= 0.0007 / ruido.std()
    y += np.resize(ruido, len(y))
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
        ini = p.get("fala", p["ini"]); fim = ini + (p["voz"] if p["tipo"] == "linha" else p["dur"])
        srt.append(f"{k}\n{ts(ini)} --> {ts(fim)}\n{frase}\n"); k += 1
    (OUT / f"v{V}.srt").write_text("\n".join(srt), encoding="utf-8")
    print(f"trilha {total / 60:.1f} min, {len(tl)} peças, pecas.json gravado")

def visual_de(n, eventos_palco):
    l = L[n - 1]
    if str(n) in PLANO.get("filmes", {}): return "filme"
    if re.search(r"\[b:", l): return "broll"
    if n in PLANO.get("cenas_extra", {}): return "extra"
    a, b = eventos_palco
    return "painel" if a <= n <= b else "extra"

def palco_linhas():
    com_a = [i for i, l in enumerate(L, 1) if "[a:" in l]
    return com_a[0], com_a[-1]

def painel():
    fundo_oficina(); os.environ["FUNDO_IMG"] = str(TMP / "fundo-centro.jpg")   # o painel usa o miolo do mesmo fundo: sem borda dos lados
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

def fundo_oficina():
    """Oficina do Walt desfocada e escura, atrás do painel e dos filmes (em vez de cor lisa)."""
    o = TMP / "fundo.png"
    if not o.exists():   # só a janela (esquerda) e as prateleiras (direita) da foto, sem o Walt no meio
        ff("-i", str(PJ / "walt-avatar/fotos-originais/walt-07.jpg"), "-filter_complex",
           "scale=1920:1080,split[a][b];[a]crop=520:1080:0:0[l];[b]crop=560:1080:1360:0[r];[l][r]hstack,scale=960:540,gblur=sigma=22,"
           "eq=brightness=-0.14:saturation=0.9,colorbalance=bs=0.10:bm=0.05,scale=3840:2160:flags=bicubic,setsar=1", "-frames:v", "1", str(o))
        ff("-i", str(o), "-vf", "crop=1920:2160:960:0", "-q:v", "2", str(TMP / "fundo-centro.jpg"))
    return o

def video():
    tl = json.loads((TMP / "linha_do_tempo.json").read_text()); pl = palco_linhas()
    trechos = json.loads((TMP / "painel.json").read_text()) if (TMP / "painel.json").exists() else []
    broll = {c["linha"]: c for c in json.loads((R / "broll.json").read_text())} if (R / "broll.json").exists() else {}
    fundo_img = fundo_oficina()
    extra = {int(k): v for k, v in PLANO.get("cenas_extra", {}).items()}
    fundo = PLANO.get("fundo_painel", "#2a0d0d")
    seg_dir = TMP / "seg"; seg_dir.mkdir(exist_ok=True); lista = []
    ENC = ["-c:v", "libx264", "-preset", os.environ.get("PRESET", "veryfast"), "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]
    FULL = "scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,setsar=1"
    zoom = 0
    usados = {}
    for i, p in enumerate(tl):
        s = seg_dir / f"{i:04d}.mp4"; lista.append(s); d = p["dur"] if p["tipo"] == "walt" else p["dur"]
        prox = tl[i + 1]["ini"] if i + 1 < len(tl) else p["ini"] + p["dur"] + 1.0
        N = round(prox * FPS) - round(p["ini"] * FPS); d = N / FPS      # cada pedaço termina no quadro em que o próximo começa
        if s.exists(): continue
        titulo = None
        if p["tipo"] == "walt":
            if p["clipe"] in PLANO.get("qr_em", []):
                ff("-loop", "1", "-r", str(FPS), "-i", str(PJ / "qr-card-4k.png"), "-vf", "setsar=1", *ENC, "-frames:v", str(N), str(s)); continue
            zoom ^= 1
            vf = FULL if not zoom else "scale=4300:-2:flags=lanczos,crop=3840:2160:(iw-3840)/2:(ih-2160)/3,setsar=1"
            ff("-ss", f"{p['de']:.3f}", "-i", str(clipe(p["clipe"])), "-vf", vf + f",fps={FPS},tpad=stop_mode=clone:stop_duration=1", *ENC, "-frames:v", str(N), str(s)); continue
        n = p["linha"]; l = L[n - 1]; tipo = visual_de(n, pl)
        m = re.search(r"\[p:\s*(PART[^\]]*)\]", l)
        if m: titulo = re.sub(r"\s{2,}", " · ", m.group(1).strip())
        if tipo == "filme":      # filme antigo de domínio público numa moldura, com zoom lento, sobre a oficina desfocada
            arq, de = PLANO["filmes"][str(n)]; c = PLANO.get("filmes_corte", {}).get(arq, "crop=iw*0.94:ih*0.92")
            ff("-framerate", str(FPS), "-i", str(fundo_img), "-ss", str(de), "-t", f"{d + 1:.3f}", "-i", str(PJ / f"producao/cenas-arquivo/{arq}.mp4"),
               "-filter_complex", f"[1]setpts=PTS-STARTPTS,{c},fps={FPS},setsar=1,scale=2520:1890:flags=lanczos,zoompan=z='1+0.05*on/{N}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=2520x1890:fps={FPS},"
               f"noise=alls=5:allf=t,vignette=PI/5,pad=2580:1950:30:30:0xf3ead8,tpad=stop_mode=clone:stop_duration=1[f];[0]format=yuv420p,loop=loop=-1:size=1:start=0[b];[b][f]overlay=(W-w)/2:(H-h)/2:format=yuv420,setsar=1", *ENC, "-frames:v", str(N), str(s)); continue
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
            ff(*ins, "-t", f"{d:.3f}", "-vf", vf, *ENC, "-frames:v", str(N), str(s))
        else:   # painel 1920x2160 no meio, fundo da cor do vídeo
            k = next(j for j, (a, b) in enumerate(trechos) if a - 0.01 <= p["ini"] <= b)
            off = p["ini"] - (trechos[k][0] - 0.2)
            ff("-framerate", str(FPS), "-i", str(fundo_img), "-ss", f"{off:.3f}", "-i", str(TMP / f"painel-{k:02d}.mp4"),
               "-filter_complex", "[1]setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1[p];[0]format=yuv420p,loop=loop=-1:size=1:start=0[b];[b][p]overlay=(W-w)/2:0:format=yuv420", "-t", f"{d:.3f}", *ENC, "-frames:v", str(N), str(s))
    (TMP / "lista.txt").write_text("".join(f"file '{x}'\n" for x in lista))
    med = subprocess.run(["ffmpeg", "-i", str(OUT / f"trilha-v{V}.wav"), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    ganho = -16 - float(re.findall(r"I:\s+(-[\d.]+) LUFS", med)[-1])      # ganho fixo + limitador: o loudnorm de uma passada sobe o ruído nas pausas
    final = OUT / f"walt-v{V}-4k.mp4"
    ff("-f", "concat", "-safe", "0", "-i", str(TMP / "lista.txt"), "-i", str(OUT / f"trilha-v{V}.wav"),
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", f"volume={ganho:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=false", "-shortest", "-movflags", "+faststart", str(final))
    print("pronto:", final, f"{dur(final) / 60:.1f} min")

{"audio": audio, "painel": painel, "video": video, "fundo": fundo_oficina}[ETAPA]()
