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
import numpy as np, soundfile as sf

W = Path(__file__).resolve().parent.parent
V, ETAPA = sys.argv[1], sys.argv[2]
PJ = Path(os.environ.get("PROJ", "/mnt/project-files/canal-walt"))
PROD = PJ / f"producao/video{V}"      # pasta nova; o 74 ficou em narracao/v74
OUT = PROD if PROD.exists() else PJ / f"narracao/v{V}"
LINHAS = Path(os.environ.get("LINHAS", OUT / "linhas"))
CLIPES = PJ / "walt-clipes-videos-4-a-8"; SFX = PJ / "sfx"
TMP = Path(os.environ.get("TMP_MONT", f"/home/user/mont{V}")); TMP.mkdir(parents=True, exist_ok=True)
SR, FPS, GAP = 48000, 30, 0.45
FONTE = os.environ.get("FONTE", "/root/.fonts/ArchivoBlack-Regular.ttf")
R = W / f"video{V}"
L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
if os.environ.get("ATE"): L = L[: int(os.environ["ATE"])]   # teste curto
PLANO = json.loads((R / "montagem.json").read_text(encoding="utf-8"))
sh = lambda *a: subprocess.run(a, check=True)

def ff(*a):      # grava com outro nome e troca no fim: se cair no meio, não sobra pedaço pela metade
    o = Path(a[-1]); t = o.with_name("_" + o.name); sh("ffmpeg", "-loglevel", "error", "-y", *a[:-1], str(t)); t.replace(o)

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

def wav_walt(c):
    w = TMP / "walt" / (c.replace("/", "-") + ".wav"); w.parent.mkdir(exist_ok=True)
    if not w.exists(): ff("-i", str(clipe(c)), "-vn", "-ac", "1", "-ar", str(SR), str(w))
    return w

def inicio_fala(c):
    """segundos parados no começo do clipe (LongCat nasce parado ~0,6 s): entra 0,08 s antes da 1ª palavra"""
    a, _ = sf.read(wav_walt(c), dtype="float32"); e = np.abs(a)
    j = int(np.argmax(e > max(0.02, e.max() * 0.08)))
    return max(0.0, round(j / SR - 0.08, 3))

def audio():
    antes = {int(k): v for k, v in PLANO.get("antes", {}).items()}      # linha -> [clipes] tocados antes dela
    lugar = {int(k): v for k, v in PLANO.get("no_lugar", {}).items()}   # linha -> [clipes] que substituem a linha
    t, tl, frases = 0.0, [], []
    for n, l in enumerate(L, 1):
        # [pausa: s] vem ANTES da fala: a peça anterior fica na tela mais esse tempo
        pz = sum(float(x) for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
        if pz and tl: tl[-1]["dur"] = round(tl[-1]["dur"] + pz, 3); t += pz
        ini_linha = t
        s = re.search(r"\[sfx:\s*([\w-]+)", l); efeito = s.group(1) if s else None
        for c in antes.get(n, []) + lugar.get(n, []):
            o = inicio_fala(c); d = dur(clipe(c)) - o
            tl.append(dict(tipo="walt", clipe=c, ini=round(t, 3), dur=round(d, 3), linha=n, off=o)); t += d + 0.25
        if n in lugar:
            next(p for p in tl if p["linha"] == n and p["ini"] >= round(ini_linha, 3))["sfx"] = efeito
            frases.append(dict(n=n, ini=round(ini_linha, 3), fim=round(t, 3))); continue
        d = dur(voz(n))
        tl.append(dict(tipo="linha", linha=n, ini=round(t, 3), dur=round(d + GAP, 3), voz=round(d, 3), sfx=efeito))
        frases.append(dict(n=n, ini=round(t, 3), fim=round(t + d, 3))); t += d + GAP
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
            a, _ = sf.read(voz(p["linha"]), dtype="float32"); por(a, p["ini"], alvo / rms(a))
        else:
            a, _ = sf.read(wav_walt(p["clipe"]), dtype="float32"); a = a[int(p.get("off", 0) * SR):]; por(a, p["ini"], alvo / rms(a))
        if p.get("sfx"):
            e, sr = sf.read(SFX / f"{p['sfx']}.wav", dtype="float32")
            if e.ndim > 1: e = e.mean(1)
            por(e, max(0, p["ini"] - 0.15), 0.35)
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

_b = R / "broll.json"
COM_CENA = {int(k) for k in PLANO.get("cenas_extra", {})} | ({c["linha"] for c in json.loads(_b.read_text()) if c["clipes"]} if _b.exists() else set())

def clareia(arq):
    """Cena escura fica mais clara (gama até 1,7): o público 65+ precisa enxergar."""
    q = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", "1", "-i", arq, "-frames:v", "1", "-vf", "scale=64:36,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    m = np.frombuffer(q, np.uint8).mean() / 255 if q else 0.4
    g = min(1.7, np.log(max(m, 0.05)) / np.log(0.36)) if m < 0.36 else 1.0
    return f",eq=gamma={g:.2f}" if g > 1.05 else ""

def visual_de(n, eventos_palco):
    l = L[n - 1]
    if str(n) in PLANO.get("filmes", {}): return "filme"
    if re.search(r"\[b:", l) and _b.exists(): return "broll"   # sem broll.json (Mixkit fora), a linha vai para as telas
    if n in COM_CENA: return "extra"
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
    broll = {c["linha"]: c for c in json.loads((R / "broll.json").read_text())} if (R / "broll.json").exists() else {}
    extra = {int(k): v for k, v in PLANO.get("cenas_extra", {}).items()}
    for n, c in broll.items():       # cenas da Coverr (coverr.py baixa): linhas sem [b:] mas com cena escolhida
        if n <= len(L) and "[b:" not in L[n - 1]: extra.setdefault(n, [k["arquivo"] for k in c["clipes"] if k.get("arquivo")])
    fundo = PLANO.get("fundo_painel", "#2a0d0d")
    seg_dir = TMP / "seg"; seg_dir.mkdir(exist_ok=True); lista = []
    ENC = ["-c:v", "libx264", "-preset", os.environ.get("PRESET", "veryfast"), "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]
    FULL = "scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,setsar=1"
    zoom = 0
    usados = {}
    for i, p in enumerate(tl):
        s = seg_dir / f"{i:04d}.mp4"; lista.append(s); 
        fim = tl[i + 1]["ini"] if i + 1 < len(tl) else p["ini"] + p["dur"] + 1.0
        nf = round(fim * FPS) - round(p["ini"] * FPS); d = nf / FPS + 0.5     # nf quadros exatos: a soma acompanha a trilha
        if os.environ.get("FATIA"):      # FATIA=0/4: processos em paralelo, cada um com a sua parte
            a_, b_ = map(int, os.environ["FATIA"].split("/"))
            if i % b_ != a_: continue
        if s.exists(): continue
        titulo = None
        if p["tipo"] == "walt":
            if p["clipe"] in PLANO.get("qr_em", []):
                ff("-loop", "1", "-t", f"{d:.3f}", "-i", str(PJ / "qr-card-4k.png"), "-vf", "setsar=1", *ENC, "-frames:v", str(nf), str(s)); continue
            zoom = sum(q["tipo"] == "walt" for q in tl[: i + 1]) % 2
            vf = FULL if not zoom else "scale=4300:-2:flags=lanczos,crop=3840:2160:(iw-3840)/2:(ih-2160)/3,setsar=1"
            ff("-ss", f"{p.get('off', 0):.3f}", "-i", str(clipe(p["clipe"])), "-vf", vf + ",tpad=stop_mode=clone:stop_duration=8", *ENC, "-frames:v", str(nf), str(s)); continue
        n = p["linha"]; l = L[n - 1]; tipo = visual_de(n, pl)
        m = re.search(r"\[p:\s*(PART[^\]]*)\]", l)
        if m: titulo = re.sub(r"\s{2,}", " · ", m.group(1).strip())
        if tipo == "filme":      # filmes antigos de domínio público (archive.org) numa moldura, com zoom lento, sobre a oficina desfocada
            fs = PLANO["filmes"][str(n)]; fs = fs if isinstance(fs[0], list) else [fs]
            cortes = [round(nf * j / len(fs)) for j in range(len(fs) + 1)]; ins, fc = [], ""
            for j, (arq, de) in enumerate(fs):
                q = cortes[j + 1] - cortes[j]
                ins += ["-ss", str(de), "-t", f"{q / FPS + 1:.3f}", "-i", str(PJ / f"producao/cenas-arquivo/{arq}.mp4")]
                fc += (f"[{j + 1}]setpts=PTS-STARTPTS,crop=iw*0.94:ih*0.92,fps={FPS},setsar=1,scale=2520:1890:flags=lanczos,"
                       f"zoompan=z='1+0.05*on/{q}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=2520x1890:fps={FPS},"
                       f"tpad=stop_mode=clone:stop_duration=2,trim=end_frame={q},setsar=1,setpts=PTS-STARTPTS[f{j}];")
            arq = W / f"motor-iphone/fundo-v{V}.mp4"
            tras = ["-stream_loop", "-1", "-i", str(arq)] if arq.exists() else ["-f", "lavfi", "-i", f"color=c={fundo}:s=3840x2160:r={FPS}"]
            fc += "".join(f"[f{j}]" for j in range(len(fs))) + f"concat=n={len(fs)}:v=1,noise=alls=5:allf=t,vignette=PI/5,pad=2580:1950:30:30:0xf3ead8[f];[0][f]overlay=(W-w)/2:(H-h)/2,setsar=1"
            texto = PLANO.get("letreiro", {}).get(str(n)) or (titulo or "").upper()
            if texto:
                tf = seg_dir / f"{i:04d}.txt"; tf.write_text(texto, encoding="utf-8")
                ate = "" if str(n) in PLANO.get("letreiro", {}) else ":enable='lt(t,4)'"
                fc += f",drawbox=x=0:y=1660:w=iw:h=340:color=black@0.7:t=fill{ate},drawtext=fontfile={FONTE}:textfile={tf}:fontcolor=white:fontsize=130:line_spacing=24:x=(w-text_w)/2:y=1660+(340-text_h)/2{ate}"
            ff(*tras, *ins, "-filter_complex", fc + "[v]", "-map", "[v]", *ENC, "-frames:v", str(nf), str(s)); continue
        if tipo in ("broll", "extra"):
            cand = (broll.get(n, {}).get("clipes", []) if tipo == "broll" else []) + [dict(arquivo=a) for a in extra.get(n, [])]
            cand = [c for c in cand if c.get("arquivo") and (R / c["arquivo"]).exists()]
            if not cand:   # sem cena: cartão com a frase principal da linha, letra grande (público 65+)
                frase = re.split(r"(?<=[.?!])\s", re.sub(r"\[[^\]]*\]", "", l).strip())[0]
                linhas_txt, cur = [], ""
                for w in frase.split():
                    if len(cur) + len(w) > 26: linhas_txt.append(cur.strip()); cur = ""
                    cur += w + " "
                linhas_txt.append(cur.strip())
                tf = seg_dir / f"{i:04d}-cartao.txt"; tf.write_text("\n".join(linhas_txt[:5]), encoding="utf-8")
                # 1080p com zoom lento (1,00 -> ~1,05) e depois 4K: barato e não fica parado
                vf = (f"drawtext=fontfile={FONTE}:textfile={tf}:fontcolor=white:fontsize=78:line_spacing=22:x=(w-text_w)/2:y=(h-text_h)/2")
                if titulo:
                    tt = seg_dir / f"{i:04d}.txt"; tt.write_text(titulo.upper(), encoding="utf-8")
                    vf += (f",drawbox=x=0:y=860:w=iw:h=140:color=black@0.6:t=fill:enable='lt(t,4)',"
                           f"drawtext=fontfile={FONTE}:textfile={tt}:fontcolor=white:fontsize=55:x=80:y=900:enable='lt(t,4)'")
                vf += f",zoompan=z='1+0.05*on/{max(nf, 1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps={FPS},scale=3840:2160:flags=lanczos"
                fundo_c = PLANO.get("fundo_cartao", fundo)
                ff("-f", "lavfi", "-i", f"gradients=s=1920x1080:c0={fundo_c}:c1=#000000:x0=0:y0=0:x1=1920:y1=1080:r={FPS}:speed=0.002",
                   "-vf", vf, *ENC, "-frames:v", str(nf), str(s))
                continue
            src = [str(R / c["arquivo"]) for c in cand[:4]]
            for x in src: usados[os.path.relpath(x, R)] = usados.get(os.path.relpath(x, R), 0) + 1
            ins, k = [], len(src)      # várias cenas na mesma linha: corte seco, tempo dividido por igual
            cortes = [round(nf * j / k) for j in range(k + 1)]
            for x in src: ins += ["-stream_loop", "-1", "-i", x]
            vf = "eq=saturation=0.92"
            if titulo:
                tf = seg_dir / f"{i:04d}.txt"; tf.write_text(titulo.upper(), encoding="utf-8")
                vf += (f",drawbox=x=0:y=1720:w=iw:h=280:color=black@0.6:t=fill:enable='lt(t,4)',"
                       f"drawtext=fontfile={FONTE}:textfile={tf}:"
                       f"fontcolor=white:fontsize=110:x=160:y=1800:enable='lt(t,4)'")
            letra = PLANO.get("letreiro", {}).get(str(n))
            if letra:        # texto fixo embaixo durante a linha (ex.: telefone de ajuda)
                tl_ = seg_dir / f"{i:04d}-l.txt"; tl_.write_text(letra, encoding="utf-8")
                vf += (f",drawbox=x=0:y=1660:w=iw:h=340:color=black@0.7:t=fill,drawtext=fontfile={FONTE}:textfile={tl_}:"
                       f"fontcolor=white:fontsize=130:line_spacing=24:x=(w-text_w)/2:y=1660+(340-text_h)/2")
            claro = [clareia(x) for x in src]
            fc = "".join(f"[{j}:v]setpts=PTS-STARTPTS,fps={FPS},{FULL}{claro[j]},trim=end_frame={cortes[j + 1] - cortes[j]},setpts=PTS-STARTPTS[c{j}];" for j in range(k))
            fc += "".join(f"[c{j}]" for j in range(k)) + f"concat=n={k}:v=1,{vf}[v]"
            ff(*ins, "-filter_complex", fc, "-map", "[v]", *ENC, "-frames:v", str(nf), str(s))
        else:   # painel 1920x2160 no meio, fundo da cor do vídeo
            k = next(j for j, (a, b) in enumerate(trechos) if a - 0.01 <= p["ini"] <= b)
            off = p["ini"] - (trechos[k][0] - 0.2)
            arq = W / f"motor-iphone/fundo-v{V}.mp4"      # fundo_oficina.py: mesma imagem atrás do celular, sem emenda
            tras = ["-stream_loop", "-1", "-i", str(arq)] if arq.exists() else ["-f", "lavfi", "-i", f"color=c={fundo}:s=3840x2160:r={FPS}"]
            ff(*tras, "-ss", f"{off:.3f}", "-i", str(TMP / f"painel-{k:02d}.mp4"),
               "-filter_complex", "[0]setpts=PTS-STARTPTS[t];[1]setpts=PTS-STARTPTS[p];[t][p]overlay=(W-w)/2:0:eof_action=repeat"   # sem isso o 1º quadro sai sem o celular
               , *ENC, "-frames:v", str(nf), str(s))
    (TMP / "lista.txt").write_text("".join(f"file '{x}'\n" for x in lista))
    if os.environ.get("FATIA"): return
    final = OUT / f"walt-v{V}-4k.mp4"
    ff("-f", "concat", "-safe", "0", "-i", str(TMP / "lista.txt"), "-i", str(OUT / f"trilha-v{V}.wav"),
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-shortest", "-movflags", "+faststart", str(final))
    print("pronto:", final, f"{dur(final) / 60:.1f} min")

{"audio": audio, "painel": painel, "video": video}[ETAPA]()
