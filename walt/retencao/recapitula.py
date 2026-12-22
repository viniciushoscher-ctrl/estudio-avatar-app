"""Depois de mexer no roteiro, acerta os tempos dos capítulos do youtube.md (e do broll.md) pela mesma linha do roteiro.
Compara com a versão do último commit. Uso: python3 recapitula.py 60 61 ..."""
import re, sys, subprocess, difflib, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def dur(l):
    return len(re.sub(r"\[[^\]]*\]", "", l).split()) * 0.384 + 0.45 + sum(float(x) for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
def inicios(L):
    t, r = 0.0, []
    for l in L: r.append(t); t += dur(l)
    return r, t
fmt = lambda s: f"{int(s//60)}:{int(s%60):02d}" if s < 3600 else f"{int(s//3600)}:{int(s%3600//60):02d}:{int(s%60):02d}"
def seg(x):
    p = [int(a) for a in x.split(":")]; return p[0]*60+p[1] if len(p) == 2 else p[0]*3600+p[1]*60+p[2]
limpa = lambda l: re.sub(r"^\[sfx:[^\]]*\]\s*\[virada:[^\]]*\]\s*", "", l)
for v in sys.argv[1:]:
    rel = f"walt/video{v}/roteiro.txt"
    velho = subprocess.run(["git", "-C", W, "show", f"HEAD:{rel}"], capture_output=True, text=True).stdout.rstrip("\n").split("\n")
    novo = open(f"{W}/video{v}/roteiro.txt").read().rstrip("\n").split("\n")
    tv, totv = inicios(velho); tn, totn = inicios(novo)
    sm = difflib.SequenceMatcher(None, [limpa(l) for l in velho], [limpa(l) for l in novo], autojunk=False)
    mapa = {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): mapa[a+k] = b+k
    def novo_t(s):
        if s == 0: return 0
        i = min(range(len(tv)), key=lambda k: abs(tv[k]-s))
        while i not in mapa and i < len(tv)-1: i += 1
        return tn[mapa[i]] + (s - tv[i]) if i in mapa else s + (totn - totv)
    for arq in ("youtube.md", "broll.md"):
        p = f"{W}/video{v}/{arq}"
        if not os.path.exists(p): continue
        s = open(p).read()
        s = re.sub(r"(?m)^(\d+:\d\d(?::\d\d)?)(\s)", lambda m: fmt(novo_t(seg(m.group(1)))) + m.group(2), s)
        s = s.replace(fmt(totv), fmt(totn))
        open(p, "w").write(s)
    print(v, fmt(totv), "->", fmt(totn))
