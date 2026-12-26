"""relogio.py CX CY RAIO: desenha o mostrador com a hora certa sobre img/clock_base.png -> img/clock_HMM.png (CX, CY e RAIO do mostrador na imagem)"""
import sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
cx,cy,r=map(float,sys.argv[1:4]);K=4;b=Image.open('img/clock_base.png').convert('RGB')
import cv2,numpy as np
g=np.array(b);yy,xx=np.mgrid[:g.shape[0],:g.shape[1]];D=np.hypot(xx-cx,yy-cy)      # apaga os ponteiros gerados: fundo suave + o mesmo grão
L=cv2.cvtColor(g,cv2.COLOR_RGB2GRAY).astype(np.float32);f=cv2.medianBlur(cv2.cvtColor(g,cv2.COLOR_RGB2GRAY),71).astype(np.float32)
m=((f-L>9)&(D<r*.9)).astype(np.uint8);m=cv2.dilate(m,np.ones((9,9),np.uint8));q=cv2.GaussianBlur(cv2.inpaint(g,m,9,cv2.INPAINT_TELEA),(0,0),9).astype(np.float32)
gr=np.random.default_rng(1).normal(0,3,g.shape[:2])[...,None];a=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]
b=Image.fromarray(np.clip(g*(1-a)+(q+gr)*a,0,255).astype(np.uint8))
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',int(r*.2*K))
def hora(h,m):
    q=int(r*2*K);t=Image.new('L',(q,q),0);d=ImageDraw.Draw(t);c=q/2;R=r*K
    P=lambda a,k:(c+R*k*math.sin(a),c-R*k*math.cos(a))
    for i in range(60): d.line([P(i*math.pi/30,.93),P(i*math.pi/30,.985 if i%5 else .99)],fill=200,width=int(R*(.012 if i%5 else .028)))
    for i in range(1,13): d.text(P(i*math.pi/6,.77),str(i),font=F,fill=215,anchor='mm')
    s=Image.new('L',(q,q),0);e=ImageDraw.Draw(s)
    for a,k,w in((2*math.pi*(h%12+m/60)/12,.5,.06),(2*math.pi*m/60,.72,.04)):
        p=a+math.pi/2;v=lambda z,o:(z[0]+R*o*math.sin(p),z[1]-R*o*math.cos(p));A=P(a,-.12);B=P(a,k)
        e.polygon([v(A,w*.5),v(A,-w*.5),v(P(a,k*.8),-w*.55),B,v(P(a,k*.8),w*.55)],fill=245)
    e.ellipse([c-R*.05,c-R*.05,c+R*.05,c+R*.05],fill=250)
    n=int(r*2);x,y=int(cx-r),int(cy-r);im=b.copy()
    so=ImageChops.offset(s,int(R*.025),int(R*.035)).resize((n,n),3).filter(ImageFilter.GaussianBlur(r*.02)).point(lambda z:int(z*.35))
    im.paste((25,12,8),(x,y),so)
    for l in(t,s): im.paste((38,24,18),(x,y),l.resize((n,n),3).filter(ImageFilter.GaussianBlur(.7)))
    im.save(f'img/clock_{h}{m:02d}.png')
for h,m in((7,0),(8,0),(8,30),(3,30),(9,0),(9,30),(10,30)): hora(h,m)
