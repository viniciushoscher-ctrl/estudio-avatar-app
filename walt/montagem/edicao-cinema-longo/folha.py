import sys,cv2,numpy as np,glob
F=sys.argv[3:];n=int(sys.argv[2]);T=[]
for f in F:
    im=cv2.resize(cv2.imread(f),(480,270),interpolation=cv2.INTER_AREA);cv2.putText(im,f.split('/')[-1][:-4],(6,20),0,.6,(0,255,255),2);T.append(im)
while len(T)%n:T.append(T[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]))
