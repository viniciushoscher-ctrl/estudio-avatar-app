import sys,cv2,numpy as np
src=open('build.py').read().split("exec(open(")[0];sys.argv=['x'];exec(src)
a=cv2.imread('/home/user/c90/imgt/w_t2.png');g=(a.min(2)>225).astype('uint8');k,l=cv2.connectedComponents(g)
b=set(l[0])|set(l[:,0])|set(l[:,-1]);b.discard(0);cc=np.bincount(l.ravel());b|={i for i in range(1,k) if cc[i]>1500 and np.argwhere(l==i)[:,0].mean()>520};m=255-(np.isin(l,list(b))*255).astype('uint8')
m=cv2.erode(m,np.ones((3,3)),iterations=2);m=cv2.GaussianBlur(m,(0,0),1.1)
a=np.clip(255*(a/255.)**.82,0,255).astype('uint8')
cv2.imwrite('w.png',np.dstack([a,m]))
O=lambda *a:'<svg class=o>'+''.join(a)+'</svg>'
tg='<i style="width:150px;height:88px;border-radius:44px;background:#34c759;position:relative;flex:none;display:block"><i style="position:absolute;right:6px;top:6px;width:76px;height:76px;border-radius:50%;background:#fff;box-shadow:0 3px 8px #0004"></i></i>'
scr=f'<div style="position:absolute;left:34px;right:34px;top:96px"><div style="font:800 82px Inter Display;letter-spacing:-3px;margin:0 0 18px 6px">Tracking</div><div style="background:#fff;border-radius:36px;padding:26px 26px 26px 30px;display:flex;align-items:center;justify-content:space-between;font:800 46px/1.12 Inter;letter-spacing:-2px"><span>Allow Apps to<br>Request to Track</span>{tg}</div></div>'
w='<img src="w.png" style="position:absolute;left:470px;top:-14px;width:1010px;filter:drop-shadow(0 0 12px #0003)">'
h=w+P(-16,262,640,1000,scr,rot=0)+T(30,30,168,'this <b class=x>one!</b>')
h+=O(ring(470,597,112,74,0,13),arrow(640,205,730,400,592,548,15))
open('90.html','w').write(f'<html><head><style>{CT}body{{background:#dff3ee}}</style></head><body>{h}</body></html>')
shots([dict(w=1280,h=720,html=os.path.abspath('90.html'),out='90.png')])
im=Image.open('90.png').convert('RGB');im.save('thumb-v90.jpg',quality=93)
G=Image.new('RGB',(1280,820),'#888');G.paste(im,(0,0));G.paste(im.resize((160,90),Image.LANCZOS),(20,725));G.save('v.jpg')
