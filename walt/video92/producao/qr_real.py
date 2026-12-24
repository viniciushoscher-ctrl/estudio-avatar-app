"""Põe um QR de verdade no cartão da mesa (link da apostila) e um inofensivo no adesivo do parquímetro."""
import cv2,numpy as np
def q(t):
    z=cv2.QRCodeEncoder.create().encode(t);return cv2.resize(z,None,fx=20,fy=20,interpolation=cv2.INTER_NEAREST)
def poe(arq,t,quad,sat,dedo=None):
    a=cv2.imread('img_ruins/'+arq+'_orig.png').astype(np.float32);h,w=a.shape[:2];z=q(t);n=z.shape[0]
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[n,0],[n,n],[0,n]]),np.float32(quad))
    G=cv2.resize(z,None,fx=1,fy=1);T=cv2.warpPerspective(255-G,M,(w*3,h*3),flags=cv2.INTER_LINEAR) if 0 else cv2.warpPerspective(cv2.GaussianBlur(255-G,(0,0),4),M,(w,h),flags=cv2.INTER_LINEAR)
    m=((a.max(2)-a.min(2)<sat)&(a.min(2)>60)).astype(np.uint8)
    if dedo: cv2.fillPoly(m,[np.int32(dedo)],0)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9)));m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)
    T=(cv2.GaussianBlur(T,(0,0),.7)/255.*m*.88)[...,None];cv2.imwrite('img/'+arq+'.png',np.clip(a*(1-T)+30*T,0,255).astype(np.uint8))
poe('qr_mesa','https://phonesecurityguide.gumroad.com/l/phone-security-guide',[(578,312),(797,311),(803,543),(584,545)],140)
poe('parquimetro','EXAMPLE ONLY',[(750,205),(1015,170),(1012,580),(765,525)],140,[(700,300),(770,312),(815,322),(838,303),(862,292),(886,298),(900,320),(901,340),(890,372),(860,402),(820,432),(780,452),(720,472),(690,470)])
