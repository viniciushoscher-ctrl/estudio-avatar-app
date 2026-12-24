#!/usr/bin/env python3
# NÃO USAR (22/12/2026): os termos da Mixkit (item 9.10) proíbem baixar em massa por script. Mantido só como registro.
"""Cenas em vídeo (b-roll) do modelo "Walt ensina".

Lê as linhas [b: descrição | tag1, tag2] de walt/videoNN/roteiro.txt, procura clipes
na Mixkit (licença Mixkit Stock Video Free: uso comercial, YouTube incluído, sem
atribuição), confere a licença de cada clipe na página dele (só aceita videoFree),
não repete clipe no mesmo vídeo e escreve walt/videoNN/broll.json + broll.md.

    python broll.py 69            # escolhe os clipes (não baixa)
    python broll.py 69 --baixar   # baixa em walt/videoNN/broll/ (2160 se houver, senão 1080)

Na montagem: durante uma linha [b:] o clipe ocupa a tela inteira (corte de 0,3 s),
a voz do Walt continua por cima; se a linha for mais longa que o clipe, emenda o 2º candidato.
"""
import json, re, subprocess, sys, time
from pathlib import Path

W = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0"

import hashlib, os
PAUSA = float(os.environ.get("PAUSA", "10"))   # segundos entre páginas: a Mixkit bloqueia quem pede rápido demais
CACHE = Path(os.environ.get("CACHE_MIXKIT", "/tmp/mixkit-cache")); CACHE.mkdir(exist_ok=True)

def get(url):
    """Página da Mixkit, guardada em cache (retomar não pede de novo). Se a Mixkit pedir verificação
    de navegador, espera 20 min e tenta de novo (até 3 vezes): nunca tenta passar pela verificação."""
    c = CACHE / hashlib.md5(url.encode()).hexdigest()
    if c.exists(): return c.read_text()
    esperas = 0
    for i in range(6):
        time.sleep(PAUSA)
        r = subprocess.run(["curl", "-s", "-m", "25", "-A", UA, url], capture_output=True, text=True)
        if "Just a moment" in r.stdout[:600]:
            esperas += 1
            if esperas > int(os.environ.get("ESPERAS", "3")):
                sys.exit("A Mixkit pediu verificação de navegador (pedidos demais deste endereço). "
                         "Rode de novo mais tarde, ou em outra máquina (o pod da RunPod ou o PC).")
            print(f"Mixkit pediu verificação; esperando {os.environ.get('ESPERA', '1200')} s ({esperas})", flush=True); time.sleep(int(os.environ.get("ESPERA", "1200"))); continue
        if r.returncode == 0 and r.stdout:
            c.write_text(r.stdout); return r.stdout
        time.sleep(5 * (i + 1))
    return ""

def head_ok(url):
    r = subprocess.run(["curl", "-sI", "-m", "20", url], capture_output=True, text=True)
    return " 200" in r.stdout.split("\n\n")[-1][:20] or "HTTP/2 200" in r.stdout

def busca(q):
    slug = re.sub(r"[^a-z0-9]+", "-", q.lower()).strip("-")
    ids = []
    for url in (f"https://mixkit.co/free-stock-video/{slug}/", f"https://mixkit.co/free-stock-video/discover/{slug}/"):
        for m in re.finditer(r'href="/free-stock-video/([a-z0-9-]+)-(\d+)/"', get(url)):
            if m.group(2) not in [i for i, _ in ids]: ids.append((m.group(2), m.group(1)))
        if ids: break
    return ids

def licenca(cid, nome):
    pag = f"https://mixkit.co/free-stock-video/{nome}-{cid}/"
    h = get(pag)
    return ("videoFree" if 'data-license="videoFree"' in h else "outra"), pag

def main():
    v = sys.argv[1]; baixar = "--baixar" in sys.argv
    pasta = W / f"video{v}"
    L = (pasta / "roteiro.txt").read_text().strip().split("\n")
    usados, cenas = set(), []
    for n, l in enumerate(L, 1):
        m = re.search(r"\[b:\s*([^|\]]+)\|\s*([^\]]*)\]", l)
        if not m: continue
        desc, tags = m.group(1).strip(), [t.strip() for t in m.group(2).split(",") if t.strip()]
        cand = []
        for q in tags + [" ".join(desc.split()[:3])]:
            for cid, nome in busca(q):
                if cid in usados or cid in [c["id"] for c in cand]: continue
                lic, pag = licenca(cid, nome)
                if lic == "videoFree": cand.append(dict(id=cid, nome=nome, pagina=pag))
                if len(cand) >= 2: break
            if len(cand) >= 2: break
        for c in cand: usados.add(c["id"])
        cenas.append(dict(linha=n, desc=desc, tags=tags, clipes=cand))
        print(f"{n:3d} {len(cand)} {desc[:60]}", flush=True)
    if baixar:
        (pasta / "broll").mkdir(exist_ok=True)
        for c in cenas:
            for k in c["clipes"]:
                for res in ("2160", "1080", "720"):
                    url = f"https://assets.mixkit.co/videos/{k['id']}/{k['id']}-{res}.mp4"
                    if head_ok(url):
                        dst = pasta / "broll" / f"{k['id']}.mp4"
                        if not dst.exists(): subprocess.run(["curl", "-s", "-m", "300", "-o", str(dst), url])
                        k["arquivo"], k["res"] = f"broll/{k['id']}.mp4", res; break
    (pasta / "broll.json").write_text(json.dumps(cenas, ensure_ascii=False, indent=1))
    md = [f"# Cenas em vídeo do vídeo {v}", "", "Fonte: Mixkit, licença Stock Video Free (uso comercial e YouTube, sem atribuição). Cada clipe foi conferido na própria página.", "",
          "| Linha | Cena | Clipe 1 | Clipe 2 |", "|---|---|---|---|"]
    for c in cenas:
        k = c["clipes"] + [{}, {}]
        lk = lambda x: f"[{x['id']}]({x['pagina']})" if x else "falta"
        md.append(f"| {c['linha']} | {c['desc']} | {lk(k[0])} | {lk(k[1])} |")
    falta = sum(1 for c in cenas if not c["clipes"])
    md += ["", f"{len(cenas)} cenas, {falta} sem clipe."]
    (pasta / "broll.md").write_text("\n".join(md) + "\n")
    print(f"{len(cenas)} cenas, {falta} sem clipe")

if __name__ == "__main__":
    main()
