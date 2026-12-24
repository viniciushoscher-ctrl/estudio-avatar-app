"""Retoques em duas imagens do 97: borda WALT legível em w_serio e quadradinho falso no rótulo do xampu."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
a=cv2.imread('img/w_serio.png');m=np.zeros(a.shape[:2],np.uint8);m[700:739,898:983]=255
a=cv2.inpaint(a,m,5,cv2.INPAINT_TELEA);n=np.random.default_rng(1).normal(0,4,a.shape[:2]);a=np.clip(a+(n*(m>0))[...,None],0,255).astype(np.uint8)
im=Image.fromarray(a[:,:,::-1]);t=Image.new('RGBA',(400,200));ImageDraw.Draw(t).text((200,100),'WALT',font=ImageFont.truetype(F,112),fill=(205,190,175,235),anchor='mm')
t=t.rotate(3,resample=Image.BICUBIC).resize((100,50),Image.LANCZOS);im.paste(t,(891,694),t);im.save('img/w_serio.png')
im=Image.open('img/xampu.png').convert('RGB');cor=np.array(im)[462:468,760:850].reshape(-1,3).mean(0)
d=ImageDraw.Draw(im);d.rectangle((760,458,898,596),fill=tuple(int(c) for c in cor))
q=Image.open('fq2.png').convert('L').resize((112,112),Image.LANCZOS);q=np.array(q)[...,None]/255*(cor-28)+28
im.paste(Image.fromarray(q.astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)),(772,470));im.save('img/xampu.png')
