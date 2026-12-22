"""Ajuda a reescrever a abertura: E(v).troca(n, texto) mantém as tags de ação/fala da linha n e troca só a fala;
.tag(n, sfx, tipo, oque) põe efeito+virada no começo da linha n; .depois(n, linha) insere linha nova.
Números de linha = arquivo original. .grava() aplica tudo."""
import re, os
AQUI = os.path.dirname(os.path.abspath(__file__))
class E:
    def __init__(s, v):
        s.p = os.path.join(AQUI, "..", f"video{v}", "roteiro.txt")
        s.L = open(s.p).read().rstrip("\n").split("\n"); s.pre = {}; s.ins = {}; s.tx = {}
    def troca(s, n, texto):
        tags = re.match(r"^((?:\[[^\]]*\]\s*)*)", s.L[n - 1]).group(1)
        s.tx[n] = tags + texto; return s
    def tag(s, n, sfx, tipo, oque):
        s.pre[n] = f"[sfx: {sfx}] [virada: {tipo} | {oque}] "; return s
    def depois(s, n, linha): s.ins.setdefault(n, []).append(linha); return s
    def grava(s):
        out = []
        for n, l in enumerate(s.L, 1):
            l = s.tx.get(n, l)
            if n in s.pre: l = re.sub(r"^\[sfx:[^\]]*\]\s*\[virada:[^\]]*\]\s*", "", l)
            out.append(s.pre.get(n, "") + l)
            out += s.ins.get(n, [])
        open(s.p, "w").write("\n".join(out) + "\n")
