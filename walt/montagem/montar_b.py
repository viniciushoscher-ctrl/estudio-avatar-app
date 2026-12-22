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
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, soundfile as sf

W = Path(__file__).resolve().parent.parent
V, ETAPA = sys.argv[1], sys.argv[2]
PJ = Path(os.environ.get("PROJ", "/mnt/project-files/canal-walt"))
PROD = Path(os.environ.get("BASE", PJ / f"producao/video{V}"))
LINHAS = Path(os.environ.get("LINHAS", PROD / "linhas" if (PROD / "linhas").exists() else PJ / f"narracao/v{V}/linhas"))
CLIPES = PJ / "walt-clipes-videos-4-a-8"; SFX = PJ / "sfx"
TMP = Path(os.environ.get("TMP_MONT", f"/home/user/mont{V}")); TMP.mkdir(parents=True, exist_ok=True)
OUT = LINHAS.parent
SR, FPS, GAP = 48000, 30, 0.45
R = W / f"video{V}"
L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
if os.environ.get("ATE"): L = L[: int(os.environ["ATE"])]   # teste curto
PLANO = json.loads((R / "montagem.json").read_text(encoding="utf-8"))
sh = lambda *a: subprocess.run(a, check=True)

def ff(*a): sh("ffmpeg", "-loglevel", "error", "-y", *a)

def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                        capture_output=True, text=True).stdout)

TONS = json.loads((OUT / "tons.json").read_text()) if (OUT / "tons.json").exists() else {}
def voz(n):
    """fala-NNN.wav crua -> 48 kHz, tom -0,7 st, ritmo 0,88 (como no canal). Linha mais de 1 st fora do tom aprovado
    (tons.json do escolher_takes.py) volta para perto dele, no máximo 1,5 st, para a voz não oscilar de uma frase para outra."""
    o = TMP / "voz" / f"{n:03d}.wav"; o.parent.mkdir(exist_ok=True)
    if not o.exists():
        st = TONS.get(str(n), 0.0); P = 2 ** ((-0.7 - np.sign(st) * min(1.5, max(0.0, abs(st) - 1.0))) / 12)
        ff("-i", str(LINHAS / f"fala-{n:03d}.wav"), "-af", f"rubberband=pitch={P}:tempo=0.88:formant=preserved:pitchq=quality:window=standard",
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
        # [pausa: N] é silêncio ANTES da fala (como no painel.py): "pare e faça agora" está na linha anterior
        tl.append(dict(tipo="linha", linha=n, ini=round(t, 3), fala=round(t + pz, 3), dur=round(d + GAP + pz, 3), voz=round(d, 3), sfx=s.group(1) if s else None))
        frases.append(dict(n=n, ini=round(t + pz, 3), fim=round(t + pz + d, 3))); t += d + GAP + pz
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
            a, _ = sf.read(voz(p["linha"]), dtype="float32"); por(a, p["fala"], alvo / rms(a))
            if p["sfx"]:
                e, sr = sf.read(SFX / f"{p['sfx']}.wav", dtype="float32")
                if e.ndim > 1: e = e.mean(1)
                por(e, max(0, p["fala"] - 0.15), 0.35)
        else:
            a, _ = sf.read(wav_walt(p["clipe"]), dtype="float32"); a = a[int(p["de"] * SR): int((p["de"] + p["dur"]) * SR)].copy()
            g = int(0.02 * SR); a[:g] *= np.linspace(0, 1, g); a[-g:] *= np.linspace(1, 0, g); por(a, p["ini"], alvo / rms(a))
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
    if PLANO.get("fundo_tom"): fundo_oficina()
    if PLANO.get("laterais") is not None: os.environ["LISO"] = "1"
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
    """Oficina do Walt desfocada e escura (montagem.json: "fundo_tom" = filtro de cor, um por vídeo) atrás de tudo."""
    o = TMP / "fundo.jpg"
    if not o.exists():   # só a janela (esquerda) e as prateleiras (direita) da foto, sem o Walt no meio
        ff("-i", str(PJ / "walt-avatar/fotos-originais/walt-07.jpg"), "-filter_complex",
           "scale=1920:1080,split[a][b];[a]crop=520:1080:0:0[l];[b]crop=560:1080:1360:0[r];[l][r]hstack,scale=960:540,gblur=sigma=30,"
           + PLANO["fundo_tom"] + ",scale=3840:2160:flags=bicubic,setsar=1", "-frames:v", "1", "-q:v", "1", str(o))
        ff("-i", str(o), "-vf", "crop=1920:2160:960:0", "-q:v", "1", str(TMP / "fundo-centro.jpg"))
    os.environ["FUNDO_IMG"] = str(TMP / "fundo-centro.jpg")   # o painel usa o miolo do mesmo fundo: sem borda dos lados
    return o

def laterais(tl):
    """Formato de aula (montagem.json: "laterais": {"total": N}): o iPhone fica no meio e as laterais, antes vazias, mostram em letra
    grande a lição (esquerda) e o caminho ou o progresso (direita). Devolve {linha: png 3840x2160}."""
    cfg = PLANO.get("laterais")   # {} = só lição e caminho, sem "N de total"
    if cfg is None: return {}
    por_linha, uniq, esq, dirp, cartao = {}, {}, ("", ""), None, False
    for n, l in enumerate(L, 1):
        novo = False
        for v in re.findall(r"\[p:\s*([^\]]*)\]", l):
            if "›" in v and "  " not in v: dirp, novo = [x.strip() for x in v.split("›")], True
            else:
                a, _, b = v.partition("  "); esq, dirp, novo = (a.strip(), b.strip().lstrip("· ")), None, True
        for v in re.findall(r"\[t:\s*([^\]]*)\]", l):   # [t: linha 1 | linha 2 | direita]: letreiro lateral que não vira capítulo (abertura)
            q = [x.strip() for x in v.split("|")] + ["", ""]; esq, dirp = (q[0], q[1]), q[2] or None
        ac = re.findall(r"\[a:\s*(\w+)", l)
        if ac: cartao = ac[-1] in ("card", "reveal")
        if str(n) in PLANO.get("filmes", {}): por_linha[n] = uniq.setdefault("[null]", len(uniq)); continue
        ch = json.dumps([None if cartao else [esq, dirp]]); por_linha[n] = uniq.setdefault(ch, len(uniq))
    (TMP / "lat").mkdir(exist_ok=True)
    esc = lambda x: x.replace("&", "&amp;").replace("<", "&lt;")
    pag = []
    for ch, k in uniq.items():
        e = json.loads(ch)[0]; h = ""
        if e:
            (a, b), d = e
            m = re.search(r"\d+", a)
            if a: h += f'<div class="e"><div class="a">{esc(a)}</div><div class="b">{esc(b)}</div></div>'
            if isinstance(d, str): h += f'<div class="d"><div class="b">{esc(d)}</div></div>'
            elif d: h += '<div class="d"><div class="w">Where to tap</div>' + "".join(f'<div class="s{" u" if i == len(d) - 1 else ""}"><i>{i + 1}</i><span>{esc(x)}</span></div>' for i, x in enumerate(d)) + "</div>"
            elif m and a.lower().startswith(("lesson", str(m.group(0)))) and cfg.get("total"): h += f'<div class="d c"><div class="n">{m.group(0)}</div><div class="o">of {cfg["total"]}</div><div class="t"><u style="width:{100 * int(m.group(0)) / cfg["total"]:.1f}%"></u></div></div>'
        pag.append((k, h))
    FUNDO = f"url(file://{fundo_oficina()}) 0 0/3840px 2160px" if PLANO.get("fundo_tom") else PLANO["fundo_painel"]
    css = f"""*{{margin:0;box-sizing:border-box}}body{{width:3840px;height:2160px;background:{FUNDO};font-family:Inter;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.65);overflow:hidden}}
    .e,.d{{position:absolute;top:0;height:2160px;display:flex;flex-direction:column;justify-content:center}}.e{{left:130px;width:1130px}}.d{{left:2600px;width:1130px}}
    .a{{font:800 108px/1.1 Inter;color:#FFD60A}}.b{{font:800 148px/1.12 Inter;margin-top:36px;letter-spacing:-2px}}
    .w{{font:700 78px Inter;color:#FFD60A;margin-bottom:50px}}.s{{display:flex;gap:34px;align-items:center;margin-bottom:54px;font:700 90px/1.12 Inter}}
    .s i{{flex:none;width:124px;height:124px;border-radius:62px;background:rgba(255,255,255,.16);font:800 68px/124px Inter;text-align:center}}.s.u i{{background:#FFD60A;color:#111}}
    .c{{align-items:center}}.n{{font:800 420px/1 Inter;letter-spacing:-14px}}.o{{font:700 92px Inter;color:rgba(255,255,255,.75)}}.t{{width:640px;height:26px;border-radius:13px;background:rgba(255,255,255,.18);margin-top:60px;overflow:hidden}}.t u{{display:block;height:26px;border-radius:13px;background:#FFD60A}}"""
    (TMP / "lat/p.json").write_text(json.dumps(dict(css=css, pag=pag)))
    (TMP / "lat/r.js").write_text("""const{chromium}=require('playwright');const fs=require('fs');(async()=>{const d=JSON.parse(fs.readFileSync(__dirname+'/p.json'));
    const b=await chromium.launch();const p=await b.newPage({viewport:{width:3840,height:2160}});
    fs.writeFileSync(__dirname+'/p.html','<meta charset=utf-8><style>'+d.css+'</style><body></body>');await p.goto('file://'+__dirname+'/p.html');
    for(const[k,h]of d.pag){await p.evaluate(h=>{document.body.innerHTML=h},h);await p.evaluate(()=>document.fonts.ready);if(k<2)await p.waitForTimeout(800);await p.screenshot({path:__dirname+'/'+k+'.png'})}await b.close()})()""")
    subprocess.run(["node", str(TMP / "lat/r.js")], check=True, env={**os.environ, "NODE_PATH": os.environ.get("NODE_PATH", "/opt/node22/lib/node_modules")})
    return {n: TMP / f"lat/{k}.png" for n, k in por_linha.items()}

def video():
    tl = json.loads((TMP / "linha_do_tempo.json").read_text()); pl = palco_linhas()
    trechos = json.loads((TMP / "painel.json").read_text()) if (TMP / "painel.json").exists() else []
    broll = {c["linha"]: c for c in json.loads((R / "broll.json").read_text())} if (R / "broll.json").exists() else {}
    extra = {int(k): v for k, v in PLANO.get("cenas_extra", {}).items()}
    fundo = PLANO.get("fundo_painel", "#2a0d0d")
    seg_dir = TMP / "seg"; seg_dir.mkdir(exist_ok=True); lista = []
    ENC = ["-c:v", "libx264", "-preset", os.environ.get("PRESET", "veryfast"), "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]
    FULL = "scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,setsar=1"
    zoom = 0; LAT = laterais(tl)   # PNG decodificado uma vez só (loop) = 3x mais rápido que -loop 1
    vazio = next((LAT[k].stem for k in LAT if json.loads((TMP / "lat/p.json").read_text())["pag"][int(LAT[k].stem)][1] == ""), None)
    LARG = 1320   # com letreiro ao lado só o miolo do painel (o celular, mesmo com o zoom do foco) cobre o fundo: a letra pode ser bem maior
    usados = {}
    fila = []   # segmentos em paralelo; grava com outro nome e só renomeia no fim, para um corte no meio não deixar pedaço quebrado
    def faz(*a): fila.append(a)
    def roda(a):
        t = a[-1][:-4] + ".tmp.mp4"; ff(*a[:-1], t); os.replace(t, a[-1])
    for i, p in enumerate(tl):
        s = seg_dir / f"{i:04d}.mp4"; lista.append(s); d = p["dur"] if p["tipo"] == "walt" else p["dur"]
        # quadros contados pelo relógio da trilha: sem isso cada pedaço arredonda para cima e a imagem atrasa da voz
        fim = tl[i + 1]["ini"] if i + 1 < len(tl) else p["ini"] + d + 1.0
        nq = round(fim * FPS) - round(p["ini"] * FPS); d = nq / FPS + 0.2; NQ = ["-frames:v", str(nq)]
        if s.exists(): continue
        titulo = None
        if p["tipo"] == "walt":
            if p["clipe"] in PLANO.get("qr_em", []):
                faz("-loop", "1", "-t", f"{d:.3f}", "-i", str(PJ / "qr-card-4k.png"), "-vf", "setsar=1", *ENC, *NQ, str(s)); continue
            zoom ^= 1
            vf = FULL if not zoom else "scale=4300:-2:flags=lanczos,crop=3840:2160:(iw-3840)/2:(ih-2160)/3,setsar=1"
            faz("-ss", f"{p['de']:.3f}", "-i", str(clipe(p["clipe"])), "-vf", vf + f",fps={FPS},tpad=stop_mode=clone:stop_duration=2", *ENC, *NQ, str(s)); continue
        n = p["linha"]; l = L[n - 1]; tipo = visual_de(n, pl)
        m = re.search(r"\[p:\s*(PART[^\]]*)\]", l)
        if m: titulo = re.sub(r"\s{2,}", " · ", m.group(1).strip())
        if tipo == "filme":   # filme antigo de domínio público numa moldura, com zoom lento, sobre o fundo do vídeo
            # filmes[linha] = [arquivo, início] ou uma lista de tomadas [[arquivo, início, segundos], ...] (a última estica até o fim da fala)
            x = PLANO["filmes"][str(n)]; tom = [[*x, 0]] if isinstance(x[0], str) else x
            q = [max(1, round(k[2] * FPS)) for k in tom[:-1]]
            while sum(q) >= nq - FPS and q: q.pop()          # fala curta: corta as tomadas que não cabem
            q.append(nq - sum(q)); ins, fc = [], "[0]format=yuv420p,loop=-1:1:0[b];"
            for j, k in enumerate(q):
                arq, de = tom[j][:2]; c = PLANO.get("filmes_corte", {}).get(arq, "crop=iw*0.92:ih*0.90")
                ins += ["-ss", str(de), "-t", f"{k / FPS + 1:.3f}", "-i", str(PJ / f"producao/cenas-arquivo/{arq}.mp4")]
                fc += (f"[{j + 1}]setpts=PTS-STARTPTS,{c},fps={FPS},setsar=1,scale=2520:1890:flags=lanczos,zoompan=z='1+0.05*on/{k}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=2520x1890:fps={FPS},"
                       f"format=yuv420p,tpad=stop_mode=clone:stop_duration=30,trim=end_frame={k},setpts=PTS-STARTPTS[f{j}];")
            fc += "".join(f"[f{j}]" for j in range(len(q))) + f"concat=n={len(q)}:v=1,noise=alls=5:allf=t,vignette=PI/5,pad=2580:1950:30:30:0xf3ead8[f];[b][f]overlay=(W-w)/2:(H-h)/2,setsar=1"
            faz("-framerate", str(FPS), "-i", str(LAT[n]), *ins, "-filter_complex", fc, *ENC, *NQ, str(s)); continue
        if tipo in ("broll", "extra"):
            cand = (broll.get(n, {}).get("clipes", []) if tipo == "broll" else []) + [dict(arquivo=a) for a in extra.get(n, [])]
            cand = [c for c in cand if c.get("arquivo") and (R / c["arquivo"]).exists()]
            if not cand:   # sem cena: repete a cena anterior mais usada ainda não esgotada
                cand = [dict(arquivo=a) for a in sorted(usados, key=usados.get)][:1]
            src = [str(R / c["arquivo"]) for c in cand[:2]]
            for x in src: usados[os.path.relpath(x, R)] = usados.get(os.path.relpath(x, R), 0) + 1
            ins = []; [ins.extend(["-stream_loop", "-1", "-i", x]) for x in src[:1]]
            vf = FULL + f",eq=saturation=0.92:gamma={PLANO.get('gamma_cenas', 1)}"
            if titulo:
                tf = seg_dir / f"{i:04d}.txt"; tf.write_text(titulo.upper(), encoding="utf-8")
                vf += (f",drawbox=x=0:y=1720:w=iw:h=280:color=black@0.6:t=fill:enable='lt(t,4)',"
                       f"drawtext=fontfile=/root/.fonts/ArchivoBlack-Regular.ttf:textfile={tf}:"
                       f"fontcolor=white:fontsize=110:x=160:y=1800:enable='lt(t,4)'")
            faz(*ins, "-t", f"{d:.3f}", "-vf", vf, *ENC, *NQ, str(s))
        else:   # painel 1920x2160 no meio, fundo da cor do vídeo
            k = next(j for j, (a, b) in enumerate(trechos) if a - 0.01 <= p["ini"] <= b)
            off = p["ini"] - (trechos[k][0] - 0.2)
            base = ["-framerate", str(FPS), "-i", str(LAT[n])] if LAT else ["-f", "lavfi", "-i", f"color=c={fundo}:s=3840x2160:r={FPS}"]
            T = f"(t+{p['ini']:.3f})"   # deriva leve do celular (nunca parado), contínua entre os pedaços
            mov = "(W-w)/2:0" if PLANO.get("fundo_tom") else f"x='(W-w)/2+14*sin({T}*0.449+1.3)':y='10*sin({T}*0.661)'" if LAT else "(W-w)/2:0"
            faz(*base, "-ss", f"{off:.3f}", "-i", str(TMP / f"painel-{k:02d}.mp4"),
               "-filter_complex", ("[0]format=yuv420p,loop=-1:1:0[b];" + f"[1]setpts=PTS-STARTPTS,crop={LARG if LAT[n].stem != vazio else 1920}:2160[c];[b][c]" if LAT else "[1]setpts=PTS-STARTPTS[c];[0][c]") + f"overlay={mov}:eof_action=repeat", *ENC, *NQ, str(s))
    with ThreadPoolExecutor(int(os.environ.get("JUNTOS", "3"))) as ex:
        for k, _ in enumerate(ex.map(roda, fila), 1):
            if k % 20 == 0: print(f"{k}/{len(fila)} segmentos", flush=True)
    (TMP / "lista.txt").write_text("".join(f"file '{x}'\n" for x in lista))
    final = OUT / f"walt-v{V}-4k.mp4"
    ff("-f", "concat", "-safe", "0", "-i", str(TMP / "lista.txt"), "-i", str(OUT / f"trilha-v{V}.wav"),
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-shortest", "-movflags", "+faststart", str(final))
    print("pronto:", final, f"{dur(final) / 60:.1f} min")

{"audio": audio, "painel": painel, "video": video}[ETAPA]()
