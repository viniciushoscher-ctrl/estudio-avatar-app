import sys,cv2,numpy as np
for n in sys.argv[1:]:
    a=cv2.imread(f'/home/user/tpose/out/{n}.png');f=cv2.GaussianBlur(a,(0,0),.8);g=(f.min(2)>241).astype('uint8');k,l=cv2.connectedComponents(g,connectivity=4)
    b=set(l[0])|set(l[:,0])|set(l[:,-1])|{x for x in set(l[-1]) if n=='ticket'};b.discard(0);m=255-(np.isin(l,list(b))*255).astype('uint8')
    if n=='envelope': cv2.fillPoly(m,[np.array([[222,452],[472,372],[560,578],[300,650]])],255)
    k,l,st,_=cv2.connectedComponentsWithStats((m>0).astype('uint8'));m=((l==1+st[1:,4].argmax())*255).astype('uint8')
    m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3)),iterations=2),(0,0),1);cv2.imwrite(f'cut_{n}.png',np.dstack([a,m]))
