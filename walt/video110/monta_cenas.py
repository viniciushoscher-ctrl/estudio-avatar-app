"""Monta cenas.txt e as ações do roteiro.txt a partir de fonte-cenas-*.txt + fonte-imagens.txt + fonte-blocos.txt: python monta_cenas.py
Na fonte, "fone TELA {ação}" abre TELA num corte seco na palavra da cena; {ação} = hl/tap/on/off/check Rótulo @palavra."""
import re, sys
from pathlib import Path
P = Path(__file__).resolve().parent; sys.path.insert(0, str(P.parent / "cinema-longo"))
from plano import limpa, norm
L = [l for l in (P / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
PER = {"ORRIN": "an old lighthouse keeper in his seventies with a thick white beard, a dark navy wool cap and a dark green oilskin coat",
       "MARIAN": "an elderly Asian American woman with a silver bob haircut, red glasses and a coral pink cardigan",
       "SON": "an Asian American man in his fifties with salt and pepper hair and a denim jacket",
       "CON": "a smooth man in his thirties with slicked back dark hair, a thin mustache and a cheap beige suit",
       "NEIGHBOR": "a Black woman in her seventies with short white curls and a teal apron",
       "REGULAR": "a stout man in his seventies with a gray mustache, a red plaid shirt and a brown cap"}
erros = 0; ult = {}; tela = {}; acoes = {}; out = []; aberta = None
def acha(n, w, de, pal, dica=None):
    global erros
    c = [i for i, x in enumerate(pal) if norm(x) == norm(w)]
    e = [i for i in c if i >= de and re.sub(r"[^A-Za-z0-9']", "", pal[i]) == re.sub(r"[^A-Za-z0-9']", "", w)] or [i for i in c if i >= de]
    if not e: print("fala", n, "não achei", w, "depois da palavra", de); erros += 1; return None, 0
    return e[0], c.index(e[0])
for f in "abc":
    for l in (P / f"fonte-cenas-{f}.txt").read_text(encoding="utf-8").splitlines():
        if not l.strip(): continue
        A = re.findall(r"\{([^}]*)\}", l); l = re.sub(r"\s*\{[^}]*\}", "", l); a, g, tp, *r = l.split(maxsplit=3); r = r[0] if r else ""
        n = int(a.rstrip("+")); pal = limpa(L[n - 1]).split(); i = 0
        if a.endswith("+"): out.append(l); continue
        if g != ".":
            w, _, k = g[1:].partition("#"); pula = w.endswith("++"); w = w.rstrip("+"); i, k = acha(n, w, ult.get(n, -1) + 1 - (tp != "walt" and ult.get(n) == 0 and out and out[-1].split()[2] == "walt"), pal)
            if i is not None and pula: i, k = acha(n, w, i + 1, pal)   # "++": salta uma repetição da palavra
            if i is None: continue
            g = f":{w}" + (f"#{k}" if k else "")
        ult[n] = i; b = f"{n} {g} {tp} "
        if tp == "fone":
            t, _, r = r.partition(" "); w0 = pal[i]; w0 = re.sub(r"[^\w'-]", "", w0); k0 = [re.sub(r"[^\w'-]", "", x).lower() for x in pal[:i]].count(w0.lower())
            ac = acoes.setdefault(n, []); ac.append(f"[a: corta {t}]" if not ac and i == 0 else f"[a: corta {t} @{w0}{f'#{k0}' if k0 else ''}]"); tela.setdefault(t, []).append(n)
            for x in A:
                v, _, w = x.partition(" @"); j, _ = acha(n, w, i, pal)
                if j is None: continue
                w1 = re.sub(r"[^\w'-]", "", pal[j]); k1 = [re.sub(r"[^\w'-]", "", z).lower() for z in pal[:j]].count(w1.lower())
                ac.append(f"[a: {v} @{w1}{f'#{k1}' if k1 else ''}]")
            b = f"{n} {g} fone "
        out.append((b + r).rstrip())
R = []
for n, l in enumerate(L, 1):
    tg = "".join(t + " " for t in re.findall(r"\[(?!a:|walt:)[^\]]*\]", l)); R.append(tg + "".join(x + " " for x in acoes.get(n, [])) + limpa(l))
(P / "roteiro.txt").write_text("\n".join(R) + "\n", encoding="utf-8")
I = (P / "fonte-imagens.txt").read_text(encoding="utf-8")
for k, v in PER.items(): I = re.sub(rf"\b{k}\b", v, I)
I = re.sub(r"(?<= = )(a|an) ", lambda m: m.group(1).capitalize() + " ", I)
(P / "cenas.txt").write_text("# gerado por monta_cenas.py: mexa nos fonte-*.txt\n" + "\n".join(out) + "\n[imagens]\n" + I.strip() + "\n\n" + (P / "fonte-blocos.txt").read_text(encoding="utf-8"), encoding="utf-8")
print(len(out), "cenas |", len(tela), "telas | erros", erros)
