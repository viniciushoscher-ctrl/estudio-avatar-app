"""telas da TV em tela cheia (img/tv_*.png), com as cenas do próprio vídeo nas miniaturas: python tv93.py [nomes]"""
import sys,os,json;sys.path.insert(0,'../nucleo')
from pecas import g
import subprocess
IMG=lambda n:f"background:#333 url('img/{n}.png') center/cover" if os.path.exists(f'img/{n}.png') else 'background:linear-gradient(135deg,#6b3f52,#23424a)'
YT='<svg width="150" height="106" viewBox="0 0 68 48"><path d="M66.500 7.700a8.500 8.500 0 0 0-6-6C55.200 0 34 0 34 0S12.800 0 7.500 1.700a8.500 8.500 0 0 0-6 6C0 13 0 24 0 24s0 11 1.500 16.300a8.500 8.500 0 0 0 6 6C12.800 48 34 48 34 48s21.200 0 26.500-1.700a8.500 8.500 0 0 0 6-6C68 35 68 24 68 24s0-11-1.500-16.300z" fill="#f03"/><path d="M27 34V14l18 10z" fill="#fff"/></svg>'
CSS='''*{box-sizing:border-box;margin:0}body{width:3840px;height:2160px;background:#0f0f0f;color:#fff;font-family:Inter;overflow:hidden;position:relative}
.rail{position:absolute;left:0;top:0;bottom:0;padding:130px 60px;background:#181818}.ri{display:flex;align-items:center;gap:50px;font-size:76px;font-weight:500;padding:34px 60px;border-radius:100px;margin-bottom:22px;color:#ddd}
.mini{padding:130px 20px}.mini span{display:none}.mini .ri{justify-content:center;padding:34px 0}
.on{background:#f1f1f1!important;color:#0f0f0f!important}.av{width:190px;height:190px;border-radius:50%;font-weight:700;font-size:100px;display:flex;align-items:center;justify-content:center;color:#fff}
.th{border-radius:36px;height:560px}.tt{font-size:62px;font-weight:600;margin-top:30px;line-height:1.2}.ts{font-size:48px;color:#aaa;margin-top:12px}
.dim{opacity:.35}.big{font-size:150px;font-weight:800;letter-spacing:-.02em}.pill{display:inline-flex;align-items:center;gap:26px;border-radius:120px;background:#303030;font-size:74px;font-weight:600;padding:42px 66px}
.sw{width:250px;height:140px;border-radius:70px;background:#555;position:relative}.sw i{position:absolute;top:14px;left:14px;width:112px;height:112px;border-radius:50%;background:#fff}.sw.l{background:#3ea6ff}.sw.l i{left:124px}
.sr{display:flex;align-items:center;justify-content:space-between;font-size:82px;font-weight:500;padding:40px 70px;border-radius:40px;margin-bottom:16px;color:#ccc}'''
def rail(sel=None,larg=1050,dim=0):
    its=[('pessoa','Walt'),('lupa','Search'),('home','Home'),('video','Shorts'),('musica','Subscriptions'),('pasta','Library'),('engr','Settings')]
    h=f'<div class="rail {"dim" if dim else ""}" style="width:{larg}px">'
    for i,(ic,l) in enumerate(its):
        on=l==sel;c='#0f0f0f' if on else '#ddd'
        gl=f'<div class="av" style="width:110px;height:110px;font-size:60px;background:#7c4d8b;margin:-10px">W</div>' if i==0 else g(ic,c,92)
        h+=f'<div class="ri {"on" if on else ""}" style="{"margin-bottom:90px" if i==0 else ""}{"margin-top:380px" if l=="Settings" else ""}">{gl}<span>{l}</span></div>'
    return h+'</div>'
def home(ths,sel=0,r=None,x=1190,tit='Recommended'):
    h=rail(r) if r else rail(None,1050)
    if not r: h=h.replace('class="rail ','class="rail mini ').replace('width:1050px','width:260px')
    if not r: x=400
    h+=f'<div style="position:absolute;left:{x}px;top:110px;right:-900px"><div style="display:flex;align-items:center;gap:40px;font-size:84px;font-weight:700">{YT}{tit}</div><div style="display:grid;grid-template-columns:repeat(4,1000px);gap:90px 60px;margin-top:80px">'
    for i,(im,t,s) in enumerate(ths): h+=f'<div><div class="th" style="{IMG(im)};{"outline:14px solid #fff;outline-offset:14px" if i==sel and not r else ""}"></div><div class="tt">{t}</div><div class="ts">{s}</div></div>'
    return h+'</div></div>'
def quem(sel,gear=None,ps=None):
    ps=ps or [('W','Walt','#7c4d8b'),('C','Carol','#2f7d6b'),('T','Tyler','#c2611f'),('','Guest','#444'),('+','Add account','#2a2a2a')]
    h='<div class="big" style="text-align:center;margin-top:330px">Who’s watching?</div><div style="display:flex;justify-content:center;gap:110px;margin-top:190px">'
    for a,n,c in ps:
        on=n==sel;h+=f'<div style="text-align:center;width:520px"><div class="av" style="margin:auto;width:420px;height:420px;font-size:210px;background:{c};{"outline:18px solid #fff;outline-offset:22px" if on else "opacity:.7"}">{a or g("pessoa","#fff",230)}</div><div style="font-size:84px;font-weight:600;margin-top:66px;color:{"#fff" if on else "#aaa"}">{n}</div>'
        if n==gear: h+=f'<div class="pill on" style="margin-top:50px;white-space:nowrap;margin-left:-60px">{g("lixo","#0f0f0f",80)}Remove</div>'
        h+='</div>'
    return h+'</div>'
SETS=['Accounts','Link with TV code','Linked devices','Autoplay','Previews with sound','Pause watch history','Clear watch history','Parent code']
def conf(sel,det):
    h='<div style="position:absolute;left:150px;top:120px" class="big">Settings</div><div style="position:absolute;left:110px;top:380px;width:1500px">'
    for s in SETS: h+=f'<div class="sr {"on" if s==sel else ""}">{s}</div>'
    return h+f'</div><div style="position:absolute;left:1820px;top:420px;right:170px;bottom:170px;background:#1d1d1d;border-radius:70px;padding:120px"><div style="font-size:120px;font-weight:800;margin-bottom:60px">{sel}</div>{det}</div>'
chave=lambda on,sub:f'<div style="display:flex;align-items:center;gap:80px;font-size:200px;font-weight:800;margin:110px 0 90px"><div class="sw {"l" if on else ""}" style="transform:scale(1.7);margin:0 90px"><i></i></div>{"On" if on else "Off"}</div><div style="font-size:76px;color:#aaa;line-height:1.4">{sub}</div>'
btn=lambda t,on=1:f'<div class="pill {"on" if on else ""}" style="margin-top:80px;font-size:90px">{t}</div>'
def play(im,sel=None,extra='',t='How to stake tomatoes',cap='',barra=1):
    h=f'<div style="position:absolute;inset:0;{IMG(im)}"></div>'
    if barra:
        h+=f'<div style="position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.94) 12%,rgba(0,0,0,.55) 40%,transparent 70%)"></div><div style="position:absolute;left:150px;bottom:640px;font-size:120px;font-weight:800">{t}</div><div style="position:absolute;left:150px;right:150px;bottom:530px;height:16px;border-radius:8px;background:#777"><i style="position:absolute;left:0;top:0;bottom:0;width:34%;background:#f03;border-radius:8px"></i></div><div style="position:absolute;left:150px;bottom:230px;display:flex;gap:44px">'
        for ic,n in [('','Subscribe'),('coracao','Like'),('lista','Description'),('mais','Save'),('foco','Ask'),('','CC'),('engr','Settings')]:
            on=n==sel;c='#0f0f0f' if on else '#fff';h+=f'<div class="pill {"on" if on else ""}" style="background:rgba(70,70,70,.9)">{g(ic,c,84) if ic else ""}{n if n in("Subscribe","CC") or on else ""}</div>'
        h+='</div>'
    return h+cap+extra
def painel(tit,its,sel):
    h=f'<div style="position:absolute;right:130px;top:130px;bottom:130px;width:1500px;border-radius:70px;background:rgba(28,28,28,.98);padding:110px 80px"><div style="font-size:120px;font-weight:800;margin:0 50px 70px">{tit}</div>'
    for l,v in its:
        r=f'<span style="color:{"#444" if l==sel else "#aaa"}">{v}</span>' if v not in(0,1) or isinstance(v,str) else f'<div class="sw {"l" if v else ""}"><i></i></div>'
        h+=f'<div class="sr {"on" if l==sel else ""}">{l}{r}</div>'
    return h+'</div>'
def marca(tit,its,sel=None):
    h=f'<div style="position:absolute;inset:0;background:linear-gradient(135deg,#1b2838,#0b1018)"></div><div style="position:absolute;left:220px;top:180px;font-size:70px;color:#8fa3b8;font-weight:600">TV Settings</div><div class="big" style="position:absolute;left:220px;top:290px">{tit}</div><div style="position:absolute;left:180px;right:180px;top:640px">'
    for l,v in its:
        r=f'<span style="color:{"#345" if l==sel else "#8fa3b8"}">{v}</span>' if isinstance(v,str) else f'<div class="sw {"l" if v else ""}"><i></i></div>'
        h+=f'<div class="sr {"on" if l==sel else ""}" style="font-size:100px;padding:62px 80px;background:rgba(255,255,255,.06)">{l}{r}</div>'
    return h+'</div>'
KID=[('trains','Cartoon trains for 3 hours','For kids'),('wrestlers','Best of old-time wrestling','2M views'),('grandson_tv','Big trains, small trains','For kids'),('kids_couch','Silly songs','For kids'),('wrestlers','The flying elbow, explained','900K views'),('trains','Tunnel! Tunnel! Tunnel!','For kids'),('cat_box','Cat versus box','4M views'),('grandson_game','Let’s play, part 41','300K views')]
EU=[('prune','How to prune roses','A gardener’s channel'),('airplanes','The last silver airliner','Old airplanes'),('quilts','A quilt in one weekend','Carol’s favorite'),('tomato_stake','How to stake tomatoes','A gardener’s channel'),('flour','Biscuits like Grandma’s','120K views'),('mystery','A village mystery','Season 2'),('boat_paint','He paints a boat','40 minutes'),('bridge','How they built the bridge','History')]
JOE=[('knee','My bad knee','Again'),('knees_wall','Knees, knees, knees','Suggested'),('knee','Knee exercises','Suggested'),('knees_wall','More about knees','Suggested'),('knee','The other knee','Suggested'),('knees_wall','Top ten knees','Suggested')]
X={
 'tv_kid':home(KID),'tv_me':home(EU),'tv_knee':home(JOE),'tv_look':home(EU,1),'tv_rail_me':home(EU,0,'Walt'),'tv_rail_set':home(EU,0,'Settings'),'tv_rail_sub':home(EU,0,'Subscriptions'),'tv_rail_kid':home(KID,0,'Walt').replace('>W<','>T<').replace('>Walt<','>Tyler<').replace('#7c4d8b','#c2611f'),
 'tv_subs':home(EU[:4],2,None,tit='Subscriptions'),'tv_later':home([EU[0],EU[4],EU[5],EU[7]],0,None,tit='Library › Watch later'),
 'tv_who':quem('Walt'),'tv_who_add':quem('Add account'),'tv_who_guest':quem('Guest'),'tv_who_tyler':quem('Tyler'),'tv_who_rem':quem('Dave','Dave',[('W','Walt','#7c4d8b'),('C','Carol','#2f7d6b'),('D','Dave','#8a6d1f'),('','Guest','#444')]),
 'tv_code':f'<div style="text-align:center;margin-top:300px">{YT}</div><div class="big" style="text-align:center;margin-top:60px">Sign in with your phone</div><div style="text-align:center;font-size:100px;color:#aaa;margin-top:110px">1. Go to <b style="color:#fff">yt.be/activate</b></div><div style="text-align:center;font-size:100px;color:#aaa;margin-top:60px">2. Type this code</div><div style="text-align:center;font-size:330px;font-weight:800;letter-spacing:.06em;margin-top:70px;color:#ffd21e">ROSE-1962</div>',
 'tv_auto_on':conf('Autoplay',chave(1,'When a video ends, another one starts by itself.')),'tv_auto_off':conf('Autoplay',chave(0,'When a video ends, it’s over.')),
 'tv_prev_on':conf('Previews with sound',chave(1,'Videos play while you’re still looking.')),'tv_prev_off':conf('Previews with sound',chave(0,'You can look in peace.')),
 'tv_pause':conf('Pause watch history',chave(1,'What you watch now isn’t written down.')),'tv_clear':conf('Clear watch history','<div style="font-size:90px;color:#ccc;line-height:1.4">This erases everything you’ve watched on this account.</div>'+btn('Clear watch history',0)),
 'tv_parent':conf('Parent code','<div style="font-size:90px;color:#ccc">Choose four numbers</div><div style="display:flex;gap:60px;margin-top:130px">'+''.join(f'<div style="width:320px;height:400px;border-radius:50px;background:#2c2c2c;font-size:260px;font-weight:800;text-align:center;line-height:400px">{c}</div>' for c in '••••')+'</div>'),
 'tv_link':conf('Link with TV code','<div style="font-size:84px;color:#ccc;line-height:1.4">On your phone, open YouTube, then Settings, then Watch on TV.</div><div style="font-size:220px;font-weight:800;margin-top:150px;color:#ffd21e;line-height:1.25">123 456<br>789 012</div>'),
 'tv_unlink':conf('Linked devices','<div style="font-size:90px;color:#ccc;line-height:1.7">Walt’s iPhone<br>Carol’s iPad<br>Tyler’s phone<br>Unknown phone</div>'+btn('Unlink all devices')),
 'tv_row':play('tomato_stake'),'tv_gear':play('tomato_stake','Settings'),'tv_cc':play('mystery','CC',t='A village mystery'),'tv_desc':play('flour','Description',t='Biscuits like Grandma’s'),'tv_ask':play('flour','Ask',t='Biscuits like Grandma’s'),
 'tv_menu':play('tomato_stake','Settings',painel('Settings',[('Audio','›'),('Captions','Off'),('Quality','Auto'),('Speed','Normal')],'Audio')),
 'tv_boost':play('tomato_stake','Settings',painel('Audio',[('Stable volume',0),('Voice boost',1)],'Voice boost')),'tv_boost0':play('tomato_stake','Settings',painel('Audio',[('Stable volume',1),('Voice boost',0)],'Voice boost')),
 'tv_wheel':play('tomato_stake',barra=0,cap='<div style="position:absolute;inset:0;background:rgba(0,0,0,.45);backdrop-filter:blur(14px)"></div><svg style="position:absolute;left:1620px;top:780px" width="600" height="600" viewBox="0 0 100 100"><circle cx="50" cy="50" r="38" fill="none" stroke="#ffffff33" stroke-width="7"/><path d="M50 12a38 38 0 0 1 38 38" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>'),
 'tv_quality':play('tomato_stake','Settings',painel('Quality',[('Auto',''),('1080p','HD'),('720p','lighter'),('480p','')],'720p')),
 'tv_fakedoc':play('doc_fake',t='Doctors hate this gummy!'),'tv_report':play('doc_fake','Settings',painel('Settings',[('Quality','Auto'),('Captions','Off'),('Speed','Normal'),('Report','›')],'Report'),t='Doctors hate this gummy!'),
 'tv_reset':marca('General',[('Language','English'),('Time',''),('About this TV','›'),('Factory reset','›')],'Factory reset'),'tv_bt':marca('Sound',[('TV speakers',''),('Soundbar',''),('Bluetooth headphones','Connect')],'Bluetooth headphones'),
 'tv_stable':play('explosion_movie','Settings',painel('Audio',[('Stable volume',1),('Voice boost',0)],'Stable volume'),t='An old movie'),
 'tv_speed':play('fast_talker','Settings',painel('Speed',[('0.5',''),('0.75','One notch down'),('Normal',''),('1.25','One notch up'),('1.5','')],'0.75'),t='The fastest review ever'),
 'tv_capsmall':play('snow_words',barra=0,cap='<div style="position:absolute;left:0;right:0;bottom:200px;text-align:center;font-size:62px;color:#fff;opacity:.85">It was the butler, in the greenhouse, with the shears.</div>'),
 'tv_capbig':play('mystery',barra=0,cap='<div style="position:absolute;left:0;right:0;bottom:220px;text-align:center"><span style="background:#000;font-size:170px;font-weight:700;padding:30px 70px;line-height:1.55;box-decoration-break:clone;-webkit-box-decoration-break:clone">It was the butler,<br>in the greenhouse.</span></div>'),
 'tv_capstyle':play('mystery','CC',painel('Captions',[('English',''),('Font size','200%'),('Background','Black'),('Background opacity','100%')],'Font size'),t='A village mystery'),
 'tv_clown':play('clowns_pie',barra=0,cap='<div style="position:absolute;left:0;right:0;bottom:220px;text-align:center"><span style="background:#000;font-size:160px;font-weight:700;padding:30px 70px">“Now add a pound of clowns.”</span></div>'),
 'tv_ad':play('hearing_aid',barra=0,cap='<div style="position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.8),transparent 45%)"></div><div style="position:absolute;left:150px;bottom:200px;font-size:90px;font-weight:700"><span style="background:#ffd21e;color:#111;border-radius:16px;padding:8px 30px;margin-right:40px">Ad</span>1 of 2 · 0:15</div>'),
 'tv_adphone':play('salesmen',barra=0,cap=f'<div style="position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.8),transparent 45%)"></div><div style="position:absolute;left:150px;bottom:200px;font-size:90px;font-weight:700"><span style="background:#ffd21e;color:#111;border-radius:16px;padding:8px 30px;margin-right:40px">Ad</span>1 of 2 · 0:20</div><div class="pill on" style="position:absolute;right:150px;bottom:170px;font-size:100px">{g("baixa","#0f0f0f",100)}Send to phone</div>'),
 'tv_adopt':play('hearing_aid',barra=0,extra=painel('Ad options',[('Send to phone','›'),('Personalized ads','On'),('Report this ad','›')],'Personalized ads')),
 'tv_priv_on':marca('Privacy',[('Terms and policies','›'),('Viewing information',1),('Content recognition',1),('Interest-based ads',1)],'Viewing information'),'tv_priv_off':marca('Privacy',[('Terms and policies','›'),('Viewing information',0),('Content recognition',0),('Interest-based ads',0)],'Content recognition'),
 'tv_accept':'<div style="position:absolute;inset:0;background:linear-gradient(135deg,#1b2838,#0b1018)"></div><div class="big" style="position:absolute;left:300px;right:300px;top:320px;text-align:center">We’ve updated our terms</div><div style="position:absolute;left:500px;right:500px;top:640px;text-align:center;font-size:84px;color:#8fa3b8;line-height:1.5">Let your television use viewing information to give you a better experience.</div><div style="position:absolute;left:0;right:0;top:1130px;text-align:center"><span style="display:inline-block;background:#2f8cff;border-radius:90px;font-size:200px;font-weight:800;padding:70px 260px">Accept</span></div><div style="position:absolute;left:0;right:0;top:1740px;text-align:center;font-size:64px;color:#62748a">No, manage my choices</div>',
 'tv_timer':marca('Sleep timer',[('Off',''),('30 minutes',''),('60 minutes',''),('90 minutes','')],'30 minutes'),'tv_pic':marca('Picture mode',[('Vivid','as in the store'),('Standard',''),('Movie','softer'),('Game','')],'Movie'),
}
json.dump(sorted(X),open('tv.json','w'))
if __name__=='__main__':
    q=sys.argv[1:] or list(X);os.makedirs('img',exist_ok=True)
    json.dump({n:f'<meta charset=utf8><style>{CSS}</style><body>{X[n]}' for n in q},open('_tv.json','w'))
    subprocess.run(['node','../nucleo/paginas.js','_tv.json','img'],check=True);print(len(q),'telas de TV')
