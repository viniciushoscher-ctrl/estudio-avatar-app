import sys;sys.path.insert(0,'/tmp/imgpkgs2')
import torch,json,time,os,gc
from diffusers import Flux2KleinPipeline
M="black-forest-labs/FLUX.2-klein-4B"
P=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True)
W,H=int(sys.argv[3]),int(sys.argv[4]);torch.set_num_threads(4)
P={k:v for k,v in P.items() if not os.path.exists(f'{out}/{k}.png')}
emb=f'{out}/emb.pt';E=torch.load(emb) if os.path.exists(emb) else {}
falta=[k for k in P if P[k] not in E]
if falta:
    p=Flux2KleinPipeline.from_pretrained(M,transformer=None,vae=None,torch_dtype=torch.bfloat16)
    for k in falta:
        t=time.time()
        with torch.no_grad(): r=p.encode_prompt(prompt=P[k],max_sequence_length=256)
        E[P[k]]=r[0].clone(); print('emb',k,round(time.time()-t,1),flush=True)
    torch.save(E,emb);del p;gc.collect()
p=Flux2KleinPipeline.from_pretrained(M,text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16)
# pesos copiados para páginas grandes de memória, em vez do arquivo mapeado: passo bem mais rápido
with torch.no_grad():
    for q in p.transformer.parameters(): q.data=q.data.clone()
# VAE em channels_last: decodifica em 5 s em vez de 17 s, mesma imagem
p.vae.to(memory_format=torch.channels_last);_d=p.vae.decode;p.vae.decode=lambda z,*a,**k:_d(z.contiguous(memory_format=torch.channels_last),*a,**k)
# cenas w_*: o próprio Walt, com a foto oficial dele como referência
from PIL import Image
ref=Image.open('/mnt/project-files/canal-walt/walt-avatar/fotos-originais/walt-07.jpg').convert('RGB');ref=ref.resize((int(ref.width*512/ref.height)//16*16,512))
for k,v in P.items():
    t=time.time()
    im=p(**(dict(image=ref) if k.startswith('w_') else {}),prompt_embeds=E[v],height=H,width=W,num_inference_steps=int(os.environ.get('PASSOS','4')),guidance_scale=1.0,generator=torch.Generator().manual_seed(sum(map(ord,k)))).images[0]
    im.save(f'{out}/{k}.png');print(k,round(time.time()-t,1),flush=True)
