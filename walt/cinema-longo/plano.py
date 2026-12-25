"""Lê walt/videoNN/cenas.txt + roteiro.txt. Formato de cada cena:
  LINHA GATILHO TIPO argumentos "letreiro"@atraso
  O atraso pode ser uma palavra da fala: "letreiro"@:palavra#k (entra quando ela é dita).
  LINHA: número da fala; "20+" = depois da fala 20 (clipe do Walt que entra a mais).
  GATILHO: "." começo | ":palavra" | ":palavra#2" (3ª vez que aparece)
  TIPO: img nome [in|lento|dir|esq] [z1.2] [pisca] | fone | walt vXX/fala-NNN [só estas palavras] | qr clipe | numero 11 |
        placar feitos/total | duelo a b | carimbo KEEP (HALF_TRUE = duas palavras) | mapa k | lista [nome k [fundo]] | neve img (chuvisco de TV) | guia | pausa img |
        sub nome (pedido de inscrição pronto: "+" entra depois da fala, "." entra no lugar dela; arquivos em pasta/ins)
  Um walt no meio da fala toma o lugar das palavras até a próxima cena da mesma fala."""
import re
from pathlib import Path
W = Path(__file__).resolve().parent.parent
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("’", "'"))
def roteiro(nn): return [l for l in (W / f"video{nn}/roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
def limpa(l): return re.sub(r"\[[^\]]*\]", "", l).strip()
def tags(l, k): return [x.strip() for x in re.findall(r"\[%s:\s*([^\]]*)\]" % k, l)]
def cenas(nn):
    out = []
    for l in (W / f"video{nn}/cenas.txt").read_text(encoding="utf-8").split("[imagens]")[0].splitlines():
        l = l.split("# ")[0].strip() if l.startswith("#") else l.strip()
        if not l or l.startswith("#"): continue
        txt = [(m.group(1), m.group(2) if (m.group(2) or "")[:1] == ":" else float(m.group(2) or .15)) for m in re.finditer(r'"([^"]*)"(?:\s*@(:\S+|[\d.]+))?', l)]
        p = re.sub(r'"[^"]*"(\s*@(:\S+|[\d.]+))?', "", l).split()
        out.append(dict(linha=int(p[0].rstrip("+")), mais=p[0].endswith("+"), gat=p[1], tipo=p[2], arg=p[3:], txt=txt))
    return out
def indice(palavras, gat):
    """índice da palavra do gatilho na fala"""
    if gat == ".": return 0
    w, _, k = gat[1:].partition("#"); c = [i for i, x in enumerate(palavras) if norm(x) == norm(w)]
    if len(c) <= int(k or 0): raise ValueError(f"gatilho {gat} não está em: {' '.join(palavras)}")
    return c[int(k or 0)]
if __name__ == "__main__":
    import sys
    nn = sys.argv[1]; L = roteiro(nn); C = cenas(nn); erro = 0
    imgs = dict(l.split(" = ", 1) for l in (W / f"video{nn}/cenas.txt").read_text().split("[imagens]")[1].split("\n[")[0].splitlines() if " = " in l)
    A = (W / f"video{nn}/cenas.txt").read_text()   # [desenhos]: imagens feitas por script (telas de TV), que o gera.py não faz
    if "[desenhos]" in A: imgs.update({k: "" for k in A.split("[desenhos]")[1].split("\n[")[0].split()})
    for n in range(1, len(L) + 1):
        cs = [c for c in C if c["linha"] == n and not c["mais"]]
        if not cs or cs[0]["gat"] != ".": print("fala", n, "sem cena no começo"); erro = 1
        ult = -1; w = 0   # um walt no começo pode dividir a palavra 0 com a cena seguinte
        for c in cs:
            try:
                i = indice(limpa(L[n - 1]).split(), c["gat"])
                if i < ult or i == ult and not w: print("fala", n, "ordem", c["gat"]); erro = 1
                ult = i; w = c["tipo"] == "walt"
            except ValueError as e: print("fala", n, e); erro = 1
            for h, at in c["txt"]:
                if isinstance(at, str):
                    try: indice(limpa(L[n - 1]).split(), at)
                    except ValueError as e: print("fala", n, "letreiro", e); erro = 1
            if c["tipo"] in ("img", "pausa", "neve") and c["arg"][0] not in imgs: print("fala", n, "imagem", c["arg"][0]); erro = 1
    us = {c["arg"][0] for c in C if c["tipo"] in ("img", "pausa", "neve")} | {c["arg"][2] for c in C if c["tipo"] == "lista" and len(c["arg"]) > 2}
    print("sem uso:", set(imgs) - us, "| cenas", len(C), "| ok" if not erro else "| COM ERRO")
