"""python folha.py saida.jpg nome1 nome2 ...: folha de contato das imagens (conferência)"""
import cv2,sys,numpy as np
ns=sys.argv[2:];c=min(4,len(ns));L=[]
for n in ns:
    im=cv2.resize(cv2.imread(f'img/{n}.png'),(480,270),interpolation=cv2.INTER_AREA);cv2.putText(im,n,(8,24),0,.7,(0,255,255),2);L.append(im)
while len(L)%c: L.append(np.zeros_like(L[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]))
