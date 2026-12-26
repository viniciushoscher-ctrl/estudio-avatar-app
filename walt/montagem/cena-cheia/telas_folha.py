"""folhas de contato das telas do celular com a fala de cada trecho: python ../nucleo/telas_folha.py PASTA_SAIDA (acha tela parada ou fora de hora)"""
import json,sys,os,textwrap
from PIL import Image,ImageDraw,ImageFont
O=sys.argv[1];os.makedirs(O,exist_ok=True)
L=json.load(open('shots.json'));P=json.load(open('palavras.json'))
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
W=[w for v in json.load(open('tempos.json')).values() for w in v['pal']]
def fala(a,b): return ' '.join(w[0] for w in W if a<=w[1]<b)
C=[]
for s in L:
    if s['tipo'] not in('motor','fone'): continue
    b=f"fr/m{round(s['ini']*25)}_{round((s['fim']-s['ini'])*25)}" if s['tipo']=='motor' else f"fr/f{s['id']}"
    if not os.path.exists(b+'.json'): continue
    m=json.load(open(b+'.json'));m=m['m'] if isinstance(m,dict) else m
    im=Image.open(f"{b}_{m[int(len(m)*.7)]}.png").convert('RGB').resize((260,532))
    t=Image.new('RGB',(280,680),'white');t.paste(im,(10,0));ImageDraw.Draw(t).text((6,536),'\n'.join(textwrap.wrap(f"{s['id']} [{s['cam']}] {fala(s['ini'],s['fim'])}",31)[:8]),fill='black',font=F);C.append(t)
for k in range(0,len(C),24):
    f=Image.new('RGB',(280*8,680*3),'white')
    for i,c in enumerate(C[k:k+24]): f.paste(c,(i%8*280,i//8*680))
    f.save(f'{O}/{k//24:02d}.jpg',quality=82)
print(len(C))
