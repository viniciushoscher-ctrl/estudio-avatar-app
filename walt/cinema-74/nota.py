import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
im=cv2.imread('img/a109a.png');k=1344/500
cv2.imwrite('nota0.jpg',im[100:640,440:940])
q=np.float32([[186.8,91],[325,87],[328,218],[194,222]])*k      # área abaixo do ímã
W,H=720,760;M=cv2.getPerspectiveTransform(q,np.float32([[0,0],[W,0],[W,H],[0,H]]))
p=cv2.warpPerspective(im,M,(W,H));lim=cv2.morphologyEx(p,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8));lim=cv2.GaussianBlur(lim,(0,0),18)
t=Image.new('L',(W,H),0);d=ImageDraw.Draw(t);f=ImageFont.truetype('caveat.ttf',88);f.set_variation_by_axes([600])
for i,s in enumerate(['1. Mark As Lost','2. Phone company','3. Bank','4. New passwords','5. Police report','6. Don’t remove it!']): d.text((40+(i%2)*6,38+i*112),s,255,font=f)
a=cv2.GaussianBlur(np.array(t),(0,0),1.1).astype(np.float32)[...,None]/255*.88
n=lim*(1-a)+np.array([95,45,35])*a
o=im.astype(np.float32);b=cv2.warpPerspective(n.astype(np.float32),np.linalg.inv(M),(1344,768));mk=np.zeros((H,W),np.float32);mk[26:-14,14:-14]=1;mk=cv2.GaussianBlur(mk,(0,0),6);m=cv2.warpPerspective(mk,np.linalg.inv(M),(1344,768))[...,None]
o=o*(1-m)+b*m;cv2.imwrite('img/a109ax.png',o.clip(0,255).astype(np.uint8));cv2.imwrite('nota1.jpg',o[60:680,400:960])
