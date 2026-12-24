from plano import *
import plano
# ---------- telas de ajustes
r=lambda l,**k:dict(l=l,**k)
def FP(sdp=None,cp=None,att=None,cc=None,sc=((0,0),),sdpv='On',folha=None,cctap=None,sdptap=None):
    x=lambda **k:{a:b for a,b in k.items() if b is not None}
    d=dict(tela='lista',t='Face ID & Passcode',sc=sc,g=[
     dict(h='Attention',r=[r('Require Attention for Face ID',tg=[1],**x(hl=att)),r('Attention Aware Features',tg=[1])]),
     dict(r=[r('Turn Passcode Off',c='#0a84ff'),r('Change Passcode',c='#0a84ff',**x(hl=cp))]),
     dict(r=[r('Stolen Device Protection',v=sdpv,**x(hl=sdp,tap=sdptap))],f='When iPhone is away from familiar locations, some actions and settings changes require Face ID.'),
     dict(h='Allow Access When Locked:',r=[r('Notification Center',tg=[1]),r('Control Center',tg=[1] if cctap is None else ([0] if cctap==0 else [1,0,cctap]),**x(hl=cc)),r('Lock Screen Widgets',tg=[1]),r('Siri',tg=[1]),r('Wallet',tg=[1])])])
    if folha: d['folha']=folha
    return d
def SDP(on=None,hl=None,alt=None):
    return dict(tela='lista',t='Stolen Device Protection',g=[dict(r=[r('Stolen Device Protection',tg=[1] if on is None else [0,1,on],**({'hl':on-.6} if on else {}))],f='When iPhone is away from familiar locations, some actions and settings changes require Face ID, and a security delay applies to some changes.'),
     dict(h='Require Security Delay',r=[r('Away from Familiar Locations',sem=1,ck=0,**({'hl':hl} if hl is not None else {})),r('Always',sem=1,**({'hl':alt} if alt is not None else {}))])])
def SET(hl=None,tap=None,sc=((0,0),)):
    k=dict(hl=hl) if hl is not None else {}
    if tap is not None:k['tap']=tap
    return dict(tela='lista',t='Settings',raiz=1,sc=sc,g=[dict(r=[r('Walt Harper',v='')]),dict(r=[r('General',ic='general'),r('Accessibility',ic='accessibility'),r('Camera',ic='camera'),r('Control Center',ic='controlcenter'),r('Display & Brightness',ic='display')]),dict(r=[r('Notifications',ic='notifications'),r('Sounds & Haptics',ic='sounds')]),dict(r=[r('Face ID & Passcode',ic='faceid',**k),r('Emergency SOS',ic='sos'),r('Privacy & Security',ic='privacy')])])
def SETN(hl=.4,tap=None):
    d=SET();d['g'][0]['r'][0].update(hl=hl);
    if tap:d['g'][0]['r'][0]['tap']=tap
    return d
def LS(t,*g,**k): return dict(tela='lista',t=t,g=list(g),**k)
ACC=lambda **k:LS('Apple Account',dict(r=[r('Personal Information'),r('Sign-In & Security',**({'hl':k['sig']} if 'sig' in k else {})),r('Payment & Shipping'),r('Subscriptions')]),dict(r=[r('iCloud',ic='icloud'),r('Family'),r('Find My',**({'hl':k['fm']} if 'fm' in k else {}))]))
def FM(a=None,b=None,c=None,tc=None):
    h=lambda v:{'hl':v} if v is not None else {}
    return LS('Find My iPhone',dict(r=[r('Find My iPhone',tg=[1],**h(a))],f='Locate, lock, or erase this iPhone. It can’t be erased and reactivated without your password.'),dict(r=[r('Find My network',tg=[1],**h(b))],f='Lets you locate this iPhone even when it’s offline.'),dict(r=[r('Send Last Location',tg=[1] if tc is None else [0,1,tc],**h(c))],f='Sends the location to Apple when the battery is critically low.'))
n=lambda t,i,a,b:dict(t=t,i=i,a=a,b=b)
LK=lambda *a,**k:dict(tela='lock',n=list(a),**k)
A='a'
def caminho(*p): return tx('<i>PATH</i>'+'<br>'.join(p),.2,'dir',tam=.68)
R7=['Hide your passcode','Stolen Device Protection: <b>ON</b>','Better passcode, Control Center off','Find My: all three <b>ON</b>','“Phone found” text = <b>FAKE</b>','Number lock at the phone company','Face ID on bank and email apps']
def RC(k,bg,fim=0): return dict(tipo='recap',bg=bg,n=k,tit='Make your iPhone worthless',linhas=R7,fim_=fim,txt=[])
def PL(bg,n0,passo,tit): return dict(tipo='placar',bg=bg,n0=n0,tit=tit,passo=passo,txt=[])
W=lambda k,z=1.0,txt=():WL(k,z,txt)
NV=[
# 20
('n20',I('a20a','in')),('n20:if+-0.1',I('a20b','dir',[tx('<b>You</b> type it',2.6)])),
('n21',I('s18_caixa','lento',z0=1.15)),("n21+2.9",I('s18b_teclado','in',z0=1.1)),("n21:you+-0.1#",None),
("n21+7.5",I('a21b','esq')),('n21+10.0',F(dict(tela='banco',em=9),'f2_oficina','frente',[tx('Phone &gt;<br><b>bank card</b>',.5,'dir')])),('n21+13.0',I('a21a','in')),
('n22',I('a22b','in',[tx('In your <b>pocket</b>',.8)])),('n22:a+-0.1',I('a22a','dir')),('n22:picked+-0.15',I('s01_mesa','lento',z0=1.15)),('n22:a#1+-0.1',I('a22c','in')),
('w060',W('w060',1.0,[tx('Printable <b>workbook</b>',1.2)])),('w097',W('w097',1.0,qr=1) if 0 else dict(tipo='walt',nome='w097',z=1.0,txt=[],qr=1)),
('n24',I('s15_longe','lento',z0=1.1)),('n24:this+-0.1',F(SDP(on=1.9),'s07c_noite','ajm')),
# 2
('n25',I('a27a','in',[tx('<i>PART 2</i>Stolen Device<br>Protection',.15)])),('n25:in+-0.1',F(SET(hl=1.0,tap=2.2),'f2_oficina','ajb',[caminho('Settings','<b>Face ID &<br>Passcode</b>')])),('n25:type+-0.1',F(dict(tela='senha',dig='274913',ks=[.2,.4,.6,.8,1.0,1.2]),'f2_oficina','meio')),
('n26',F(FP(sdp=1.4,sdpv='Off',sc=((0,0),(.3,560)),sdptap=4.6),'f2_oficina','aj',[tx('Stolen Device<br>Protection:<br><b>Off?</b> Tap it',2.8,'dir',tam=.72)])),
('w103',W('w103',1.12)),
('n27',F(SDP(on=.9),'f2_oficina','ajt',[tx('Turn it<br><b>ON</b>',.9,'dir')])),("n27:here's+-0.1",I('a27a','dir')),('n27+4.2',I('a37b','in',[tx('Away from home:<br><b>face only</b>',.3)])),('n27:the+-0.1#',None),('n27:passcode+-0.2',F(dict(tela='naoabre',em=.7),'f_bar','frente',[tx('Passcode alone?<br><b>Not enough</b>',.5,'dir',tam=.8)])),
('n28',F(dict(tela='senhas',em=9),'s07c_noite','texto',)),('n28:turning+-0.1',F(dict(tela='findmy',em=9),'f_bar','topo')),('n28:using#1+-0.1',I('a21a','esq')),('n28:all+-0.1',F(dict(tela='naoabre',em=1.2),'f2_oficina','perto',[tx('All need<br><b>your face</b>',.4,'dir')])),('n28:the+-0.1#',None),('n28:thief+-0.2',I('a28a','in')),
('n29',F(dict(tela='conta',em=9),'f2_oficina','frente',[tx('Big changes',.4,'dir')])),("n29:there's+-0.1",I('a29a','in',[tx('<b>1 hour</b> wait',.3,tam=1.3)])),('n29+6.95',I('s19_rosto','lento',z0=1.1)),('n29:a+-0.1#',None),("n29+9.3",I('a29b','in')),("n29+11.4",I('a58a','lento')),
('n30',F(FP(sdp=.6,sc=((0,560),),sdpv='On'),'f2_oficina','aj',[caminho('Settings','Face ID &<br>Passcode','<b>Stolen Device<br>Protection: ON</b>')])),
('n30+6.1',I('s14_contar','lento',z0=1.1,txt=[tx('<b>Pause</b> and do it now',.1)])),('w030',W('w030',1.0)),
('n31',F(SDP(hl=2.1,alt=4.1),'f2_oficina','ajm')),('n31+5.3',I('a27a','esq',[tx('<b>Always</b>: even at home',.2)])),('n31+8.5',F(SDP(hl=.3),'f2_oficina','ajt',[tx('Most people:<br>the <b>first one</b>',.4,'dir',tam=.8)])),('n31:if+-0.1',I('a62a','dir')),('n31:choose+-0.1',F(SDP(alt=.2),'f2_oficina','ajm')),
('n32',I('a133a','in')),('n32:i+-0.1',I('s19_rosto','dir')),('n32:at#1+-0.1',I('a32a','in',[tx('It asked me <b>once</b>',.5)])),('n32:small+-0.1',I('a74a','lento')),
('x1',F(SDP(),'f2_oficina','ajm')),('x1:trade+-0.1',I('a121a','in')),('x1:come+-0.1',F(dict(tela='lista',t='Stolen Device Protection',g=[dict(r=[r('Stolen Device Protection',tg=[1,0,1.6],hl=.9)],f='When iPhone is away from familiar locations, some actions and settings changes require Face ID, and a security delay applies to some changes.')]),'f2_oficina','ajt',[tx('Selling it?<br>Turn it <b>off</b><br>first',1.6,'dir',tam=.8)])),('x1:until+-0.1',F(SDP(on=.6),'f2_oficina','ajt',[tx('Until then:<br><b>ON</b>',.5,'dir')])),
('n33',F(FP(cp=1.0),'f_bar','aj',[tx('A better<br><b>passcode</b>',.4,'dir')])),("n33+2.9",F(dict(tela='senha',dig='1234',ks=[.1,.3,.5,.7]),'f_bar','meio')),('n33+5.25',F(dict(tela='senha',dig='123456',ks=[.05,.4,.75,1.1,1.4,1.75]),'f_bar','perto',[tx('<b>123456</b>?<br>Change it',.4,'dir')])),
('n34',F(FP(att=.9),'f2_oficina','ajt',[tx('Require<br>Attention:<br><b>ON</b>',.9,'dir',tam=.85)])),('n34:it+-0.1',I('s19_rosto','in',z0=1.25)),('n34:nobody+-0.1',I('a34a','in')),('n34:hospital+-0.5',I('a34b','lento')),
('n35',I('a35a','in',[tx('<b>6 numbers</b> that mean<br>nothing to anyone',.5)])),("n35:here's+-0.1",F(FP(cp=.3,folha=dict(t=1.7,r=['Custom Alphanumeric Code','Custom Numeric Code','4-Digit Numeric Code'],hl=0)),'f2_oficina','ajb',[tx('Tap<br><b>Passcode<br>Options</b>',1.6,'dir',tam=.85)])),('n35+7.8',F(FP(cp=9,folha=dict(t=-1,r=['Custom Alphanumeric Code','Custom Numeric Code','4-Digit Numeric Code'],hl=0)),'f2_oficina','ajb',[tx('Letters too:<br><b>a little word</b>',.6,'dir',tam=.8)])),('n35+11.5',I('s02_olha','in',z0=1.3)),
('n36',F(FP(sc=((0,560),(1.0,1180))),'f2_oficina','aj',[tx('Allow Access<br><b>When Locked</b>',2.4,'dir',tam=.85)])),('n36:these+-0.1',I('a37a','in')),
('n37',F(FP(cc=.0,cctap=.7,sc=((0,1180),)),'f2_oficina','aj',[tx('Control Center:<br><b>OFF</b>',.8,'dir',tam=.9)])),('n37:otherwise+-0.1',F(dict(tela='centro',av=2.6),'s07c_noite','meio')),('n37:then+-0.1',I('a28a','dir')),('n37+10.3',F(dict(tela='senha',dig='000000',ks=[1.3,1.6,1.9,2.2,2.5,2.8]),'s07c_noite','frente')),('n37+13.3',I('a37b','in',[tx('And he <b>can’t</b>',.1)])),
('n38',F(FP(cc=.4,cctap=0,sc=((0,1180),)),'f2_oficina','aj',[caminho('Settings','Face ID &<br>Passcode','Allow Access<br>When Locked','<b>Control Center: OFF</b>')])),
('n38+8.2',I('a59a','esq',[tx('<b>Pause</b> and check yours',.1)],z0=1.15)),('w031',W('w031',1.12)),
('n39',F(dict(tela='centro',av=99),'f2_oficina','frente',[tx('Your face<br>opens it',.6,'dir')])),('n39:it+-0.1',I('a37a','lento',z0=1.15)),
('n40',I('s09b_espreita','esq',z0=1.15)),('n40:now+-0.1',I('s01_mesa','in',z0=1.1)),('n40:keep+-0.1',PL('f2_oficina',0,[1.6,2.0,2.4],'<b>3 of 7</b> done')),
# 3
('n41',I('a41a','in',[tx('<i>PART 3</i>The Grab',.15)])),('n41:a#1+-0.1#',None),('n41+5.7',I('a41a','dir',z0=1.3)),('n41:bicycle+-0.2',I('a41b','esq')),("n41+10.3",I('s01b_corre','in')),('n41+11.6',I('a41c','in')),
('n42',I('a42a','esq',[tx('<b>2 seconds</b>',.5,tam=1.3)])),("n42:he's+-0.1",I('a42b','in')),('n42:an+-0.1',I('a53b','lento')),("n42:that's+-0.1",I('s09b_espreita','in',z0=1.3)),
('n43',I('a44a','lento',z0=1.1)),('n43:front+-0.2',I('a22b','lento',z0=1.15)),('n43+5.2',I('a43a','in')),('n43:not#0+-0.1',I('a41a','dir',[tx('<b>Not</b> the table',.1)])),('n43:not#1+-0.1',I('a41c','lento',[tx('<b>Not</b> the back pocket',.1)],z0=1.2)),('n43:not#2+-0.1',I('a43b','in',[tx('<b>Not</b> the cart',.1)])),
('n44',I('a44a','in',[tx('Bag <b>across</b> your body',.6)])),('n44:is+-0.1',I('a44b','lento',z0=1.1)),('n44:and+-0.1',I('a43a','dir',z0=1.15)),('n44:pickpockets+-0.1',I('a44b','in')),("n44:don't+-0.1",I('a45a','lento',z0=1.1)),
('n45',I('a45a','in',[tx('A phone <b>strap</b>',.5)])),('n45:it+-0.1',I('a49b','dir')),
('n46',I('a46a','in',[tx('<b>Both hands</b> near the curb',2.2)])),("n46:that's+-0.1",I('a41b','in',z0=1.15)),
('n47',I('a47a','in',[tx('The <b>car</b>',.3)])),('n47:a#1+-0.1#',None),('n47:thief+-0.2',I('a47b','in')),('n47:it#1+-0.1',I('a47c','dir')),('n47:grocery+-0.1#',None),
('n48',I('a22b','esq')),("n48:put+-0.1",I('a48a','in',[tx('Hide it <b>before</b> you arrive',.6)])),('n48:because+-0.1',I('a48b','in')),
('x2',I('a71b','lento')),('x2:the+-0.1',I('a43b','dir',z0=1.15,txt=[])),('x2:before+-0.1',I('a22c','esq',z0=1.1)),('x2:if+-0.1',I('a57a','in',[tx('<b>10 seconds.</b><br>Still there?',.9)])),
('n49',I('a49a','in')),('n49:he+-0.1',I('a47b','dir',z0=1.15)),('n49:the#1+-0.1',I('a49a','lento',z0=1.3)),('n49:now+-0.1',I('a49b','in')),
('n50',I('a50a','in')),('n50+3.4',F(dict(tela='dono'),'s08_penhor','meio')),('n50:let+-0.1',I('s08_penhor','lento',z0=1.15)),
# 4
('n51',I('a53b','in',[tx('<i>PART 4</i>Find My',.15)])),('n51:in+-0.1',F(SETN(.9,2.0),'f2_oficina','ajt',[tx('Tap your<br><b>name</b>',.9,'dir')])),('n51:then+-0.1',F(ACC(fm=.2),'f2_oficina','aj',[caminho('Your Name','Find My','<b>Find My iPhone</b>')])),
('n52',F(FM(a=.4),'f2_oficina','ajt',[tx('Find My<br>iPhone: <b>ON</b>',.6,'dir')])),('n52:something+-0.1',I('a50a','dir',[tx('<b>Activation Lock</b>',.5)])),
('n53',F(dict(tela='dono'),'s07c_noite','meio')),("n53:it+-0.1",F(dict(tela='dono'),'f_bar','frente',[tx('Needs <b>your</b><br>password',1.4,'dir')])),('n53:the+-0.1#',None),('n53:becomes+-0.4',I('a53b','dir',[tx('A very expensive<br><b>paperweight</b>',.7)])),("n53:that's+-0.1",I('a53a','in')),
('n54',F(FM(b=.4,c=1.8,tc=2.4),'f2_oficina','aj',[tx('Turn on<br><b>all three</b>',.6,'dir')])),('n54:even+-0.1',I('a54a','in')),('n54:often+-0.3',F(dict(tela='mapa',sub='Last seen 11:42 PM'),'f2_oficina','meio')),
('n55',F(FM(a=.3,b=.9,c=1.5),'f2_oficina','aj',[caminho('Settings','Your Name','Find My','<b>Find My iPhone</b>')])),
('n55+6.4',I('a56b','esq',[tx('<b>Pause</b> and check yours',.1)],z0=1.2)),('w033',W('w033',1.0)),
('n56',I('a56a','in',[tx('icloud.com<b>/find</b>',1.3)])),("n56:or+-0.1",I('a56b','in')),("n56:you'll+-0.1",F(dict(tela='mapa',hl=2.0,tap=2.8),'f2_oficina','aj',[tx('Tap <b>Mark<br>As Lost</b>',1.9,'dir')])),
('n57',F(dict(tela='perdido'),'a57a','frente',[tx('Locked.<br>Apple Pay<br><b>off.</b>',.7,'dir')])),('n57:shows+-0.1',F(dict(tela='perdido'),'a57a','texto')),('n57:put+-0.1',I('a57b','in',[tx('A <b>family member’s</b> number',.7)])),('n57:since+-0.1',I('s07_casa','esq',z0=1.15)),
('n58',I('a98a','in')),('n58:file+-0.1',I('a58a','in')),("n58:don't+-0.1",I('a58b','in',[tx('<b>Don’t</b> chase the dot',.4)])),('n58:give+-0.1',I('a101a','in')),('n58:a#1+-0.1#',None),
('n59',I('a59a','in')),('n59:in+-0.1',F(LS('About',dict(r=[r('Name',v='Walt’s iPhone',sem=1),r('iOS Version',v='27.2',sem=1),r('Model Name',v='iPhone 17',sem=1),r('Serial Number',v='F7••••••Q2',sem=1,hl=3.0)]),dict(r=[r('Network',v='Carrier',sem=1),r('IMEI',v='35 •••••• ••••41',sem=1,hl=4.4)])),'f2_oficina','aj',[caminho('Settings','General','<b>About</b>')])),('n59:take+-0.1',I('a59a','dir',[tx('<b>Write it down</b>',.8)],z0=1.2)),('n59:the#2+-0.1',I('a58a','esq',z0=1.15)),
('n60',I('a60a','in')),('n60:you+-0.1',F(LS('Share My Location',dict(r=[r('Share My Location',tg=[1],hl=.5)]),dict(h='Family',r=[r('Daughter',v='Sharing',sem=1),r('Son',v='Sharing',sem=1)])),'f2_oficina','ajt',[tx('Share with<br><b>family</b>',.6,'dir')])),('n60:then+-0.1',I('a60b','lento')),('n60:and#2+-0.1',F(dict(tela='mapa',nome='Dad’s iPhone',sub='Now · At home'),'a60b','meio')),
('n61',I('a61a','in')),('n61:so+-0.1',I('a53a','lento',z0=1.15)),('n61+8.9',I('a62a','in',z0=1.2,txt=[tx('<b>You.</b>',.1,tam=1.6)])),('n61+10.0',F(dict(tela='sms'),'s07c_noite','texto')),
# 5
('n62',I('a61a','lento',[tx('<i>PART 5</i>The Text That Follows',.15,tam=.9)],z0=1.15)),('n62:a+-0.1',I('a62a','dir')),('n62:your+-0.1',F(LK(n(.1,'messages','Unknown','Your lost iPhone has been found. Tap here to see its location.')),'a62a','notif')),('n62:it+-0.1',F(dict(tela='sms',msg='<b>Apple:</b> Your iPhone 17, 256 GB, Blue, was found today.<br>See its location now:<br><u>find-iphone-supp…</u>'),'s07c_noite','texto')),
('n63',F(dict(tela='pagina'),'s07c_noite','meio')),('n63:it+-0.1',F(dict(tela='pagina',fake=3.3),'s07c_noite','frente',[tx('Looks <b>real</b>',.3,'dir')])),('n63:the#1+-0.1#',None),('n63:thief+-0.2',I('a63a','in')),('n63:he#1+-0.1',I('a63b','in',[tx('Full price again',1.4)])),
('w088',W('w088',1.1)),
('n64',I('a64a','in',[tx('Here’s the <b>rule</b>',.1)])),('n64:apple+-0.1',F(dict(tela='sms',fake=2.4),'s03c_cozinha','texto')),('n64:if+-0.1',I('a64a','dir',[tx('<b>Don’t tap</b> the link',1.6)],z0=1.2)),('n64+9.3',F(dict(tela='mapa'),'f2_oficina','frente',[tx('Open <b>Find My</b><br>yourself',.4,'dir')])),('n64+11.2',I('a64b','in',[tx('icloud.com<b>/find</b>',.5)])),
('w085',W('w085',1.0)),
('n65',I('a65a','in')),("n65:they're+-0.1",I('a65b','in',[tx('“This is <b>Apple Support</b>”',.1,tam=.85)])),('n65:no+-0.1',I('a101a','lento',[tx('Nobody real asks for<br>your <b>password</b>',1.2,tam=.85)])),('n65:hang+-0.1',I('a65c','in',[tx('<b>Hang up</b>',.1,tam=1.3)])),
('n66',F(dict(tela='sms',de='Unknown number',msg='We have your iPhone. To return it, please remove it from your Apple&nbsp;Account.',fake=4.6),'s07c_noite','texto')),('n66:never+-0.1',I('a66a','in',[tx('<b>Never</b> remove it',.3)])),("n66:that's+-0.1",I('a63b','dir')),
('n67',I('a68b','lento',z0=1.15)),('n67+2.0',F(dict(tela='perdido'),'a57a','frente')),("n67+5.0",I('a57b','lento',z0=1.1)),('n67+9.9',I('a35a','dir',z0=1.1,txt=[tx('Remember the <b>rule</b>',.1)])),('n67+11.4',I('a67a','in',[tx('Honest finder:<br>wants to <b>meet you</b>',1.0,tam=.9)])),('n67+15.0',I('a65b','lento',[tx('Never needs your<br><b>password</b>',.6,tam=.9)],z0=1.2)),
('w043',W('w043',1.14)),
('n68',I('a68a','in')),('n68:he+-0.1',I('a68b','in')),('n68:he#1+-0.1',I('a65a','dir',z0=1.15)),('n68:a#1+-0.1#',None),('n68+9.8',I('a58a','esq',z0=1.2)),('n68+12.2',I('a68c','in')),
('x3',PL('a50a',0,[1.6],'The <b>scoreboard</b>')),('x3+3.6',PL('a27a',1,[.15],'Stolen Device Protection')),('x3+6.1',PL('a37a',2,[.15],'Control Center <b>off</b> when locked')),('x3+9.3',PL('a53b',3,[.15],'Find My')),('x3+11.1',PL('a64a',4,[.15],'“Phone found” = <b>fake</b>')),("x3:that's+-0.1",PL('f2_oficina',5,[],'<b>5 of 7</b>')),("x3:if+-0.1",I('a133a','esq')),
('w014',W('w014',1.0)),
('n70',I('a70b','in',[tx('<b>45 methods</b>, big letters',.6)])),('n70:the+-0.1',I('a70a','in',[tx('Link in the <b>description</b>',.3)])),
# 6
('n71',I('a71a','in',[tx('<i>PART 6</i>Traveling',.15)])),('n71+3.2',I('a71a','dir',z0=1.25)),('n71:not+-0.1',I('a71b','in',[tx('Just <b>left behind</b>',1.7)])),
('n72',I('a72a','in',[tx('The <b>#1</b> place',.2)])),("n72:you+-0.1",I('a72b','in')),('n72:the#2+-0.1#',None),('n72:phone+-0.2',I('a72a','dir',z0=1.2)),('n72:put+-0.1',I('a72c','in',[tx('In your bag, <b>before</b><br>the bin',.4,tam=.9)])),
('n73',I('a73a','in')),('n73:stay+-0.1',I('a73b','in',[tx('Stay <b>right next</b> to it',.3)])),('n73:if+-0.1',I('a74b','dir')),
('n74',I('a74a','in',[tx('Same spot, <b>every night</b>',1.0)])),('n74+4.9',I('a74a','esq',z0=1.3)),('n74:and+-0.1',I('a32a','esq',z0=1.1)),('n74:chargers+-0.1',I('a74b','in')),
('n75',I('a75a','in')),('n75:find+-0.1',F(dict(tela='mapa',sub='12 min ago · Airport, Gate'),'a71a','meio')),('n75:the#2+-0.1#',None),('n75:airline+-0.2',I('a75b','in')),('n75:without+-0.1',I('a71b','lento',z0=1.2)),("n75:that's+-0.1",I('a75b','dir',z0=1.15)),('n75:now+-0.1',PL('a71a',5,[],'Protection <b>number 6</b>')),('n75:this+-0.1',I('a76a','lento',z0=1.15)),('n75:he+-0.1',I('a77b','in',[tx('Your <b>number</b>',.5,tam=1.3)])),
# 7
('n76',I('a76a','in',[tx('<i>PART 7</i>Stealing Your Number',.15,tam=.9)])),('n76:this+-0.1',I('a78b','in')),
('n77',I('a77a','in',[tx('“Hi, I lost my phone…”',1.2,tam=.85)])),('n77:he#1+-0.1',I('a76a','esq',z0=1.2)),('n77+7.8',I('a83a','esq',z0=1.1)),("n77:it's+-0.1",I('a77b','in',[tx('<b>SIM swapping</b>',.2)])),('n77:if+-0.1',I('a78b','dir',z0=1.1)),
('n78',F(LK(sos=.7),'a78a','stat',[tx('<b>SOS only</b>?',.8,'dir')])),('n78:meanwhile+-0.1',I('a78b','lento',z0=1.25)),("n78:the+-0.1",F(LK(n(.2,'bank','Your Bank','Password reset code: 558 201')),'s07c_noite','notif',[tx('The code goes<br>to <b>him</b>',.5,'dir',tam=.85)])),("n78:that's+-0.1",I('a78c','in')),
('w081',W('w081',1.0)),
('n79',I('a78a','in',[tx('No signal <b>at home</b>?',1.6)])),('n79+4.7',F(LK(sos=.1),'a78a','stat')),('n79:call+-0.1',I('a79a','in',[tx('Call <b>right away</b>',.3)])),
('n80',I('a80a','in')),('n80:ask+-0.1',I('a80a','lento',[tx('Ask for a<br><b>number lock</b>',.4)],z0=1.2)),('n80:each+-0.1',I('a77a','dir',z0=1.15)),('n80:it#0+-0.1#',None),('n80:nobody+-0.3',I('a80b','in')),
('n81',I('a81a','in')),('n81:ask+-0.1',I('a81a','lento',[tx('Add a <b>PIN</b>',.6)],z0=1.2)),('n81+8.0',I('a82a','lento',z0=1.15)),('n81:they+-0.1',I('a122a','lento',[tx('It’s <b>free</b>',1.2)])),
('n82',I('a82a','in',[tx('PIN <b>at home</b>, on paper',.5)])),('n82:it#1+-0.1',I('a80b','dir',z0=1.15)),('n82:and#2+-0.1',I('a133b','in',[tx('<b>Subscribe</b> for the next one',.6,tam=.85)])),
('w059',W('w059',1.12)),
('n83',F(LS('Cellular',dict(r=[r('Cellular Data',tg=[1]),r('SIM PIN',v='Off',hl=2.6)])),'f2_oficina','ajt',[caminho('Settings','Cellular','<b>SIM PIN</b>')])),('n83:it+-0.1#',None),('n83+6.6',I('a83a','in')),('n83:puts+-0.1',I('a83a','dir',z0=1.2,txt=[tx('Needs a <b>code</b>',1.0)])),
('n84',I('a84a','in',[tx('<b>Careful</b> with this one',.2)])),('n84:and+-0.1',I('a77b','dir',[tx('<b>3 wrong tries</b> = locked',.7,tam=.9)])),('n84+9.7',I('a77a','lento',z0=1.25)),('n84:write+-0.1',I('a80a','esq',z0=1.15)),('n84:if#2+-0.1',I('a81a','esq',[tx('Number lock<br>matters <b>more</b>',1.6)],z0=1.1)),
('n85',I('a85a','in')),('n85:saying+-0.1',F(LK(n(.2,'messages','Your phone company','Your number will be moved to a new SIM today.')),'a85a','notif')),('n85:call+-0.1',I('a85b','in',[tx('Use the number<br>on your <b>bill</b>',.5)])),
('n86',I('a80a','dir')),('n86:the+-0.1',I('a86a','in')),('n86:nobody+-0.1',I('a35a','dir')),
('w034',W('w034',1.0)),
('n87',I('a35a','lento',z0=1.15)),('n87+1.5',F(LK(n(.6,'messages','Sign-in code','Your code is 338 107')),'s03c_cozinha','notif')),('n87+4.3',I('a87a','in',[tx('Someone who can <b>help</b>',.8)])),
('n88',F(SETN(.3,1.2),'f2_oficina','ajt')),('n88:then+-0.1',F(ACC(sig=.2),'f2_oficina','aj',[caminho('Your Name','Sign-In & Security','<b>Account Recovery</b>')])),
('w099',W('w099',1.12)),
('n89',F(LS('Recovery Contacts',dict(r=[r('Add Recovery Contact',c='#0a84ff',hl=.4)],f='Someone you trust who can help you get back into your account.')),'f2_oficina','ajt',[tx('Pick <b>family</b>',2.2,'dir')])),('n89:if+-0.1',I('a87a','esq',z0=1.15)),('n89:they#1+-0.1',I('a60a','lento',[tx('They <b>never</b> see your data',.3,tam=.9)],z0=1.1)),
('x4',I('a109b','lento')),('x4:when+-0.1',I('a98a','lento',[tx('<b>You</b> call them',.8)],z0=1.1)),('x4:if+-0.1',I('a65b','esq')),('x4+10.4',I('a66a','lento',z0=1.25,txt=[tx('The answer is <b>no</b>',.2)])),
# 8
('n90',I('a90b','in',[tx('<i>PART 8</i>Your Money Apps',.15)])),('n90:even+-0.1',I('a90a','in')),('n90+7.7',I('s02c_polegar','dir',z0=1.15)),('n90:some+-0.1',F(dict(tela='banco',em=.8),'s07c_noite','texto')),("n90:let's+-0.1",I('a90b','dir',z0=1.2)),
('n91',F(dict(tela='bancoface',em=99),'f2_oficina','meio')),('n91:look+-0.1',F(LS('Bank Settings',dict(r=[r('Notifications'),r('Require Face ID',tg=[0,1,3.4],hl=1.6),r('Statements')])),'f2_oficina','ajt',[tx('Require<br><b>Face ID</b>',1.7,'dir')])),('n91+7.9',I('a87a','lento',z0=1.25,txt=[tx('Turn it <b>on</b>',.2)])),('n91:now+-0.1',F(dict(tela='bancoface',em=1.7),'f2_oficina','frente',[tx('Your face,<br><b>every time</b>',1.7,'dir')])),
('w032',W('w032',1.0)),
('n92',I('a93a','lento')),('n92:press+-0.1',F(dict(tela='menu',em=1.1,hl=3.2),'f2_oficina','menu',[tx('Press <b>and hold</b><br>the app',.2,'dir',tam=.9)])),('n92+8.6',I('a59a','lento',z0=1.2,txt=[tx('<b>Tap</b> it',.2)])),('n92:now+-0.1',F(dict(tela='naoabre',em=1.5),'s07c_noite','frente',[tx('Only<br><b>your face</b>',.5,'dir')])),
('n93',F(dict(tela='face',em=9),'f2_oficina','meio')),("n93:your+-0.1",F(LS('Require Face ID',dict(r=[r('Bank',tg=[0,1,.3]),r('Mail',tg=[0,1,1.0]),r('Photos',tg=[0,1,1.7])])),'f2_oficina','ajt',[tx('Money<br>Email<br><b>Photos</b>',.2,'dir')])),('n93+10.6',I('s11_ladrao_carro','lento',z0=1.15)) if 0 else ('n93+10.6',F(dict(tela='bancoface',em=.9),'f2_oficina','meio')),('n93+13.2',I('a93a','in',[tx('Do it again on an <b>iPad</b>',.6,tam=.9)])),
('n94',I('s14_contar','in',[tx('<b>4 apps.</b> 2 minutes.',5.0)])),('n94:four+-0.1',I('a133b','dir',z0=1.15)),('n94:and#1+-0.1',I('a94a','in')),("n94:he+-0.1",I('a94b','in')),
('n95',F(dict(tela='pagar',em=2.8),'f2_oficina','meio')),('n95:every+-0.1',I('a95a','in')),('n95:one#1+-0.1',I('s02_olha','dir',z0=1.2,txt=[tx('<b>Hide that code</b>',.7)])),("n95:that's+-0.1",PL('f2_oficina',6,[.5],'<b>7 out of 7!</b>')),("n95:your#3+-0.1",I('a53a','dir')),('n95:but+-0.1',I('a96a','in',[tx('But what if it <b>happens</b>?',.3,tam=.9)])),
# 9
('n96',I('a96a','esq',[tx('<i>PART 9</i>The First Hour',.15)],z0=1.15)),("n96:let's+-0.1",I('s14_contar','dir',z0=1.15)),
('w005',W('w005',1.1)),
('n97',I('a97a','in',[tx('<b>1</b> Mark As Lost',.3)])),('n97+3.6',I('a56a','lento',[tx('icloud.com<b>/find</b>',.6)],z0=1.1)),('n97+6.4',I('a56b','lento',z0=1.1)),('n97:tap+-0.1',F(dict(tela='mapa',hl=.2,tap=.9,em=-1),'f2_oficina','aj')),('n97:that+-0.1',F(dict(tela='perdido'),'a57a','meio')),
('n98',I('a98a','in',[tx('<b>2</b> Phone company',.3)])),('n98:they+-0.1',I('a86a','lento')),
('n99',I('a99a','in',[tx('<b>3</b> Your bank',.3)])),('n99:tell+-0.1',I('a98a','esq',z0=1.2)),
('n99+7.5',F(dict(tela='banco',em=99),'f2_oficina','frente',[tx('Watch it or<br><b>freeze it</b>',.2,'dir',tam=.85)])),('w044',W('w044',1.0)),
('n100',I('a100a','in',[tx('<b>4</b> Change passwords',.3)])),('n100+3.9',F(dict(tela='conta',em=2.2),'f2_oficina','meio')),('n100:with+-0.1',I('a29b','lento',z0=1.1)),
('n101',I('a101a','in',[tx('<b>5</b> Police report',.3)])),('n101:and+-0.1',I('a58a','lento',z0=1.2)),
('n102',I('a66a','dir',[tx('<b>6</b> Don’t remove it',.3)])),('n102+3.6',I('s14_contar','esq',z0=1.25)) if 0 else ('n102+3.6',F(LS('Find My',dict(r=[r('Play Sound'),r('Mark As Lost',v='On')]),dict(r=[r('Erase This Device',c='#ff453a')]),dict(r=[r('Remove This Device',c='#ff453a')])),'f2_oficina','ajt',[tx('<b>Don’t</b> tap<br>these two',.4,'dir')])),('n102:as+-0.1',F(dict(tela='dono'),'f_bar','frente',[tx('Locked<br><b>to you</b>',.5,'dir')])),("n102:that's+-0.1",I('a102a','in')),
('n103',I('a103a','in')),('n103:choose+-0.1',F(dict(tela='restaura',d=5),'f2_oficina','meio')),('n103:as+-0.1',I('a103b','in')),
('n104',I('a102a','dir')),("n104:go+-0.1",F(dict(tela='mapa',nome='Old iPhone',sub='No location found'),'f2_oficina','frente',[tx('Remove it<br><b>only then</b>',.4,'dir')])),('n104:until+-0.1',I('a50a','lento',z0=1.15)),('n104:once+-0.1',I('a104a','in',[tx('<b>Once a month</b>',.1)])),('n104:it#1+-0.1',F(dict(tela='mapa',sub='Now · At home'),'f2_oficina','meio')),
('x5',I('a35a','lento',[tx('Quick <b>quiz</b>',.4)])),('x5:your+-0.1',I('a96a','lento',z0=1.25,txt=[tx('What’s <b>first</b>?',1.2)])),('x5:not+-0.1',I('a99a','lento',[tx('Not the bank',.1)])),('x5:not#1+-0.1',I('a101a','dir',[tx('Not the police',.1)])),('x5+9.3',F(dict(tela='mapa',hl=.4,em=-1),'f2_oficina','aj',[tx('<b>Mark<br>As Lost</b>',.6,'dir')])),('x5+11.2',I('a86a','dir',[tx('<b>2</b> Phone company',.1)],z0=1.1)),('x5+12.7',I('a99a','dir',[tx('<b>3</b> Bank',.1)],z0=1.15)),('x5+14.1',I('a98a','in',[tx('Lock it. Call. <b>Call.</b>',.1)],z0=1.15)),('x5+16.7',I('a35a','in',z0=1.2)),
# 10
('n105',I('a105a','in',[tx('<i>PART 10</i>The Whole Family',.15,tam=.9)])),('n105:teenagers+-0.1',I('a105b','in')),('n105:parents+-0.1',I('a105c','in')),
('n106',I('a106a','in')),('n106:stolen+-0.1',F(SDP(),'a105a','ajt',[tx('<b>1</b> Stolen Device<br>Protection',.1,'dir',tam=.7)])),('n106+7.4',F(FM(a=.0),'a105a','ajt',[tx('<b>2</b> Find My',.1,'dir')])),('n106:a#0+-0.1#',None),('n106:passcode+-0.15',F(dict(tela='senha',dig='829104',ks=[.1,.35,.6,.85,1.1,1.35]),'a105a','frente',[tx('<b>3</b> A real<br>passcode',.1,'dir')])),('n106:it+-0.1',I('a106a','dir',z0=1.2)),
('n107',I('a107a','in')),('n107+3.6',F(SDP(),'a106a','ajm')),("n107:i'll+-0.1",I('a106a','esq',z0=1.35,txt=[tx('“What’s <b>that</b>?”',2.6)])),('n107:and+-0.1',I('a107b','in',[tx('Now <b>you’re</b> teaching',.3)])),
('n108',I('a108a','in')),('n108+4.0',I('a108a','lento',z0=1.45)),("n108:that's+-0.1",I('a108a','esq',z0=1.3)),('n108:we+-0.1',I('a22c','dir',z0=1.1)),
('n109',I('a109b','in')),('n109:share+-0.1',I('a109a','in',[tx('Steps on the <b>fridge</b>',1.6)])),('n109+9.6',I('a109a','lento',z0=1.45)),('n109+11.5',I('a96a','lento',z0=1.1)),('n109+15.3',I('a110a','lento',[tx('Next: the <b>myths</b>',.2)])),
('n109+17.2',F(dict(tela='senha',dig='274913',ks=[9]),'f_bar','perto',[tx('Myth <b>#4</b>',.1,'dir')])),('w012',W('w012',1.0)),
# 11
('n110',I('a110a','in',[tx('<i>PART 11</i>6 Myths',.15)])),
('n111',I('a111a','in',[tx('<i>MYTH 1</i>“It drains the battery”',.2,tam=.8)])),('n111+4.2',F(FM(a=.8),'a111a','ajt',[tx('<b>No.</b>',.1,'dir',tam=1.5)])),('n111+7.4',I('a53a','esq',z0=1.1)),('n111+10.8',F(FM(a=.1),'f2_oficina','ajm',[])),
('n112',I('a112a','in',[tx('<i>MYTH 2</i>“Airplane Mode hides it”',.2,tam=.8)])),("n112:that's+-0.1",F(FP(cc=.3,cctap=0,sc=((0,1180),)),'f2_oficina','aj',[tx('We turned<br>this <b>off</b>',.5,'dir')])),('n112:and+-0.1',F(dict(tela='mapa',sub='4 min ago · Offline'),'s07c_noite','meio')),('n112:by+-0.1',I('a112b','in')),
('n113',I('a113a','in',[tx('<i>MYTH 3</i>“Nobody wants an old one”',.2,tam=.8)])),('n113:thieves+-0.1',I('a118a','lento')),('n113:and+-0.1',I('s04_avo','dir')),
('n114',I('a37a','dir',[tx('<i>MYTH 4</i>“Locked means safe”',.2,tam=.8)])),('n114:as+-0.1',I('s06c_olhar','in')),("n114:a+-0.1#",None),("n114:locked#1+-0.2",I('s05b_tijolo','in',[tx('Secret code = <b>brick</b>',.6)])),("n114:locked#2+-0.2",I('a114a','in',[tx('Watched code =<br><b>open door</b>',.8)])),
('n115',I('a115a','in',[tx('<i>MYTH 5</i>“Insurance covers it”',.2,tam=.8)])),('n115:it+-0.1',I('a78c','dir')),('n115+7.9',I('s12b_album','in',z0=1.1)),('n115+10.0',F(SDP(),'f2_oficina','ajm',[])),
('n116',I('a105b','dir',[tx('<i>MYTH 6</i>“Only young people”',.2,tam=.8)],z0=1.1)),('n116:they+-0.1',I('s15_longe','dir',z0=1.15)),('n116:a+-0.1#',None),('n116:grandmother+-0.2',I('a116a','in')),('n116:man+-0.2',I('a116b','in')),('n116:anybody+-0.1',I('a132a','lento')),('n116:anybody#1+-0.1',I('a50a','in',z0=1.1,txt=[tx('<b>Not worth</b> stealing',.8)])),('n116:where+-0.1',I('a42b','dir',[tx('Where do they <b>go</b>?',.1)])),
# 12
('n117',I('s08_penhor','dir',[tx('<i>PART 12</i>Where They Go',.15)])),
('n118',I('a118a','in',[tx('Sold for <b>parts</b>',.6)])),('n118:a+-0.1#',None),('n118:locked+-0.2',I('a118b','in')),('n118:some+-0.1',I('a119a','in')),
('n119',I('a119b','in')),('n119:investigators+-0.1',I('a68c','dir',z0=1.1)),("n119:where+-0.1",I('a118b','dir',z0=1.15)),('n119:the+-0.1',I('a118a','esq',z0=1.2)),
('n120',I('s13b_chave','lento',z0=1.1)),('n120:every+-0.1',I('a133b','lento')),('n120+7.3',I('a22b','esq',z0=1.2)),('n120:thieves+-0.1',I('a120a','in',[tx('<b>Thieves talk</b>',.1)])),
('n121',I('a121a','in')),('n121:only+-0.1',I('a103a','dir',z0=1.15)),('n121:if#1+-0.1',F(dict(tela='dono'),'f2_oficina','frente',[tx('Someone else’s<br>account?<br><b>Walk away</b>',.6,'dir',tam=.75)])),('n121:it#1+-0.1#',None),('n121:may+-0.2',I('a121b','in')),
('n122',F(dict(tela='ola'),'f2_oficina','meio')),('n122:the#1+-0.1',F(dict(tela='ola'),'f2_oficina','frente',[tx('<b>Hello</b> screen<br>= good',.4,'dir',tam=.9)])),('n122:if+-0.1',F(LK(),'f_bar','frente',[tx('A lock screen?<br><b>Don’t buy</b>',.8,'dir',tam=.8)])),('n122+12.1',F(dict(tela='dono'),'f_bar','meio')),('n122:better+-0.1',I('a122a','in',[tx('Buy with a <b>receipt</b>',2.4)])),
('n123',I('s06c_olhar','esq',z0=1.1)),('n123:how+-0.1',I('a132c','in')),
# recap
('n124',RC(0,'s14_contar')),('n125',RC(1,'a21b')),('n126',RC(2,'a27a')),('n127',RC(3,'a37a')),('n128',RC(4,'a50a')),('n129',RC(5,'a64a')),('n130',RC(6,'a80a')),('n131',RC(7,'f2_oficina',1)),
('n132',I('a29b','dir')),("n132:here's+-0.1",I('a132a','in')),('n132:most#1+-0.1',I('a132b','in',[tx('Most people are <b>kind</b>',.2)])),('n132:these+-0.1',I('a132c','in',[tx('He leaves with <b>nothing</b>',4.0)],z0=1.1)),
('w111',W('w111',1.14)),
('n133',I('a133a','in')),('n133:not+-0.2',I('a50a','esq',[tx('<b>Not worth</b> stealing',.1)])),('n133+5.1',I('a108a','dir',z0=1.2)),
('n134',I('a70a','dir',[tx('<b>45 methods</b> on paper',1.2)])),('n134:in+-0.1',I('a70b','dir',z0=1.15)),('n134:the+-0.1',I('a70a','lento',[tx('Link in the <b>description</b>',.2)],z0=1.2)),
('n135',I('a135a','in',[tx('Tell me <b>below</b>',.1)])),('n135:what+-0.1',I('a110a','dir',z0=1.1)),('n135:your+-0.1',I('a67a','lento',z0=1.1)),
('w112',W('w112',1.0)),('w022',W('w022',1.12)),
('w022+5.6',dict(tipo='fim',bg='a133a',mov='in',txt=[])),
]
TROCA={a:a+'x' for a in 'a29b a41c a44b a49a a47a a60b a70b a78a a80a a103a a101a a104a a99a a109a a121b a133a a120a'.split()}
TROCA["a80a"]="a80ay"
FUNDOS=[('n25','f2_oficina'),('n33','a27a'),('n41','f2_oficina'),('n51','a53b'),('n62','s03c_cozinha'),('n76','a82a'),('n88','f2_oficina'),('n90','a93a'),('n96','a98a'),('n103','f2_oficina'),('n110','a111a'),('n117','a122a')]
FIM=T['w022']['fim']+10.8
def lista():
    base=[(a,s) for a,s in plano.P]
    out=[];er=[]
    for a,s in base+[x for x in NV if x[1]]:
        try: out.append([a if isinstance(a,(int,float)) else q(a),s,a])
        except Exception as e: er.append(a)
    if er: print('ERRO',er)
    out.sort(key=lambda x:x[0])
    for i,(a,s,o) in enumerate(out):
        s=dict(s);s['ini']=round(a*25)/25;s['fim']=round((out[i+1][0] if i+1<len(out) else FIM)*25)/25;s['id']=i;s['a']=o
        if s['tipo']=='fone' and isinstance(s['tela'].get('fake'),tuple): s['tela']={**s['tela'],'fake':q(s['tela']['fake'][0])-s['ini']}
        if i>64 and s['tipo']=='fone' and s['bg']=='f2_oficina':
            for t0,b in FUNDOS:
                if s['ini']>=q(t0): s['bg']=b
        for k in('src','bg'):
            if s.get(k) in TROCA: s[k]=TROCA[s[k]]
        out[i]=s
    return out
if __name__=='__main__':
    L=lista();json.dump(L,open('shots.json','w'))
    d=[(round(s['fim']-s['ini'],1),s['id'],s['a']) for s in L[65:]]
    print(len(L),'curtas',[x for x in d if x[0]<1.3],'\nlongas',[x for x in d if x[0]>6.2],L[-1]['fim'])
    import os;print('faltam',sorted({s[k] for s in L for k in('src','bg') if s.get(k)}-set(json.load(open('p74.json')))-{f[:-4] for f in os.listdir('img')}))
    print('sem uso',sorted(set(json.load(open('p74.json')))-{s.get(k) for s in L for k in('src','bg')}))
