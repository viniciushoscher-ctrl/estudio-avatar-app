#!/usr/bin/env python3
"""Fecha um roteiro escrito em walt/roteiros/fonte/vNN.txt (vídeos 75 em diante, sem falas novas do Walt na câmera).

Lê a fonte e gera, em walt/videoNN/: roteiro.txt, youtube.md, montagem.json e broll.md; e walt/motor-iphone/telas/vNN.json
(telas buscadas nos vídeos anteriores + cartões da fonte). Depois confere tudo.

Formato da fonte
  #T título   #B título B   #TH thumb   #D descrição (várias)   #S fonte | url (várias)   #H nome do 1º capítulo
  #FORMATO x  #FUNDO #rrggbb (cor atrás do painel do iPhone)
  %card id | lista  | Título | subtítulo | item; detalhe | item; detalhe ... | rod: rodapé
  %card id | msgs   | Título | etiqueta  | De > texto | ntf > texto | out > texto ... | rod: rodapé
  %card id | compara| Título | FAKE: a; b; c | REAL: a; b; c | rod: rodapé
  %card id | texto  | Título | emoji | corpo | rod: rodapé
  %card summary | lista | ...                     (a lista do resumo revela item a item)
  %tela id | {json}                               (tela própria do vídeo)
  ## comentário
  o resto: uma linha = uma fala, com as marcas do roteiro no começo. Atalhos:
    [v: hit | tipo | o que vira]  ->  [sfx: hit] [virada: tipo | o que vira]
    [c: 👵 ☕ 📱 | frase com <b>destaque</b>]       ilustração desenhada (no lugar de cena filmada); vira um cartão il1, il2...
    [walt: lugar c1 c2*] / [walt: antes c1]       clipes prontos do Walt (vXX/fala-NNN); * = cartão do QR
Uso: python3 walt/roteiros/fechar.py 77 78 ...
"""
import collections, copy, glob, json, os, re, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent; W = AQUI.parent; M = W / "motor-iphone"
sys.path.insert(0, str(M))
import painel as P
# ritmo REAL da voz já com o pós-processo (tom -0,7 st, ritmo 0,88): 1,64 s por fala + 0,31 s por palavra (vídeo 64, 22/12;
# o 74 pronto dá 1,90 + 0,30), mais 0,45 s entre falas. Não medir os wav crus da narração: eles são 12% mais curtos.
RITMO, FIXO, GAP, MINIMO = 0.31, 1.64, 0.45, 1810
CLIPE = 5.8                       # duração média de um clipe pronto do Walt
LIVRO = "https://phonesecurityguide.gumroad.com/l/phone-security-guide"
fala = lambda l: re.sub(r"\[[^\]]*\]", "", l).strip()
pausa = lambda l: sum(float(x) for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
mmss = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"

def dur(l):
    m = re.search(r"\[walt:\s*(lugar|antes)\s+([^\]]+)\]", l)
    c = len(m.group(2).split()) * (CLIPE + 0.25) if m else 0
    if m and m.group(1) == "lugar": return c
    return c + (FIXO + len(fala(l).split()) * RITMO if fala(l) else 0) + GAP + pausa(l)

def cartao(corpo, avisos):
    f = [x.strip() for x in corpo.split("|")]; cid, tipo, tit = f[:3]; r = f[3:]; c = dict(titulo=tit)
    if r and r[-1].startswith("rod:"): c["rod"] = r.pop()[4:].strip()
    par = lambda s: [x.strip() for x in s.split(";")]
    if tipo == "lista":
        c.update(tipo="lista", num=not cid.startswith("m-"), itens=[par(x) + ([""] if ";" not in x else []) for x in r[1:]])
        if r[0] and len(c["itens"]) < 7: c["sub"] = r[0]      # 7 ou 8 itens: sem subtítulo, para a letra não encolher
        if len(c["itens"]) > 8: avisos.append(f"cartão {cid}: {len(c['itens'])} itens (máximo 8)")
    elif tipo == "msgs":
        c.update(tipo="msgs", tag=r[0], msgs=[])
        for x in r[1:]:
            de, _, t = x.partition(" > ")
            c["msgs"].append(dict(txt=t, lado=de) if de in ("out", "ntf") else dict(de=de, txt=t))
    elif tipo == "compara":
        lado = lambda s, cls: dict(t=s.partition(":")[0].strip(), itens=par(s.partition(":")[2]), cls=cls)
        c.update(tipo="compara", esq=lado(r[0], "bad"), dir=lado(r[1], "good"))
    elif tipo == "texto": c.update(tipo="texto", emo=r[0], corpo=r[1])
    else: avisos.append(f"cartão {cid}: tipo '{tipo}' desconhecido")
    if cid == "summary": c["revelar"] = 0
    return cid, c

TONS = ("#5a3a12,#1c1006", "#123f4a,#06161c", "#4a1f2e,#190a10", "#2c4718,#0d1707", "#33285e,#0f0b20", "#5b4a1a,#1b1607")

def ilustra(n, emo, frase, avisos):
    """Cena desenhada: até 4 figuras grandes num chão iluminado e uma frase curta. Quatro composições que se alternam, com cores diferentes."""
    fig = emo.split()
    if len(fig) > 4: avisos.append(f"ilustração {n}: {len(fig)} figuras (máximo 4)")
    tam = {1: 620, 2: 480, 3: 370}.get(len(fig), 290); modo = n % 4; q = f"#card-il{n}"; claro = modo == 2
    tom = "radial-gradient(90% 60% at 50% 62%,{0})".format(TONS[n % len(TONS)]) if not claro else "linear-gradient(180deg,#f6ecd6,#dcc9a3)"
    letras = len(re.sub(r"<[^>]*>", "", frase)); f = 150 if letras < 28 else 126 if letras < 48 else 106
    topo_f, topo_t = ((380, 1290), (1010, 300), (430, 1330), (960, 330))[modo]
    css = (f"{q} .emo{{left:0;width:100%;margin:0;top:{topo_f}px;height:760px;line-height:760px;font-size:{tam}px;word-spacing:-50px;white-space:nowrap;"
           f"filter:drop-shadow(0 50px 40px rgba(0,0,0,.45))}}"
           f"{q} .corpo{{top:{topo_t}px;left:130px;right:130px;font:{'700' if modo % 2 else '600'} {f}px {'Georgia,serif' if modo in (1, 2) else 'Inter'};line-height:1.24;color:{'#3a2a12' if claro else '#fff'}}}"
           f"{q} .corpo b{{color:{'#a3260f' if claro else '#FFD60A'};font-weight:800}}"
           f"{q} .rod{{bottom:100px;font-size:46px;opacity:.7;{'color:#5a4420' if claro else ''}}}")
    return dict(tipo="texto", titulo=f"<style>{css}</style>", emo=" ".join(fig), corpo=frase, fundo=tom)

def estilo(cid, c):
    """Letra grande para o público 65+ e listas que cabem na tela (2160 px de altura), sem mexer no palco.html."""
    q = f"#card-{cid}"
    if c["tipo"] == "texto":
        n = len(re.sub(r"<[^>]*>", "", c["corpo"])); f = 124 if n < 45 else 104 if n < 90 else 84
        css = f"{q} .corpo{{font-size:{f}px;line-height:1.28;left:110px;right:110px}}{q} .corpo b{{font-weight:800}}"
    elif c["tipo"] == "lista":
        topo = 560 if c.get("sub") else 430; n = len(c["itens"]); h = min(300, (2160 - topo - 250) / n); vao = h * 0.13; util = h - vao
        det = any(len(i) > 1 and i[1] for i in c["itens"]); f = min(76, util * (0.30 if det else 0.36)); e = f * 0.80
        pad = max(8, (util - f * 1.22 - (e * 1.22 + 6 if det else 0)) / 2)
        css = (f"{q} li{{font-size:{f:.0f}px;padding:{pad:.0f}px 40px {pad:.0f}px 150px;margin-bottom:{vao:.0f}px;border-radius:34px;min-height:{util:.0f}px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center}}"
               f"{q} li em{{font-size:{e:.0f}px;margin-top:6px}}{q} li span{{top:{(util - 80) / 2:.0f}px}}")
    elif c["tipo"] == "msgs": css = f"{q} .bx .m{{font-size:66px}}{q} .bx .m small{{font-size:46px}}{q} .bx .tag{{font-size:48px}}"
    else: css = f"{q} .col p{{font-size:58px}}{q} .col h5{{font-size:66px}}"
    c["titulo"] = f"<style>{css}{q} .rod{{bottom:100px;font-size:50px}}</style>" + c["titulo"]

def biblioteca(v):
    """id da tela -> [(arquivo, tela)] dos outros vídeos, do mais novo para o mais velho."""
    B = collections.defaultdict(list)
    for a in sorted(glob.glob(str(M / "telas/v??.json")), reverse=True):
        if Path(a).stem == f"v{v}" or int(Path(a).stem[1:]) > 75: continue
        for k, s in json.loads(Path(a).read_text(encoding="utf-8")).get("telas", {}).items(): B[k.split("@")[0]].append((Path(a).stem, k, s))
    for k, s in json.loads((M / "telas/comum.json").read_text(encoding="utf-8"))["telas"].items(): B[k].append(("comum", k, s))
    return B

def telas(v, linhas, proprias):
    """Escolhe, para cada tela citada, a versão que tem os rótulos usados, e traz junto as telas-mãe."""
    B, quer, atual = biblioteca(v), collections.OrderedDict(), None
    quer["settings"] = set(); inicial = {}
    for l in linhas:
        for verbo, arg in re.findall(r"\[a:\s*(\w+)\s*([^\]]*)\]", l):
            arg = arg.strip()
            if verbo == "go": atual = arg; quer.setdefault(atual, set())
            elif verbo == "root": atual = "settings"
            elif verbo == "home": atual = "home"; quer.setdefault("home", set())
            elif verbo in ("hl", "on", "off", "check", "tap", "hold") and atual:
                quer[atual].add(arg)
                if verbo in ("on", "off"): inicial.setdefault((atual, arg), 0 if verbo == "on" else 1)
    out, fila = dict(proprias), [k for k in quer]
    sem = lambda x: x.split("@")[0]
    while fila:
        k = fila.pop(0)
        if k in out: continue
        cand = B.get(sem(k), [])
        if not cand: continue
        cand = sorted(cand, key=lambda c: -len(quer.get(k, set()) & set(P.rotulos(c[2]))))
        orig = cand[0][0]; s = copy.deepcopy(cand[0][2]); out[k] = s
        if s.get("de"):
            de = s["de"]; lst = de if isinstance(de[0], list) else [de]
            lst = [[sem(a), b] for a, b in lst]; s["de"] = lst if isinstance(de[0], list) else lst[0]
            for mae, rot in lst[:1] if not isinstance(de[0], list) else lst: quer.setdefault(mae, set()).add(rot); fila.append(mae)
        if s.get("alias"): s["alias"] = sem(s["alias"]); fila.append(s["alias"])
        if s.get("app"): quer.setdefault("home", set()).add(s["app"]); fila.append("home")
        for g in s.get("groups", []):
            for r in g.get("rows", []):
                if r.get("go"):
                    r["go"] = sem(r["go"])
                    if r["go"] not in quer and r["go"] not in out and not any(sem(x[1]) == r["go"] for x in B.get(r["go"], [])): r.pop("go")
                    elif r["l"] in quer.get(k, set()): quer.setdefault(r["go"], set()); fila.append(r["go"])
                    elif r["go"] not in quer: r.pop("go")
    for (k, rot), ini in inicial.items():
        for g in out.get(k, {}).get("groups", []):
            for r in g.get("rows", []):
                if r["l"] == rot and "tog" in r: r["tog"] = ini
    # a tela-mãe comum serve se ela tiver a linha; senão fica a do vídeo
    return out

def fecha(v):
    global RITMO, FIXO, GAP
    # do 95 em diante, ritmo medido nos vídeos prontos 90, 91 e 94 (motor novo): 0,316 s por palavra, já com as pausas
    RITMO, FIXO, GAP = (0.316, 0, 0) if int(v) >= 95 else (0.31, 1.64, 0.45)
    if int(v) >= 101: RITMO = 0.295      # medido no 101 (28:13) e no 102 (27:58), 25/12: ~6.200 palavras para 30 min
    if int(v) >= 108: RITMO = 0.279      # medido no 107 (6.250 palavras dariam ~29:00), 25/12: ~6.500 palavras para 30 min
    av, H, D, S, cards, prop, linhas = [], {}, [], [], {}, {}, []
    for x in (AQUI / f"fonte/v{v}.txt").read_text(encoding="utf-8").splitlines():
        x = x.strip()
        if not x or x.startswith("## "): continue
        if x.startswith("%card "): k, c = cartao(x[6:], av); cards[k] = c; continue
        if x.startswith("%tela "): k, _, j = x[6:].partition("|"); prop[k.strip()] = json.loads(j); continue
        m = re.match(r"#([A-Z]+) (.*)", x)
        if m:
            if m.group(1) == "D": D.append(m.group(2))
            elif m.group(1) == "S": S.append(m.group(2))
            else: H[m.group(1)] = m.group(2)
            continue
        x = re.sub(r"\[v:\s*(\w+)\s*\|\s*([^|\]]+?)\s*\|\s*([^\]]+)\]", r"[sfx: \1] [virada: \2 | \3]", x)
        def il(m):
            k = f"il{sum(c.startswith('il') for c in cards) + 1}"
            cards[k] = ilustra(int(k[2:]), m.group(1).strip(), m.group(2).strip(), av); return f"[a: card {k}]"
        x = re.sub(r"\[c:\s*([^|\]]+)\|([^\]]+)\]", il, x)
        linhas.append(x)
    t = ult = 0.0      # modelo Foco: nunca mais de 80 s sem uma virada com efeito (só marca, não muda a voz)
    for n, l in enumerate(linhas):
        if "[sfx:" in l: ult = t
        elif t > 180 and t - ult > 80 and fala(l) and "[walt:" not in l:
            m = re.search(r"\[p:\s*([^\]]*)\]", l); rot = re.sub(r"\s+", " ", m[1])[:50] if m else "passo novo na tela"
            linhas[n] = f"[sfx: {'whoosh' if m else 'tick'}] [virada: {'nova parte' if m else 'micro-virada'} | {rot}] " + l; ult = t
        t += dur(l)
    R = W / f"video{v}"; R.mkdir(exist_ok=True)
    (R / "roteiro.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    # plano dos clipes prontos do Walt
    plano = dict(_doc="Gerado por walt/roteiros/fechar.py a partir das marcas [walt: ...] do roteiro. antes = toca antes da linha; no_lugar = substitui a narração da linha.",
                 antes={}, no_lugar={}, qr_em=[], fundo_painel=H.get("FUNDO", "#0d1a2a"), cenas_busca={}, cenas_extra={})
    for n, l in enumerate(linhas, 1):
        for modo, cs in re.findall(r"\[walt:\s*(lugar|antes)\s+([^\]]+)\]", l):
            c = cs.split(); plano["no_lugar" if modo == "lugar" else "antes"][str(n)] = [x.rstrip("*") for x in c]
            plano["qr_em"] += [x.rstrip("*") for x in c if x.endswith("*")]
    velho = json.loads((R / "montagem.json").read_text(encoding="utf-8")) if (R / "montagem.json").exists() else {}
    for k, x in velho.items():      # guarda o que foi escolhido à mão na montagem (filmes, cortes)
        if k not in plano: plano[k] = x; av.extend(f"montagem: filme na linha {n}, que não tem [b:]" for n in (x if k == "filmes" else []) if "[b:" not in linhas[int(n) - 1])
    (R / "montagem.json").write_text(json.dumps(plano, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    T = telas(v, linhas, prop)
    grad = "radial-gradient(110% 90% at 50% 25%,{0},#05070c)".format(H.get("FUNDO", "#0d1a2a"))
    for c in cards.values():
        c.setdefault("fundo", grad); c.setdefault("rod", "Walter Harper Tips")
    for k, c in cards.items():
        if not re.fullmatch(r'il\d+', k): estilo(k, c)
    (M / f"telas/v{v}.json").write_text(json.dumps(dict(telas=T, cartoes=cards, fundo=grad), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # tempos, capítulos, cenas
    t, cap, cenas, ini = 0.0, [(0, H.get("H", "The hook"))], [], []
    for n, l in enumerate(linhas, 1):
        ini.append(t)
        m = re.search(r"\[p:\s*([^\]]+?)\s{2,}([^\]]+)\]", l)
        if m and t > 20: cap.append((t, f"{m.group(1)}: {m.group(2)}"))
        b = re.search(r"\[b:\s*([^|\]]+)\|\s*([^\]]+)\]", l)
        if b: cenas.append(f"| {n} | {mmss(t)} | {round(dur(l))} s | {b.group(1).strip()} | {b.group(2).strip()} |")
        t += dur(l)
    (R / "broll.md").write_text(f"# Vídeo {v}: cenas em vídeo (b-roll)\n\nSó fontes livres: filme antigo em domínio público (archive.org) ou licença livre (Wikimedia Commons, com crédito na descrição). Não baixar por script da Mixkit nem da Coverr. Sem cena boa, a linha pode ficar com a ilustração ou tela anterior.\n\n"
        "| Linha | Começa em | Dura | Cena | Busca |\n|---|---|---|---|---|\n" + "\n".join(cenas) + "\n", encoding="utf-8")
    fontes = "\n".join("• " + ": ".join(p.strip() for p in s.rsplit("|", 1)) for s in S)
    (R / "youtube.md").write_text(f"""# Vídeo {v} · {H.get('FORMATO', '')}

**Título:** {H['T']}

**Título B (teste):** {H['B']}

**Thumb:** {H['TH']}

**Duração estimada:** {mmss(t)} (ritmo medido na voz do vídeo 74; capítulos se acertam pelo pecas.json na montagem)

## Descrição

{chr(10).join(x + chr(10) for x in D)}
📘 My printable workbook, The Phone Security Guide, has 45 methods for your phone (iPhone and Android), in big letters, with boxes to tick: {LIVRO}

## Chapters

{chr(10).join(f"{mmss(a)} {b}" for a, b in cap)}

## 📚 Sources

{fontes}

{"Archive footage: public domain and free licenses (list the files used here). " if cenas else ""}Walt's stories are told by the channel's presenter character. Not affiliated with Apple or any company or agency named here.
""", encoding="utf-8")
    # conferências
    if t < MINIMO: av.append(f"duração {mmss(t)}: menos de 30 min (faltam ~{int((MINIMO - t) / RITMO)} palavras)")
    com_a = [i for i, l in enumerate(linhas) if "[a:" in l]; vistos = {}
    for i, l in enumerate(linhas):
        f = fala(l); n = i + 1
        if not f: av.append(f"linha {n}: sem fala")
        if not ("[b:" in l or "[walt: lugar" in l or (com_a and com_a[0] <= i <= com_a[-1])): av.append(f"linha {n}: sem imagem")
        if "[" in re.sub(r"^(\s*\[[^\]]*\])+", "", l): av.append(f"linha {n}: marca no meio da fala")
        if re.search(r"[&%/→*_#@$]|\d", f): av.append(f"linha {n}: símbolo ou algarismo na fala: {re.search(r'[&%/→*_#@$]|[0-9]+', f).group()}")
        if len(f.split()) > 68: av.append(f"linha {n}: {len(f.split())} palavras (máximo 68)")
        if re.search(r"\be-?books?\b", f, re.I): av.append(f"linha {n}: 'ebook'")
        if f in vistos and len(f) > 25: av.append(f"linha {n}: repete a linha {vistos[f]}")
        vistos[f] = n
    usados = set(re.findall(r"\[a: card ([\w-]+)", "\n".join(linhas)))
    for c in set(cards) - usados: av.append(f"cartão '{c}' não é usado")
    vir = [ini[i] for i, l in enumerate(linhas) if "[virada:" in l]
    marcos = [x for x in vir if x > 180]; ant = 180
    for x in marcos + [t]:
        if x - ant > 330: av.append(f"{mmss(ant)} a {mmss(x)}: mais de 5 min sem virada")
        ant = x
    if len(H["T"]) > 100 or len(H["B"]) > 100: av.append("título com mais de 100 letras")
    walt = [n for n, l in enumerate(linhas, 1) if "[walt:" in l]
    print(f"\n=== {v}  {len(linhas)} linhas, {sum(len(fala(l).split()) for l in linhas)} palavras, {mmss(t)}, {len(cenas)} cenas, {len(cards)} cartões, {len(T)} telas, Walt em {len(walt)} pontos, {len(vir)} viradas")
    for a in av: print("  AVISO", a)
    ok = not av
    for cmd, cwd in (([sys.executable, "painel.py", str(v)], M), ([sys.executable, str(W / "retencao/viradas.py"), str(v)], W)):
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
        for x in (r.stdout + r.stderr).splitlines():
            if "AVISO" in x and not (av and "ícone" in x) or "Error" in x: print(" ", x.strip()); ok = False
    return ok

if __name__ == "__main__":
    res = {v: fecha(v) for v in sys.argv[1:]}
    print("\nSEM AVISO:", " ".join(k for k, r in res.items() if r) or "nenhum", "| COM AVISO:", " ".join(k for k, r in res.items() if not r) or "nenhum")
    sys.exit(0 if all(res.values()) else 1)
