"""Refaz a tabela de cenas do broll.md pelos tempos atuais do roteiro (sem rede). Uso: python3 broll_tabela.py 69 72 74"""
import re, sys, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def dur(l): return len(re.sub(r"\[[^\]]*\]", "", l).split()) * 0.384 + 0.45 + sum(float(x) for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
fmt = lambda s: f"{int(s//60)}:{int(s%60):02d}"
for v in sys.argv[1:]:
    L = open(f"{W}/video{v}/roteiro.txt").read().rstrip("\n").split("\n"); t = 0; rows = []
    for n, l in enumerate(L, 1):
        m = re.search(r"\[b:\s*([^|\]]+)\|\s*([^\]]+)\]", l)
        if m: rows.append(f"| {n} | {fmt(t)} | {round(dur(l))} s | {m.group(1).strip()} | {m.group(2).strip()} |")
        t += dur(l)
    p = f"{W}/video{v}/broll.md"; s = open(p).read().split("\n")
    i = next(k for k, x in enumerate(s) if x.startswith("|---"))
    j = i + 1
    while j < len(s) and s[j].startswith("| "): j += 1
    s = s[:i+1] + rows + s[j:]
    out = "\n".join(s)
    out = re.sub(r"\b\d\d:\d\d( de vídeo| no total| total)", lambda m: fmt(t) + m.group(1), out)
    open(p, "w").write(out); print(v, len(rows), "cenas", fmt(t))
