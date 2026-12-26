"""python fq.py saida.jpg COLUNAS T0 T1: folha dos quadros de conferência em q/"""
import cv2,sys,glob,numpy as np
c=int(sys.argv[2]);a,b=map(float,sys.argv[3:5]);F=[f for f in sorted(glob.glob('q/*.jpg'),key=lambda f:float(f[2:-4])) if a<=float(f[2:-4])<=b];L=[]
for f in F:
    im=cv2.resize(cv2.imread(f),(1920//c,1080//c),interpolation=cv2.INTER_AREA);cv2.putText(im,f[2:-4],(6,16),0,.45,(0,255,255),1);L.append(im)
while len(L)%c: L.append(np.zeros_like(L[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]));print(len(F))
