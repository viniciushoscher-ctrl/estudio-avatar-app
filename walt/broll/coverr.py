"""Cenas em vídeo da Coverr (licença gratuita: uso comercial e YouTube, sem crédito para vídeos do site; https://coverr.co/license).

  python coverr.py acha old man phone        # lista os nomes do mapa do site que têm todas as palavras
  python coverr.py baixa 69                  # baixa as cenas de walt/video69/cenas.json e escreve broll.json

cenas.json: {"linha": ["nome-da-cena", ...]} (1 a 3 por linha). Só aceita cena que não é Premium nem feita por IA.
Usa o mapa do site (a busca ?q= é vedada no robots.txt) e uma página a cada PAUSA segundos (4). A licença proíbe baixar
a biblioteca em massa e repassar os arquivos: baixe só o que o vídeo usa. Os clipes ficam em CENAS e não vão para o repo."""
# AVISO (22/12/2026): os termos do site (coverr.co/terms, seção 3, vii e viii) proíbem acesso por ferramenta automática.
# Não usar "acha" nem "baixa" para buscar cenas novas; preferir domínio público (archive.org, Prelinger).
import html, json, os, re, subprocess, sys, time
from pathlib import Path
W = Path(__file__).resolve().parent.parent
CENAS = Path(os.environ.get("CENAS", "/mnt/project-files/canal-walt/producao/cenas"))
CACHE = Path("/tmp/coverr"); CACHE.mkdir(exist_ok=True); PAUSA = float(os.environ.get("PAUSA", "4"))

def pega(url, f):
    f = CACHE / f
    if not f.exists():
        time.sleep(PAUSA)
        r = subprocess.run(["curl", "-sf", "-m", "60", url, "-o", str(f)])
        if r.returncode: return ""
    return f.read_text(errors="ignore")

def mapa():
    urls = re.findall(r"<loc>(https://coverr\.co/videos/[^<]+)", pega("https://coverr.co/sitemap/sitemap_videos.xml", "mapa.xml"))
    m = {}
    for u in urls:
        s = u.rsplit("/", 1)[1]; m.setdefault(re.sub(r"-(?=[a-z0-9]{10}$)(?=[a-z0-9]*\d)[a-z0-9]{10}$", "", s), u); m[s] = u
        if re.search(r"-[a-z0-9]{10}$", s): m.setdefault(s[:-11], u)   # sufixo só de letras
    return m

def baixa(v):
    M, R = mapa(), W / f"video{v}"; cenas = json.loads((R / "cenas.json").read_text()); info = {}
    idx = CENAS / "indice.tsv"; ja = idx.read_text() if idx.exists() else ""
    for s in dict.fromkeys(s for l in cenas.values() for s in l):
        if s not in M: print("NÃO EXISTE", s); continue
        nome = f"coverr-{s}.mp4"; dst = CENAS / nome
        h = pega(M[s], s + ".html"); slug = M[s].rsplit("/", 1)[1]
        k = h.find(f'"video:{slug}"'); bloco = h[k:k + 12000] if k > 0 else ""
        prem, ia = re.search(r'"isPremium":(\w+)', bloco), re.search(r'"isAiGenerated":(\w+)', bloco)
        if not (prem and ia) or prem.group(1) != "false" or ia.group(1) != "false":
            print("RECUSADA (Premium, IA ou sem dados)", s); continue
        u = re.search(r'https://[^"]+1080p\.mp4\?download=true', bloco)
        if not u: print("SEM 1080p", s); continue
        if not dst.exists():
            time.sleep(1); t = CACHE / nome
            if subprocess.run(["curl", "-sfL", "-m", "300", html.unescape(u.group(0)), "-o", str(t)]).returncode: print("FALHOU", s); continue
            dst.write_bytes(t.read_bytes())
        if nome not in ja:
            with idx.open("a") as f: f.write(f"{nome}\t{s.replace('-', ' ')}\t{M[s]}\tCoverr free license\n")
            ja += nome
        info[s] = dict(id=s, nome=s, pagina=M[s], arquivo=str(dst))
    (R / "broll.json").write_text(json.dumps([dict(linha=int(n), clipes=[info[s] for s in l if s in info]) for n, l in cenas.items()], indent=1))
    print(len(info), "cenas prontas; linhas sem cena:", [n for n, l in cenas.items() if not any(s in info for s in l)])

if __name__ == "__main__":
    if sys.argv[1] == "acha": print("\n".join(s for s in sorted(mapa()) if all(p in s for p in sys.argv[2:]))[:6000])
    else: baixa(sys.argv[2])
