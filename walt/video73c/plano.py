# avisos do iOS 27 para o vídeo 73: telas, cortes e letreiros
import json,copy
R='/home/user/estudio-avatar-app/walt/motor-iphone/telas/';E=json.load(open('/home/user/am73/eventos.json'));N=json.load(open(R+'v73c.json'))['telas']
E['telas']=dict(E['telas'],set26=copy.deepcopy(E['telas']['settings']),settings=N['settings'],appearance=N['appearance']);e=lambda t,op,**k:dict(t=t,op=op,**k)
E['eventos']=[e(-.4,'show',s='settings',top=1),e(3.9,'scroll',l='Appearance',d=1.0),e(5.4,'hl',l='Appearance'),e(7.2,'tap',l='Appearance',d=.6),e(7.45,'hl',l=None),e(7.5,'push',s='appearance',d=.4),
 e(9.0,'hl',l='Bold Text'),e(9.75,'hl',l='Text Size'),e(11.6,'hl',l=None),e(11.9,'show',s='set26',top=1),e(11.92,'scroll',l='Display & Brightness',d=.1),e(12.9,'hl',l='Display & Brightness'),e(15.7,'hl',l=None),
 e(15.8,'show',s='appearance',top=1),e(17.6,'hl',l='Display Zoom'),e(21.3,'hl',l=None),e(21.4,'show',s='appearance',top=1),e(23.4,'hl',l='Bold Text'),e(24.0,'hl',l='Text Size')]
E['palco_fim']=26;json.dump(E,open('eventos.json','w'))
S=[]
def s(i,f,cam,bg,*tx): S.append(dict(ini=i,fim=f,n=1,tipo='fone',cam=cam,g=None,bg=bg,id=len(S),txt=[dict(html=h,at=a) for h,a in tx]))
s(0,4.12,'abre','d84_noite',('On <b>iOS 27</b>',2.8));s(4.12,7.92,'zoom','d84_noite');s(7.92,11.96,'abre','d84_noite',('Settings ›<br><b>Appearance</b>',.05));s(11.96,15.84,'abre','d84_noite',('iOS 26:<br><b>stay here</b>',.9))
s(15.84,18.64,'zoom','d84_noite');s(18.64,21.44,'abre','d84_noite',('iOS 27:<br><b>Appearance</b>',.05));s(21.44,23.24,'zoom','d60_olhos');s(23.24,25.84,'abre','d60_olhos',('iOS 27:<br><b>Appearance</b>',.9))
json.dump(S,open('shots.json','w'));json.dump([[x['ini'],x['fim']] for x in S],open('intervalos.json','w'))
v=json.load(open('/home/user/am73/visual.json'));json.dump(v,open('visual.json','w'))
