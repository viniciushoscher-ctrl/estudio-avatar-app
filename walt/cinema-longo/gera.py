"""Cenas do vídeo com FLUX.2-klein-4B (Apache 2.0) na CPU, ~90 s cada. Pare a narração antes.
Lê a parte [imagens] de walt/videoNN/cenas.txt; as que começam com w_ usam a foto do Walt como referência; com vert_ no nome saem em pé (para dentro da tela do celular).
Rodar com jemalloc (imagens.sh) e sozinho na máquina: ~1 min por imagem. 3 passos; 4 nas do Walt.
Uso: python gera.py NN pasta [nome1,nome2]   (com nomes: refaz, com outra semente se SEMENTE for dado)"""
import sys; sys.path.insert(0, "/tmp/imgpkgs2")
import torch, time, os, gc
from pathlib import Path
from PIL import Image
from diffusers import Flux2KleinPipeline
M = "black-forest-labs/FLUX.2-klein-4B"; W, H = map(int, os.environ.get("TAM", "1344x768").split("x")); RH = int(os.environ.get("REFH", 512))   # TAM=1152x656 e REFH=384: ~40% mais rápido
nn, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); torch.set_num_threads(4)
so = sys.argv[3].split(",") if len(sys.argv) > 3 else None; S = int(os.environ.get("SEMENTE", 0))
TUDO = (Path(__file__).resolve().parent.parent / f"video{nn}" / "cenas.txt").read_text(encoding="utf-8"); txt = TUDO.split("[imagens]")[1].split("\n[")[0]
P = dict([x.strip() for x in l.split(" = ", 1)] for l in txt.splitlines() if " = " in l)
EST = "Candid documentary photograph, shallow depth of field, 35mm film look, natural skin texture, bright natural colors. "
if "[estilo]" in TUDO: EST = TUDO.split("[estilo]")[1].split("\n[")[0].strip() + " "
WALT = ("The same man as in the reference image: same face, short white hair, clear-frame eyeglasses, completely plain navy blue jacket without any name tag, patch, logo or text, gray t-shirt under it, in a completely new place and pose. ")
HEL = "The same woman as in the reference image: same face, same short silver curly hair, round glasses, bright red cardigan, in a completely new place and pose. "   # h_: personagem fixa (img/helen_ref.png)
VAZIO = EST.replace("movie still", "movie location photograph without people").replace(", natural skin texture", "")   # "Nobody" no prompt: sem isto o estilo põe um ator na paisagem
def prompt(k): return (VAZIO if "Nobody" in P[k] or "no people" in P[k] else EST) + ((WALT if "bed" not in P[k] else WALT.replace("completely plain navy blue jacket without any name tag, patch, logo or text, gray t-shirt under it", "plain gray t-shirt")) if k.startswith("w_") else HEL if k.startswith("h_") else "") + P[k]
fazer = [k for k in sorted(P, key=lambda k: not k.endswith("_ref")) if not P[k].startswith("(desenho") and (k in so if so else not (out / f"{k}.png").exists())]   # *_ref primeiro: as h_ dependem dela
print(len(fazer), "imagens", flush=True)
arq = out / "emb.pt"; E = torch.load(arq) if arq.exists() else {}
falta = [k for k in fazer if prompt(k) not in E]
if falta:
    p = Flux2KleinPipeline.from_pretrained(M, transformer=None, vae=None, torch_dtype=torch.bfloat16)
    for k in falta:
        t = time.time()
        with torch.no_grad(): E[prompt(k)] = p.encode_prompt(prompt=prompt(k), max_sequence_length=256)[0].clone()
        print("texto", k, round(time.time() - t, 1), flush=True)
    torch.save(E, arq); del p; gc.collect()
p = Flux2KleinPipeline.from_pretrained(M, text_encoder=None, tokenizer=None, torch_dtype=torch.bfloat16)
p.vae.to(memory_format=torch.channels_last); _d = p.vae.decode; p.vae.decode = lambda z, *a, **k: _d(z.contiguous(memory_format=torch.channels_last), *a, **k)   # 3x mais rápido
ref = Image.open(os.environ.get("REF", "/mnt/project-files/canal-walt/walt-avatar/fotos-originais/walt-07.jpg")).convert("RGB")
w, h = ref.size; ref = ref.resize((int(w * RH / h) // 16 * 16, RH))
def refh():
    im = Image.open(out / "helen_ref.png").convert("RGB"); return im.resize((int(im.width * RH / im.height) // 16 * 16, RH))
for k in fazer:
    t = time.time(); a = dict(image=ref) if k.startswith("w_") else dict(image=refh()) if k.startswith("h_") else {}
    im = p(prompt_embeds=E[prompt(k)], height=W if "vert_" in k else H, width=H if "vert_" in k else W, num_inference_steps=int(os.environ.get("PASSOS", 4 if k[:2] in ("w_", "h_") else 3)), guidance_scale=1.0,
           generator=torch.Generator().manual_seed(sum(map(ord, k)) + S), **a).images[0]
    im.save(out / f"{k}.png"); print(k, round(time.time() - t, 1), flush=True)
