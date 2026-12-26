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
    for j,k in enumerate(falta):
        t=time.time()
        with torch.no_grad(): r=p.encode_prompt(prompt=P[k],max_sequence_length=256)
        E[P[k]]=r[0].clone(); print('emb',k,round(time.time()-t,1),flush=True)
        if j%15==14 or k==falta[-1]: torch.save(E,emb+'.t');os.replace(emb+'.t',emb)   # retoma se a máquina reiniciar
    del p;gc.collect()
E=torch.load(emb,mmap=True)   # lidos do disco só na hora de usar: com 300 textos na memória o modelo passava a ser relido e cada imagem triplicava de tempo
gc.collect()
p=Flux2KleinPipeline.from_pretrained(M,text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16)
p.vae.to(memory_format=torch.channels_last);_d=p.vae.decode;p.vae.decode=lambda z,*a,**k:_d(z.contiguous(memory_format=torch.channels_last),*a,**k)
for k,v in P.items():
    t=time.time()
    im=p(prompt_embeds=E[v],height=H,width=W,num_inference_steps=int(os.environ.get("PASSOS","3")),guidance_scale=1.0,generator=torch.Generator().manual_seed(sum(map(ord,k)))).images[0]
    im.save(f'{out}/{k}.tmp.png');os.replace(f'{out}/{k}.tmp.png',f'{out}/{k}.png');print(k,round(time.time()-t,1),flush=True)
