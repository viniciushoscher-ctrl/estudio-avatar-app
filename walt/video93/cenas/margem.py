"""margem.py: empurra 3,5% para a direita as telas de TV com menu na esquerda, para o zoom da câmera não cortar os ícones"""
import cv2,os
os.makedirs('velho/tv',exist_ok=True)
for n in 'rail_kid rail_me rail_set rail_sub auto_on auto_off prev_on prev_off parent clear pause unlink link kid me knee later look subs'.split():
    f=f'img/tv_{n}.png';g=f'velho/tv/{n}.png'
    if os.path.exists(g): continue
    im=cv2.imread(f);cv2.imwrite(g,im);k=round(im.shape[1]*.035)
    cv2.imwrite(f+'.t.png',cv2.copyMakeBorder(im,0,0,k,0,cv2.BORDER_REPLICATE)[:,:-k]);os.replace(f+'.t.png',f);print(n,end=' ')
