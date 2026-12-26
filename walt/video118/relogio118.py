# acerta o relógio do Vernon para 12:04: apaga números e ponteiros e redesenha
import cv2,numpy as np,math,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
I='/home/user/v118/img/relogio_1204.png' if len(sys.argv)<2 else sys.argv[1]
a=cv2.imread(I);cx,cy=648,301
rx,ry=172,200   # face visível (elipse) a partir do centro
m=np.zeros(a.shape[:2],np.uint8);cv2.ellipse(m,(cx,cy),(rx,ry),0,0,360,255,-1)
f=a.copy();f[m==0]=np.median(a[m>0],0);b=cv2.morphologyEx(f,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)));b=cv2.GaussianBlur(b,(0,0),14)
b=np.clip(b+np.random.default_rng(1).normal(0,1.6,b.shape),0,255)
k=(cv2.GaussianBlur(m,(0,0),2)/255.)[...,None];o=(a*(1-k)+b*k).astype(np.uint8)
S=4;L=Image.new('RGBA',(1152*S,656*S));d=ImageDraw.Draw(L);C=(34,42,46,240)
def P(t,r): return ((cx+r*KX*math.sin(t))*S,(cy-r*math.cos(t))*S)
KX=.85;R=190
F=ImageFont.truetype('/home/user/cine/fone/Inter-Bold.ttf' if False else '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',36*S)
for i in range(60):
    t=i*math.pi/30;g=i%5==0;d.line([P(t,R),P(t,R-(13 if g else 9))],fill=C,width=(5 if g else 2)*S)
for h in range(1,13):
    x,y=P(h*math.pi/6,R-38);d.text((x,y),str(h),font=F,fill=C,anchor='mm')
def H(t,r,w,q):
    n=(math.cos(t)*w*S,math.sin(t)*w*S);p=P(t,r);z=P(t+math.pi,26);d2=q
    d2.polygon([(z[0]-n[0],z[1]-n[1]),(z[0]+n[0],z[1]+n[1]),(p[0]+n[0]*.45,p[1]+n[1]*.45),(p[0]-n[0]*.45,p[1]-n[1]*.45)],fill=C)
G=Image.new('RGBA',L.size);g=ImageDraw.Draw(G)
H(math.radians(2),100,7,g);H(math.radians(24),160,5,g);g.ellipse([(cx-13)*S,(cy-13)*S,(cx+13)*S,(cy+13)*S],fill=(24,28,31,255))
sh=G.getchannel('A').resize((1152,656),Image.LANCZOS).filter(ImageFilter.GaussianBlur(4));B=Image.fromarray(o[...,::-1]).convert('RGBA')
s=Image.new('RGBA',(1152,656),(40,40,40,0));s.putalpha(sh.point(lambda v:int(v*.35)));z=Image.new('RGBA',(1152,656));z.paste(s,(9,8));B.alpha_composite(z)
for q in(L,G): B.alpha_composite(q.resize((1152,656),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.7)))
B.convert('RGB').save(sys.argv[2] if len(sys.argv)>2 else I)
