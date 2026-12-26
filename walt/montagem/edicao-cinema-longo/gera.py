import sys;sys.path[:0]=['/tmp/imgpkgs2','/tmp/hub_new']
import torch,json,time,os,gc
from diffusers import Flux2KleinPipeline
M="black-forest-labs/FLUX.2-klein-4B"
LENTA="bf16" not in open("/proc/cpuinfo").read()   # máquina sem AMX/bf16: bfloat16 é emulado (4 a 12x mais lento)
class L8(torch.nn.Module):
    """Linear em int8: pesos por canal, entrada por ficha (cada linha dividida pelo seu maior valor). Erro medido de 0,9%."""
    def __init__(s,l):
        super().__init__();w=l.weight.data.float();c=(w.abs().amax(1)/127).clamp_min(1e-9)
        s.in_features,s.out_features=l.in_features,l.out_features
        s.p=torch.ops.quantized.linear_prepack(torch.quantize_per_channel(w,c.double(),torch.zeros(len(c),dtype=torch.long),0,torch.qint8),None);s.b=None if l.bias is None else l.bias.data.float()
    def forward(s,x):
        d=x.dtype;x=x.float();m=x.abs().amax(-1,keepdim=True).clamp_min(1e-9);y=torch.ops.quantized.linear_dynamic(x/m,s.p,False)*m
        return (y if s.b is None else y+s.b).to(d)
def leve(m):
    for n,f in list(m.named_children()):
        if type(f) is torch.nn.Linear: setattr(m,n,L8(f));del f
        else: leve(f)
    return m
if LENTA: torch.backends.quantized.engine='x86'
P=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True)
W,H=int(sys.argv[3]),int(sys.argv[4]);torch.set_num_threads(4)
P={k:v for k,v in P.items() if not os.path.exists(f'{out}/{k}.png')}
emb=f'{out}/emb.pt';E=torch.load(emb) if os.path.exists(emb) else {}
falta=[k for k in P if P[k] not in E]
if falta:
    p=Flux2KleinPipeline.from_pretrained(M,transformer=None,vae=None,torch_dtype=torch.bfloat16)
    if LENTA: leve(p.text_encoder).float();gc.collect();print('texto em int8',flush=True)
    for k in falta:
        t=time.time()
        with torch.no_grad(): r=p.encode_prompt(prompt=P[k],max_sequence_length=256)
        E[P[k]]=r[0].to(torch.bfloat16).clone(); print('emb',k,round(time.time()-t,1),flush=True)
    torch.save(E,emb);del p;gc.collect()
p=Flux2KleinPipeline.from_pretrained(M,text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16)
p.vae.to(memory_format=torch.channels_last);_d=p.vae.decode;p.vae.decode=lambda z,*a,**k:_d(z.contiguous(memory_format=torch.channels_last),*a,**k)
for m in(p.transformer,p.vae): # pesos na memória comum, em páginas grandes: lidos direto do arquivo a máquina fica lenta
    if LENTA: leve(m).float();gc.collect()
    for q in m.parameters(): q.data=q.data.clone()
for k,v in P.items():
    t=time.time()
    im=p(prompt_embeds=E[v].float() if LENTA else E[v],height=H,width=W,num_inference_steps=int(os.environ.get("PASSOS","3")),guidance_scale=1.0,generator=torch.Generator().manual_seed(sum(map(ord,k)))).images[0]
    im.save(f'{out}/{k}.png');print(k,round(time.time()-t,1),flush=True)
