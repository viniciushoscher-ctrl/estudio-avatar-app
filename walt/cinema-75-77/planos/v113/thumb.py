"""Thumb do 113 (na pasta com build.py): caixa com moedas douradas, uma com o papel rasgado, e o Walt mordendo a moeda. imgt/ vem de t.json."""
import sys
src=open('build.py').read().split("exec(open(")[0];sys.argv=['x'];exec(src)
D='/home/user/c113/'
import cv2,numpy as np
def corta(n,tol):
    """tira o fundo branco e as sombras claras; fica só o maior contorno"""
    a=cv2.imread(D+f'imgt/{n}.png');g=cv2.copyMakeBorder(a,2,2,2,2,cv2.BORDER_CONSTANT,value=(255,255,255));m=np.zeros((g.shape[0]+2,g.shape[1]+2),np.uint8)
    if n[0]=='w': g=g[:-2];m=m[:-2]
    cv2.floodFill(g.copy(),m,(0,0),0,(tol,)*3,(tol,)*3,4|cv2.FLOODFILL_FIXED_RANGE|cv2.FLOODFILL_MASK_ONLY|(255<<8));bg=m[1:-1,1:-1]>0
    fg=cv2.morphologyEx((~bg).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)));ct,_=cv2.findContours(fg,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);fg[:]=0;cv2.drawContours(fg,[max(ct,key=cv2.contourArea)],-1,1,-1)
    al=cv2.GaussianBlur(cv2.erode(fg*255,np.ones((3,3))),(0,0),1.0)[2:2+a.shape[0],2:2+a.shape[1]]
    cv2.imwrite(D+f'thumb/{n}.png',np.dstack([a,al]))
corta('w_thumb1',14);corta('caixa_thumb',60);corta('moeda_rasgada',95)
O=lambda *a:'<svg class=o>'+''.join(a)+'</svg>'
im=lambda n,x,y,w,r=0,s='':f'<img src="{n}.png" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);{s}">'
SO='filter:drop-shadow(0 16px 18px #0006)'
h=im('w_thumb1',590,-26,790)+im('caixa_thumb',-95,150,640,0,SO)+im('moeda_rasgada',300,310,440,10,'filter:hue-rotate(-9deg) saturate(1.25) brightness(1.12) drop-shadow(0 16px 18px #0006)')
h+=T(20,16,145,'<b class=x>NOT GOLD?!</b>',ex='white-space:nowrap;z-index:5')
h+=O(ring(520,530,186,172,0,15),arrow(330,235,440,225,476,330,24))
open('113.html','w').write(f'<html><head><style>{CT}body{{background:linear-gradient(100deg,#fff 30%,#bfe3ff)}}</style></head><body>{h}</body></html>')
shots([dict(w=1280,h=720,html=os.path.abspath('113.html'),out='113.png')])
im=Image.open('113.png').convert('RGB');im.save('thumb-v113.jpg',quality=93)
G=Image.new('RGB',(1280,820),'#888');G.paste(im,(0,0));G.paste(im.resize((160,90),Image.LANCZOS),(20,725));G.save('v.jpg')
