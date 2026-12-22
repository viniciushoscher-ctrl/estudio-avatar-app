#!/usr/bin/env python3
"""Montagem 4K 25 fps do Walt sem Walt novo, versão 2 (vídeos 60 e 62). Mesmas entradas do montar_b.py; o que muda:
- tudo numa grade de quadros: cada peça tem um número inteiro de quadros, então imagem e voz não se separam em 30 min;
- 25 fps, o mesmo dos clipes do Walt (sem quadro repetido);
- clipes do Walt cortados da 1ª à última palavra (sem a parte parada do começo);
- iPhone sobre a oficina desfocada, em 16:9, codificado uma vez só (render4k.js);
- legenda dividida por frase; QR fica QR_S segundos na tela, mesmo se a fala do Walt for mais curta;
- linha [b:] sem cena escolhida mostra o iPhone.

  python montar_c.py 60 audio | painel | cenas | final
Cenas: walt/videoNN/broll.json, trechos (ini, fim em s) de filmes de domínio público do archive.org em producao/cenas-arquivo/
Saída: producao/videoNN/ (trilha, .srt, MP4). Peças intermediárias em TMP_MONT (pulam se já existem).
"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import soundfile as sf

W = Path(__file__).resolve().parent.parent
V, ETAPA = sys.argv[1], sys.argv[2]
PJ = Path(os.environ.get("PROJ", "/mnt/project-files/canal-walt"))
OUT = PJ / f"producao/video{V}"; LINHAS = Path(os.environ.get("LINHAS", OUT / "linhas"))
CLIPES, SFX = PJ / "walt-clipes-videos-4-a-8", PJ / "sfx"
TMP = Path(os.environ.get("TMP_MONT", f"/home/user/mont{V}"))
for d in ("voz", "walt", "seg"): (TMP / d).mkdir(parents=True, exist_ok=True)
SR, FPS, GAP, QR_S, NP = 48000, 25, 0.45, 7.5, int(os.environ.get("PARTES", "4"))
R = W / f"video{V}"
L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
PLANO = json.loads((R / "montagem.json").read_text(encoding="utf-8"))
ANTES = {int(k): v for k, v in PLANO.get("antes", {}).items()}
LUGAR = {int(k): v for k, v in PLANO.get("no_lugar", {}).items()}
QR = set(PLANO.get("qr_em", []))
BROLL = {c["linha"]: c["clipes"][0] for c in json.loads((R / "broll.json").read_text()) if c["clipes"]} if (R / "broll.json").exists() else {}
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), "-video_track_timescale", "12800", "-an"]


def ff(*a): subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *map(str, a)], check=True)
def limpa(l): return re.sub(r"\[[^\]]*\]", "", l).strip()
def caminho(c): v, f = c.split("/"); return CLIPES / v / f"{f}-4k.mp4"


def bordas(a, pre=0.10, pos=0.20):
    """Começo e fim da fala (s), com uma folga pequena."""
    q = SR // 100; e = np.sqrt(np.mean(a[: len(a) // q * q].reshape(-1, q) ** 2, axis=1))
    on = np.where(e > 0.06 * np.percentile(e, 98))[0]
    return max(0, on[0] / 100 - pre), min(len(a) / SR, (on[-1] + 1) / 100 + pos)


def voz(n):
    """Narração crua -> 48 kHz, tom -0,7 semitom, ritmo 0,88, sem silêncio nas pontas."""
    o = TMP / "voz" / f"{n:03d}.wav"; cru = LINHAS / f"fala-{n:03d}.wav"
    if not o.exists() or o.stat().st_mtime < cru.stat().st_mtime:
        ff("-i", cru, "-af", f"rubberband=pitch={2 ** (-0.7 / 12)}:tempo=0.88:formant=preserved:pitchq=quality:window=standard", "-ar", SR, "-ac", 1, o)
    a, _ = sf.read(o, dtype="float32"); i, f = bordas(a, 0.05, 0.12)
    return a[int(i * SR): int(f * SR)]


def fala_walt(c):
    o = TMP / "walt" / (c.replace("/", "-") + ".wav")
    if not o.exists(): ff("-i", caminho(c), "-vn", "-ac", 1, "-ar", SR, o)
    a, _ = sf.read(o, dtype="float32"); i, f = bordas(a)
    return a, i, f


def audio():
    n_voz = [n for n in range(1, len(L) + 1) if n not in LUGAR]
    with ThreadPoolExecutor(4) as ex: vozes = dict(zip(n_voz, ex.map(voz, n_voz)))
    q, tl, sons, frases, srt = 0, [], [], [], []     # q = quadro atual
    textos = {f"{a[0]}/{a[1]}": a[2] for a in (r.split("\t") for r in (CLIPES / "falas-texto.tsv").read_text(encoding="utf-8").splitlines()) if len(a) == 3}
    quadros = lambda s: int(np.ceil(s * FPS))
    for n, l in enumerate(L, 1):
        ini0 = q; clipes = ANTES.get(n, []) + LUGAR.get(n, [])
        s = re.search(r"\[sfx:\s*([\w-]+)", l); efeito = s.group(1) if s else None
        for c in clipes:
            a, i, f = fala_walt(c); d = quadros(f - i + 0.12)
            tl.append(dict(tipo="qr" if c in QR else "walt", clipe=c, corte=round(i, 3), ini=q, n=d, linha=n))
            sons.append((q / FPS, a[int(i * SR): int(f * SR)])); srt.append((q / FPS, q / FPS + f - i, textos.get(c, ""))); q += d
        if n in LUGAR:
            if efeito: sons.append((ini0 / FPS, efeito))
            frases.append(dict(n=n, ini=ini0 / FPS, fim=q / FPS)); continue
        a = vozes[n]; pz = sum(float(x) for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l)); d = quadros(len(a) / SR + GAP + pz)
        tl.append(dict(tipo="linha", ini=q, n=d, linha=n)); sons.append((q / FPS, a))
        if efeito: sons.append((q / FPS, efeito))
        frases.append(dict(n=n, ini=q / FPS, fim=q / FPS + len(a) / SR)); srt.append((q / FPS, q / FPS + len(a) / SR, limpa(l))); q += d
    for k, p in enumerate(tl):                       # QR: completa QR_S segundos por cima da linha seguinte
        if p["tipo"] == "qr" and p["n"] < QR_S * FPS and k + 1 < len(tl):
            x = min(int(QR_S * FPS) - p["n"], tl[k + 1]["n"] - FPS); p["n"] += x; tl[k + 1]["ini"] += x; tl[k + 1]["n"] -= x
    tl[-1]["n"] += FPS // 2; q += FPS // 2
    assert all(a["ini"] + a["n"] == b["ini"] for a, b in zip(tl, tl[1:])) and tl[-1]["ini"] + tl[-1]["n"] == q
    (TMP / "pecas.json").write_text(json.dumps(dict(frases=frases, duracao=q / FPS)))
    (TMP / "linha_do_tempo.json").write_text(json.dumps(tl, indent=0))
    y = np.zeros(int(q / FPS * SR), dtype=np.float32)
    forte = lambda a: float(np.sqrt(np.mean(a[np.abs(a) > 0.01] ** 2))) if np.any(np.abs(a) > 0.01) else 0.1
    for t, a in sons:
        if isinstance(a, str):
            e, sr = sf.read(SFX / f"{a}.wav", dtype="float32"); assert sr == SR, a
            a = (e.mean(1) if e.ndim > 1 else e) * 0.35; t = max(0, t - 0.15)
        else: a = a * (0.08 / forte(a))
        i = int(t * SR); a = a[: len(y) - i]; y[i:i + len(a)] += a
    pico = np.max(np.abs(y)); sf.write(OUT / f"trilha-v{V}.wav", y / pico * 0.89 if pico > 0.89 else y, SR)
    ts = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x * 1000 % 1000):03d}"
    itens = []
    for i, f, txt in srt:                            # legenda: até ~80 letras por vez, tempo proporcional ao texto
        partes = []
        for fr in re.split(r"(?<=[.?!])\s+", txt):
            pal = fr.split(); atual = ""
            for w in pal:
                if len(atual) + len(w) > 80: partes.append(atual); atual = ""
                atual = (atual + " " + w).strip()
            if atual: partes.append(atual)
        junto = []
        for x in partes:
            if junto and len(junto[-1]) + len(x) < 60: junto[-1] += " " + x
            else: junto.append(x)
        tot = sum(map(len, junto)) or 1; t = i
        for x in junto: d = (f - i) * len(x) / tot; itens.append((t, t + d, x)); t += d
    (OUT / f"v{V}.srt").write_text("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{x}\n" for k, (a, b, x) in enumerate(itens, 1)), encoding="utf-8")
    print(f"{q / FPS / 60:.2f} min, {len(tl)} peças; Walt na tela {sum(p['n'] for p in tl if p['tipo'] == 'walt') / FPS:.0f} s")
    if q / FPS < 1800: print("AVISO: menos de 30 min")
    t = 0
    for f in frases:                                 # capítulos reais
        m = re.search(r"\[p:\s*([^\]]*  [^\]]*)\]", L[f["n"] - 1])
        if m: print(f"{int(f['ini'] // 60)}:{int(f['ini'] % 60):02d} {re.sub(r'  +', ' ', m.group(1))}")


def grupos():
    """Peças vizinhas do iPhone viram um trecho só; trechos longos são divididos para render em paralelo."""
    out = []
    for p in json.loads((TMP / "linha_do_tempo.json").read_text()):
        cena = p["tipo"] == "linha" and p["linha"] in BROLL
        tipo = "broll" if cena else "painel" if p["tipo"] == "linha" else p["tipo"]
        if tipo == "painel" and out and out[-1]["tipo"] == "painel" and out[-1]["n"] < 40 * FPS: out[-1]["n"] += p["n"]
        else: out.append(dict(p, tipo=tipo))
    for g in out: g["arq"] = str(TMP / "seg" / f"{g['tipo']}-{g['ini']:06d}-{g['n']}{'-' + str(BROLL[g['linha']]['id']) if g['tipo'] == 'broll' else ''}.mp4")
    return out


def fundo():
    """Oficina do Walt desfocada, sem o Walt: janela à esquerda, estante à direita; a emenda fica atrás do iPhone."""
    o = TMP / "fundo.png"
    if not o.exists():
        from PIL import Image, ImageChops, ImageFilter
        ff("-ss", 0.2, "-i", caminho("v08/fala-103"), "-vf", "scale=1920:1080", "-frames:v", 1, TMP / "oficina.png")
        im = Image.open(TMP / "oficina.png").convert("RGB")
        esq = im.crop((0, 0, 400, 720)).resize((600, 1080)).resize((800, 1080)); base = im.crop((1040, 0, 1920, 720)).resize((1320, 1080))
        q = Image.new("RGB", (1920, 1080)); q.paste(base, (600, 0)); q.paste(esq, (0, 0))
        q = q.filter(ImageFilter.GaussianBlur(PLANO.get("desfoque", 16)))
        q = ImageChops.multiply(q, Image.new("RGB", q.size, tuple(PLANO.get("cor_fundo", [150, 160, 185]))))
        q.resize((3840, 2160), Image.BICUBIC).save(o); Image.open(o).crop((960, 0, 2880, 2160)).save(TMP / "fundo-meio.png")
    return o


def painel():
    fundo()
    subprocess.run([sys.executable, str(W / "motor-iphone/painel.py"), V] + (["--pecas", str(TMP / "pecas.json")] if (TMP / "pecas.json").exists() else []), check=True)
    ev = json.loads((W / f"motor-iphone/eventos-v{V}.json").read_text())
    ev["fundo"] = f"url('file://{TMP}/fundo-meio.png') center/cover"
    faixa = "linear-gradient(90deg,rgba(8,16,32,0),rgba(8,16,32,.86) 9%,rgba(8,16,32,.86) 91%,rgba(8,16,32,0))"
    ev["card"] = faixa; ev["plano"] = 1
    for c in ev["cartoes"].values(): c.pop("fundo", None)
    arq = TMP / "eventos.json"; arq.write_text(json.dumps(ev, ensure_ascii=False))
    if os.environ.get("FOTOS"):
        subprocess.run(["node", str(W / "motor-iphone/foto.js"), str(arq), os.environ["FOTOS"], str(TMP / "foto")], check=True); return
    tar = [dict(ini=g["ini"] / FPS, n=g["n"], saida=g["arq"]) for g in grupos() if g["tipo"] == "painel"]
    (TMP / "tarefas.json").write_text(json.dumps(tar))
    subprocess.run(["node", str(W / "motor-iphone/render4k.js"), str(arq), str(TMP / "tarefas.json"), str(TMP / "fundo.png"), str(NP)],
                   check=True, env=dict(os.environ, FPS=str(FPS)))


def clarear(arq, i=0, f=None):
    """Cenas escuras sobem para um brilho médio legível em TV e celular."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(i), *(["-t", str(f - i)] if f else []), "-i", arq, "-vf", "fps=1,scale=320:-1,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"], capture_output=True, text=True).stdout
    m = np.mean([float(x) for x in re.findall(r"YAVG=([\d.]+)", r)] or [110]); m = min(max((m - 16) / 219, 0.05), 0.9)
    g = float(np.clip(np.log(m) / np.log(0.38), 1.0, 1.8))
    return f",eq=gamma={g:.2f}:contrast={1 + (g - 1) * 0.12:.2f}:saturation={0.94 + (g - 1) * 0.2:.2f}"


def cenas():
    CHEIO = "scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,setsar=1"
    fazer, lado = [], 0
    for g in grupos():
        if g["tipo"] == "painel": continue
        d, o = g["n"] / FPS, Path(g["arq"])
        if g["tipo"] == "qr": args = ["-loop", 1, "-framerate", FPS, "-i", PJ / "qr-card-4k.png", "-vf", "setsar=1"]
        elif g["tipo"] == "walt":                    # enquadramento aberto e fechado se alternam
            lado ^= 1; vf = CHEIO if lado else "scale=4300:-2:flags=lanczos,crop=3840:2160:(iw-3840)/2:(ih-2160)/3,setsar=1"
            args = ["-ss", g["corte"], "-i", caminho(g["clipe"]), "-vf", vf + ",tpad=stop_mode=clone:stop_duration=2"]
        else:
            c = BROLL[g["linha"]]; i, f = c.get("ini", 0), c.get("fim")
            if f:                                    # trecho de filme de arquivo (4:3): corta mais embaixo que em cima; plano curto vira câmera lenta
                lento = max(1.0, (d + 0.1) / (f - i))
                vf = (f"setpts={lento:.4f}*(PTS-STARTPTS),fps={FPS},hqdn3d=2:1.5:4:4,crop=iw*0.95:iw*0.95*9/16:(iw-ow)/2:(ih-oh)*0.35,"
                      "scale=3840:2160:flags=lanczos,unsharp=7:7:0.6,setsar=1" + clarear(c["arquivo"], i, f) + ",tpad=stop_mode=clone:stop_duration=2")
                args = ["-ss", i, "-t", f - i, "-i", c["arquivo"], "-vf", vf]
            else: args = ["-stream_loop", -1, "-ss", i, "-i", c["arquivo"], "-vf", f"fps={FPS}," + CHEIO + clarear(c["arquivo"])]
        if not o.exists(): fazer.append((args, g["n"], o))
    def um(x):
        args, n, o = x; tmp = o.with_suffix(".parcial.mp4"); ff(*args, *ENC, "-threads", 2, "-frames:v", n, tmp); tmp.rename(o); print(o.name, flush=True)
    with ThreadPoolExecutor(2) as ex: list(ex.map(um, fazer))


def final():
    gs = grupos(); falta = [g["arq"] for g in gs if not Path(g["arq"]).exists()]
    if falta: sys.exit(f"faltam {len(falta)} peças: {falta[:4]}")
    def nq(g): return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", g["arq"]], capture_output=True, text=True).stdout.strip().strip(","))
    with ThreadPoolExecutor(4) as ex: ruins = [(g["arq"], g["n"], k) for g, k in zip(gs, ex.map(nq, gs)) if k != g["n"]]
    if ruins: sys.exit(f"peças com quadros a mais ou a menos: {ruins}")
    (TMP / "lista.txt").write_text("".join(f"file '{g['arq']}'\n" for g in gs))
    o, loc = OUT / f"walt-v{V}-4k.mp4", TMP / f"walt-v{V}-4k.mp4"
    ff("-f", "concat", "-safe", 0, "-i", TMP / "lista.txt", "-i", OUT / f"trilha-v{V}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
       "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", SR, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", loc)
    subprocess.run(["cp", str(loc), str(o)], check=True); print("pronto:", o, f"{o.stat().st_size / 1e9:.2f} GB")


{"audio": audio, "painel": painel, "cenas": cenas, "final": final}[ETAPA]()
