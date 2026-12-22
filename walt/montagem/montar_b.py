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
import functools, json, math, os, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf

W = Path(__file__).resolve().parent.parent
V, ETAPA = sys.argv[1], sys.argv[2]
PJ = Path(os.environ.get("PROJ", "/mnt/project-files/canal-walt"))
OUT = Path(os.environ.get("SAIDA", PJ / f"narracao/v{V}")); OUT.mkdir(parents=True, exist_ok=True)   # vídeos do lote: producao/videoNN
LINHAS = Path(os.environ.get("LINHAS", OUT / "linhas"))
CLIPES = PJ / "walt-clipes-videos-4-a-8"; SFX = PJ / "sfx"
TMP = Path(os.environ.get("TMP_MONT", f"/home/user/mont{V}")); TMP.mkdir(parents=True, exist_ok=True)
SR, FPS, GAP = 48000, 30, 0.45
R = W / f"video{V}"
L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
if os.environ.get("ATE"): L = L[: int(os.environ["ATE"])]   # teste curto
PLANO = json.loads((R / "montagem.json").read_text(encoding="utf-8"))
sh = lambda *a: subprocess.run(a, check=True)

def ff(*a): sh("ffmpeg", "-loglevel", "error", "-y", *a)

def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                        capture_output=True, text=True).stdout)

dur_cache = functools.lru_cache(None)(dur)
FONTE = Path.home() / ".fonts/ArchivoBlack-Regular.ttf"   # github.com/google/fonts, ofl/archivoblack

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

@functools.lru_cache(None)
def fala_clipe(c):
    """(wav 48 kHz, início, duração) do clipe do Walt sem o começo parado: entra 0,08 s antes da 1ª palavra e sai 0,3 s depois da última."""
    w = TMP / "walt" / (c.replace("/", "-") + ".wav"); w.parent.mkdir(exist_ok=True)
    if not w.exists(): ff("-i", str(clipe(c)), "-vn", "-ac", "1", "-ar", str(SR), str(w))
    a, _ = sf.read(w, dtype="float32"); h = SR // 100
    r = np.sqrt(np.mean(a[: len(a) // h * h].reshape(-1, h) ** 2, 1)); on = np.where(r > 0.08 * np.percentile(r, 98))[0]
    ini = max(0.0, on[0] / 100 - 0.08); fim = min(len(a) / SR, on[-1] / 100 + 0.3)
    return a[int(ini * SR):int(fim * SR)], round(ini, 3), round(fim - ini, 3)

def audio():
    antes = {int(k): v for k, v in PLANO.get("antes", {}).items()}      # linha -> [clipes] tocados antes dela
    lugar = {int(k): v for k, v in PLANO.get("no_lugar", {}).items()}   # linha -> [clipes] que substituem a linha
    t, tl, frases = 0.0, [], []
    for n, l in enumerate(L, 1):
        ini_linha = t
        for c in antes.get(n, []) + lugar.get(n, []):
            _, corte, d = fala_clipe(c); tl.append(dict(tipo="walt", clipe=c, corte=corte, ini=round(t, 3), dur=round(d, 3), linha=n)); t += d + 0.15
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
            a = fala_clipe(p["clipe"])[0].copy(); k = SR // 50; a[-k:] *= np.linspace(1, 0, k); por(a, p["ini"], alvo / rms(a))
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

def fundo_oficina():
    """Oficina do Walt desfocada e escura, atrás do painel e dos filmes (em vez de cor lisa)."""
    o = TMP / "fundo.png"
    if not o.exists():   # só a janela (esquerda) e as prateleiras (direita) da foto, sem o Walt no meio
        ff("-i", str(PJ / "walt-avatar/fotos-originais/walt-07.jpg"), "-filter_complex",
           "scale=1920:1080,split[a][b];[a]crop=520:1080:0:0[l];[b]crop=560:1080:1360:0[r];[l][r]hstack,scale=960:540,gblur=sigma=22,"
           "eq=brightness=-0.14:saturation=0.9,colorbalance=bs=0.10:bm=0.05,scale=3840:2160:flags=bicubic,setsar=1", "-frames:v", "1", str(o))
        ff("-i", str(o), "-vf", "crop=1920:2160:960:0", "-q:v", "2", str(TMP / "fundo-centro.jpg"))
    return o

sys.path.insert(0, str(W / "broll")); import arquivo
FILMES, LETRAS = arquivo.ler(R)      # filmes.txt e letreiros.txt: cenas de domínio público e frases ao lado

def cena_filme(n, nf, titulo, seg, qr=False):
    """Linha com filme antigo: moldura clara sobre a oficina desfocada; com letreiro, o filme vai para a esquerda e a frase entra grande à direita."""
    letra = LETRAS.get(n); w, h = (2200, 1650) if letra else (2520, 1890); x0 = 150 if letra else (3840 - w) // 2; y0 = (2160 - h) // 2
    base = seg.with_name(seg.stem + "-base.png")      # tudo o que não se mexe é desenhado uma vez só
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(fundo_oficina()).convert("RGB"); dr = ImageDraw.Draw(im); dr.rectangle((x0 - 24, y0 - 24, x0 + w + 23, y0 + h + 23), fill="#f3ead8")
    if letra:
        larg = lambda tam: max(ImageFont.truetype(str(FONTE), tam).getlength(t) for t in letra)
        tam = min(190, int(100 * 1240 / larg(100))); F = ImageFont.truetype(str(FONTE), tam); alt = int(tam * 1.3); y = 1080 - alt * len(letra) // 2
        for k, t in enumerate(letra):
            dr.text((2486, y + k * alt + 6), t, font=F, fill="#000000"); dr.text((2480, y + k * alt), t, font=F, fill="#ffd34d" if k == 0 and len(letra) > 1 else "#ffffff")
    im.save(base, compress_level=1)
    tom = FILMES[n]; livre = sum(t[2] for t in tom); alvo, partes, ins = nf / FPS, [], ["-i", str(base)]
    resto_q, resto = nf, list(tom)
    for j, (arq, ini, util) in enumerate(tom):
        # tempo dividido por igual, mas quem é curto cede a sobra aos outros; se ainda faltar, a cena fica até 1,8x mais lenta
        cota = resto_q / len(resto); outros = sum(t[2] for t in resto[1:]) * FPS
        nq = resto_q if len(resto) == 1 else round(max(min(cota, util * FPS), resto_q - outros) if livre >= alvo else resto_q * util / sum(t[2] for t in resto))
        lento = min(1.8, max(1.0, nq / FPS / util)); resto_q -= nq; resto.pop(0)
        ins += ["-ss", f"{ini:.3f}", "-t", f"{nq / FPS / lento + 0.1:.3f}", "-i", str(arq)]
        cor = "hue=s=0.12," if "PlaneTal" in str(arq) else ""     # cópia avermelhada pelo tempo
        partes.append(f"[{j + 1}]setpts=(PTS-STARTPTS)*{lento:.4f},fps={FPS},crop=iw*0.95:ih*0.93,{cor}eq=gamma=1.06:contrast=1.03,scale={w}:{h}:flags=bicubic,setsar=1,"
                      f"tpad=stop_mode=clone:stop_duration=9,trim=end_frame={nq},setpts=PTS-STARTPTS[f{j}]")
    fc = ";".join(partes) + ";" + "".join(f"[f{j}]" for j in range(len(tom))) + f"concat=n={len(tom)}:v=1[f];"
    fc += f"[0]format=yuv420p,setsar=1,loop=-1:1,setpts=N/{FPS}/TB[b];[b][f]overlay={x0}:{y0}"
    if titulo:
        tf = seg.with_name(seg.stem + "-t.txt"); tf.write_text(titulo.upper(), encoding="utf-8")
        fc += (f",drawbox=x=0:y=1720:w=iw:h=280:color=black@0.72:t=fill:enable='lt(t,4)',drawtext=fontfile={FONTE}:textfile={tf}:expansion=none:"
               f"fontcolor=white:fontsize=110:x=160:y=1800:enable='lt(t,4)'")
    if qr:      # o cartão do QR fica mais 2 s sobre o começo da linha seguinte (6 a 8 s no total)
        ins += ["-i", str(PJ / "qr-card-4k.png")]; fc += f"[v];[{len(tom) + 1}]scale=3840:2160,setsar=1,format=yuv420p[q];[v][q]overlay=0:0:enable='lt(t,2)'"
    return [*ins, "-filter_complex", fc]

def visual_de(n, eventos_palco):
    l = L[n - 1]
    if n in FILMES: return "filme"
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

def video():
    tl = json.loads((TMP / "linha_do_tempo.json").read_text()); pl = palco_linhas()
    trechos = json.loads((TMP / "painel.json").read_text()) if (TMP / "painel.json").exists() else []
    broll = {c["linha"]: c for c in json.loads((R / "broll.json").read_text())} if (R / "broll.json").exists() else {}
    extra = {int(k): v for k, v in PLANO.get("cenas_extra", {}).items()}
    seg_dir = TMP / "seg"; seg_dir.mkdir(exist_ok=True); lista = []
    ENC = ["-c:v", "libx264", "-preset", os.environ.get("PRESET", "veryfast"), "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]
    FULL = "scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,setsar=1"
    zoom = 0
    usados = {}
    for i, p in enumerate(tl):
        s = seg_dir / f"{i:04d}.mp4"; lista.append(s); d = p["dur"] if p["tipo"] == "walt" else p["dur"]
        if p["tipo"] == "walt": d = p["dur"] + 0.15
        # quadros contados na linha do tempo inteira: a imagem não escorrega em relação à voz
        nf = round((p["ini"] + d) * FPS) - round(p["ini"] * FPS); d = nf / FPS
        feito = s.exists(); final_s, s = s, s.with_name("tmp-" + s.name); titulo = None
        def grava(*a): ff(*a, "-frames:v", str(nf), *ENC, str(s)); s.replace(final_s)
        if p["tipo"] == "walt":
            if p["clipe"] in PLANO.get("qr_em", []):
                if not feito: grava("-loop", "1", "-r", str(FPS), "-i", str(PJ / "qr-card-4k.png"), "-vf", "scale=3840:2160,setsar=1")
                continue
            zoom ^= 1
            if feito: continue
            vf = FULL if not zoom else "scale=4300:-2:flags=lanczos,crop=3840:2160:(iw-3840)/2:(ih-2160)/3,setsar=1"
            grava("-ss", str(p["corte"]), "-i", str(clipe(p["clipe"])), "-vf", f"fps={FPS}," + vf + ",tpad=stop_mode=clone:stop_duration=1"); continue
        n = p["linha"]; l = L[n - 1]; tipo = visual_de(n, pl)
        m = re.search(r"\[p:\s*(PART[^\]]*)\]", l)
        if m: titulo = re.sub(r"\s{2,}", " · ", m.group(1).strip())
        if tipo == "filme":
            if not feito: grava(*cena_filme(n, nf, titulo, s, qr=i > 0 and tl[i - 1].get("clipe") in PLANO.get("qr_em", [])))
            continue
        if tipo in ("broll", "extra"):
            cand = (broll.get(n, {}).get("clipes", []) if tipo == "broll" else []) + [dict(arquivo=a) for a in extra.get(n, [])]
            cand = [c for c in cand if c.get("arquivo") and (R / c["arquivo"]).exists()]
            if not cand:   # sem cena: repete a cena anterior mais usada ainda não esgotada
                cand = [dict(arquivo=a) for a in sorted(usados, key=usados.get)][:1]
            src = [str(R / c["arquivo"]) for c in cand]
            for x in src: usados[os.path.relpath(x, R)] = usados.get(os.path.relpath(x, R), 0) + 1
            if feito: continue
            # tomadas de no máximo ~5,5 s: alterna as cenas da linha; cena repetida volta em outro ponto e mais fechada
            nt = max(1, math.ceil((d - 0.5) / 5.5)); cortes = [round(nf * j / nt) for j in range(nt + 1)]
            ins, partes, vez = [], [], {}
            for j in range(nt):
                x = src[j % len(src)]; k = vez.get(x, 0); vez[x] = k + 1; nq = cortes[j + 1] - cortes[j]
                rep = usados[os.path.relpath(x, R)] - 1 + k          # quantas vezes já apareceu no vídeo
                folga = max(0.0, dur_cache(x) - nq / FPS - 0.1); ini = folga * [0, 0.6, 0.3, 0.9][rep % 4]
                ins += ["-stream_loop", "-1", "-ss", f"{ini:.3f}", "-t", f"{nq / FPS + 0.2:.3f}", "-i", x]
                esc = ["3840:2160", "4416:2484"][rep % 2]
                partes.append(f"[{j}:v]fps={FPS},scale={esc}:force_original_aspect_ratio=increase:flags=bicubic,crop=3840:2160,setsar=1,eq=saturation=0.95:gamma=1.12,"
                              f"format=yuv420p,trim=end_frame={nq},setpts=N/{FPS}/TB[p{j}]")
            vf = ";".join(partes) + ";" + "".join(f"[p{j}]" for j in range(nt)) + f"concat=n={nt}:v=1:a=0"
            if titulo:
                tf = seg_dir / f"{i:04d}.txt"; tf.write_text(titulo.upper(), encoding="utf-8")
                vf += (f",drawbox=x=0:y=1720:w=iw:h=280:color=black@0.6:t=fill:enable='lt(t,4)',"
                       f"drawtext=fontfile={FONTE}:textfile={tf}:"
                       f"fontcolor=white:fontsize=110:x=160:y=1800:enable='lt(t,4)'")
            grava(*ins, "-filter_complex", vf)
        else:   # painel 1920x2160 no meio, sobre a oficina desfocada
            if feito: continue
            k = next(j for j, (a, b) in enumerate(trechos) if a - 0.01 <= p["ini"] <= b)
            off = p["ini"] - (trechos[k][0] - 0.2)
            grava("-i", str(fundo_oficina()), "-ss", f"{off:.3f}", "-i", str(TMP / f"painel-{k:02d}.mp4"),
                  "-filter_complex", f"[0]format=yuv420p,setsar=1,loop=-1:1,setpts=N/{FPS}/TB[b];[1]setpts=PTS-STARTPTS[p];[b][p]overlay=(W-w)/2:0:eof_action=repeat,setsar=1")
    (TMP / "lista.txt").write_text("".join(f"file '{x}'\n" for x in lista))
    final = OUT / f"walt-v{V}-4k.mp4"
    ff("-f", "concat", "-safe", "0", "-i", str(TMP / "lista.txt"), "-i", str(OUT / f"trilha-v{V}.wav"),
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-shortest", "-movflags", "+faststart", str(final))
    print("pronto:", final, f"{dur(final) / 60:.1f} min")

{"audio": audio, "painel": painel, "video": video}[ETAPA]()
