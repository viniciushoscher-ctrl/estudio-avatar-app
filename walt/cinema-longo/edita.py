"""Muda uma imagem pronta com FLUX.2-klein na CPU (ex.: a mesma foto sem o homem atrás).
Uso (com o LD_PRELOAD do imagens.sh): python edita.py entrada.png saida.png "o que mudar"   """
import sys, time, gc, os; sys.path.insert(0, "/tmp/imgpkgs2")
import torch
from PIL import Image
from diffusers import Flux2KleinPipeline
M = "black-forest-labs/FLUX.2-klein-4B"; torch.set_num_threads(4); ent, sai, txt = sys.argv[1:4]
p = Flux2KleinPipeline.from_pretrained(M, transformer=None, vae=None, torch_dtype=torch.bfloat16)
with torch.no_grad(): e = p.encode_prompt(prompt=txt, max_sequence_length=256)[0].clone()
del p; gc.collect(); im = Image.open(ent).convert("RGB"); W, H = im.size
p = Flux2KleinPipeline.from_pretrained(M, text_encoder=None, tokenizer=None, torch_dtype=torch.bfloat16); t = time.time()
p(prompt_embeds=e, image=im, height=H, width=W, num_inference_steps=4, guidance_scale=1.0, generator=torch.Generator().manual_seed(int(os.environ.get("SEMENTE", 7)))).images[0].save(sai); print(round(time.time() - t, 1))
