"""Ajustes nas telas do 77: a barra de baixo do app Telefone vai para o pé da tela."""
import json,sys
ev=json.load(open('/home/user/prod/walt/motor-iphone/eventos-v77.json'));v=ev['telas']['phonefav']
assert 'left:0;right:0;bottom:60px' in v['html'];v['html']=v['html'].replace('left:0;right:0;bottom:60px','left:0;right:0;top:2290px')
json.dump(ev,open('eventos.json','w'))
# Favoritos fiéis ao iPhone: escolher a pessoa, Call, o número, e só então ela entra na lista
ev=json.load(open('eventos.json'));T=ev['telas'];fav=T['phonefav'];fav.pop('tapa',None)
av=lambda i,n=150:f'<div style="width:{n}px;height:{n}px;border-radius:50%;background:#636366;display:flex;align-items:center;justify-content:center;font:600 {int(n*.4)}px Inter;flex:none">{i}</div>'
lin=lambda i,n,s:f'<div data-l="{n}" style="display:flex;align-items:center;gap:36px;padding:40px 0;border-bottom:2px solid #2c2c2e">{av(i)}<div><div style="font:600 64px Inter">{n}</div><div style="font:400 46px Inter;color:#8E8E93">{s}</div></div></div>'
k=fav['html'].index('<div style="display:flex;align-items:center;gap:36px;padding:40px 0');T['phonefav2']={**fav,'html':fav['html'][:k]+lin('DH','Danny','mobile')+fav['html'][k:]}
CT=[('B','Dr. Bennett'),('H','Danny Harper'),('','Mary Harper'),('','Tom Harper'),('L','Linda Lee'),('S','Joan Sutton')]
lista=''.join((f'<div style="font:600 46px Inter;color:#8E8E93;padding:34px 0 10px">{a}</div>' if a else '')+f'<div data-l="{n}" style="font:500 62px Inter;padding:36px 0;border-bottom:2px solid #2c2c2e">{n}</div>' for a,n in CT)
base='<div style="padding:0 60px"><div style="text-align:center;font:400 42px Inter;color:#8E8E93;margin-bottom:24px">Choose a contact to add to Favorites</div><div style="display:flex;justify-content:space-between;align-items:center"><span style="font:700 84px Inter">Contacts</span><span style="font:400 56px Inter;color:#0A84FF">Cancel</span></div>'+lista+'</div>'
def menu(its):
    r=''.join(f'<div data-l="{n}" style="display:flex;justify-content:space-between;align-items:center;padding:44px 54px;{"border-top:2px solid #48484a;" if j else ""}font:500 62px Inter"><span>{n}</span><span style="color:#8E8E93;font:400 48px Inter">{v}</span></div>' for j,(n,v) in enumerate(its))
    return base+'<div style="position:absolute;left:0;right:0;top:-300px;height:2900px;background:rgba(0,0,0,.6)"></div><div style="position:absolute;left:150px;right:150px;top:900px;border-radius:56px;background:#2c2c2e;overflow:hidden"><div style="text-align:center;font:600 48px Inter;color:#8E8E93;padding:38px 0;border-bottom:2px solid #48484a">Add to Favorites</div>'+r+'</div>'
for n,h in (('addfav',base),('addmenu',menu([('Message','›'),('Call','›'),('Video','›')])),('addnum',menu([('Call','⌄'),('mobile','(614) 555-0192')]))): T[n]={'app':'Phone','nonav':True,'html':h}
T['danny']={'app':'Phone','title':'','navR':'Edit','html':f'<div style="text-align:center;padding-top:40px"><div style="display:flex;justify-content:center">{av("DH",240)}</div><div style="font:600 78px Inter;margin-top:30px">Danny Harper</div></div><div style="height:60px"></div>','groups':[{'rows':[{'l':'mobile','v':'(614) 555-0192','nochev':1}]},{'rows':[{'l':'Send Message','blue':1,'noic':1},{'l':'Share Contact','blue':1,'noic':1}]},{'rows':[{'l':'Block Contact','red':1,'noic':1}]}]}
E=[e for e in ev['eventos'] if not(871.7<=e['t']<=919 and e['op'] in('alert','show','tap','hl','scroll'))]
N=[(872.4,'hl','Add'),(873.0,'tap','Add'),(873.3,'hl',None),(873.35,'show','addfav'),(873.95,'hl','Danny Harper'),(874.7,'tap','Danny Harper'),(875.05,'hl',None),(875.1,'show','addmenu'),(875.8,'hl','Call'),(876.15,'tap','Call'),(876.5,'hl',None),(876.55,'show','addnum'),(876.95,'hl','mobile'),(877.35,'tap','mobile'),(877.7,'hl',None),(877.75,'show','phonefav2'),
 (882.95,'show','danny'),(884.9,'hl','mobile'),(889.0,'hl',None),(904.43,'show','phonefav2'),(906.6,'hl','Add'),(907.1,'tap','Add'),(908.3,'hl',None)]
for t,o,v in N: E.append({'t':t,'op':o,**({'s':v,'top':1} if o=='show' else {'l':v}),**({'d':.6} if o=='tap' else {})})
ev['eventos']=sorted(E,key=lambda e:e['t']);json.dump(ev,open('eventos.json','w'))
