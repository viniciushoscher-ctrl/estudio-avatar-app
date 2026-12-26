"""Caminhos e leitura do roteiro, comuns às etapas da montagem em tela cheia (vídeos longos).
TRAB=/pasta/de/trabalho (padrão ~/amNN) guarda voz/, img/, prof/, fr/ e os json intermediários."""
import json, os, re, sys
from pathlib import Path
V = sys.argv[1]
W = Path(__file__).resolve().parent.parent
VD = W / f"video{V}"
PF = Path(os.environ.get("PF", "/mnt/project-files/canal-walt"))
BASE = Path(os.environ.get("BASE", PF / f"producao/video{V}"))
CLIPES = PF / "walt-clipes-videos-4-a-8"
AMOSTRA = PF / "producao/ferramentas/edicao-cinema"
T = Path(os.environ.get("TRAB", Path.home() / f"am{V}")); T.mkdir(exist_ok=True)
LINHAS = [l for l in (VD / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
TEXTO = [re.sub(r"\[[^\]]*\]", "", l).strip() for l in LINHAS]
PAUSA = [float(m.group(1)) if (m := re.search(r"\[pausa:\s*([\d.]+)\]", l)) else 0.0 for l in LINHAS]
CENA = json.loads((VD / "cinema.json").read_text(encoding="utf-8"))   # walt: clipes; placares; fundos por parte
norm = lambda w: re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'")).strip("'")

def clipe(s):
    """'v06/fala-058<Good>need' -> (chave, clipe, primeira palavra, última palavra)"""
    m = re.match(r"([^<>]+)(?:<([^>]+))?(?:>(.+))?$", s)
    return m.group(1).replace("/fala-", "-"), m.group(1), m.group(2), m.group(3)

ENC = CENA.get("encaixe")   # trecho novo de um vídeo pronto: {"inicio": s antes da 1ª fala, "fim": s depois da última, "de"/"ate": ponto do original onde ele entra e onde o original volta, "troca": s em que a música passa de um lado para o outro}
INS = PF / "producao/ferramentas/pedido-inscricao"; SUB = CENA.get("inscricao")   # {"antes": linha, "clipe": N}: pedido de inscrição pronto (sub-N.mp4), encaixado antes da linha

def sequencia():
    """[(tipo, nome, ...)] na ordem do vídeo: ('fala', n, desde), ('walt', texto do clipe, n) ou ('sub', N, n)"""
    a, l, d, out = CENA["antes"], CENA["no_lugar"], CENA.get("desde", {}), []
    for n in range(1, len(LINHAS) + 1):
        if SUB and SUB["antes"] == n: out.append(("sub", SUB["clipe"], n))
        out += [("walt", c, n) for c in a.get(str(n), [])]
        if str(n) in l: out += [("walt", c, n) for c in l[str(n)]]
        else: out.append(("fala", n, d.get(str(n))))
    return out
