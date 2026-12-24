"""Troca o texto ilegível que o gerador escreve (cardápio e lupa) por texto de verdade, na perspectiva da foto."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/usr/share/fonts/truetype/liberation/LiberationSerif-'
def f(n,b=1): return ImageFont.truetype(D+('Bold' if b else 'Regular')+'.ttf',n)
def poe(arq,quad,limpa,W,H,des,tinta,bl):
    a=cv2.imread('img_ruins/'+arq+'_orig.png').astype(np.float32);h,w=a.shape[:2]
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32(limpa)],255);ms=cv2.GaussianBlur(m,(0,0),7)[...,None]/255.
    c=cv2.morphologyEx(a.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)));c=cv2.GaussianBlur(c,(0,0),14).astype(np.float32)
    c+=np.random.default_rng(2).normal(0,2.5,(h,w,1));a=a*(1-ms)+c*ms
    t=Image.new('L',(W,H),0);des(ImageDraw.Draw(t));M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32(quad))
    T=cv2.warpPerspective(cv2.GaussianBlur(np.asarray(t),(0,0),1.6),M,(w,h),flags=cv2.INTER_AREA);T=cv2.GaussianBlur(T,(0,0),bl)[...,None]/255.*.9
    cv2.imwrite('img/'+arq+'.png',np.clip(a*(1-T)+np.float32(tinta)*T,0,255).astype(np.uint8))
def menu(d):
    d.text((700,150),"Sunday Supper",font=f(150),fill=255,anchor='mm');d.line((350,260,1050,260),fill=255,width=6)
    for i,(p,x) in enumerate([('Tomato Soup','6'),('Chicken Pot Pie','14'),('Roast Beef','18'),('Baked Fish','16'),('Green Beans','5'),('Apple Pie','7')]):
        y=380+i*135;d.text((150,y),p,font=f(98),fill=255,anchor='lm');d.text((1250,y),x,font=f(98),fill=255,anchor='rm')
def lupa(d):
    for i,l in enumerate(['Take one tablet','every morning','with a full glass','of water.']): d.text((500,110+i*170),l,font=f(135),fill=255,anchor='mm')
import sys
poe('cardapio',[(165,325),(645,140),(1215,385),(735,690)],[(200,325),(640,150),(1180,385),(735,660)],1400,1200,menu,(40,45,50),.8)
poe('lupa',[(368,345),(785,205),(900,410),(478,560)],[(340,350),(790,185),(900,330),(890,450),(520,575),(400,520)],1000,740,lupa,(45,45,45),1.0)
