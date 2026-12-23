"""Cola um QR (só um texto de exemplo, sem link nenhum) no adesivo do parquímetro."""
import cv2,numpy as np
f=cv2.imread('img/parquimetro.png');q=cv2.QRCodeEncoder_create().encode('Example only. Never scan a sticker on a parking meter.')
q=cv2.resize(q,(400,400),interpolation=cv2.INTER_NEAREST);c=np.full((560,440),255,np.uint8);c[90:490,20:420]=q
P=np.float32([[519,279],[718,282],[724,552],[526,575]]);M=cv2.getPerspectiveTransform(np.float32([[0,0],[440,0],[440,560],[0,560]]),P)
w=cv2.warpPerspective(c,M,(f.shape[1],f.shape[0]),borderValue=255,flags=cv2.INTER_AREA);w=cv2.GaussianBlur(w,(0,0),.8).astype(np.float32)/255
cv2.imwrite('img/parquimetro.png',(f*(.16+.84*w)[...,None]).astype(np.uint8))
