# recorta o barco pelo contorno, vira de cabeça para baixo e pousa sobre os cavaletes vazios
# uso: virado.py origem fundo saida x y largura giro
import cv2,numpy as np,sys
src,fundo,saida=sys.argv[1:4];X,Y,LG,gi=map(float,sys.argv[4:8]);a=cv2.imread(src);b=cv2.imread(fundo)
P=np.array([[193,271],[260,279],[330,276],[450,262],[600,240],[750,224],[880,217],[960,222],[1001,238],[999,262],[976,267],[965,310],[940,370],[905,425],[862,464],[828,490],[760,508],[650,526],[560,530],[450,524],[380,508],[330,478],[290,430],[250,370],[222,303],[196,296]],float)
c=np.array([597,374.]);t=np.linspace(0,1,len(P)+1);z=lambda p:tuple(np.round(p*16).astype(int))
m=np.zeros(a.shape[:2],'uint8');cv2.fillPoly(m,[np.round(P*16).astype(int)],255,cv2.LINE_AA,4)
s=LG/808;M=cv2.getRotationMatrix2D((597,656-374),gi,s);w,h=int(900*s),int(520*s);M[:,2]+=np.array([w/2,h/2])-np.array([597,656-374])
f=lambda i:cv2.warpAffine(i[::-1],M,(w,h),flags=cv2.INTER_AREA)
C=f(a).astype(float);q=cv2.GaussianBlur(f(m),(0,0),.9).astype(float)/255
g=np.linspace(1.18,.7,h)[:,None,None];X,Y=int(X),int(Y);S=np.zeros(b.shape[:2]);S[Y:Y+h,X:X+w]=q[:b.shape[0]-Y,:b.shape[1]-X]
s2=cv2.GaussianBlur(np.roll(S,20,0),(0,0),16);o=b*(1-.6*s2[...,None]);r=o[Y:Y+h,X:X+w];q=q[...,None]
o[Y:Y+h,X:X+w]=r*(1-q)+np.clip(C*g,0,255)*q;cv2.imwrite(saida,o.astype('uint8'))
