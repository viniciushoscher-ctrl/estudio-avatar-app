"""Cenas em vídeo com MENOS pedidos à Mixkit (que bloqueia quem pede muito): busca ~30 temas amplos,
# NÃO USAR (22/12/2026): os termos da Mixkit (item 9.10) proíbem baixar em massa por script. Mantido só como registro.
escolhe para cada linha [b:] o clipe cujo nome mais combina com a cena (sem repetir), confere a licença
(videoFree) só dos escolhidos e baixa. Escreve walt/videoNN/broll.json no mesmo formato do broll.py.
  PAUSA=15 python pool.py 74"""
import json, re, subprocess, sys
sys.argv, V = sys.argv[:1], sys.argv[1]
import broll as B
import os
TEMAS = [t.strip() for t in os.environ["TEMAS"].split(",")] if os.environ.get("TEMAS") else ["phone", "smartphone", "mobile phone", "texting", "bar", "night city", "street", "cafe", "old man", "grandmother",
         "laptop", "credit card", "airport", "police", "family", "kitchen", "money"]
MAXV = int(os.environ.get("MAXV", "40"))   # no máximo tantos clipes conferidos; depois reusa (longe da última vez)
VER = {}   # cid -> pagina dos já conferidos como videoFree
R = B.W / f"video{V}"; L = [l for l in (R / "roteiro.txt").read_text().splitlines() if l.strip()]
pool = {}
for t in TEMAS:
    for cid, nome in B.busca(t): pool.setdefault(cid, nome)
    print("tema", t, len(pool), flush=True)
raiz = lambda w: re.sub(r"(ing|es|s|ed)$", "", w)
PARE = set("a an the of on in at with to and or his her their someone person close up close-up into from out".split())
pal = lambda s: {raiz(w) for w in re.findall(r"[a-z]+", s.lower()) if w not in PARE and len(w) > 2}
usados, cenas = set(), []
for n, l in enumerate(L, 1):
    m = re.search(r"\[b:\s*([^|\]]+)\|\s*([^\]]*)\]", l)
    if not m: continue
    desc, tags = m.group(1).strip(), [t.strip() for t in m.group(2).split(",") if t.strip()]
    alvo = pal(desc) | pal(" ".join(tags)) | pal(" ".join(tags))
    nota = sorted(((len(alvo & pal(nome)) + 0.5 * len(pal(" ".join(tags)) & pal(nome)), cid) for cid, nome in pool.items()
                  if cid not in usados), reverse=True)
    esc = []
    if len(VER) < MAXV:
        for s, cid in nota[:6]:
            lic, pag = B.licenca(cid, pool[cid])
            if lic == "videoFree":
                esc.append(dict(id=cid, nome=pool[cid], pagina=pag)); usados.add(cid); VER[cid] = (pag, len(cenas)); break
    if not esc and VER:   # reusa um conferido que não apareceu nas últimas 12 cenas
        ok = [(len(alvo & pal(pool[c])), c) for c, (pg, k) in VER.items() if len(cenas) - k > 12]
        if ok:
            c = max(ok)[1]; esc.append(dict(id=c, nome=pool[c], pagina=VER[c][0])); VER[c] = (VER[c][0], len(cenas))
    cenas.append(dict(linha=n, desc=desc, tags=tags, clipes=esc))
    print(n, desc[:50], "->", esc[0]["nome"] if esc else "FALTA", flush=True)
    (R / "broll.json").write_text(json.dumps(cenas, ensure_ascii=False, indent=1))
(R / "broll").mkdir(exist_ok=True)
for c in cenas:
    for k in c["clipes"]:
        for res in ("2160", "1080", "720"):
            url = f"https://assets.mixkit.co/videos/{k['id']}/{k['id']}-{res}.mp4"
            if B.head_ok(url):
                dst = R / "broll" / f"{k['id']}.mp4"
                if not dst.exists(): subprocess.run(["curl", "-s", "-m", "300", "-o", str(dst), url])
                k["arquivo"], k["res"] = f"broll/{k['id']}.mp4", res; break
(R / "broll.json").write_text(json.dumps(cenas, ensure_ascii=False, indent=1))
print("baixado", sum(1 for c in cenas if c["clipes"]), "de", len(cenas))
