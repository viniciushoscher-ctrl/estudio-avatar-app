"""QR de cena: parece um QR, mas nenhum leitor o reconhece (os três cantos estão quebrados e os pontos são sorteados). Grava fq0..fq3.png na pasta atual."""
import numpy as np
from PIL import Image
def fq(sem,n=29,px=36,esc=(16,16,20)):
    r=np.random.default_rng(sem);m=(r.random((n,n))<.48).astype(int)
    for y0,x0,corte in ((0,0,1),(0,n-7,2),(n-7,0,3)):
        m[max(0,y0-1):y0+8,max(0,x0-1):x0+8]=0;b=np.zeros((7,7),int);b[0]=b[-1]=1;b[:,0]=b[:,-1]=1;b[2:5,2:5]=1
        b[2:5,3]=0 if corte==1 else b[2:5,3];b[3,:]=0 if corte!=1 else b[3,:]     # corta o anel e o miolo: sem a proporção 1:1:3:1:1
        if corte==1: b[:,3]=0
        if corte==2: b[2,4]=0;b[0,2:4]=0
        if corte==3: b[4,2]=0;b[6,3:5]=0
        m[y0:y0+7,x0:x0+7]=b
    q=np.full((n+4,n+4,3),255,np.uint8);q[2:-2,2:-2][m==1]=esc
    return Image.fromarray(q.repeat(px,0).repeat(px,1))
if __name__=='__main__':
    for i in range(4): fq(97+i).save(f'fq{i}.png')
