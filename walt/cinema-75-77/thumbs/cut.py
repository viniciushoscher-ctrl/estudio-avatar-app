import cv2,numpy as np
F='/mnt/project-files/canal-walt/walt-avatar/fotos-originais/'
for n in '13 14 17'.split():
    a=cv2.imread(F+f'walt-{n}.jpg');g=(a.min(2)>222).astype('uint8');h,w=g.shape
    k,l=cv2.connectedComponents(g);b=set(l[0])|set(l[:,0])|set(l[:,-1]);b.discard(0)
    m=255-(np.isin(l,list(b))*255).astype('uint8');m=cv2.erode(m,np.ones((3,3)));cv2.imwrite(f'cut/m{n}.png',cv2.GaussianBlur(m,(0,0),1.2));print(n,a.shape)
