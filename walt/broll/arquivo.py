"""Cenas de filmes de domínio público (coleção Prelinger, archive.org) para a montagem.

walt/videoNN/filmes.txt: "linha SIGLA@segundo SIGLA@segundo", uma tomada por item, na ordem em que aparecem (SIGLA=segundo entra no meio da tomada).
walt/videoNN/letreiros.txt: "linha texto | texto" (| quebra a linha): frase curta ao lado do filme.
As tomadas (começo e duração) e as folhas de contato ficam em producao/cenas-arquivo/tomadas/, uma por filme.
Só entra filme cuja página no archive.org traz licença publicdomain.

  python walt/broll/arquivo.py 69     # confere se todo item aponta para uma tomada que existe"""
import json, os, sys
from pathlib import Path
ARQ = Path(os.environ.get("ARQUIVO", "/mnt/project-files/canal-walt/producao/cenas-arquivo"))
SIGLAS = dict(AD="ADTWhenE1958", A5="American1958", A6="American1962_2", BB="BigBounc1960", BC="BanksAndCred", CE="Century21964", DD="DateWith1950",
              DP="DinnerPa1945", DO="i_am_a_doctor_1", DT="DayofTha1951", FD="FromDawn1937_2", HG="HowtoGoP1954", HL="HowtoLis1957", HU="HowtoUse1927",
              LI="LifeInsu1948", NA="Nationat1951", OE="OfficeEt1950", OU="OnceUpon1956", PH="Photogra1946", PL="PlacetoL1948", PO="ThisIsYo1951",
              PT="PlaneTal1965", RW="RelaxedW1957", SF="Sleepfor1950", SH="Shopping1957", SW="StoryWit1950", TT="Townandt1950", US="Usingthe1947",
              WB="WritingB1950", WL="WeLearnA1965", YC="YouCanTe1945", YP="YourPerm1951")

def ler(pasta):
    """{linha: [(arquivo mp4, começo, duração útil)]} e {linha: letreiro}"""
    filmes, letras, cache = {}, {}, {}
    f = Path(pasta) / "filmes.txt"
    for l in (f.read_text(encoding="utf-8").splitlines() if f.exists() else []):
        if not l.strip() or l.startswith("#"): continue
        n, *itens = l.split(); filmes[int(n)] = []
        for it in itens:
            exato = "=" in it                              # SIGLA=622: entra nesse segundo, no meio de uma tomada longa
            s, t = it.replace("=", "@").split("@"); nome = SIGLAS[s]
            tom = cache.setdefault(nome, json.loads((ARQ / f"tomadas/{nome}.json").read_text()))
            if exato:
                b = next(b for a, b in tom if a <= float(t) < b); filmes[int(n)].append((ARQ / f"{nome}.mp4", float(t), b - float(t) - 0.25)); continue
            a, b = min(tom, key=lambda x: abs(x[0] - float(t)))
            if abs(a - float(t)) > 1.6: raise SystemExit(f"linha {n}: {it} não é começo de tomada (mais perto: {a:.1f})")
            filmes[int(n)].append((ARQ / f"{nome}.mp4", a + 0.15, b - a - 0.4))   # folga: não pega o quadro do corte
    g = Path(pasta) / "letreiros.txt"
    for l in (g.read_text(encoding="utf-8").splitlines() if g.exists() else []):
        if l.strip() and not l.startswith("#"): n, t = l.split(" ", 1); letras[int(n)] = [x.strip() for x in t.split("|")]
    return filmes, letras

if __name__ == "__main__":
    R = Path(__file__).resolve().parent.parent / f"video{sys.argv[1]}"
    F, T = ler(R); L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    uso = {}
    for n, v in F.items():
        for x in v: uso.setdefault((x[0].stem, round(x[1])), []).append(n)
        seg = 0.354 * len(__import__("re").sub(r"\[[^\]]*\]", "", L[n - 1]).split()) + 0.45
        if sum(x[2] for x in v) * 1.5 < seg: print(f"linha {n}: cena curta, {sum(x[2] for x in v):.0f} s para {seg:.0f} s")
    print(len(F), "linhas com filme,", len(uso), "tomadas; repetidas:", {f"{k[0]}@{k[1]}": v for k, v in uso.items() if len(v) > 1})
    print("sem filme:", [n for n, l in enumerate(L, 1) if "[b:" in l and n not in F])
