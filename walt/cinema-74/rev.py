import cv2,glob,os,sys,numpy as np
v=set(open('vistos.txt').read().split()) if os.path.exists('vistos.txt') else set()
F=[f for f in sorted(glob.glob('img/a*.png'),key=os.path.getmtime) if f not in v][:int(sys.argv[1]) if len(sys.argv)>1 else 24];ims=[]
for f in F:
    im=cv2.resize(cv2.imread(f),(500,286),interpolation=cv2.INTER_AREA);cv2.putText(im,f[4:-4],(8,26),0,.8,(0,0,0),5);cv2.putText(im,f[4:-4],(8,26),0,.8,(0,255,255),2);ims.append(im)
while len(ims)%4: ims.append(np.zeros_like(ims[0]))
cv2.imwrite('rev.jpg',cv2.vconcat([cv2.hconcat(ims[i:i+4]) for i in range(0,len(ims),4)]),[1,85]);open('vistos.txt','a').write('\n'.join(F)+'\n');print(len(F))
