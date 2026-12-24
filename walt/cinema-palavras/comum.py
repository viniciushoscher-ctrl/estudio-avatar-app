"""Montagem de cinema para vídeos longos do Walt (padrão da amostra aprovada do 74). Caminhos e tempo de cada palavra."""
import json, os, re, sys
from pathlib import Path
V = sys.argv[1]
AQUI = Path(__file__).resolve().parent
WALT = Path(os.environ.get("WALT", "/home/user/estudio-avatar-app/walt"))
PJ = Path("/mnt/project-files/canal-walt")
D = Path(os.environ.get("CINE", f"/home/user/cine/v{V}")); D.mkdir(parents=True, exist_ok=True)
REC = Path(os.environ.get("RECURSOS", "/home/user/cine"))      # pastas mus/ e sfx/ (também em producao/ferramentas/cinema-longo)
R, CLIPES = WALT / f"video{V}", PJ / "walt-clipes-videos-4-a-8"; LINHAS = D / "linhas" if (D / "linhas").is_dir() else PJ / f"producao/video{V}/linhas"
SR, FPS = 48000, 25
L = [l for l in (R / "roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
M = json.loads((R / "montagem.json").read_text(encoding="utf-8"))
ANTES = {int(k): v for k, v in M.get("antes", {}).items()}
LUGAR = {int(k): v for k, v in M.get("no_lugar", {}).items()}
INS = {int(k): v for k, v in M.get("inscricao", {}).items()}      # {linha: "sub-5"}: clipe do kit pedido-inscricao (copiado para REC/inscr) antes dessa linha
QR = set(M.get("qr_em", []))
FALAS = {f"{a[0]}/{a[1]}": a[2] for a in (r.split("\t") for r in (CLIPES / "falas-texto.tsv").read_text(encoding="utf-8").splitlines()) if len(a) == 3}
limpa = lambda l: re.sub(r"\[[^\]]*\]", "", l).strip()
tags = lambda l: [(k, v.strip()) for k, v in re.findall(r"\[(\w+):\s*([^\]]*)\]", l)]
clipe = lambda c: CLIPES / c.split("/")[0] / (c.split("/")[1] + "-4k.mp4")
norm = lambda w: re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))
def parte(c):
    """"v06/fala-068[9:11]" -> clipe e intervalo de palavras (só esse pedaço da fala)."""
    m = re.match(r"([^\[]+)(?:\[(\d+):(\d+)\])?$", c); return m.group(1), (int(m.group(2)), int(m.group(3))) if m.group(2) else None
chave = lambda c: parte(c)[0].replace("/", "_")
