import json
p='/home/user/cine/v80/eventos.json'; src='/home/user/estudio-avatar-app/walt/motor-iphone/eventos-v80.json'; D=json.load(open(src)); L=D['eventos']
KP=('card','pill')
def rm(a,b,ops=None):
    global L; n=len(L); L=[e for e in L if not(a<=e['t']<=b and e['op'] not in KP and (ops is None or e['op'] in ops))]; assert len(L)<n,(a,b)
def ad(t,op,**k): L.append({'t':round(t,2),'op':op,**k})
def hl(t,l,sc=True):
    if sc: ad(t-.35,'scroll',l=l,d=.6)
    ad(t,'hl',l=l)
def tap(t,l,tg=0): ad(t,'tap',l=l,d=.6,**({'tg':1} if tg else {}))
def tog(t,s,l,v=0): tap(t,l,1); ad(t+.15,'tog',k=f'{s}|{l}',v=v,d=.45)
def nav(t,l,s): ad(t-1.0,'scroll',l=l,d=.8); tap(t,l); ad(t+.3,'push',s=s,d=.4)
# 1, 9 e 10
hl(8.6,'Remove my information'); ad(10.6,'hl',l=None); ad(49.6,'scroll',l='Name',d=.3)
rm(62.5,62.6); hl(62.3,'Lives at',0); hl(63.5,'Age',0); hl(64.5,'Lived at',0); hl(68.3,'Related to',0); hl(81.0,'Home value'); ad(83.3,'hl',l=None)
for e in L:
    if e.get('s')=='gsearch80' and 430<e['t']<436: e['t']=427.2      # a tela do Google já aparece quando ele diz o nome dela
# 15 já certo; 35: o que o Google procura
rm(433.9,434.2,['hl']); hl(435.4,'Name',0); hl(436.3,'Home address',0); hl(437.3,'Phone number',0)
tap(454.3,'Search page 1')
ad(480.8,'hl',l=None)
# 53
rm(667.8,668.2); tog(666.9,'tracking','Allow Apps to Request to Track')
# 54: lista de apps
hl(679.5,'Coupon Hub'); ad(681.9,'hl',l=None); tog(687.2,'tracking','Coupon Hub'); tog(688.0,'tracking','Daily Puzzles')
# 55
rm(691.3,696.0); ad(691.4,'pop',s='privacy',d=.4); ad(692.6,'scroll',l='Apple Advertising',d=1.6); hl(694.6,'Apple Advertising',0); tap(695.6,'Apple Advertising'); ad(695.95,'push',s='advertising',d=.4); ad(696.5,'hl',l='Personalized Ads'); tog(697.2,'advertising','Personalized Ads')
# 56
rm(706.9,709.4); ad(709.0,'pop',s='privacy',d=.4); ad(709.5,'scroll',l='Location Services',d=.6); tap(710.6,'Location Services'); ad(710.95,'push',s='locservices',d=.4); ad(712.2,'scroll',l='Maps',d=1.6)
# 59, 60, 61
rm(749.5,750.2); ad(749.5,'scroll',l='Camera',d=.8); hl(752.4,'Weather')
rm(761.0,765.4); ad(761.2,'scroll',l='Weather',d=.4); ad(761.4,'hl',l='Maps'); hl(763.2,'Weather',0); tap(763.7,'Weather'); ad(764.0,'push',s='loc-weather',d=.35); tap(764.8,'While Using the App'); ad(764.95,'ck',k='loc-weather|While Using the App',off=['loc-weather|Never','loc-weather|Ask Next Time Or When I Share','loc-weather|While Using the App or Widgets','loc-weather|Always'])
rm(774.0,775.6); hl(776.2,'Precise Location',0); tog(778.4,'loc-weather','Precise Location')
# 62
rm(784.4,786.9); ad(784.4,'pop',s='privacy',d=.4); ad(786.6,'scroll',l='Contacts',d=.8); hl(788.0,'Contacts',0); tap(788.8,'Contacts'); ad(789.1,'push',s='contacts',d=.4)
# 63: refaz o caminho
ad(799.95,'show',s='settings',top=1); ad(800.2,'scroll',l='Privacy & Security',d=.8); tap(801.6,'Privacy & Security'); ad(801.9,'push',s='privacy',d=.35); tap(802.7,'Location Services'); ad(803.0,'push',s='locservices',d=.35); ad(804.2,'scroll',l='Maps',d=1.2)
ad(810.2,'hl',l=None); ad(765.0,'vk',k='locservices|Weather',v='While Using')
# 85
rm(1099.3,1100.0); ad(1099.2,'scroll',l='Name',d=.3); ad(1102.4,'scroll',l='Remove my information',d=1.0); hl(1105.6,'Remove my information',0)
ad(1450,'hl',l=None); ad(1450.2,'scroll',l='Name',d=.3); hl(1498.2,'Lives at',0); hl(1547.3,'Lives at',0); hl(1573.3,'Related to',0)
L.sort(key=lambda e:e['t']); D['eventos']=L; json.dump(D,open(p,'w'),ensure_ascii=False)
