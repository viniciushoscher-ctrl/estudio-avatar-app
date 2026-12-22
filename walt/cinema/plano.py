import json
T=json.load(open('tempos.json'))
def q(s,n=0):
    """'n06a:unlock' -> tempo da palavra; 'n06a' -> início; 'n06a+0.5'"""
    d=0.0
    if '+' in s: s,x=s.split('+');d=float(x)
    if ':' not in s: return T[s]['ini']+d
    k,w=s.split(':');n=0
    if '#' in w: w,n=w.split('#');n=int(n)
    c=[t for p,t in T[k]['pal'] if p.strip('.,?!').lower()==w.lower()];return c[n]+d
def tx(html,at=.15,pos='be',tam=1.0,**k): return dict(html=html,at=at,pos=pos,tam=tam,**k)
I=lambda src,mov='in',txt=(),**k: dict(tipo='img',src=src,mov=mov,txt=list(txt),**k)
F=lambda tela,bg,cam,txt=(),**k: dict(tipo='fone',tela=tela,bg=bg,cam=cam,txt=list(txt),**k)
WL=lambda nome,z=1.0,txt=():dict(tipo='walt',nome=nome,z=z,txt=list(txt))
P=[
(0,WL('a_walt',1.0,[tx('How thieves<br>steal <b>iPhones</b>',.12)])),
('n01',I('s01_mesa','in')),
('n01:and',I('s08_penhor','dir',[tx('<b>Worthless</b> to them',.75)])),
('n02',I('s02_olha','in')),
('n02:six+-0.1',F(dict(tela='senha',dig='274913',ks=[.12,.32,.5,.72,.9,1.1]),'f_bar','perto',[tx('<b>6</b> numbers',.15,'dir')])),
('n03',F(dict(tela='sms',fake=('n03:never#1',0)),'s03c_cozinha','texto')),
('n04',I('s04_avo','in')),
('n04:theives+-0.12',I('s11_ladrao_carro','esq',[tx('They want<br><b>any</b> iPhone',.3)])),
('n05',F(dict(tela='dono'),'f2_oficina','meio')),
('n05:turns+-0.05',I('s05b_tijolo','in',[tx('A <b>brick</b>',.7)])),
('n06a',I('s06_amigo','in')),
('n06a:you+-0.1',I('s06b_foto','dir')),
('n06a:but+-0.1',I('s06c_olhar','lento')),
('n06b+-0.15',F(dict(tela='senha',dig='274913',ks=[.45,.62,.85,1.15,1.4,1.75]),'f_bar','soco',[tx('He wants<br><b>these 6<br>numbers</b>',.5,'dir')])),
('n07a',I('s07_casa','in')),
('n07a:he\'s',F(dict(tela='conta',em=.9),'s07c_noite','texto')),
("n07a:he's#1",F(dict(tela='banco',em=.55),'s07c_noite','texto')),
('n07a:and#1',F(dict(tela='lock',n=[dict(t=1.3,i='messages',a='Apple Support',b='Your lost iPhone was found. Tap to see its location.')]),'s03c_cozinha','notif',[tx('The <b>next day</b>',.2,'dir')])),
('walt_panico',WL('walt_panico',1.14)),
('n07b',I('s12e_vazio','lento')),
('n07b:hold+-0.1',F(dict(tela='sms'),'s07c_noite','texto2',[tx('Coming up:<br>the <b>fake text</b>',.3,'dir')])),
('walt_eu',WL('walt_eu',1.0,[tx('Walt Harper<small>Walter Harper Tips</small>',.05)])),
('n08+-0.05',I('s09b_espreita','in')),
('n08:pawn+-0.2',I('s08_penhor','in',z0=1.25)),
('n08:seven',dict(tipo='placar',bg='f2_oficina',n0=0,passo=[],txt=[],tit='<b>7 protections</b>',todos=1)),
('n08:one+-0.1',F(dict(tela='face',em=.6),'f2_oficina','frente',[tx('One step<br>at a time',.2,'dir')])),
('n08:about+-0.1',I('s14_contar','in',[tx('Chapters in the<br><b>description</b>',1.3)])),
('walt_devagar',WL('walt_devagar',1.14)),
('n09',I('s09b_espreita','lento',[tx('<i>PART 1</i>The Watcher',.15)],z0=1.2)),
('n09:for+-0.1',I('s09_antigo','esq')),
("n09:they'd+-0.1",I('s08_penhor','esq',z0=1.1)),
('n09:but+-0.1',I('s02_olha','lento',z0=1.25)),
('n10',I('s10e_ny','in',[tx('Reported by<br><b>The Wall Street Journal</b>',.4,tam=.8)])),
('n10:chicago+-0.15',I('s10f_chicago','dir')),
('n10:new#1+-0.1',I('s10g_nola','in')),
('n10:thieves+-0.1',I('s02c_polegar','lento')),
('n10:sometimes',I('s15_longe','in')),
('n10:sometimes#1',I('s10d_empresta','in',[tx('“Can I see<br>your phone?”',1.5)])),
('n11',I('s01b_corre','esq')),
('n11:and',I('s11_ladrao_carro','in')),
('n11:change+-0.1',F(dict(tela='conta',em=1.6),'s07c_noite','frente',[tx('You’re<br><b>locked out</b>',2.2,'dir')])),
('n11:turn+-0.1',F(dict(tela='findmy',em=.55),'s07c_noite','topo')),
('n11:open+-0.1',F(dict(tela='senhas',em=.8),'s07c_noite','texto')),
('n11:get+-0.1',F(dict(tela='banco',em=.9),'s07c_noite','texto2',[tx('Your money,<br><b>gone</b>',1.4,'dir')])),
('n12',I('s12e_vazio','in')),
('n12:and+-0.1',I('s07_casa','lento',z0=1.15)),
('n12:some#1+-0.1',I('s12b_album','esq',[tx('Years of <b>pictures</b>',1.1)])),
('walt_sei',WL('walt_sei',1.2)),
('n13',I('s13b_chave','in',[tx('The <b>master key</b>',.9)])),
('n13:the#2+-0.1',F(dict(tela='senha',dig='274913',ks=[.1,.35,.6,.85,1.1,1.35]),'f_bar','meio')),
("n13:that's+-0.1",I('s19_rosto','lento')),
('n14',dict(tipo='placar',foto_ate=1.75,bg='s14_contar',n0=0,tit='How many do <b>you</b> have?',passo=[],txt=[])),
("n14:by+-0.1",dict(tipo='placar',bg='s14_contar',n0=0,tit='<b>All 7</b> by the end',passo=[.7,.85,1.0,1.15,1.3,1.45,1.6],txt=[],flash=('n14:picture',0))),
('n15',F(dict(tela='senha',dig='829104756382',ks=[.5+.22*i for i in range(12)]),'f2_oficina','frente',[tx('Long passcode<br>= <b>safe</b>?',.6,'dir')])),
('n15:it',I('s15_longe','in',z0=1.2,txt=[tx('<b>No.</b>',.2,tam=1.7)])),
('n15:12+-0.1',F(dict(tela='senha',dig='829104756382',ks=[0]*12),'f_bar','perto',[tx('12 digits<br>= <b>useless</b>',.5,'dir')])),
('n15:once+-0.1',I('s16_grupo','in')),
('walt_regra',WL('walt_regra',1.0)),
('n18',I('s18b_teclado','in')),
('n18:you+-0.1',I('s18_caixa','dir')),
('n18:treat+-0.1',I('s02c_polegar','in',[tx('Treat it like<br>your <b>PIN</b>',.3)])),
('n19',I('s19_rosto','in')),
('n19:face+-0.2',F(dict(tela='face',em=.35),'f2_oficina','frente',[tx('Use your<br><b>face</b>',.1,'dir')])),
('n19:if+-0.1',I('s19b_concha','in',[tx('Cup your <b>hand</b>',2.6)])),
('n19:it+-0.1',dict(tipo='placar',bg='f2_oficina',n0=0,tit='<b>1</b> down, 6 to go',passo=[.9],txt=[])),
]
def lista():
    out=[]
    for a,s in P: out.append([a if isinstance(a,(int,float)) else q(a),s])
    out.sort(key=lambda x:x[0]);fim=T['n19']['fim']+1.3
    for i,(a,s) in enumerate(out):
        s=dict(s);s['ini']=round(a*25)/25;s['fim']=round((out[i+1][0] if i+1<len(out) else fim)*25)/25;s['id']=i
        if s['tipo']=='fone' and isinstance(s['tela'].get('fake'),tuple): s['tela']={**s['tela'],'fake':q(s['tela']['fake'][0])-s['ini']}
        out[i]=s
    return out
if __name__=='__main__':
    L=lista();json.dump(L,open('shots.json','w'))
    for s in L: print(s['id'],s['ini'],round(s['fim']-s['ini'],2),s['tipo'],s.get('src') or s.get('tela',{}).get('tela') if s['tipo']!='walt' else s['nome'])
