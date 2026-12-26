"""Modelo Foco do minuto 3 em diante, nos vídeos 60 a 73.
Uso, na raiz do repo:  python3 regancho.py NN [NN...]      (edita walt/videoNN/roteiro.txt; rodar de novo não repete nada)
1. "fique até o fim" a cada 3 a 5 min e um convite para se inscrever depois dos 15 min: frase nova no FIM de uma fala que já existe,
   sem criar linha, então a numeração da narração e do montagem.json não muda. narrar_lote.py relê só essas falas.
2. virada com efeito no começo de cada parte e nas falas que contradizem o público, onde havia mais de 25 s sem nenhuma, e um toque leve quando passam 80 s sem nada: só marcas, não muda a voz.
As falas são achadas pelo texto. Se uma foi reescrita, sai AVISO e ela fica como estava."""
import json, re, sys
from pathlib import Path
A = Path(__file__).resolve().parent; J = json.loads((A / "regancho.json").read_text(encoding="utf-8"))
limpa = lambda l: re.sub(r"\[[^\]]*\]", "", l).strip()
CONTRA = re.compile(r"(You'd think|Now, here's|Here's the (part|thing|twist|trick|secret)|Here's a secret|And here's|The surprise|But here's)", re.I)
def dur(l):
    m = re.search(r"\[walt:\s*lugar([^\]]*)", l); f = limpa(l)
    return (len(m[1].split()) * 6 if m else 1.64 + 0.31 * len(f.split()) if f else 0) + 0.45 + sum(map(float, re.findall(r"\[pausa:\s*([\d.]+)", l)))
for v in sys.argv[1:]:
    p = Path(f"walt/video{v}/roteiro.txt"); L = p.read_text(encoding="utf-8").splitlines(); mudou = []
    cheias = [i for i, l in enumerate(L) if l.strip()]; num = {i: k for k, i in enumerate(cheias, 1)}
    for fim, novo in J[v]["frases"]:
        i = [i for i in cheias if limpa(L[i]).endswith(fim)]
        if any(limpa(L[k]).endswith(novo) for k in cheias): continue
        if len(i) != 1: print(f"{v} AVISO: não achei (ou achei {len(i)}) fala que termina em {fim!r}"); continue
        L[i[0]] = L[i[0]].rstrip() + " " + novo; mudou.append(num[i[0]])
    for de, para in J[v].get("trocas", []):
        i = [i for i in cheias if de in L[i]]
        if len(i) == 1:
            antes = limpa(L[i[0]]); L[i[0]] = L[i[0]].replace(de, para)
            if limpa(L[i[0]]) != antes: mudou.append(num[i[0]])
        elif not any(para in L[k] for k in cheias): print(f"{v} AVISO: trecho não achado {de!r}")
    t, ult, k, marc = 0.0, 0.0, 0, 0
    for i in cheias:
        l = L[i]
        if "[sfx:" in l: ult = t
        elif t > 180 and t - ult > 25 and limpa(l) and "[walt: lugar" not in l:
            m = re.search(r"\[p:\s*([^\]]*)\]", l); parte = m and (" › " not in m[1] or t - ult > 60)
            if parte or CONTRA.match(limpa(l)) or t - ult > 80:
                contra = not parte and CONTRA.match(limpa(l)); sfx = "hit" if contra else ("whoosh", "ding", "tick")[k % 3]; k += 1; marc += 1
                rot = re.sub(r"\s+", " ", m[1]).strip()[:50] if parte else "contra o que se espera" if contra else "passo novo na tela"
                L[i] = f"[sfx: {sfx} @{int(t // 60)}:{int(t % 60):02d}] [virada: {'nova parte' if parte else 'surpresa' if contra else 'micro-virada'} | {rot}] " + l; ult = t
        t += dur(l)
    p.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{v}: falas para narrar de novo: {' '.join(map(str, sorted(mudou))) or 'nenhuma'} | {marc} viradas novas (só marca) | {t / 60:.1f} min")
