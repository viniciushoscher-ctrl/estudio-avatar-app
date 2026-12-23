import json
W=json.load(open('palavras.json'))
def ate(k,p,q=0): return [i for i,w in enumerate(W[k]) if w[0].lower().strip('.,?!')==p][q]
V='73';ALVO=1840;ABERTURA=8
ANTES={17:[('w030',0,ate('w030','number')-1)],41:[('w033',0,None)],60:[('w012',0,None)],101:[('w032',0,None)],104:[('w059',0,None)],129:[('w111',0,None)],145:[('w099',0,None)],153:[('w081',0,None)]}
TROCA={8:[('w068',ate('w068',"i'm"),ate('w068','walt')),('n',2,None)]}
PAUSA={};PAUSA_DEPOIS={}
