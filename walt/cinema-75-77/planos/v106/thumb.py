"""Thumb do 106 (na pasta com build.py): iPhone com aviso inventado de depósito trocado, Walt de camisa xadrez com o molho de chaves. imgt/ vem de t.json."""
import sys
src=open('build.py').read().split("exec(open(")[0];sys.argv=['x'];exec(src)
D='/home/user/c106/'
import cv2,numpy as np
a=cv2.imread(D+'imgt/w_thumb2.png');g=cv2.copyMakeBorder(a,2,0,2,2,cv2.BORDER_CONSTANT,value=(255,255,255));m=np.zeros((g.shape[0]+2,g.shape[1]+2),np.uint8)
cv2.floodFill(g.copy(),m,(0,0),0,(13,)*3,(13,)*3,4|cv2.FLOODFILL_FIXED_RANGE|cv2.FLOODFILL_MASK_ONLY|(255<<8));bg=m[3:-1,3:-3]>0
fg=cv2.morphologyEx((~bg).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15)));ct,_=cv2.findContours(fg,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);fg[:]=0;cv2.drawContours(fg,[max(ct,key=cv2.contourArea)],-1,1,-1);k=np.zeros_like(fg);k[int(.5*len(k)):]=1;bg=(fg==0)|(bg&(k>0))
al=cv2.GaussianBlur(cv2.erode((~bg).astype(np.uint8)*255,np.ones((3,3))),(0,0),1.0);cv2.imwrite(D+'thumb/walt.png',np.dstack([a,al[:a.shape[0],:a.shape[1]]]))
O=lambda *a:'<svg class=o>'+''.join(a)+'</svg>'
SINO='<svg viewBox="0 0 24 24" width=74 height=74 fill="#fff"><path d="M12 2 2 8v2h20V8L12 2zM4 12h3v7H4zM10.500 12h3v7h-3zM17 12h3v7h-3zM3 20h18v2H3z"/></svg>'
m=f'<div style="position:absolute;inset:0;background:linear-gradient(#dfe8f5,#b9cbe4)"></div><div style="position:absolute;left:20px;right:20px;top:82px;background:#fff;border-radius:44px;padding:24px 26px 34px;box-shadow:0 14px 34px #0003"><div style="display:flex;align-items:center;gap:20px;font:800 40px Inter;color:#333"><span style="width:84px;height:84px;border-radius:26px;background:#1c4a86;display:flex;align-items:center;justify-content:center">{SINO}</span>ALERT<span style="margin-left:auto;font-weight:500;color:#888">now</span></div><div style="font:900 79px/1.04 Inter Display;letter-spacing:-4px;margin-top:16px;color:#111;white-space:nowrap">Your deposit<br>account was<br><span style="font-size:104px;color:#111;display:inline-block;margin-top:16px;padding-left:14px">changed</span></div></div>'
w='<img src="walt.png" style="position:absolute;left:530px;top:-8px;width:790px">'
h=P(30,168,590,1000,m,rot=-4,bg='#dfe8f5')+w+T(24,10,176,'<b class=x>LOCK IT!</b>')
h+=O(ring(314,632,240,66,-4,14))
open('106.html','w').write(f'<html><head><style>{CT}body{{background:linear-gradient(100deg,#fff 30%,#ffe9b0)}}</style></head><body>{h}</body></html>')
shots([dict(w=1280,h=720,html=os.path.abspath('106.html'),out='106.png')])
im=Image.open('106.png').convert('RGB');im.save('thumb-v106.jpg',quality=93)
G=Image.new('RGB',(1280,820),'#888');G.paste(im,(0,0));G.paste(im.resize((160,90),Image.LANCZOS),(20,725));G.save('v.jpg')
