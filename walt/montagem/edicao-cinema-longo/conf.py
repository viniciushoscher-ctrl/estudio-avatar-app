"""conf.py PASTA_JPG SAIDA COLUNAS POR_FOLHA: folhas de contato do vídeo inteiro."""
import sys,glob,cv2,numpy as np
f=sorted(glob.glob(sys.argv[1]+'/*.jpg'),key=lambda x:float(x.split('/')[-1][:-4]));C=int(sys.argv[3]);N=int(sys.argv[4])
for q in range(0,len(f),N):
    o=[]
    for x in f[q:q+N]:
        i=cv2.resize(cv2.imread(x),(400,225),interpolation=cv2.INTER_AREA);cv2.putText(i,x.split('/')[-1][:-4],(4,220),0,.5,(0,255,255),1);o.append(i)
    o+=[np.zeros_like(o[0])]*(-len(o)%C);cv2.imwrite(f'{sys.argv[2]}{q//N}.jpg',np.vstack([np.hstack(o[k:k+C]) for k in range(0,len(o),C)]),[1,85])
