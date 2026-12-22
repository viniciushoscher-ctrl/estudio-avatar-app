import json
W=json.load(open('palavras.json'))
def ate(k,p,q=0): return [i for i,w in enumerate(W[k]) if w[0].lower().strip('.,?!')==p][q]
V='84';ALVO=2150;ABERTURA=8
ANTES={10:[('w005',0,None)],18:[('w080',0,None)],28:[('w103',0,None)],30:[('w033',0,None)],45:[('w059',0,None)],59:[('w031',0,None)],65:[('w043',0,None)],76:[('w111',0,None)],82:[('w070',0,None)],85:[('w088',0,None)],89:[('w081',0,None)],105:[('w012',0,None)],138:[('w112',0,None)]}
TROCA={7:[('w090',ate('w090',"i'm"),ate('w090','walt')),('n',2,None)],35:[('w036',0,None),('w029',0,None)],139:[('w046',ate('w046',"i'm"),ate('w046','walt')),('n',2,None)]}
PAUSA={};PAUSA_DEPOIS={35:1}
