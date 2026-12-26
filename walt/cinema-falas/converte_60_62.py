"""converte_60_62.py NN plano.txt grafs.json: plano do motor-60-62 (linha|palavra|imagem|letreiro@palavra) -> walt/videoNN/cenas.txt.
Linhas já escritas em walt/videoNN/cenas-mao.txt valem no lugar das convertidas."""
import json, re, sys
from pathlib import Path
V, plano, grafs = sys.argv[1:4]; VD = Path(__file__).resolve().parent.parent / f"video{V}"; G = json.loads(Path(grafs).read_text())
def anc(a):                                            # lá a contagem começa em 1; aqui, em 0
    w, _, k = a.partition("#"); return w + (f"#{int(k) - 1}" if k else "")
CAM = {"@lado": "L", "@ladoT": "R", "@perto": "alvo", "@perto2": "alvo", "@perto3": "alvo", "@": ""}
def cena(n, img, tx, w):
    t = f' "{tx}"' if tx else ""
    if img == "#t": return f'l "x|0>{tx}"'
    if img.startswith("#lista"):
        L = G["lista"][img.split()[1]]; ps = L["passos"].get(str(n), []); its = [("" if a.isdigit() else a + (" " if a.endswith("?") else ": ")) + (b if a.isdigit() else f"*{b}*") for a, b in L["itens"]]
        ps = ps + [None] * (len(its) - len(ps)); return "l \"" + L["tit"] + "|" + "|".join(f"{anc(p)}>{i}" for p, i in zip(ps, its) if p) + '"'
    if img[0] == "@": return f"f {CAM[img]}".strip() + t
    return f"i {img}" + t + (f" >{anc(w)}" if w and tx else "")
S = {}
for r in Path(plano).read_text(encoding="utf-8").splitlines():
    if not r.strip(): continue
    n, a, img, tx = (r.split("|") + [""])[:4]; tx, _, w = tx.rpartition("@") if "@" in tx else (tx, "", "")
    if img.startswith("#t "): tx = img[3:]; img = "#t"
    if img == "#placar": S.setdefault(int(n), []).append((a, 'p truques 0 "*Six* videos"')); continue
    S.setdefault(int(n), []).append((a, cena(int(n), img, tx.replace("/", "~"), w)))
M = {int(l.split(":")[0]): l for l in (VD / "cenas-mao.txt").read_text(encoding="utf-8").splitlines() if l.strip()} if (VD / "cenas-mao.txt").exists() else {}
out = {n: f"{n}: " + " / ".join((f"{anc(a)}@ " if a else "") + c for a, c in cs) for n, cs in S.items()} | M
(VD / "cenas.txt").write_text("\n".join(out[n] for n in sorted(out)) + "\n", encoding="utf-8"); print(len(out), "falas")
