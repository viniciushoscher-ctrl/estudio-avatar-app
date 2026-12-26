"""qr6.py: QR code na tela por 6 s ou mais (regra: 6 a 8 s). Muda shots.json depois do plano.py; o número de cenas não muda."""
import json
M={69:(54,151.35,157.4),72:(55,None,None),85:(122,453.0,None),89:(148,502.4,None)}
for v,(i,a,b) in M.items():
    f=f'/home/user/v{v}/shots.json';S=json.load(open(f));w,q=S[i],S[i+1]
    if w['tipo']=='qr': continue
    assert w['tipo']=='walt' and q['tipo']=='qr'
    if a: S[i-1]['fim']=a;w['ini']=a
    if b:
        d=round(b-q['fim'],3);q['fim']=b;n=S[i+2];n['ini']=b
        for t in n.get('txt') or []: t['at']=t.get('at',0)-d
    n=dict(q);n.update(id=w['id'],nome=w['nome'],ini=w['ini'],fim=w['fim']);S[i]=n
    json.dump(S,open(f,'w'),ensure_ascii=False);print(v,round(q['fim']-n['ini'],2),'s')
