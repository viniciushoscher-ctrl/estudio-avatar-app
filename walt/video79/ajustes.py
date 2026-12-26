# ajustes feitos à mão no plano do 79 depois de ver as telas
import json
p='/home/user/am79/shots.json';S=json.load(open(p))
S[120].update(chat=["<Here’s the new app, Frank!"],nome="Grace",passo=[0.05])
s=S[260]; assert s['tipo']=='trilha'
for k in('itens','cru','passo','bg'): s.pop(k)
s.update(tipo='img',src='j06',mov='in')
json.dump(S,open(p,'w'),ensure_ascii=False)
print([(s['id'],s['passo'][:2],round(s['fim']-s['ini'],1)) for s in S if s['tipo']=='trilha'])
# telas de Ajustes no meio do quadro: celular mais perto, letra maior
S=json.load(open(p))
for i in (411,412,413,417,418,422,428,432): assert S[i]['tipo']=='fone'; S[i]['cam']='Q'
json.dump(S,open(p,'w'),ensure_ascii=False)

# QR perto de 2:30: entra sobre a cozinha desfocada e continua no clipe do Walt (mais de 6 s na tela)
S=json.load(open(p)); S[53].update(src='bh2',qr=True,qrd=-.5); S[54].update(qr=True,qrd=9,txt=[dict(html='My printable<br><b>workbook</b>',at=.3,pos='be')])
json.dump(S,open(p,'w'),ensure_ascii=False)
