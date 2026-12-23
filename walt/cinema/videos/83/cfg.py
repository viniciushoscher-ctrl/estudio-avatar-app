import json
W=json.load(open('palavras.json'))
def ate(k,p,q=0): return [i for i,w in enumerate(W[k]) if w[0].lower().strip('.,?!')==p][q]
V='83';ALVO=2043;ABERTURA=8
ANTES={9:[('w005',0,None)],11:[('w033',0,None)],13:[('w075',0,None)],15:[('w048',0,None)],53:[('w059',0,None)],64:[('w099',0,None)],68:[('w031',0,None)],75:[('w057',0,None)],78:[('w103',0,None)],82:[('w111',0,None)],90:[('w058',0,None)],95:[('w080',0,None)],129:[('w066',0,None)],140:[('w112',0,None)]}
TROCA={7:[('w068',ate('w068',"i'm"),ate('w068','walt')),('n',2,None)],37:[('w060',0,None),('w053',0,None)],141:[('w113',ate('w113',"i'm"),ate('w113','walt')),('n',2,None)]}
PAUSA={};PAUSA_DEPOIS={37:2}
