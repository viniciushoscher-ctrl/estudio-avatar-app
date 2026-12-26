"""Vídeo 108: acende a luzinha azul no bolso de cima do casaco da Dorothy (img-sem-luz guarda a imagem original)."""
import cv2,numpy as np,os,shutil,sys
B='/home/user/v108/';os.makedirs(B+'img-sem-luz',exist_ok=True)
# nome: x, y da luz, raio, largura do telefone (0 = só a luz), inclinação em graus
L=dict(t_dorothy=(628,384,2.6,13,8),t_dorothy_mao=(566,322,2.8,14,-20),t_dorothy_nota=(738,338,3.2,17,10),t_dorothy_vai=(596,404,2,9,10),
dor_rosto=(905,590,6,66,6),dor_meio=(708,478,4.2,42,-3),dor_meio_2=(810,560,5.5,58,6),dor_carro=(706,375,4,34,8),quiosque_2=(548,392,4,30,-14),
mulher_ajuda=(862,436,4.5,38,-2),atendente=(872,462,4.5,38,-4))
def pinta(n):
    x,y,r,w,a=L[n];o=f'{B}img-sem-luz/{n}.png'
    if not os.path.exists(o):shutil.copy(f'{B}img/{n}.png',o)
    S=4;im=cv2.imread(o);H,W=im.shape[:2];g=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC).astype(np.float32)
    M=cv2.getRotationMatrix2D((x*S,y*S),-a,1);P=lambda px,py:(M@np.array([px*S,py*S,1])).astype(int)
    if w:
        h=w*.42;m=np.zeros(g.shape[:2],np.uint8);x0,x1=x-w*.28,x+w*.72;y0,y1=y-h*.5,y+h*.55;c=w*.13
        pts=[P(x0+c-c*np.cos(t),y0+c-c*np.sin(t)) for t in np.linspace(0,np.pi/2,8)]+[P(x1-c+c*np.sin(t),y0+c-c*np.cos(t)) for t in np.linspace(0,np.pi/2,8)]+[P(x1,y1),P(x0,y1)]
        cv2.fillPoly(m,[np.array(pts)],255);k=max(3,int(w*.05*S)|1);m=cv2.GaussianBlur(m,(k,k),0)[...,None]/255.
        g=g*(1-m)+np.array([26,20,18],np.float32)*m
        for dy,cor,f in((0,.45,1),(w*.05,1.25,1)): # boca do bolso: sombra e costura
            q=np.zeros(g.shape[:2],np.uint8);cv2.line(q,tuple(map(int,P(x0-w*.35,y1+dy))),tuple(map(int,P(x1+w*.35,y1+dy))),255,max(2,int(w*.035*S)));q=cv2.GaussianBlur(q,(k,k),0)[...,None]/255.
            g=g*(1-q*.8)+g*cor*q*.8
    yy,xx=np.mgrid[0:H*S,0:W*S].astype(np.float32)/S;d=np.hypot(xx-x,yy-y)
    lz=np.exp(-(d/(r*3.2))**2)*.75+np.exp(-(d/(r*8))**2)*.22
    g+=lz[...,None]*np.array([255,120,20],np.float32);c=np.clip((r-d)*2+.5,0,1)[...,None];g=g*(1-c)+np.array([255,215,150],np.float32)*c
    cv2.imwrite(f'{B}img/{n}.png',cv2.resize(np.clip(g,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_AREA))
for n in(sys.argv[1:] or L):pinta(n)
