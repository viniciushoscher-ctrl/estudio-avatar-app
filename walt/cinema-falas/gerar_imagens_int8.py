"""gera8.py prompts.json pasta LARG ALT: igual ao gerar_imagens.py, para CPU SEM AMX: camadas lineares em int8 (VNNI), resto em fp32"""
import sys;sys.path[:0]=['/tmp/imgpkgs2','/tmp/hub_new']
import torch,json,time,os,gc,warnings;warnings.filterwarnings('ignore')
from diffusers import Flux2KleinPipeline
M="black-forest-labs/FLUX.2-klein-4B";P=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True);W,H=int(sys.argv[3]),int(sys.argv[4]);torch.set_num_threads(4)
P={k:v for k,v in P.items() if not os.path.exists(f'{out}/{k}.png')}
E=torch.load(os.environ.get('EMB',f'{out}/emb.pt')) if os.path.exists(os.environ.get('EMB',f'{out}/emb.pt')) else {}
falta=[k for k in P if P[k] not in E]
if falta:
    p=Flux2KleinPipeline.from_pretrained(M,transformer=None,vae=None,torch_dtype=torch.bfloat16)
    for k in falta:
        t=time.time()
        with torch.no_grad(): E[P[k]]=p.encode_prompt(prompt=P[k],max_sequence_length=256)[0].clone()
        print('emb',k,round(time.time()-t,1),flush=True)
    torch.save(E,f'{out}/emb.pt');del p;gc.collect()
torch.backends.quantized.engine='onednn'
from torch.ao.quantization import quantize_dynamic,per_channel_dynamic_qconfig as Q
class Q8(torch.nn.Module):
    def __init__(s,l): super().__init__();l=torch.nn.Sequential(l.float());s.q=quantize_dynamic(l,{torch.nn.Linear:Q},dtype=torch.qint8)
    def forward(s,x): return s.q(x.float())
def troca(m):
    for n,c in list(m.named_children()):
        if isinstance(c,torch.nn.Linear) and c.weight.numel()>4e6: setattr(m,n,Q8(c));gc.collect()
        elif isinstance(c,torch.nn.Linear): c.float()
        else: troca(c)
t=time.time();p=Flux2KleinPipeline.from_pretrained(M,text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16)
troca(p.transformer)
for q in list(p.transformer.parameters())+list(p.transformer.buffers()): q.data=q.data.float() if q.is_floating_point() else q.data
p.vae.float().to(memory_format=torch.channels_last);d=p.vae.decode;p.vae.decode=lambda z,*a,**k:d(z.float().contiguous(memory_format=torch.channels_last),*a,**k);print('pronto',round(time.time()-t),flush=True)
for k,v in P.items():
    t=time.time();im=p(prompt_embeds=E[v].float(),height=H,width=W,num_inference_steps=3,guidance_scale=1.0,generator=torch.Generator().manual_seed(sum(map(ord,k)))).images[0]
    im.save(f'{out}/{k}.png');print(k,round(time.time()-t,1),flush=True)
