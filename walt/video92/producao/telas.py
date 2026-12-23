"""Telas do 92: Central de Controle desenhada em cine/cc.py, mudando junto com cada frase. Lê tempos.json e eventos-v92.json, grava eventos.json."""
import json,re,sys;sys.path.insert(0,'/home/user/cine7');import cc
from cc import pagina as pg,menu,slider,galeria,GAL,IC,VID,tela
nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
TP=json.load(open('tempos.json'));ev=json.load(open('/home/user/prod/walt/motor-iphone/eventos-v92.json'));T=ev['telas'];E=[]
def w(n,fr=None,off=0.):
    d=TP[n if isinstance(n,str) else f'{n:03d}']
    if fr is None: return d['ini']-.2+off
    A=[nz(p) for p,_ in d['pal']];B=[nz(x) for x in fr.split()]
    for i in range(len(A)-len(B)+1):
        if A[i:i+len(B)]==B: return d['pal'][i][1]-.1+off
    raise SystemExit(f'telas: {n} «{fr}»')
def poe(t,op,**k): E.append(dict(t=round(t,2),op=op,**k))
_n={}
def show(t,s,hl=None,at=.5):
    """mostra uma tela (nome ou dicionário) e, depois de um instante, marca um botão"""
    if isinstance(s,dict):
        j=json.dumps(s,sort_keys=True)
        if j not in _n: _n[j]=f'z{len(_n)}';T[_n[j]]=s
        s=_n[j]
    poe(t,'hl',l=None);poe(t+.01,'show',s=s,top=1)
    if hl: poe(t+at,'hl',l=hl)
def hl(t,l): poe(t,'hl',l=l)
def tap(t,l): poe(t,'tap',l=l,d=.6)
row=lambda l,v=None,**k:{'l':l,**({'v':v} if v else {}),**k}
TOPO='Camera · Phone, recently';c0=pg()
show(0,'home');show(w(1,None,.9),c0);show(w(1,"and it doesn't"),c0)
show(w(2),c0);show(w(3,"It's not on"),c0)
show(w(5,'Now pull'),'home');show(w(5,'Now pull',.8),c0);show(w(6),c0);show(w(8),c0)
show(w(10),c0);hl(w(10,'On the right',.4),'Pages');show(w(11),c0);hl(w(11,'slide up',.1),'Pages')
T['setcc']={'title':'Control Center','groups':[{'rows':[row('Access Within Apps',tog=1)],'f':'Allow access to Control Center within apps. When disabled, you can still access Control Center from the Home Screen.'}]}
show(w(12,'Settings then'),'settings','Control Center',.4);poe(w(12,'Settings then',.5),'scroll',l='Control Center',d=1.0);poe(w(12,'Turn off Access',-.2),'hl',l=None);poe(w(12,'Turn off Access',-.15),'push',s='setcc',d=.4)
t=w(12,'Turn off Access',.6);hl(t,'Access Within Apps');poe(t+.5,'tap',l='Access Within Apps',tg=1,d=.6);poe(t+.65,'tog',k='setcc|Access Within Apps',v=0,d=.45)
AIR=pg(air=1,wifi=0,cel=0)
show(w(13,'Up in the'),c0,'Group');show(w(13,'Button number one'),c0,'Airplane Mode',.3)
show(w(14,'Turn the airplane'),c0,'Airplane Mode',.1);tap(w(14,'Turn the airplane',.7),'Airplane Mode');show(w(14,'Turn the airplane',1.0),AIR,'Airplane Mode',.05)
show(w(14,'and turn it off'),AIR,'Airplane Mode',.1);tap(w(14,'and turn it off',.6),'Airplane Mode');show(w(14,'and turn it off',.9),c0,'Airplane Mode',.05)
show(w(15,'look here'),AIR,'Airplane Mode',.3)
W0=pg(wifi=0)
show(w(16),c0,'Wi-Fi');show(w(16,'When you tap'),c0,'Wi-Fi',.05);tap(w(16,'When you tap',.7),'Wi-Fi');show(w(16,'When you tap',1.0),W0,'Wi-Fi',.05)
T['wifi92']={'title':'Wi-Fi','groups':[{'rows':[row('Wi-Fi',tog=1),row('Harper Home',ck=1)]},{'h':'Networks','rows':[row('Library Guest'),row('Maple Street')]}]}
show(w(18),'wifi92');t=w(18,"that's in Settings",.5);hl(t,'Wi-Fi');poe(t+.5,'tap',l='Wi-Fi',tg=1,d=.6);poe(t+.65,'tog',k='wifi92|Wi-Fi',v=0,d=.45)
show(w(18,'Tap it let'),c0,'Wi-Fi',.05);show(w(18,'Tap it let',.7),W0,'Wi-Fi',.05)
show(w(19),c0,'Wi-Fi',.3);show(w(19,"it'll tell you"),menu('Wi-Fi',[('Grand Hotel Guest','wifi'),('FREE Hotel WiFi','wifi'),('Lobby Printer','wifi'),('Wi-Fi Settings…',None)],'wifi',0),'Grand Hotel Guest',.8)
B0=pg(bt_=0)
show(w(20),c0,'Bluetooth',.3);show(w(20,'Gray means',.2),B0,'Bluetooth',.05);show(w(21,'Pull this down'),c0,'Bluetooth',.3);show(w(21,'Pull this down',1.5),B0,'Bluetooth',.05)
show(w(22,'look here'),B0,'Bluetooth',.2);show(w(23),pg(cel=0),'Cellular',.3);show(w(23,'Green is'),c0,'Cellular',.1)
show(w(24,'Put your finger'),c0,'Group',.3)
CON=[('Airplane Mode','airplane'),('AirDrop','airdrop'),('Wi-Fi','wifi'),('Cellular Data','cell'),('Bluetooth','bt'),('Personal Hotspot','cast')]
show(w(25),menu('Connections',CON),'AirDrop',.8)
AD=[('Receiving Off',None),('Contacts Only',None),('Everyone for 10 Minutes',None)]
show(w(25,'Look at'),menu('AirDrop',AD,'airdrop',2));show(w(26,'It goes back'),menu('AirDrop',AD,'airdrop',2),'Contacts Only',.6);t=w(26,'but Contacts Only');tap(t,'Contacts Only');show(t+.35,menu('AirDrop',AD,'airdrop',1),'Contacts Only',.05)
tr=lambda p:slider('torch',p,'Flashlight')
show(w(28),c0,'Flashlight',.3);show(w(28,'But hold it'),c0,'Flashlight',.05);tap(w(28,'But hold it',.3),'Flashlight');show(w(28,'A tall bar',-.2),tr(.75))
for i,p in enumerate((.75,.68,.6,.52,.44,.36,.29,.25)): show(w(28,'Slide your',.25+.12*i),tr(p))
bri=lambda p,d=0,n=0:slider('sun',p,'Brightness',[('Dark Mode','dark',d),('Night Shift','night',n),('True Tone','sun',1)])
show(w(30),c0,'Brightness',.3);show(w(31),c0,'Brightness',.05);show(w(31,'Down at the bottom',-.3),bri(.62))
hl(w(31,'Dark Mode',.1),'Dark Mode');t=w(31,'Dark Mode',1.2);tap(t,'Dark Mode');show(t+.35,bri(.62,1),'Dark Mode',.05)
show(w(31,'Try it'),bri(.62,1),'Dark Mode',.05);tap(w(31,"It's one tap"),'Dark Mode');show(w(31,"It's one tap",.35),bri(.62),'Dark Mode',.05)
show(w(33),bri(.62),'Night Shift',.4);t=w(33,'Night Shift',.6);tap(t,'Night Shift');show(t+.35,bri(.62,0,1),'Night Shift',.05)
T['autob']={'title':'Display & Text Size','groups':[{'rows':[row('Reduce White Point',tog=0),row('Auto-Brightness',tog=1)],'f':'Turning off auto-brightness may affect battery life.'}]}
show(w(34,"It's called"),'autob','Auto-Brightness',.5)
show(w(35),c0,'Volume',.3)
T['sons']={'title':'Sounds & Haptics','groups':[{'h':'Ringtone and Alerts','rows':[row('Volume','35%'),row('Change with Buttons',tog=0)],'f':'The volume of the ringer and alerts will not be affected by the volume buttons.'},{'rows':[row('Ringtone','Reflection'),row('Text Tone','Note'),row('New Voicemail','Tri-tone')]}]}
T['sons2']=json.loads(json.dumps(T['sons']));T['sons2']['groups'][0]['rows'][0]['v']='90%'
show(w(36),'sons');show(w(36,'Go slide'),'sons','Volume',.05);show(w(36,'Go slide',.9),'sons2','Volume',.02);show(w(37,"There's a line"),'sons2','Change with Buttons',.6)
tm=lambda i,x:slider('timer',(i+1)/7,x,marcas=['2 hr','1 hr','45 min','20 min','10 min','5 min','1 min'],bot='Start')
show(w(38),c0,'Timer',.3);show(w(38,'But hold'),c0,'Timer',.05);show(w(38,'and you get'),tm(1,'5 minutes'))
show(w(39),tm(1,'5 minutes'));show(w(39,'ten',.0),tm(2,'10 minutes'));hl(w(39,'Tap Start'),'Start');tap(w(39,'Tap Start',.4),'Start')
T['tends']={'title':'When Timer Ends','groups':[{'rows':[row(x,ck=int(x=='Radial')) for x in ('Radial','Chimes','Harp','Night Owl','Uplift','Waves')]},{'rows':[row('Stop Playing',ck=0)]}]}
show(w(41),'tends');t=w(41,'Stop Playing');hl(t,'Stop Playing');poe(t+.5,'tap',l='Stop Playing',d=.6);poe(t+.65,'ck',k='tends|Stop Playing',off=['tends|Radial'])
show(w(42),c0,'Camera',.3);show(w(42,'and you can',-.4),menu('Camera',[('Take Selfie','selfie'),('Record Video','video'),('Take Portrait','selfie'),('Take Photo','camera')],'camera'),'Record Video',.6)
F1=pg(foco=1)
show(w(44),c0,'Focus',.3);show(w(44,'Tap it tap'),c0,'Focus',.05);show(w(44,'and your phone'),F1,'Focus',.05)
DND=menu('Do Not Disturb',[('For 1 hour',None),('Until this evening',None),('Until I leave this location',None)],'moon')
show(w(45),DND);hl(w(45,'For One Hour'),'For 1 hour');show(w(45,'Or Until'),DND,'Until I leave this location',.3)
T['pessoas']={'title':'People','groups':[{'h':'Allow Notifications From','rows':[row('Tom Harper'),row('Linda Harper'),row('Joan (rides)'),row('Add People',blue=1)]},{'h':'Also Allow','rows':[row('Calls From','Favorites'),row('Allow Repeated Calls',tog=1)]}]}
show(w(46),'pessoas')
show(w(48),c0,'Music',.3);show(w(48,'pull down'),c0,'Music',.1);show(w(48,'It stops'),pg(toca=0),'Music',.02)
KS=pg(toca=2);SA=[('iPhone',None),('Kitchen Speaker','vol'),('Living Room TV','tv')]
show(w(49),KS,'Output',.8);show(w(49,'It shows'),menu('Morning Radio',SA,'cast',1));show(w(49,'Pick the'),menu('Morning Radio',SA,'cast',1),'iPhone',.05);show(w(49,'that says',.2),menu('Morning Radio',SA,'cast',0),'iPhone',.02)
TV1=pg(trava=1)
show(w(53),TV1,'Orientation Lock',.5);show(w(53,'Tap it'),TV1,'Orientation Lock',.02);tap(w(53,'Tap it',.3),'Orientation Lock');show(w(53,'Tap it',.7),c0,'Orientation Lock',.02)
show(w(54),pg(tira=('Orientation Lock',)))
M1=pg(mudo=1);show(w(55,'Look for'),M1,'Silent Mode',.5);show(w(55,'Tap it'),M1,'Silent Mode',.02);tap(w(55,'Tap it',.2),'Silent Mode');show(w(55,'Tap it',.6),c0,'Silent Mode',.02)
show(w(57,'Tap the bell'),c0,'Silent Mode',.05);show(w(57,'Tap the bell',.8),M1,'Silent Mode',.02)
MI=[('Living Room TV','tv'),('Bedroom TV','tv')]
show(w(59),c0,'Screen Mirroring',.4);show(w(60),menu('Screen Mirroring',MI,'mirror'),'Living Room TV',.8)
show(w(62,"When you're"),menu('Screen Mirroring',MI+[('Stop Mirroring',None)],'mirror',0),'Stop Mirroring',1.0)
show(w(63),menu('Screen Mirroring',MI+[('Apt 4B TV','tv')],'mirror'),'Apt 4B TV',1.0)
CH=pg(app='Phone');MM=lambda i:menu('Mic Mode',[('Standard',None),('Voice Isolation',None),('Wide Spectrum',None)],'mic',i,'Phone')
show(w(64,"Don't hang"),c0);show(w(64,'and pull down',.4),CH);show(w(65),CH,'App',.5);show(w(65,'Tap that'),CH,'App',.02);show(w(65,"You'll see"),MM(0))
show(w(66),MM(0),'Voice Isolation',.3);show(w(66,None,1.2),MM(1),'Voice Isolation',.02);show(w(67),MM(1),'Wide Spectrum',.6);show(w(67,'and then put'),MM(2),'Voice Isolation',.05);show(w(67,'put it back',.2),MM(1),'Voice Isolation',.02)
CT=pg(topo=TOPO);show(w(68),CT,'Recent',.8);show(w(68,"If something's"),CT,'Recent',.05);show(w(69,"What you're"),pg(topo='Flash Light Plus, recently'),'Recent',.6)
show(w(70,'Well look'),c0,'Power',.6);show(w(71),c0,'Power',.2)
OFF=tela(f'<div style="position:absolute;inset:0;background:rgba(0,0,0,.45)"></div><div data-l="Slide" style="position:absolute;left:150px;right:150px;top:560px;height:220px;border-radius:110px;{VID};display:flex;align-items:center;font:500 62px Inter"><i style="width:190px;height:190px;border-radius:50%;background:#fff;margin:0 40px 0 15px;display:flex;align-items:center;justify-content:center">{IC["power"](110,"#e0322a")}</i>slide to power off</div><div style="position:absolute;left:0;right:0;bottom:260px;text-align:center"><div style="width:190px;height:190px;border-radius:50%;margin:0 auto 24px;{VID};font:400 110px/184px Inter">✕</div><div style="font:500 52px Inter">Cancel</div></div>')
show(w(71,'A slider'),OFF,'Slide',.4)
T['lock92']={'title':'Face ID & Passcode','groups':[{'h':'Allow Access When Locked','rows':[row('Today View and Search',tog=1),row('Notification Center',tog=1),row('Control Center',tog=1),row('Siri',tog=1),row('Wallet',tog=1)]}]}
show(w(74,'Settings Face'),'lock92');t=w(74,'turn off Control',.6);hl(t-.4,'Control Center');poe(t+.1,'tap',l='Control Center',tg=1,d=.6);poe(t+.25,'tog',k='lock92|Control Center',v=0,d=.45)
ED=pg(ed=1);show(w(76,'Open the'),c0);show(w(76,'Look in'),c0,'Add',.2);show(w(76,'Everything on'),ED)
show(w(77),ED,'Add a Control',.8);G0=galeria(GAL);show(w(77,'At the top'),G0,'Search',.4)
show(w(78),galeria(GAL[:1],'mag'),'Magnifier',.8)
M=[('Magnifier','mag')];EM=pg(ed=1,extra=M);CM=pg(extra=M)
show(w(79),EM);show(w(79,"That's how"),CM)
show(w(80),CM,'Magnifier',.4)
XX=M+[('Text Size','text')];show(w(84),pg(extra=XX),'Text Size',.5)
ts=lambda i:slider('text',(i+1)/7,['85%','90%','100%','110%','120%','135%','150%'][i],marcas=['A','A','A','A','A','A','A'])
show(w(84,'Pull down'),ts(2));show(w(84,'and slide it'),ts(3));show(w(84,'and slide it',.4),ts(4));show(w(85),ts(5));show(w(85,'slide it down'),ts(5));show(w(85,'slide it down',.5),ts(2));show(w(85,'and slide it back',.3),ts(5))
XX2=XX+[('Scan Code','qr')];show(w(86),pg(extra=XX2),'Scan Code',.5);show(w(86,'Tap it'),pg(extra=XX2),'Scan Code',.02)
XX3=XX2+[('Low Power Mode','batt')];show(w(89),pg(extra=XX3),'Low Power Mode',.5);show(w(90,'The screen may'),pg(extra=XX3,bri=.4),'Low Power Mode',.3)
XX4=XX3+[('Recognize Music','song')];show(w(92),pg(extra=XX4),'Recognize Music',.4);show(w(93),pg(extra=XX4),'Recognize Music',.05)
show(w(93,'hold the phone'),menu('Recognize Music',[('Listening…',None)],'song'))
show(w(94),menu('Recognize Music',[('Moon River',None),('Blue Skies',None),('History',None)],'song'),'History',1.0)
show(w(95),galeria([('Apple TV Remote','remote')],'remote'),'Apple TV Remote',.5);show(w(95,'Search for'),galeria([('Apple TV Remote','remote')],'remote'),'Search',.2)
EX=pg(ed=1,extra=XX4);show(w(98),pg(extra=XX4));show(w(98,'Tap the'),pg(extra=XX4),'Add',.05);show(w(98,'and every'),EX)
show(w(99),EX,'Remove',.3);show(w(99,None,1.9),pg(ed=1,extra=XX4,tira=('Calculator',)))
show(w(100,'Take off everything'),pg(ed=1,tira=('Orientation Lock','Silent Mode','Focus','Timer','Calculator','Camera','Screen Mirroring','Brightness')))
G1=pg(grande=1);show(w(101),ED);show(w(101,"There's a little"),ED);show(w(101,'The button grows'),G1);show(w(102),G1)
show(w(103,'While everythings'),ED,'Pages',.8)
VZ=tela(f'<div style="position:absolute;left:60px;right:60px;top:420px;bottom:420px;border-radius:110px;border:5px dashed rgba(255,255,255,.35)"></div><div data-l="Add a Control" style="position:absolute;left:285px;right:285px;top:2290px;height:130px;border-radius:65px;{VID};display:flex;align-items:center;justify-content:center;gap:26px;font:600 52px Inter">{IC["plus"](56)}Add a Control</div>')
show(w(103,"It's an empty"),VZ)
show(w(104),G0,'Alarm',.7);show(w(104,"And there's Screen"),G0,'Screen Recording',.3)
T['audiovis']={'title':'Audio & Visual','groups':[{'rows':[row('Background Sounds','Off'),row('Headphone Accommodations','Off')]},{'rows':[row('Mono Audio',tog=0),row('Balance','0.00')]}]}
T['bgs']={'title':'Background Sounds','groups':[{'rows':[row('Background Sounds',tog=0),row('Sound','Rain')]},{'rows':[row('Volume','50%'),row('Use When Media Is Playing',tog=1)]}]}
show(w(107,"It's in"),'audiovis','Background Sounds',.6);show(w(108),'bgs');t=w(108,None,.9);hl(t-.4,'Background Sounds');poe(t,'tap',l='Background Sounds',tg=1,d=.6);poe(t+.15,'tog',k='bgs|Background Sounds',v=1,d=.45);hl(w(108,'tap Sound',.1),'Sound')
show(w(109,'Walt I'),EM);show(w(109,'Yes Tap'),EM,'Timer',.4)
T['velho']={'title':'Control Center','groups':[{'h':'Included Controls','rows':[row('Flashlight'),row('Timer'),row('Camera')]},{'h':'More Controls','rows':[row('Magnifier'),row('Text Size'),row('Hearing'),row('Screen Recording')]}]}
show(w(110,'On those'),'settings','Control Center',.4);poe(w(110,'On those',.45),'scroll',l='Control Center',d=.8);show(w(110,'and add them'),'velho')
HE=[('Hearing','ear')];GH=galeria(HE,'hearing');CH2=pg(extra=HE)
show(w(115),CH2,'Hearing',.2);show(w(115,"It's called"),CH2,'Hearing',.02);show(w(115,'Tap the plus'),c0,'Add',.05);show(w(115,'Add a Control'),ED,'Add a Control',.05);show(w(115,'and type'),G0,'Search',.05);show(w(115,'and type',.9),GH);show(w(115,'Then tap it',-.1),GH,'Hearing',.05);show(w(115,"That's the one"),CH2,'Hearing',.05)
HL=lambda on:menu('Hearing',[('Live Listen','ear'),('Background Sounds','rain'),('Text Size','text')] if 0 else [('Live Listen','ear'),('Background Sounds','rain')],'ear',0 if on else 9,'AirPods Pro · Connected')
show(w(116),HL(0),'Live Listen',1.0);show(w(117,'He taps'),CH2,'Hearing',.02);show(w(117,'and taps Live'),HL(0),'Live Listen',.05);show(w(117,'and taps Live',.7),HL(1),'Live Listen',.02)
show(w(119,'Settings Accessibility'),'accessibility','Live Captions',1.4);poe(w(119,'Settings Accessibility',.3),'scroll',l='Live Captions',d=1.0);show(w(119,'you turn that',-.2),'livecaptions','Live Captions',.1);poe(w(119,'you turn that',.5),'tog',k='livecaptions|Live Captions',v=1,d=.4)
show(w(120),'livecaptions');show(w(122),c0,'Add',.6);show(w(122,'Add a Control'),ED,'Add a Control',.05);show(w(122,'Hearing',-.1),GH,'Hearing',.05);show(w(122,'Hearing',.8),CH2,'Hearing',.05)
show(w(125),CH2)
# falas a mais (x01 a x12)
show(w('x01'),c0);show(w('x01','Down from'),'home');show(w('x01','Down from',.7),c0);show(w('x01','Up from'),c0);show(w('x01','Up from',.9),'home');show(w('x01','Down And up'),c0);show(w('x01','And up'),'home')
AW=pg(air=1,wifi=1,cel=0,bt_=0);AN=pg(air=1,wifi=0,cel=0,bt_=0)
show(w('x02','Turn it on'),c0,'Airplane Mode',.1);tap(w('x02','Turn it on',.5),'Airplane Mode');show(w('x02','Turn it on',.8),AN,'Airplane Mode',.05);show(w('x02','Then if the'),AN);hl(w('x02','tap the Wi-Fi'),'Wi-Fi');tap(w('x02','tap the Wi-Fi',.4),'Wi-Fi');show(w('x02','tap the Wi-Fi',.75),AW,'Wi-Fi',.02)
show(w('x03'),menu('Connections',CON),'Personal Hotspot',.9)
LZ=pg(luz=1);show(w('x04'),LZ,'Flashlight',.4);show(w('x04','Pull down the'),LZ,'Flashlight',.4);t=w('x04','tap the flashlight');tap(t,'Flashlight');show(t+.35,c0,'Flashlight',.02)
T['pessoas2']=json.loads(json.dumps(T['pessoas']).replace('"tog": 1','"tog": 0'))
show(w('x06'),'pessoas2');t=w('x06',"It's called",.2);hl(t,'Allow Repeated Calls');poe(t+.7,'tap',l='Allow Repeated Calls',tg=1,d=.6);poe(t+.85,'tog',k='pessoas2|Allow Repeated Calls',v=1,d=.45)
show(w('x07','On a lot'),menu('FaceTime',[('Portrait','selfie'),('Studio Light','sun')],'video'),'Portrait',.5)
T['bat92']={'title':'Battery','groups':[{'h':'Today','rows':[row('Screen Active','3h 12m'),row('Screen Idle','1h 40m')]},{'h':'App and System Activity','rows':[row('Candy Garden','41%'),row('Photos','17%'),row('Phone','12%'),row('Weather','6%'),row('Messages','5%')]}]}
show(w('x10','Settings Battery'),'settings','Battery',.3);poe(w('x10','Settings Battery',.35),'scroll',l='Battery',d=.7);show(w('x10','It shows you'),'bat92');hl(w('x10','with a number'),'Candy Garden')
show(w('y01'),bri(.62),'True Tone',.5)
MG=[('Quick Note','nota'),('Stopwatch','timer'),('Wallet','card'),('Alarm','alarm'),('Calculator','calc'),('Dark Mode','dark'),('Low Power Mode','batt'),('Magnifier','mag')]
IC['card']=cc._s('<rect x=2.500 y=5 width=19 height=14 rx=2.500 /><path d="M2.500 10h19M6 15h4"/>',1.8)
IC['nota']=cc._s('<path d="M19 12.500V18a2.500 2.500 0 0 1-2.500 2.500H6A2.500 2.500 0 0 1 3.500 18V7.500A2.500 2.500 0 0 1 6 5h5.500M18.500 3.200l2.300 2.300L13 13.300l-3 .7.700-3z"/>',1.8);G2=galeria(MG);show(w('y03'),G2,'Quick Note',1.6);show(w('y03',"There's a stopwatch"),G2,'Stopwatch',.05);hl(w('y03',"There's one for"),'Wallet')
CO=[s['ini'] for s in json.load(open('shots.json')) if s.get('palco')]
for e in E:      # troca de tela que cai um triz antes do corte vai para o corte: sem piscar a tela seguinte
    c=next((c for c in CO if c-.16<=e['t']<c),None)
    if c is not None: e['t']=round(c-.004+(e['t']-c+.16)*.02,5)
ev['eventos']=sorted(E,key=lambda e:e['t']);json.dump(ev,open('eventos.json','w'));print('telas 92 ok',len(E),'telas novas',len(_n))
