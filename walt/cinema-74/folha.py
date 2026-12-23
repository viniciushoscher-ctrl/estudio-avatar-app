import sys,glob,cv2,numpy as np
d,out,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]);F=sorted(glob.glob(d+'/*.jpg'));ims=[]
for f in F:
    im=cv2.resize(cv2.imread(f),(480,270),interpolation=cv2.INTER_AREA);cv2.putText(im,f.split('/')[-1][:-4],(6,20),0,.6,(0,0,0),4);cv2.putText(im,f.split('/')[-1][:-4],(6,20),0,.6,(0,255,255),1);ims.append(im)
while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out,cv2.vconcat([cv2.hconcat(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,85])
