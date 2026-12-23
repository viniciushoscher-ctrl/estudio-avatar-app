"""cinema_l.py ALTURA saida [id0 id1] (na pasta amNN). QUADROS=x TODOS=1: um jpg a cada x s, para conferir.
Base: edicao-cinema/cinema.py (padrão aprovado em 22/12). Novo: iPhone com telas reais do motor, câmera que segue o destaque, gestos, passos, placar de N, botões do aparelho."""
import sys;sys.path.insert(0,"/tmp/imgpkgs2")
import json,subprocess,numpy as np,cv2,os,glob
sys.path.insert(0,'.');from clipes import C as WC
H=int(sys.argv[1]);W=H*16//9;SAI=sys.argv[2];FPS=25;K=H/2160
L=json.load(open('shots.json'));T=json.load(open('tempos.json'));VI=json.load(open('visual.json'))
a,b=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,len(L)-1);SO=os.environ.get('QUADROS')
CL='/mnt/project-files/canal-walt/walt-clipes-videos-4-a-8/';QR='/mnt/project-files/canal-walt/qr-card-4k.png'
cv2.setNumThreads(1);ez=lambda x:1-(1-min(1,max(0,x)))**3
M={};[M.update(json.load(open(f))) for f in sorted(glob.glob('fone/m*.json'))]
rng=np.random.default_rng(1);GR=[cv2.resize(rng.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H)) for _ in range(5)]
GP=[np.clip(g*2.6,0,255).astype(np.uint8)[...,None].repeat(3,2) for g in GR];GN=[np.clip(-g*2.6,0,255).astype(np.uint8)[...,None].repeat(3,2) for g in GR];del GR
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);rr=((xx/(W/4)-.5)**2*1.1+(yy/(H/4)-.5)**2*1.3)
VG8=(cv2.resize(np.clip(1.04-.55*rr,.6,1),(W,H))*255).astype(np.uint8)[...,None].repeat(3,2)
# o fundo desfocado é calculado em meia resolução e só cresce no fim (sem diferença visível, metade do tempo)
cheio=lambda f: f if f.shape[0]==H else cv2.resize(f,(W,H),interpolation=cv2.INTER_LINEAR)
BGR=lambda g: cv2.cvtColor(g,cv2.COLOR_GRAY2BGR)
def fin(f,n,vin=True):
    f=cheio(f)
    if vin: cv2.multiply(f,VG8,f,scale=1/255)
    cv2.add(f,GP[n%5],f);cv2.subtract(f,GN[n%5],f);return f
_c={}
def foto(nome):
    if nome not in _c:
        if len(_c)>3: _c.pop(next(iter(_c)))
        im=cv2.imread(f'img/{nome}.png')
        if im is None: print('FALTA',nome);im=np.full((768,1344,3),90,np.uint8)
        q=int(H*1.10);im=cv2.resize(im,(q*im.shape[1]//im.shape[0],q),interpolation=cv2.INTER_LANCZOS4 if q>im.shape[0] else cv2.INTER_AREA)
        s=cv2.GaussianBlur(im,(0,0),1.6*K*1.4+.3);im=cv2.addWeighted(im,1.45,s,-.45,0);d=cv2.imread(f'prof/{nome}.png',0)
        d=np.full(im.shape[:2],128,np.uint8) if d is None else d;_c[nome]=(im,d.astype(np.float32)/255)
    return _c[nome]
MV={'in':(0,0,1.0,0,0,1.085),'lento':(0,0,1.03,.004,0,1.085),'dir':(-.016,0,1.07,.016,-.003,1.09),'esq':(.018,0,1.07,-.018,0,1.09)}
def camera(nome,mov,p,t,z0=1.0,par=.011):
    im,d=foto(nome);h,w=im.shape[:2];m=MV[mov];e=p*.75+.25*(p*p*(3-2*p));x=m[0]+(m[3]-m[0])*e;y=m[1]+(m[4]-m[1])*e;z=(m[2]+(m[5]-m[2])*e)*z0
    x+=.0016*np.sin(t*1.7+.4)+.0009*np.sin(t*3.9);y+=.0014*np.sin(t*2.1+1)+.0008*np.sin(t*4.3)
    qh,qw=H//12,W//12;v,u=np.mgrid[0:qh,0:qw].astype(np.float32);u=(u+.5)/qw-.5;v=(v+.5)/qh-.5
    dd=cv2.resize(d,(qw,qh),interpolation=cv2.INTER_AREA);dd=cv2.GaussianBlur(dd,(0,0),1.6)-.5;zz=z*(1+(e-.5)*par*5*dd);px=(m[3]-m[0])*(e-.5)*1.3*dd
    U=((u/zz+x*.6+px+.5)*w).astype(np.float32);V=((v/zz)*w*9/16+(y+.5)*h).astype(np.float32)
    return cv2.remap(im,cv2.resize(U,(W,H)),cv2.resize(V,(W,H)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
_p={}
def png(f,full=True):
    if f not in _p:
        if len(_p)>5: _p.pop(next(iter(_p)))
        im=cv2.imread(f,cv2.IMREAD_UNCHANGED)
        if full and H!=2160: im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)
        im[...,:3]=cv2.multiply(im[...,:3],im[...,3:].repeat(3,2),scale=1/255);_p[f]=im
    return _p[f]
_bx={}
def cola(f,im,op=1.0,dy=0,z=1.0):
    k=id(im)
    q=im[::4,::4,3];nz=cv2.findNonZero(q)
    if nz is None: return f
    x,y,w,h=cv2.boundingRect(nz);x,y,w,h=x*4,y*4,w*4+4,h*4+4;s=im[y:min(H,y+h),x:min(W,x+w)]
    if z!=1.0:
        h0,w0=s.shape[:2];s=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);x-=int((s.shape[1]-w0)/2);y-=int((s.shape[0]-h0)/2)
    y+=int(dy);x0,y0=max(0,-x),max(0,-y);s=s[y0:,x0:];x,y=max(0,x),max(0,y);s=s[:H-y,:W-x]
    if s.size==0: return f
    if op<1: s=cv2.convertScaleAbs(s,alpha=op)
    r=f[y:y+s.shape[0],x:x+s.shape[1]];f[y:y+s.shape[0],x:x+s.shape[1]]=cv2.add(cv2.multiply(r,cv2.bitwise_not(cv2.cvtColor(s[...,3],cv2.COLOR_GRAY2BGR)),scale=1/255),s[...,:3]);return f
PH,PW=2584,1222
AL=np.zeros((PH,PW),np.uint8);cv2.rectangle(AL,(190,1),(PW-191,PH-2),255,-1);cv2.rectangle(AL,(1,190),(PW-2,PH-191),255,-1)
for cx in (190,PW-191):
    for cy in (190,PH-191): cv2.circle(AL,(cx,cy),189,255,-1,cv2.LINE_AA)
_t={}
def tela(h):
    if h not in _t:
        if len(_t)>8: _t.pop(next(iter(_t)))
        im=cv2.imread(f'fone/f{h}.jpg');_t[h]=cv2.merge([*cv2.split(cv2.multiply(im,cv2.cvtColor(AL,cv2.COLOR_GRAY2BGR),scale=1/255)),AL])
    return _t[h]
# nome: escala início/fim, posição do alvo na tela, giro y início/fim, giro z
CAM={'zoom':(1.62,1.80,(.5,.50),5,1.5,.8),'lado':(1.26,1.38,(.60,.50),12,6,1.5),'esq':(1.26,1.38,(.40,.50),-12,-6,-1.5),'meio':(1.0,1.09,(.5,.52),-9,-4,-.8),'abre':(1.0,1.07,(.29,.52),-11,-5,-1.2),'topo':(2.1,2.3,(.45,.40),5,2,.6),'pe':(1.3,1.4,(.29,.52),-9,-4,-1)}
def alvo(s):
    """y do destaque ao longo do corte, amaciado"""
    if '_y' in s: return s['_y']
    n0=round(s['ini']*FPS);N=round((s['fim']-s['ini'])*FPS);d={'meio':1130,'abre':1180,'topo':150,'pe':2150}.get(s['cam'],1000);ys=[];u=None
    for i in range(N):
        m=M.get(str(n0+i));h=m and m[1]
        if h and s['cam'] not in ('topo','pe') and h[3]<1500: u=h[1]+h[3]/2-20
        ys.append(u if u is not None else None)
    pr=next((y for y in ys[:12] if y is not None),None);s['_hl']=u is not None;y=pr if pr is not None else d;o=[]
    for q in ys:
        g=q if q is not None else (pr if pr is not None else d);y+=(g-y)*.11;o.append(y)
    s['_y']=o;return o
def perspectiva(f,q,s,tx,ty,px,py,ry,rz):
    h,w=q.shape[:2];ay,az=np.radians(ry),np.radians(rz);f0=7000.;P=np.array([[0,0],[w,0],[w,h],[0,h]],np.float64)-[tx,ty]
    X=P[:,0]*np.cos(ay);Z=P[:,0]*np.sin(ay);k=f0/(f0+Z*s);X,Y=X*k,P[:,1]*k;X,Y=X*np.cos(az)-Y*np.sin(az),X*np.sin(az)+Y*np.cos(az)
    D=np.stack([X*s*K+px*W,Y*s*K+py*H],1).astype(np.float32);S=np.float32([[0,0],[w,0],[w,h],[0,h]]);sc=s*K;im=q
    if sc<.6: im=cv2.resize(q,None,fx=sc*1.15,fy=sc*1.15,interpolation=cv2.INTER_AREA);S=S*(sc*1.15)
    m=cv2.getPerspectiveTransform(S,D);R=8;m8=np.diag([1/R,1/R,1.])@np.array([[1,0,46*K],[0,1,70*K],[0,0,1.]])@m
    sh=cv2.warpPerspective(im[...,3],m8,(W//R,H//R),flags=cv2.INTER_AREA);sh=cv2.GaussianBlur(sh,(0,0),64*K/R+.5);sh=cv2.resize(sh,(f.shape[1],f.shape[0]));f=cheio(cv2.multiply(f,BGR(255-cv2.convertScaleAbs(sh,alpha=.66)),scale=1/255))
    x0,y0=np.maximum(np.floor(D.min(0)).astype(int)-2,0);x1,y1=np.ceil(D.max(0)).astype(int)+2;x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0: return f
    o=cv2.warpPerspective(im,np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@m,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);r=f[y0:y1,x0:x1]
    f[y0:y1,x0:x1]=cv2.add(cv2.multiply(r,cv2.cvtColor(255-o[...,3],cv2.COLOR_GRAY2BGR),scale=1/255),o[...,:3]);return f
GE={'up':((611,2470),(611,1450)),'left':((960,1350),(260,1350)),'right':((260,1350),(960,1350)),'down':((611,900),(611,1750)),'cc':((1090,70),(1060,980))}
def dedo(im,g,t):
    (x0,y0),(x1,y1)=GE[g];q=(t-.35)%1.7;
    if t<.35 or q>1.15: return im
    im=im.copy();e=min(1,q/.75);e=e*e*(3-2*e);op=min(1,q/.12)*(1-max(0,(q-.85)/.3));x,y=x0+(x1-x0)*e,y0+(y1-y0)*e
    la=im[...,:3].copy();cv2.line(la,(int(x0+(x-x0)*max(0,e-.45)),int(y0+(y-y0)*max(0,e-.45))),(int(x),int(y)),(230,230,230),92,cv2.LINE_AA);im[...,:3]=cv2.addWeighted(la,.32*op,im[...,:3],1-.32*op,0)
    la=im[...,:3].copy();cv2.circle(la,(int(x),int(y)),82,(255,255,255),-1,cv2.LINE_AA);im[...,:3]=cv2.addWeighted(la,.72*op,im[...,:3],1-.72*op,0)
    im[...,:3]=cv2.multiply(im[...,:3],im[...,3:].repeat(3,2),scale=1/255);return im
def fone(f,s,i,p,t):
    y=alvo(s);s0,s1,(px,py),r0,r1,rz=CAM[s['cam']];e=ez(p*1.15)*.7+p*.3;sc=s0+(s1-s0)*e;hl=s['_hl']
    if hl and s['cam']=='abre': sc*=1.13
    if hl and s['cam']=='zoom': sc*=1.06
    ty=y[min(i,len(y)-1)];hh=1080/sc
    if s['cam'] in('abre','meio') and not hl: ty=(PH/2 if s.get('g') else 1100)-(0 if s['cam']=='abre' else 40)
    elif 2*hh<PH: ty=min(max(ty,hh-110),PH-hh+110)
    m=M.get(str(round(s['ini']*FPS)+i)) or next(v for k,v in M.items() if int(k)>=round(s['ini']*FPS));im=tela(m[0])
    if s.get('g'): im=dedo(im,s['g'],t)
    return perspectiva(f,im,sc,PW*(.62 if s['cam']=='topo' else .5),ty,px+.0012*np.sin((t+s['id'])*1.5),py+.002*np.sin((t+s['id'])*1.9+1),r0+(r1-r0)*e+.5*np.sin((t+s['id'])*1.1),rz)
_b={}
def fundo(nome,p,esc=.78,sig=8):
    k=(nome,sig,esc)
    if k not in _b:
        if len(_b)>6: _b.pop(next(iter(_b)))
        im,_=foto(nome);s=cv2.resize(im,(W//4,int(W//4*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA);_b[k]=cv2.convertScaleAbs(cv2.GaussianBlur(s,(0,0),sig*K+.1),alpha=esc)
    im=_b[k];h,w=im.shape[:2];z=(4.35+.22*p);return cv2.warpAffine(im,np.float32([[z/2,0,(W/2-w/2*z-22*K*4*(p-.5))/2],[0,z/2,(H/2-h/2*z)/2]]),(W//2,H//2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
_s={}
def sombra(f,pos,op):
    if pos not in _s:
        g={'be':np.clip((yy/(H/4)-.38)/.62,0,1)*np.clip(1.3-xx/(W/4)*.8,0,1)*.68,'pe':np.clip((yy/(H/4)-.3)/.7,0,1)*.75}[pos];_s[pos]=cv2.resize(g,(W,H))
    return cv2.multiply(f,BGR(cv2.convertScaleAbs(_s[pos],alpha=-255*op,beta=255)),f,scale=1/255)
HW={'direita':(1.42,1.52,1150,1000,(.38,.5)),'apaga':(1.42,1.52,1150,1000,(.38,.5)),'cima':(1.5,1.6,250,980,(.66,.5)),'baixo':(1.5,1.6,250,1080,(.66,.5)),'esquerda':(1.4,1.5,250,900,(.66,.5)),'acao':(1.5,1.6,250,800,(.66,.5)),'lados':(.80,.86,700,1332,(.5,.5)),'sos':(.84,.9,700,1332,(.29,.5)),'frozen':(.84,.9,700,1332,(.29,.5)),'redondo':(.84,.9,700,1332,(.29,.5))}
def quadro(s,i,cap=None):
    N=max(1,round((s['fim']-s['ini'])*FPS));p=i/max(1,N-1);t=i/FPS;k=s['tipo'];bg=s.get('bg')
    if k=='img': f=camera(s['src'],s['mov'],p,t+s['id'],s.get('z0',1.0))
    elif k=='fone': f=fone(fundo(bg,p),s,i,p,t)
    elif k=='hw':
        s0,s1,tx,ty,pos=HW[s['est']];e=ez(p*1.1);ap=(.55<=t<.85) if s['est']!='apaga' else t>=.6
        f=perspectiva(fundo(bg,p),png(f"fr/h_{s['est']}_{int(ap)}.png",False),s0+(s1-s0)*e,tx,ty,*pos,(9 if pos[0]>.55 else -9)*(1-.5*e),0)
    elif k=='capa':
        im=cv2.imread('capa.png',cv2.IMREAD_UNCHANGED) if '_c' not in s else None
        if im is not None: im=im if im.shape[2]==4 else cv2.cvtColor(im,cv2.COLOR_BGR2BGRA);s['_c']=cv2.resize(im,(1240,1240*im.shape[0]//im.shape[1]),interpolation=cv2.INTER_AREA)
        c=s['_c'];f=perspectiva(fundo(bg,p),c,1.08+.07*ez(p),c.shape[1]/2,c.shape[0]/2,.29,.5,-14+6*p,-2)
    elif k=='placar':
        f=cheio(fundo(bg,p,.5,5));tm=min(.9,(s['fim']-s['ini'])*.4) if s['k'] else 0;q=int(t>=tm);f=cola(f,png(f"fr/p{s['id']}_{q}.png"),ez(t/.3),(1-ez(t/.35))*60*K,1+.02*max(0,1-abs(t-tm)/.2)*bool(s['k'])+.02*p)
    elif k=='lista': f=cola(cheio(fundo(bg,p,.45,6)),png('fr/li.png'),ez(t/.35),(1-ez(t/.4))*50*K,1.0)
    elif k=='qr': 
        if '_q' not in s: s['_q']=cv2.resize(cv2.imread(QR),(W,H),interpolation=cv2.INTER_AREA)
        return s['_q'].copy()
    else:
        f=cap(i);z=s['z']*(1+.035*p);h,w=f.shape[:2];ch,cw=h/z,w/z;f=cv2.warpAffine(f,np.float32([[z,0,-(w-cw)/2*z],[0,z,-(h-ch)*.22*z]]),(W,H),flags=cv2.INTER_LINEAR)
    f=fin(f,i,k!='walt')
    if s.get('licao'): q=ez((t-.12)/.3);f=sombra(f,'be',q);f=cola(f,png(f"fr/l{s['id']}.png"),q,(1-q)*60*K,1+.015*p)
    if s.get('item'): q=ez((t-.05)/.25);f=sombra(f,'pe',q);f=cola(f,png(f"fr/i{s['id']}.png"),q,(1-q)*50*K,1+.012*p)
    if s.get('passos'):
        A=s['passos']['at'];n=sum(t>=x for x in A)-1
        if n>=0: f=cola(f,png(f"fr/s{s['id']}_{n}.png"),1 if n else ez((t-A[0])/.25),0,1+.012*max(0,1-(t-A[n])/.25))
    for q0,x in enumerate(s.get('txt',[])):
        q=(t-x['at'])/.28
        if q>0:
            if q0+1<len(s['txt']) and t>s['txt'][q0+1]['at']: continue
            if k in('img','walt'): f=sombra(f,'be',ez(q))
            f=cola(f,png(f"fr/t{s['id']}_{q0}.png"),ez(q),(1-ez(q))*46*K,1+.012*p)
    return f
def walt(s):
    d=T[s['nome']];src=d['src'][0]+(s['ini']-d['ini']);p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{max(0,src):.3f}','-i',CL+WC[d['chave']]+'-4k.mp4','-vf',f'fps={FPS},scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);st={'f':None}
    def cap(i):
        x=p.stdout.read(W*H*3)
        if len(x)==W*H*3: st['f']=np.frombuffer(x,np.uint8).reshape(H,W,3)
        return st['f'].copy()
    return cap,p
if SO:
    os.makedirs(SAI,exist_ok=True);passo=float(SO)
    for s in L[a:b+1]:
        N=round((s['fim']-s['ini'])*FPS);t=np.ceil(s['ini']/passo)*passo;tt=[]
        while t<s['fim']-.02: tt.append(t);t+=passo
        if os.environ.get('TODOS'): tt=[s['ini']+(s['fim']-s['ini'])*.78]
        cap,pr=walt(s) if s['tipo']=='walt' else (None,None);cur=-1
        for t in tt:
            i=min(N-1,round((t-s['ini'])*FPS))
            if cap:
                while cur<i: fr=cap(0);cur+=1
                f=quadro(s,i,lambda _:fr)
            else: f=quadro(s,i)
            cv2.imwrite(f"{SAI}/{s['id']:04d}_{s['n']:03d}_{t:07.2f}.jpg",f,[1,86])
        if pr: pr.kill()
else:
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset',os.environ.get('PRE','veryfast'),'-crf',os.environ.get('CRF','21'),'-maxrate',os.environ.get('MAXR','10M'),'-bufsize','20M','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-pix_fmt','yuv420p','-g','50','-threads','2',SAI,'-vf','scale=1280:720:flags=area:out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','22','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-pix_fmt','yuv420p','-g','50','-threads','1',os.path.join(os.path.dirname(SAI),'leve-'+os.path.basename(SAI))],stdin=subprocess.PIPE)
    for s in L[a:b+1]:
        cap,pr=walt(s) if s['tipo']=='walt' else (None,None)
        for i in range(round((s['fim']-s['ini'])*FPS)): e.stdin.write(memoryview(np.ascontiguousarray(quadro(s,i,cap))).cast('B'))
        if pr: pr.kill()
        print(s['id'],flush=True)
    e.stdin.close();e.wait();sys.exit(e.returncode)
