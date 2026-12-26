"""Monta os shots em tela cheia: python cinema.py ALTURA saida.mp4 [id0 id1]"""
import json,sys,subprocess,numpy as np,cv2,os,glob
H=int(sys.argv[1]);W=H*16//9;SAI=sys.argv[2];FPS=25;K=H/2160
L=json.load(open('shots.json'));T=json.load(open('tempos.json'))
a,b=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,len(L)-1)
SO=os.environ.get('QUADROS')            # "0.5": só um quadro a cada x s, em jpg (conferência)
CL='/mnt/project-files/canal-walt/walt-clipes-videos-4-a-8/'
cv2.setNumThreads(1)
ez=lambda x:1-(1-min(1,max(0,x)))**3
rng=np.random.default_rng(1)
GR=[cv2.resize(rng.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H)) for _ in range(5)]
GP=[np.clip(g*3.2,0,255).astype(np.uint8)[...,None].repeat(3,2) for g in GR];GN=[np.clip(-g*3.2,0,255).astype(np.uint8)[...,None].repeat(3,2) for g in GR]
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);rr=((xx/(W/4)-.5)**2*1.1+(yy/(H/4)-.5)**2*1.3)
VG=cv2.resize(np.clip(1.04-.62*rr,.55,1),(W,H));VG8=(VG*255).astype(np.uint8)[...,None].repeat(3,2)
def fin(f,n,vin=True):
    if vin: f=cv2.multiply(f,VG8,scale=1/255)
    return cv2.subtract(cv2.add(f,GP[n%5]),GN[n%5])
_c={}
def foto(nome):
    if nome not in _c:
        _c.clear() if len(_c)>3 else None
        im=cv2.imread(f'up/{nome}.png') if os.path.exists(f'up/{nome}.png') else cv2.imread(f'img/{nome}.png')
        if im is None: im=np.full((768,1344,3),90,np.uint8)
        M=int(H*1.10);im=cv2.resize(im,(M*im.shape[1]//im.shape[0],M),interpolation=cv2.INTER_LANCZOS4 if M>im.shape[0] else cv2.INTER_AREA)
        s=cv2.GaussianBlur(im,(0,0),1.6*K*1.4+.3);im=cv2.addWeighted(im,1.45,s,-.45,0)
        d=cv2.imread(f'prof/{nome}.png',0);d=np.full(im.shape[:2],128,np.uint8) if d is None else d
        _c[nome]=(im,d.astype(np.float32)/255)
    return _c[nome]
MV={'in':(0,0,1.0,0,0,1.085),'lento':(0,0,1.03,.004,0,1.085),'dir':(-.016,0,1.07,.016,-.003,1.09),'esq':(.018,0,1.07,-.018,0,1.09)}
_fc={}
def foco(nome,d):   # onde está o assunto (parte mais perto da câmera), para o corte fechado
    if nome not in _fc:
        q=cv2.resize(d,(96,54));m=q>np.quantile(q,.72);y,x=np.nonzero(m);_fc[nome]=(float(np.median(x))/96-.5,float(np.median(y))/54-.5-.06)
    return _fc[nome]
def camera(nome,mov,p,t,z0=1.0,par=.011):
    im,d=foto(nome);h,w=im.shape[:2];m=MV[mov];e=p*.75+.25*(p*p*(3-2*p))
    x=m[0]+(m[3]-m[0])*e;y=m[1]+(m[4]-m[1])*e;z=(m[2]+(m[5]-m[2])*e)*z0
    if z0>1.05: fx,fy=foco(nome,d);lm=.5-.5/z0;x+=float(np.clip(fx*.55,-lm,lm))/.6*.9;y+=float(np.clip(fy*.55,-lm,lm))*.9
    x+=.0016*np.sin(t*1.7+.4)+.0009*np.sin(t*3.9);y+=.0014*np.sin(t*2.1+1)+.0008*np.sin(t*4.3)   # mão na câmera
    qh,qw=H//12,W//12;v,u=np.mgrid[0:qh,0:qw].astype(np.float32);u=(u+.5)/qw-.5;v=(v+.5)/qh-.5
    dd=cv2.resize(d,(qw,qh),interpolation=cv2.INTER_AREA);dd=cv2.GaussianBlur(dd,(0,0),1.6)-.5
    zz=z*(1+(e-.5)*par*5*dd)                            # perto cresce mais que o fundo
    px=(m[3]-m[0])*(e-.5)*1.3*dd
    U=((u/zz+x*.6+px+.5)*w).astype(np.float32);V=((v/zz)*w*9/16+(y+.5)*h).astype(np.float32)
    return cv2.remap(im,cv2.resize(U,(W,H),interpolation=cv2.INTER_LINEAR),cv2.resize(V,(W,H),interpolation=cv2.INTER_LINEAR),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
_p={}
def png(f):
    if f not in _p:
        if len(_p)>6: _p.pop(next(iter(_p)))
        im=cv2.imread(f,cv2.IMREAD_UNCHANGED)
        if '/f' not in f[len('fr'):][:2]: im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA) if H!=2160 else im
        im[...,:3]=cv2.multiply(im[...,:3],im[...,3:].repeat(3,2),scale=1/255);_p[f]=im
    return _p[f]
def cola(f,im,op=1.0,dy=0,z=1.0):
    """camada RGBA pré-multiplicada, só na área usada"""
    x,y,w,h=cv2.boundingRect(cv2.findNonZero(im[::4,::4,3]) if im[::4,::4,3].any() else np.zeros((1,1,2),np.int32));x,y,w,h=x*4,y*4,w*4+4,h*4+4
    s=im[y:min(H,y+h),x:min(W,x+w)]
    if z!=1.0:
        h0,w0=s.shape[:2];s=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);x-=int((s.shape[1]-w0)/2);y-=int((s.shape[0]-h0)/2)
    y+=int(dy)
    x0,y0=max(0,-x),max(0,-y);s=s[y0:,x0:];x,y=max(0,x),max(0,y);s=s[:H-y,:W-x]
    if s.size==0: return f
    if op<1: s=cv2.convertScaleAbs(s,alpha=op)
    r=f[y:y+s.shape[0],x:x+s.shape[1]]
    f[y:y+s.shape[0],x:x+s.shape[1]]=cv2.add(cv2.multiply(r,cv2.bitwise_not(cv2.cvtColor(s[...,3],cv2.COLOR_GRAY2BGR)),scale=1/255),s[...,:3]);return f
# câmera do celular: centro x,y (fração da tela), escala (1 = altura 2660 px em 4K), giro em y e z (graus): início -> fim
CAM={'msg':((.31,.87,1.40,-8,-1.5),(.31,.90,1.5,-4,-.6)),'frente':((.29,.59,.95,-13,-2),(.29,.57,1.02,-6,-1)),'perto':((.33,.40,1.12,11,3),(.33,.43,1.18,5,1.5)),
'soco':((.32,.44,1.05,-9,-2),(.33,.45,1.30,-4,-1)),'texto':((.5,.86,1.42,9,1.5),(.5,.90,1.54,3,.5)),'meio':((.5,.56,.92,-12,-1.5),(.5,.55,1.02,-5,-.5)),'texto2':((.31,.80,1.18,-10,-2),(.32,.84,1.27,-5,-1)),
'notif':((.33,.55,1.12,10,2),(.33,.52,1.2,5,1)),'topo':((.5,.98,1.35,-10,-2),(.5,1.0,1.46,-4,-1))}
def fone(f,q,cam,p,t,yy0=None):
    c0,c1=CAM[cam] if cam!='segue' else ((.32,yy0,1.22,-7,-.8),(.32,yy0,1.27,-3,-.3));e=ez(p*1.15)*.7+p*.3;x,y,s,ry,rz=[u+(v-u)*e for u,v in zip(c0,c1)]
    x+=.0012*np.sin(t*1.5);y+=.002*np.sin(t*1.9+1);ry+=.5*np.sin(t*1.1)
    h,w=2660,1300;ay,az=np.radians(ry),np.radians(rz);f0=7000.
    pts=np.array([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],np.float64)
    X=pts[:,0]*np.cos(ay);Z=pts[:,0]*np.sin(ay);Y=pts[:,1];k=f0/(f0+Z);X,Y=X*k,Y*k
    X,Y=X*np.cos(az)-Y*np.sin(az),X*np.sin(az)+Y*np.cos(az)
    D=np.stack([X*s*K+x*W,Y*s*K+y*H],1).astype(np.float32);S=np.float32([[0,0],[w,0],[w,h],[0,h]])
    im=q
    sc=s*K
    if sc<.6: im=cv2.resize(q,None,fx=sc*1.15,fy=sc*1.15,interpolation=cv2.INTER_AREA);S=S*(sc*1.15)
    M=cv2.getPerspectiveTransform(S,D)
    # sombra em 1/8
    R=8;m8=np.diag([1/R,1/R,1.])@np.array([[1,0,46*K],[0,1,70*K],[0,0,1.]])@M
    sh=cv2.warpPerspective(im[...,3],m8,(W//R,H//R),flags=cv2.INTER_AREA);sh=cv2.GaussianBlur(sh,(0,0),64*K/R+.5)
    sh=cv2.resize(sh,(W,H));f=cv2.multiply(f,255-cv2.convertScaleAbs(sh,alpha=.72)[...,None].repeat(3,2),scale=1/255)
    x0,y0=np.maximum(np.floor(D.min(0)).astype(int)-2,0);x1,y1=np.ceil(D.max(0)).astype(int)+2;x1,y1=min(W,x1),min(H,y1)
    o=cv2.warpPerspective(im,np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    r=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=cv2.add(cv2.multiply(r,cv2.cvtColor(255-o[...,3],cv2.COLOR_GRAY2BGR),scale=1/255),o[...,:3]);return f
def segue(s,i):
    if not s.get('palco'): return None
    if '_y' not in s:
        ys=json.load(open(f"fr/y{s['id']}.json"));u=next((y for y in ys if y is not None),1000.);o=[];v=u
        for y in ys: u=u if y is None else y;v+=(u-v)*.09;o.append(v)
        s['_y']=o
    y=s['_y'][min(i,len(s['_y'])-1)];e=1.25;c=.5-(y-1330)*e/2160;return float(np.clip(c,1-1330*e/2160-.06,1330*e/2160+.06))
_q=[]
def QR():
    if not _q: _q.append(cv2.imread('/mnt/project-files/canal-walt/qr-card-4k.png'))
    return _q[0].copy()
_b={}
def fundo(nome,p,t,esc=.72,sig=8):
    k=(nome,sig)
    if k not in _b:
        im,_=foto(nome);s=cv2.resize(im,(W//4,int(W//4*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA);s=cv2.GaussianBlur(s,(0,0),sig*K+.1);_b[k]=cv2.convertScaleAbs(s,alpha=esc)
    im=_b[k];h,w=im.shape[:2];z=(4.35+.22*p);M=np.float32([[z,0,W/2-w/2*z-22*K*4*(p-.5)],[0,z,H/2-h/2*z]])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
SH=np.linspace(0,1,H,dtype=np.float32)
def sombra_texto(f,pos,op):
    """escurece de leve o canto do texto, sem caixa"""
    if pos=='dir': return f
    k=('st');
    if k not in _b:
        g=np.clip((yy/(H/4)-.42)/.58,0,1)*np.clip(1.25-xx/(W/4)*.8,0,1)*.62;_b[k]=cv2.resize(g,(W,H))
    return cv2.multiply(f,(255*(1-_b[k]*op)).astype(np.uint8)[...,None].repeat(3,2),scale=1/255)
from PIL import Image,ImageDraw,ImageFont
_fx={}
def letreiro(txt,tam,cor=(255,255,255)):
    """texto de câmera de segurança (letra fixa, contorno escuro) já pré-multiplicado"""
    k=(txt,tam,cor)
    if k not in _fx:
        if len(_fx)>40: _fx.clear()
        ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',tam);x0,y0,x1,y1=ft.getbbox(txt);m=tam//4
        im=Image.new('RGBA',(x1+2*m,y1+2*m),(0,0,0,0));ImageDraw.Draw(im).text((m,m),txt,font=ft,fill=cor[::-1]+(255,),stroke_width=max(1,tam//14),stroke_fill=(10,12,12,255))
        a=np.array(im)[...,[2,1,0,3]];a[...,:3]=cv2.multiply(a[...,:3],a[...,3:].repeat(3,2),scale=1/255);_fx[k]=a
    return _fx[k]
def bota(f,a,x,y):
    x,y=int(x),int(y);r=f[y:y+a.shape[0],x:x+a.shape[1]];a=a[:r.shape[0],:r.shape[1]]
    r[:]=cv2.add(cv2.multiply(r,255-a[...,3:].repeat(3,2),scale=1/255),a[...,:3])
def fita(f,s,t):
    """imagem da câmera de segurança: s['fita'] = hora em segundos, s['f0'] = começo da cena, s['modo'] = play, rew ou pausa"""
    modo=s.get('modo','play');q=s['ini']+t-s['f0'];n=int((s['ini']+t)*FPS)
    luz=None
    if s.get('src','').startswith('t_dorothy'):   # a luzinha azul do bolso continua azul na fita
        bb,_,rr=cv2.split(f);m=cv2.bitwise_and(cv2.inRange(bb,195,255),cv2.inRange(cv2.subtract(bb,rr),75,255))
        if cv2.countNonZero(m): luz=(f.copy(),m)
    g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);f=cv2.addWeighted(f,.42,g,.62,0)
    if luz is not None:
        cor,m=luz;x,y,w,h=cv2.boundingRect(m);e=max(3,H//150);y0,y1,x0,x1=max(0,y-4*e),min(H,y+h+4*e),max(0,x-4*e),min(W,x+w+4*e)
        qz=cv2.GaussianBlur(cv2.dilate(m[y0:y1,x0:x1],np.ones((e,e),np.uint8)),(0,0),e*.6)[...,None]/255.
        f[y0:y1,x0:x1]=(f[y0:y1,x0:x1]*(1-qz)+cor[y0:y1,x0:x1]*qz).astype(np.uint8)
    f=cv2.multiply(f,np.array([1.02,1.05,.93,0.]));k='linhas'
    if k not in _b:
        l=np.full((H,1,3),255,np.uint8);p=max(2,round(H/270));l[(np.arange(H)//(p/2)).astype(int)%2==1]=214;_b[k]=np.ascontiguousarray(np.broadcast_to(l,(H,W,3)))
    f=cv2.multiply(f,_b[k],scale=1/255)
    y=int((n*.0075%1.25-.12)*H);a,b=max(0,y),min(H,y+H//9)          # faixa clara que desce
    if b>a: f[a:b]=cv2.add(f[a:b],np.full_like(f[a:b],13))
    r=np.random.default_rng(n//2)
    if modo=='rew':
        for _ in range(9):
            y=int(r.integers(0,H-H//14));h=int(r.integers(H//90,H//14));f[y:y+h]=np.roll(f[y:y+h],int(r.integers(-W//11,W//11)),1)
        for _ in range(4):
            y=int(r.integers(0,H-H//60));h=max(2,H//200);f[y:y+h]=cv2.addWeighted(f[y:y+h],.35,np.full_like(f[y:y+h],235),.65,0)
    elif modo=='play' and q<.24:
        y=int(r.integers(H//5,H*4//5));f[y:y+H//12]=np.roll(f[y:y+H//12],W//40,1)
    c=s['fita']+(q if modo=='play' else 0 if modo=='pausa' else -q*37);c=int(max(0,c));h,m,e=c//3600%24,c//60%60,c%60
    z=int(126*K);bota(f,letreiro(f"SAT  {(h-1)%12+1:2d}:{m:02d}:{e:02d} {'AM' if h<12 else 'PM'}",z),W-1650*K,90*K)
    if modo=='play':
        if n//13%2==0: cv2.circle(f,(int(190*K),int(184*K)),int(44*K),(40,40,235),-1,cv2.LINE_AA)
        bota(f,letreiro('CAM 1',z),270*K,90*K)
    elif modo=='rew': bota(f,letreiro('<< REW',int(150*K),(70,215,255)),150*K,84*K)
    else:
        for x in (160,222): cv2.rectangle(f,(int(x*K),int(132*K)),(int((x+34)*K),int(246*K)),(255,255,255),-1)
        bota(f,letreiro('PAUSE',z),290*K,90*K)
    return f
def quadro(s,i,cap=None):
    N=max(1,round((s['fim']-s['ini'])*FPS));p=i/max(1,N-1);t=i/FPS
    if s['tipo']=='img': f=camera(s['src'],s['mov'],p,t+s['id'],s.get('z0',1.0))
    elif s['tipo']=='fone':
        m=s.get('_m') or s.setdefault('_m',json.load(open(f"fr/f{s['id']}.json")));f=fundo(s['bg'],p,t);f=fone(f,png(f"fr/f{s['id']}_{m[min(i,len(m)-1)]}.png"),s['cam'],p,t+s['id'],segue(s,i))
    elif s['tipo']=='graf':
        n=max([k for k,(a,_) in enumerate(s['est']) if t>=a-.001],default=-1);f=fundo(s['bg'],p,t,s.get('esc',.5),s.get('sig',6))
        if n>=0:
            a=s['est'][n][0];fi=s['est'][n][1].get('k')=='ficha'
            if n==0: f=cola(f,png(f"fr/g{s['id']}_0.png"),ez((t-a)/.22),(1-ez((t-a)/(.42 if fi else .35)))*(420 if fi else 60)*K,1+.03*p)
            else: f=cola(f,png(f"fr/g{s['id']}_{n}.png"),1,0,1+.03*p+.012*max(0,1-(t-a)/.2))
    elif s['tipo']=='qr': f=cv2.resize(QR(),(W,H),interpolation=cv2.INTER_AREA)
    elif s['tipo']=='placar' and t<s.get('foto_ate',0): f=camera(s['bg'],'esq',t/s['foto_ate'],t,1.12)
    elif s['tipo']=='placar':
        t-=s.get('foto_ate',0)
        f=fundo(s['bg'],p,t,.55,5);n=sum(t>=x for x in s['passo']);u=max([x for x in s['passo'] if t>=x],default=-9)
        f=cola(f,png(f"fr/p{s['id']}_{n}.png"),ez(t/.3),(1-ez(t/.35))*60*K,1+.02*max(0,1-(t-u)/.2)+.02*p)
    else:
        f=cap(i);z=s['z']*(1+.035*p)
        if z>1: h,w=f.shape[:2];ch,cw=h/z,w/z;x0=(w-cw)/2+w*.0;y0=(h-ch)*.22;f=cv2.warpAffine(f,np.float32([[z,0,-x0*z],[0,z,-y0*z]]),(W,H),flags=cv2.INTER_LINEAR)
    vin=s['tipo'] not in ('walt','qr')
    f=fin(f,i,vin)
    if 'fita' in s: f=fita(f,s,t)
    for k,x in enumerate(s.get('txt',[])):
        q=(t-x['at'])/.28 if not (x.get('ate') and t>x['ate']) else -1
        if q>0: f=sombra_texto(f,x['pos'],ez(q));f=cola(f,png(f"fr/t{s['id']}_{k}.png"),ez(q),(1-ez(q))*46*K,1+.012*p)
    if s.get('flash') and s['fim']-s['ini']>3.4 and 0<=t-3.35<.22: f=cv2.addWeighted(f,1-(1-(t-3.35)/.22)*.75,np.full_like(f,255),(1-(t-3.35)/.22)*.75,0)
    return f
def walt(s):
    d=T[s['nome']];src=d['src'][0]+(s['ini']-d['ini'])
    N=round((s['fim']-s['ini'])*FPS);r=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,src):.3f}','-i',CL+d['chave']+'-4k.mp4','-frames:v',str(N+2),'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE) if False else None
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{max(0,src):.3f}','-i',CL+d['chave']+'-4k.mp4','-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    st={'f':None}
    def cap(i):
        x=p.stdout.read(W*H*3)
        if len(x)==W*H*3: st['f']=np.frombuffer(x,np.uint8).reshape(H,W,3)
        return st['f'].copy()
    return cap,p
if SO:
    os.makedirs(SAI,exist_ok=True);passo=float(SO)
    for s in L[a:b+1]:
        t=np.ceil(s['ini']/passo)*passo;N=round((s['fim']-s['ini'])*FPS);tt=[]
        while t<s['fim']-.02: tt.append(t);t+=passo
        if not tt and os.environ.get('TODOS'): tt=[(s['ini']+s['fim'])/2+.2]
        cap,pr=walt(s) if s['tipo']=='walt' else (None,None);cur=-1
        for t in tt:
            i=min(N-1,round((t-s['ini'])*FPS))
            if cap: 
                while cur<i: fr=cap(0);cur+=1
                f=quadro(s,i,lambda _:fr)
            else: f=quadro(s,i)
            cv2.imwrite(f'{SAI}/{t:06.2f}.jpg',f,[1,88])
        if pr: pr.kill()
else:
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset',os.environ.get('PRE','veryfast'),'-crf',os.environ.get('CRF','19'),*(['-maxrate',os.environ['MAXR'],'-bufsize','24M'] if 'MAXR' in os.environ else []),'-pix_fmt','yuv420p','-threads','3',SAI],stdin=subprocess.PIPE)
    for s in L[a:b+1]:
        cap,pr=walt(s) if s['tipo']=='walt' else (None,None)
        for i in range(round((s['fim']-s['ini'])*FPS)): e.stdin.write(quadro(s,i,cap).tobytes())
        if pr: pr.kill()
        print(s['id'],flush=True)
    e.stdin.close();e.wait()
