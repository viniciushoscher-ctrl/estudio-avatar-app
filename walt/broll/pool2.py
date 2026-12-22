"""Cenas Mixkit SEM abrir a página de cada clipe: a página de busca traz, nos dados estruturados (JSON-LD) de cada
# NÃO USAR (22/12/2026): os termos da Mixkit (item 9.10) proíbem baixar em massa por script. Mantido só como registro.
clipe, "copyrightNotice": "Free" ou "Mixkit Restricted License". Só aceita "Free" (licença videoFree: uso comercial
e YouTube, sem crédito). Poucas buscas amplas (cache em /tmp/mixkit-cache), escolha pelo nome, reuso longe (12+ cenas).
  SO_CACHE=1 python pool2.py 74     # não pede nada à Mixkit, usa só as buscas já guardadas
  PAUSA=30 python pool2.py 74       # busca os temas que faltam, devagar"""
import json, os, re, subprocess, sys, hashlib
from pathlib import Path
sys.argv, V = sys.argv[:1], sys.argv[1]
import broll as B
TEMAS = os.environ.get("TEMAS", "phone,smartphone,mobile phone,texting,typing,recording,worried,bar,cafe,city,street,old man,"
        "grandmother,laptop,credit card,airport,police,family,kitchen,money").split(",")
def pagina(url):
    c = B.CACHE / hashlib.md5(url.encode()).hexdigest()
    if c.exists(): return c.read_text()
    return "" if os.environ.get("SO_CACHE") else B.get(url)
RX = re.compile(r'\{"@type":"VideoObject","@id":"https://mixkit.co/free-stock-video/([a-z0-9-]+)-(\d+)/#video","name":"([^"]*)"(?:,"description":"(?:[^"\\]|\\.)*")?,"copyrightNotice":"([^"]*)","isAccessibleForFree":\w+,"license":"([^"]*)"')
pool = {}
for t in TEMAS:
    slug = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    for url in (f"https://mixkit.co/free-stock-video/{slug}/", f"https://mixkit.co/free-stock-video/discover/{slug}/"):
        h = pagina(url)
        for m in RX.finditer(h):
            nome, cid, titulo, aviso, lic = m.groups()
            if aviso == "Free" and lic.endswith("#videoFree"):
                pool.setdefault(cid, dict(nome=nome, titulo=titulo, pagina=f"https://mixkit.co/free-stock-video/{nome}-{cid}/"))
        if h: break
    print("tema", t, len(pool), flush=True)
for c in B.CACHE.iterdir():   # também tudo o que já está no cache (páginas de clipe trazem clipes relacionados)
    for m in RX.finditer(c.read_text(errors="ignore")):
        nome, cid, titulo, aviso, lic = m.groups()
        if aviso == "Free" and lic.endswith("#videoFree"):
            pool.setdefault(cid, dict(nome=nome, titulo=titulo, pagina=f"https://mixkit.co/free-stock-video/{nome}-{cid}/"))
print("clipes Free no total:", len(pool), flush=True)
R = B.W / f"video{V}"; L = [l for l in (R / "roteiro.txt").read_text().splitlines() if l.strip()]
raiz = lambda w: re.sub(r"(ing|es|s|ed)$", "", w)
PARE = set("a an the of on in at with to and or his her their someone person close up close-up into from out".split())
pal = lambda s: {raiz(w) for w in re.findall(r"[a-z]+", s.lower()) if w not in PARE and len(w) > 2}
ultimo, cenas = {}, []
M = json.loads((R / "montagem.json").read_text()) if (R / "montagem.json").exists() else {}
alvos = []
for n, l in enumerate(L, 1):
    m = re.search(r"\[b:\s*([^|\]]+)\|\s*([^\]]*)\]", l)
    if m: alvos.append((n, m.group(1).strip(), [t.strip() for t in m.group(2).split(",") if t.strip()]))
    elif str(n) in M.get("cenas_busca", {}): alvos.append((n, M["cenas_busca"][str(n)], []))
for n, desc, tags in alvos:
    alvo = pal(desc) | pal(" ".join(tags))
    nota = sorted(((len(alvo & pal(v["titulo"])) + 0.5 * len(pal(" ".join(tags)) & pal(v["titulo"])) - (0.6 if cid in ultimo else 0), cid)
                   for cid, v in pool.items() if len(cenas) - ultimo.get(cid, -99) > 12), reverse=True)
    MIN = float(os.environ.get("MIN_NOTA", "1"))   # abaixo disso a linha fica sem cena (vira cartão de texto): cena errada é pior
    esc = [dict(id=c, nome=pool[c]["nome"], pagina=pool[c]["pagina"], licenca="Free (JSON-LD da busca)") for s, c in nota[:1] if s >= MIN]
    for c in esc: ultimo[c["id"]] = len(cenas)
    cenas.append(dict(linha=n, desc=desc, tags=tags, clipes=esc))
    print(n, desc[:50], "->", pool[esc[0]["id"]]["titulo"] if esc else "FALTA", flush=True)
(R / "broll").mkdir(exist_ok=True)
CEN = Path("/mnt/project-files/canal-walt/producao/cenas"); CEN.mkdir(parents=True, exist_ok=True)
ind = CEN / "indice.tsv"
ja = set(x.split("\t")[0] for x in ind.read_text().splitlines()[1:]) if ind.exists() else set()
for c in cenas:
    for k in c["clipes"]:
        dst = R / "broll" / f"{k['id']}.mp4"; comum = CEN / f"{k['id']}.mp4"
        if not dst.exists() and comum.exists(): dst.symlink_to(comum)
        if not dst.exists():
            for res in ("2160", "1080", "720"):
                url = f"https://assets.mixkit.co/videos/{k['id']}/{k['id']}-{res}.mp4"
                if B.head_ok(url): subprocess.run(["curl", "-s", "-m", "600", "-o", str(dst), url]); k["res"] = res; break
        if dst.exists(): k["arquivo"] = f"broll/{k['id']}.mp4"
        if dst.exists() and k["id"] not in ja and not comum.exists():
            subprocess.run(["cp", str(dst.resolve()), str(comum)])
            with ind.open("a") as f: f.write(f"{k['id']}\t{k['nome']}\t{k['pagina']}\t{k['licenca']}\n")
            ja.add(k["id"])
(R / "broll.json").write_text(json.dumps([c for c in cenas if "[b:" in L[c["linha"] - 1]], ensure_ascii=False, indent=1))
M["cenas_extra"] = {str(c["linha"]): [k["arquivo"] for k in c["clipes"] if k.get("arquivo")] for c in cenas if "[b:" not in L[c["linha"] - 1]}
(R / "montagem.json").write_text(json.dumps(M, ensure_ascii=False, indent=1))
print("cenas", len(cenas), "com clipe", sum(1 for c in cenas if any(k.get("arquivo") for k in c["clipes"])), "clipes únicos", len({k["id"] for c in cenas for k in c["clipes"]}))
