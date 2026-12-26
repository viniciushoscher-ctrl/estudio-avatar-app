"""acha e corta a moldura clara (ou preta) de foto impressa que algumas imagens trazem. python borda.py [corta]"""
import sys,glob,os,numpy as np
from PIL import Image
for f in sorted(glob.glob('img/*.png')):
    im=Image.open(f).convert('RGB')
    if im.size!=(1152,656): continue
    a=np.asarray(im).astype(int);H,W=a.shape[:2];L=[]
    for g in (a,a[::-1],a.transpose(1,0,2),a[:,::-1].transpose(1,0,2)):      # cima, baixo, esquerda, direita
        ref=np.median(g[1],axis=0);n=0
        if ref.min()>185 or ref.max()<45:
            while n<40 and (np.abs(g[n]-ref).max(1)<38).mean()>.9: n+=1
        L.append(n if 0<n<40 else 0)
    if sum(x>0 for x in L)>=2:
        m=max(L)+8;print(os.path.basename(f),L)
        if 'corta' in sys.argv:
            my=round(m*H/W);im.crop((m,my,W-m,H-my)).resize((W,H),Image.LANCZOS).save(f+'.t.png');os.replace(f+'.t.png',f)
