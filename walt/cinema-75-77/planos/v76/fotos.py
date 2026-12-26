"""Troca os desenhos das telas do app Fotos por fotos de verdade (as cenas do vídeo). Entra eventos-v76.json, sai eventos.json."""
import re,json
from PIL import Image
D='/home/user/c76/img/';ev=json.load(open('/home/user/prod/walt/motor-iphone/eventos-v76.json'));T=ev['telas']
import os;os.makedirs('mini',exist_ok=True)
def u(n,l=700):
    o=f'/home/user/c76/mini/{n}-{l}.jpg'
    if not os.path.exists(o): im=Image.open(D+n+'.png').convert('RGB');im.thumbnail((l*2,l));im.save(o,quality=92)
    return 'file://'+o
LIV=['praia','neto_ri','cao_bola','torta','grupo','por_do_sol','hortensia','cachorrinho','lago','retrato','bebe','mesa_acao','casamento','passaro','ferias','montanhas','velas','caminhao_azul']
USO=dict(photoslib=LIV,deleted=['irlanda','borrada','foto_escura','cao_sapato','piscou','horizonte','flash','rua_borrada','sobremesa','selfie_baixo','grao','lago'],photosearch=['praia','cao_bola','cachorrinho','cao_sapato'],photoscoll=['lago','grupo','casamento','irlanda'],newshared=['velas','teatro','neto_ri','mesa_acao'],dupes=['por_do_sol','por_do_sol','torta','torta','passaro','passaro','lago','lago'])
CENTRO=['50% 50%','30% 50%','70% 50%','45% 40%']
def tiles(h,L):
    k=[0]
    def r(m):
        i=k[0];k[0]+=1;return f"url('{u(L[i%len(L)])}') {CENTRO[(i//len(L))%4]}/cover"
    return re.sub(r'linear-gradient\(135deg,#\w+,#\w+\)',r,h)
for k,L in USO.items():
    h=T[k]['html']
    if k=='photosearch':
        h=re.sub(r'(<div style="aspect-ratio:1;[^>]*>)<div [^>]*></div><div [^>]*></div></div>',r'\1</div>',h)
        h=h.replace('birthday cake','dog')
    T[k]['html']=tiles(h,L)
def svg(m):
    s=m[0];w=re.search(r'width="([\d.%]+)"',s);a=re.search(r'height="([\d.%]+)"',s);px=lambda x:x[1] if x and '%' in x[1] else (x[1]+'px' if x else '100%')
    return f'<img src="{u("menino",1400)}" style="display:block;width:{px(w)};height:{px(a)};object-fit:cover;object-position:50% 50%">'
for k,v in T.items():
    for c in('html','over'):
        if v.get(c):
            v[c]=re.sub(r'<svg(?=[^>]*viewBox="0 0 1170 1560").*?</svg>',svg,v[c],flags=re.S).replace("'Segoe Print','Bradley Hand','Comic Sans MS',cursive",'Kalam')
def troca(k,ini,n):
    c='html' if T[k].get('html') else 'over';h=T[k][c];a=h.index(ini);p=a;q=0
    for m in re.finditer(r'<div|</div>',h[a:]):
        q+=1 if m[0]=='<div' else -1
        if q==0: p=a+m.end();break
    ab=re.match(r'<div[^>]*>',h[a:])[0];ab=re.sub(r'background:.*?(;|"(?=>))',lambda m:f"background:url('{u(n,1400)}') 50% 50%/cover"+m[1],ab)
    T[k][c]=h[:a]+ab+'</div>'+h[p:]
troca('photolookup','<div style="position:absolute;left:0;right:0;top:300px;height:1080px','hortensia')
troca('photoedit','<div style="position:absolute;left:80px;right:80px;top:420px;height:1240px','foto_escura')
# busca: cada fala com a sua pesquisa na tela
TP=json.load(open('tempos.json'));BASE=T['photosearch']['html']
def busca(nome,q,L,n,fala,pal,d=0):
    h=BASE.replace('</span>dog<','</span>'+q+'<').replace('23 results',f'{n} results')
    G='<div style="aspect-ratio:1;';a=h.index(G);pt=re.findall(r'<div style="aspect-ratio:1;[^>]*></div>',h);fim=a+sum(map(len,pt))
    assert ''.join(pt)==h[a:fim]
    h=h[:a]+''.join(re.sub(r"url\('[^']*'\)",f"url('{u(x)}')",pt[i]) for i,x in enumerate(L))+h[fim:]
    T[nome]={**T['photosearch'],'html':h}
    t=next(b for w,b in TP[fala]['pal'] if w.lower().strip('.,')==pal)+d
    ev['eventos'].append({'t':round(t,2),'op':'show','s':nome,'top':1})
busca('ps_natal','Mary Christmas',['selfie_alto','corre_foto','mesa_acao','torta','grupo','bandeja'],6,'089','mary')
busca('ps_praia','Mary beach',['praia','selfie_alto','ferias'],3,'092','mary')
busca('ps_carro','blue truck',['caminhao_azul','placa'],2,'093','blue')
ev['eventos'].sort(key=lambda e:e['t'])
json.dump(ev,open('eventos.json','w'))
