import json
W=json.load(open('palavras.json'))
def ate(k,p,q=0): return [i for i,w in enumerate(W[k]) if w[0].lower().strip('.,?!')==p][q]
V='68';ALVO=2300;ABERTURA=8
ANTES={31:[('w033',0,None)],54:[('w059',0,None)],83:[('w080',0,None)],95:[('w031',0,None)],100:[('w111',0,None)],104:[('w099',0,None)],126:[('w030',0,ate('w030','number')-1)],150:[('w103',0,None)],174:[('w044',0,None)],192:[('w032',0,None)]}
TROCA={8:[('w113',ate('w113',"i'm"),ate('w113','walt')),('n',2,None)],253:[('w090',ate('w090',"i'm"),None)]}
PAUSA={};PAUSA_DEPOIS={}
