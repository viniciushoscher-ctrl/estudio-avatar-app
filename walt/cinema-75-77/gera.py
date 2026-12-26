import sys;sys.path.insert(0,"/tmp/imgpkgs2")
import torch,json,time,os,gc
from diffusers import Flux2KleinPipeline
M="black-forest-labs/FLUX.2-klein-4B"
P=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True)
REF={k:v[1] for k,v in P.items() if isinstance(v,list)};P={k:v[0] if isinstance(v,list) else v for k,v in P.items()}   # [texto, foto de referência]: a mesma casa em outra cena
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
p.vae.to(memory_format=torch.channels_last);_d=p.vae.decode;p.vae.decode=lambda z,*a,**k:_d(z.contiguous(memory_format=torch.channels_last),*a,**k)
from PIL import Image
ref=Image.open('/mnt/project-files/canal-walt/walt-avatar/fotos-originais/walt-07.jpg').convert('RGB');ref=ref.resize((int(ref.width*512/ref.height)//16*16,512))
def foto(n): i=Image.open(n).convert('RGB');return i.resize((int(i.width*512/i.height)//16*16,512))
for k,v in P.items():
    t=time.time()
    w=k.startswith('w_') or k in REF;a=dict(image=foto(REF[k]) if k in REF else ref) if w else {}      # w_* = o Walt, com a foto oficial como referência
    im=p(prompt_embeds=E[v],height=H,width=W,num_inference_steps=int(os.environ.get('PASSOS',4 if w else 3)),**a,guidance_scale=1.0,generator=torch.Generator().manual_seed(sum(map(ord,k)))).images[0]
    im.save(f'{out}/{k}.png');print(k,round(time.time()-t,1),flush=True)
