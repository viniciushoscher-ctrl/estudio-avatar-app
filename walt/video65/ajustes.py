# ajustes feitos à mão no plano do 65 depois de ver as 582 cenas
import json
p='/home/user/am65/shots.json';S=json.load(open(p))
def img(i,src,mov='in'):
    s=S[i]; assert s['tipo']=='fone',s; s.update(tipo='img',src=src,mov=mov)
    for k in ('cam','bg'): s.pop(k,None)
    for x in s.get('txt',[]): x['pos']='be'
    print(i,round(s['fim']-s['ini'],1),src,[S[j].get('src') for j in (i-2,i-1,i+1,i+2)],[x['html'] for x in s.get('txt',[])])
for i,s,m in [(181,'f10','dir'),(186,'f05','in'),(299,'e10','in'),(302,'e14','in'),(342,'e18','dir'),(344,'g04','lento'),(352,'g08','dir'),(465,'f16','lento'),(508,'k05','dir')]: img(i,s,m)
S[107]['txt'][0]['html']='<b>Set Up</b><br><b>Emergency</b><br><b>Contacts</b>'
S[550]['txt'][0]['html']='<b>Buy with</b><br><b>Apple Pay</b>'
json.dump(S,open(p,'w'),ensure_ascii=False)
