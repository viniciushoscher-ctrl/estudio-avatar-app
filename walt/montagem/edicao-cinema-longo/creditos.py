"""creditos.py NN mus1,mus2: põe o crédito das músicas (CC BY 4.0) no youtube.md, no lugar da linha de filmes de arquivo."""
import re,sys
p=f'/home/user/prod/walt/video{sys.argv[1]}/youtube.md';s=open(p,encoding='utf-8').read()
m=[x.replace('_',' ') for x in dict.fromkeys(sys.argv[2].split(','))]
s=re.sub(r'\n*Music: .*?licenses/by/4\.0/\nSound effects: [^\n]*','',s,flags=re.S);s=re.sub(r'(Archival|Stock) footage: [^\n]*?\)\. ?','',s).rstrip()
s+='\n\nMusic: '+', '.join(f'"{x}"' for x in m)+' by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License, http://creativecommons.org/licenses/by/4.0/\nSound effects: FSD50K (CC0).\n'
open(p,'w',encoding='utf-8').write(s)
