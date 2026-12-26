import re,sys
s=open(f'/home/user/v{sys.argv[1]}/plano.py').read().split('def seq')[0];print(','.join(dict.fromkeys(re.findall(r'v0\d/fala-\d+',s))))
