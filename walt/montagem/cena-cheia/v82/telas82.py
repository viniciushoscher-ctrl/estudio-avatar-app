"""telas do vídeo 82 (senhas): gera telas_extra.json; com tempos.json (voz pronta) gera também ajuste.json pelas palavras"""
import json,os,re,sys
sys.path.insert(0,'../nucleo');import pecas as p;from pecas import *
B=json.load(open('/home/user/estudio-avatar-app/walt/motor-iphone/telas/v82.json'))['telas'];X={}
CH='<circle cx="8.500" cy="12" r="4.500"/><path d="M13 12h8M18 12v3.500M21 12v2.500"/>'
PW='<svg viewBox="0 0 87 87" style="width:100%;height:100%;display:block"><rect width="87" height="87" rx="20" fill="#30B14E"/><g transform="translate(15 15) scale(2.350) rotate(-45 12 12)" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round">'+CH+'</g></svg>'
_i=p.ico
def ico(n,z,r=.225): return f'<div style="width:{z}px;height:{z}px;border-radius:{z*r}px;overflow:hidden">{PW}</div>' if n=='pw' else _i(n,z,r)
p.ico=ico
A=[('mail','Mail'),('calendar','Calendar'),('photos','Photos'),('camera','Camera'),('clock','Clock'),('weather','Weather'),('notes','Notes'),('maps','Maps'),('settings','Settings'),('appstore','App Store'),('calculator','Calculator'),('pw','Passwords'),('books','Books'),('translate','Translate')]
C=casa(ap=A);z=180;X['home']=tela(C+f'<div data-l="Passwords" style="position:absolute;left:{877+38}px;top:{300+2*290-10}px;width:200px;height:260px"></div>')
def busca(t): return tela(BORR(C,30,.45)+f'<div data-l="busca" style="position:absolute;left:50px;right:50px;top:1420px;height:130px;border-radius:65px;background:rgba(90,90,100,.75);display:flex;align-items:center;gap:26px;padding-left:46px;font:400 56px Inter;color:#fff">{g("lupa","#c7c7cc",60)}{t}<span style="width:5px;height:64px;background:#0a84ff;margin-left:-16px"></span></div>'+(f'<div data-l="achado" style="position:absolute;left:50px;right:50px;top:230px;border-radius:60px;background:rgba(70,70,80,.75);padding:44px;box-sizing:border-box;display:flex;align-items:center;gap:44px">{ico("pw",190)}<div style="font:600 60px Inter;color:#fff">Passwords<div style="font:400 44px Inter;color:#c7c7cc;margin-top:8px">App</div></div></div>' if len(t)>4 else '')+TEC)
rows=['qwertyuiop','asdfghjkl','⇧zxcvbnm⌫'];TEC='<div style="position:absolute;left:0;right:0;bottom:0;height:880px;background:#1c1c20">'
for r,row in enumerate(rows):
    x=(1170-(len(row)*100+(len(row)-1)*13+(70 if r==2 else 0)))/2
    for c in row:
        w=135 if c in'⇧⌫' else 100;TEC+=f'<div style="position:absolute;left:{x}px;top:{40+r*160}px;width:{w}px;height:130px;border-radius:22px;background:{"#3a3a3e" if w>100 else "#5a5a60"};font:400 66px/126px Inter;color:#fff;text-align:center">{c}</div>';x+=w+13
for x,w,t in((18,250,'123'),(281,608,'space'),(902,250,'return')): TEC+=f'<div style="position:absolute;left:{x}px;top:520px;width:{w}px;height:130px;border-radius:22px;background:{"#5a5a60" if t=="space" else "#3a3a3e"};font:400 48px/126px Inter;color:#fff;text-align:center">{t}</div>'
TEC+='</div>'
X['spot1']=busca('p');X['spot2']=busca('pass');X['spot3']=busca('passwords')
def base(k,**r):
    d=dict(B[k]);d.pop('de',None);d['abre']='show'
    s=json.dumps(d)
    for a,b in r.get('troca',[]): assert a in s,(k,a);s=s.replace(a,b,1)
    return json.loads(s)
X['cofre']=base('pwhome')
X['cofre4']=base('pwhome',troca=[('>11<','>4<')])
X['passwords']=base('pwhome',troca=[('New Group','<span data-l=\\"New Shared Group\\">New Group</span>')])
def caixa(l,h): return f'<div data-l="{l}" style="border-radius:60px;background:#1c1c1e;overflow:hidden;margin-bottom:50px">{h}</div>'
def par(a,b,l='',c='#8e8e93'): return f'<div data-l="{l or a}" style="display:flex;justify-content:space-between;padding:42px 48px;border-bottom:2px solid #38383a;font:400 50px Inter;color:#fff"><span>{a}</span><span style="color:{c}">{b}</span></div>'
quad=lambda t,c:f'<div style="width:120px;height:120px;border-radius:28px;background:{c};font:700 60px/120px Inter;color:#fff;text-align:center;flex:none">{t}</div>'
pag=lambda t,h:tela(nav(t)+f'<div style="position:absolute;left:50px;right:50px;top:350px">{h}</div>',bg='#000')
item=lambda n,s,l,c:f'<div data-l="{n}" style="display:flex;gap:36px;padding:38px 44px;border-bottom:2px solid #38383a">{quad(l,c)}<div><div style="font:600 50px Inter;color:#fff">{n}</div><div style="font:400 40px/1.35 Inter;color:#8e8e93;margin-top:8px">{s}</div></div></div>'
cab=lambda t:f'<div style="font:600 42px Inter;color:#8e8e93;margin:0 0 22px 30px">{t}</div>'
VZ='<span style="color:#ff453a">●</span> This password has appeared in a data leak.'
def lista(k): return pag('Security',(cab('High Priority')+caixa('v',(item('shoes.example',VZ,'S','#c2571a') if k else '')+item('library.example',VZ,'L','#1b7f4b')))+cab('Other Recommendations')+caixa('o',item('garden.example','This password is reused on other websites.','G','#3a7bd5')+item('crossword.example','This password is reused on other websites.','C','#8e44ad')+item('lures.example','This password is easy to guess.','L','#5d6d7e')))
X['lista11']=lista(1);X['lista10']=lista(0)
bot=lambda t,l=None:f'<div data-l="{l or t}" style="padding:42px 48px;font:500 50px Inter;color:#0a84ff;border-bottom:2px solid #38383a">{t}</div>'
def det(v): return pag('Shoe Store',caixa('a',par('User Name','walt@example.com')+par('Password','<span style="color:#fff">Fluffy1962!</span>' if v else '••••••••••','Password')+par('Website','shoes.example'))+caixa('b',f'<div style="padding:44px 48px;font:400 44px/1.4 Inter;color:#fff">{VZ}</div>'+bot('Change Password')))
X['det0']=det(0);X['det1']=det(1)
def web(sug,fim=0):
    c=lambda l,t,o=0:f'<div style="font:500 40px Inter;color:#6b6b70;margin-top:44px">{l}</div><div style="height:130px;border-radius:28px;border:4px solid {"#0a84ff" if o else "#c8c8cc"};margin-top:14px;padding:0 36px;font:500 52px/126px Inter;color:#111;background:{"#FFF5C2" if t else "#fff"};box-sizing:border-box">{t or ""}</div>'
    h='<div style="position:absolute;inset:0;background:#fff"></div><div style="position:absolute;left:80px;right:80px;top:230px"><div style="font:800 60px Inter;color:#c2571a">Shoe Store</div><div style="font:700 80px Inter;color:#111;margin-top:50px">Sign In</div>'+c('Email','walt@example.com' if fim else '',not fim)+c('Password','••••••••••••••' if fim else '')+'<div style="height:140px;border-radius:70px;background:#c2571a;margin-top:70px;font:700 54px/140px Inter;color:#fff;text-align:center">Sign In</div></div>'
    if sug: h+=TEC+f'<div data-l="oferta" style="position:absolute;left:30px;right:30px;bottom:900px;height:190px;border-radius:60px;background:#2c2c30;display:flex;align-items:center;gap:36px;padding:0 40px;box-sizing:border-box;box-shadow:0 20px 60px rgba(0,0,0,.35)">{ico("pw",120)}<div style="font:600 48px Inter;color:#fff">Use Password<div style="font:400 40px Inter;color:#c7c7cc;margin-top:4px">walt@example.com</div></div></div>'
    return tela(h,bg='#fff')
X['web1']=web(1);X['web2']=web(0,1)
face='<div style="position:absolute;left:385px;top:1000px;width:400px;height:400px;border-radius:90px;background:rgba(50,50,56,.97);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px;font:600 50px Inter;color:#fff">'+g('face','#fff',190,1.6)+'Face ID</div>'
X['webface']=tela(BORR(X['web1']['html'],10,.6)+face,bg='#fff')
cod=lambda n,s,l,c,k,f:f'<div data-l="{n}" style="display:flex;align-items:center;gap:36px;padding:42px 44px;border-bottom:2px solid #38383a">{quad(l,c)}<div style="flex:1"><div style="font:600 50px Inter;color:#fff">{n}</div><div style="font:400 40px Inter;color:#8e8e93">{s}</div></div><div style="font:600 76px Inter;color:#fff">{k}</div><svg width="66" height="66" viewBox="0 0 66 66"><circle cx="33" cy="33" r="28" fill="none" stroke="#38383a" stroke-width="8"/><circle cx="33" cy="33" r="28" fill="none" stroke="#ffd60a" stroke-width="8" stroke-dasharray="{176*f} 176" transform="rotate(-90 33 33)"/></svg></div>'
for i,(a,b,f) in enumerate((('482 913','207 554',.35),('482 913','207 554',.15),('915 026','638 471',.95))): X[f'codigos{i}']=pag('Codes',caixa('c',cod('Email','walt@example.com','E','#0a84ff',a,f)+cod('Shoe Store','walt@example.com','S','#c2571a',b,f)))
X['wifis']=pag('Wi-Fi',caixa('w',linha('Harper Home','Current network',g('wifi','#0a84ff',90))+linha('Lakeside Diner','Saved',g('wifi','#8e8e93',90))+linha('Public Library','Saved',g('wifi','#8e8e93',90))))
X['wifi1']=pag('Harper Home',caixa('w',par('Network','Harper Home')+f'<div data-l="senha" style="padding:50px 48px;font:400 46px Inter;color:#8e8e93">Password<div style="font:700 84px Inter;color:#fff;margin-top:20px">tugboat-supper-42</div></div>')+caixa('q',bot('Show Network QR Code')))
X['chaves']=pag('Passkeys',caixa('p',''.join(item(n,'Passkey · walt@example.com',l,c) for n,l,c in(('Example Bank','B','#1b7f4b'),('Pharmacy','P','#d64545'),('Shoe Store','S','#c2571a')))))
X['fones']=pag('Email &amp; Phone Numbers',cab('Trusted Phone Numbers')+caixa('f',f'<div data-l="velho" style="display:flex;gap:36px;align-items:center;padding:42px 44px;border-bottom:2px solid #38383a"><div style="width:70px;height:70px;border-radius:35px;background:#ff453a;font:600 70px/56px Inter;color:#fff;text-align:center">−</div><div style="font:500 52px Inter;color:#fff">(555) 010-2011<div style="font:400 40px Inter;color:#8e8e93">Old number</div></div></div><div data-l="novo" style="display:flex;gap:36px;align-items:center;padding:42px 44px;border-bottom:2px solid #38383a"><div style="width:70px"></div><div style="font:500 52px Inter;color:#fff">(555) 014-7788<div style="font:400 40px Inter;color:#8e8e93">This iPhone</div></div></div>'+bot('Add a Trusted Phone Number')))
def seis(n):
    pts=''.join(f'<span style="display:inline-block;width:50px;height:50px;border-radius:25px;border:5px solid #fff;box-sizing:border-box;margin:0 22px;background:{"#fff" if i<n else "transparent"}"></span>' for i in range(6))
    t='';L=['','ABC','DEF','GHI','JKL','MNO','PQRS','TUV','WXYZ']
    for i in range(9): t+=f'<div style="position:absolute;left:{24+(i%3)*378}px;top:{1620+(i//3)*170}px;width:366px;height:156px;border-radius:28px;background:#5a5a60;text-align:center;color:#fff;font:500 66px/84px Inter;padding-top:14px;box-sizing:border-box">{i+1}<div style="font:600 26px/30px Inter;letter-spacing:5px">{L[i]}</div></div>'
    t+='<div style="position:absolute;left:402px;top:2130px;width:366px;height:156px;border-radius:28px;background:#5a5a60;text-align:center;color:#fff;font:500 66px/156px Inter">0</div>'
    return tela('<div style="position:absolute;left:0;right:0;top:180px;text-align:center;font:600 54px Inter;color:#fff">Change Passcode</div><div data-l="pontos" style="position:absolute;left:150px;right:150px;top:640px;text-align:center;color:#fff"><div style="font:500 56px Inter;margin-bottom:80px">Enter your new passcode</div>'+pts+'</div>'+t,bg='#000')
for n in range(7): X[f'seis{n}']=seis(n)
pes=lambda n,c,s:f'<div data-l="{n}" style="display:flex;align-items:center;gap:36px;padding:34px 44px;border-bottom:2px solid #38383a"><div style="width:110px;height:110px;border-radius:55px;background:{c};font:600 54px/110px Inter;text-align:center;color:#fff">{n[0]}</div><div style="font:500 50px Inter;color:#fff">{n}<div style="font:400 40px Inter;color:#8e8e93">{s}</div></div></div>'
X['grupo']=pag('Family',cab('Members')+caixa('m',pes('Walt','#5b6478','Owner')+pes('Mary','#8a5a83','Member'))+cab('Shared Passwords')+caixa('s',item('Electric Company','Shared with Family','E','#e0a100')+item('Television','Shared with Family','T','#7b1fa2')))
dv=lambda n,s,gl,a=0:f'<div data-l="{n}" style="display:flex;align-items:center;gap:36px;padding:40px 44px;border-bottom:2px solid #38383a"><div style="width:110px;height:110px;border-radius:28px;background:{"#5a1f1c" if a else "#2c2c2e"};display:flex;align-items:center;justify-content:center">{g(gl,"#ff453a" if a else "#fff",64)}</div><div style="flex:1;font:500 50px Inter;color:#fff">{n}<div style="font:400 40px Inter;color:{"#ff453a" if a else "#8e8e93"}">{s}</div></div></div>'
G.update(cel2=('M8 3h8v18H8zM11 18h2',''),tab=('M5 3h14v18H5zM11 18h2',''),pc=('M3 5h18v11H3zM8 20h8M12 16v4',''));X['saida']=tela('<div style="position:absolute;left:70px;right:70px;top:260px;text-align:center;color:#fff"><div style="font:700 74px/1.15 Inter">Sign Out Other Devices?</div><div style="font:400 46px/1.4 Inter;color:#8e8e93;margin-top:30px">These devices are signed in to your Apple Account.</div></div><div style="position:absolute;left:50px;right:50px;top:660px">'+caixa('d',dv('Walt’s iPhone','This iPhone','cel2')+dv('Walt’s iPad','Kitchen','tab')+dv('Unknown PC','Last used yesterday','pc',1))+'</div><div data-l="Sign Out" style="position:absolute;left:70px;right:70px;top:1960px;border-radius:80px;background:#0a84ff;font:600 56px/150px Inter;color:#fff;text-align:center">Sign Out Other Devices</div><div style="position:absolute;left:70px;right:70px;top:2150px;font:500 52px Inter;color:#0a84ff;text-align:center">Don’t Sign Out</div>',bg='#000')
# página de troca da própria loja (o modelo do motor é de um e-mail) e AutoFill já ligado
if os.path.exists('eventos.json'):
    B=json.load(open('eventos.json'))['telas'];tr=json.dumps({k:v for k,v in B['pwaccount'].items() if k!='de'},ensure_ascii=False).replace('Example Mail','Shoe Store').replace('mail.example.com','shoes.example')
    tr=tr.replace('800 56px Inter;color:#0A84FF','800 56px Inter;color:#c2571a').replace('margin-top:60px;background:#0A84FF','margin-top:60px;background:#c2571a');X['troca']=json.loads(tr)
    af=json.loads(json.dumps({k:v for k,v in B['autofill'].items() if k!='de'}));af['groups'][0]['rows'][0]['tog']=1;X['autofill2']=af
json.dump(X,open('telas_extra.json','w'),ensure_ascii=False)
# roteiro: (linha, palavra[#n] ou 0 = começo, tela, destaque, palavra do destaque)
E=[(23,0,'home','Passwords','called'),(23,'open','unlock','Face ID','face'),
 (24,0,'home',0,0),(24,'pull','spot1',0,0),(24,'type','spot2',0,0),(24,'word','spot3','achado','passwords'),(24,'older','spot3','achado','older'),(24,'settings','settings',0,0),
 (25,0,'cofre','All','all'),(25,'codes',0,'Codes','codes'),(25,'security',0,'Security','security'),
 (26,0,'cofre','Security','security'),(26,'list','lista11','garden.example','reused'),(26,'easy',0,'lures.example','easy'),(26,'appeared',0,'shoes.example','appeared'),
 (28,0,'lista11','garden.example','reused'),(28,'crossword',0,'crossword.example','crossword'),(29,0,'lista11',0,0),
 (51,'visit','web1','oferta','offers'),(51,'face','webface',0,0),(51,'types','web2',0,0),
 (52,0,'autofill2',0,0),(52,'delete',0,'Delete After Use','delete'),
 (53,0,'cofre','Security','security'),(53,'pick','lista11','shoes.example','pick'),(53,'tap#2','det0','Change Password','change'),(53,'takes','troca',0,0),
 (54,0,'troca','Use Strong Password','use'),
 (55,0,'troca',0,0),(55,'tap','lista11','shoes.example','name'),(55,'touch','det0','Password','password'),(55,'shows','det1','Password','shows'),
 (56,0,'lista11',0,0),(56,'less','lista10',0,0),(56,'number','cofre4','Security','number'),
 (63,0,'cofre','Wi-Fi','wi'),(63,'open','wifis','Harper Home','tap'),(63,"there's#2",'wifi1','senha','password'),
 (64,0,'cofre',0,0),(64,'so','seis0','pontos','one#2'),(65,'pick','seis0','pontos','six'),(65,'hint','seis3',0,0),
 (69,0,'signin','Email & Phone Numbers','phone'),(69,'where','fones','velho','old'),(69,'add',0,'Add a Trusted Phone Number','add'),
 (73,0,'cofre','Codes','codes'),(73,'bit','codigos0','Email','bit'),(73,'text#2','codigos1',0,0),(73,'better','codigos2',0,0),
 (77,0,'cofre','Passkeys','it'),(77,'showing','chaves',0,0),
 (88,0,'passwords','New Shared Group','group'),(88,'put','grupo','Electric Company','electric'),(88,'television',0,'Television','television'),(88,'wife',0,'Mary','wife'),
 (116,'sign#2','saida',0,0),(116,"there's",0,'Unknown PC',"there's"),(116,'yes',0,'Sign Out','yes')]
if os.path.exists('tempos.json'):
    T=json.load(open('tempos.json'));lim=lambda w:re.sub(r"[^a-z0-9']",'',w.lower().replace('’',"'"));falta=[]
    def q(l,w):
        P=T[str(l)]
        if not w: return P['ini']
        w,_,n=w.partition('#');A=[t for a,t in P['pal'] if lim(a)==w or lim(a).startswith(w+"'") ]
        if len(A)<int(n or 1): falta.append((l,w,[a for a,_ in P['pal']]));return P['ini']
        return A[int(n or 1)-1]
    poe=[]
    for l,w,t,h,hw in E:
        a=q(l,w)
        if t: poe+=[[a-.02,'hl',None,None],[a,'show',t,None]]
        if h: poe.append([max(q(l,hw),a+.15),'hl',None,h])
    a=q(65,'six')
    for i in range(1,4): poe.append([a+.5*i,'show',f'seis{i}',None])
    todo={l for l,w,*_ in E if w==0};L=[[T[str(l)]['ini']-.05,T[str(l)]['fim']+.05] for l in todo]+[[q(51,'visit'),T['51']['fim']],[q(65,'pick'),T['65']['fim']],[q(116,'sign#2'),T['116']['fim']]]
    m=T['22']['ini']-274.28   # Settings › Apps › Passwords junto com a fala
    MP=[[a+m for a in x] for x in((274.5,275.9,271.6,272.9),(276.4,278.4,272.95,274.4),(278.7,279.45,274.6,275.3),(280.3,280.6,277.0,277.3))]
    json.dump(dict(mapa=MP,limpa=L,poe=sorted(poe,key=lambda x:x[0])),open('ajuste.json','w'),ensure_ascii=False);print('faltam palavras:',falta)
print(len(X),'telas')
