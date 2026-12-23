"""fim.py NN (na pasta amNN): capítulos com os tempos reais e o crédito obrigatório das músicas (CC BY 4.0) no youtube.md."""
import re,subprocess,sys,glob,os
from pathlib import Path
V=sys.argv[1];W=Path(__file__).resolve().parents[1];R=W/f'video{V}'
if '--sem-capitulos' not in sys.argv: subprocess.run([sys.executable,str(W/'montagem/capitulos.py'),V],check=True)
cfg=Path('visual.json').read_text();us=[m for m in sorted(os.path.splitext(os.path.basename(f))[0] for f in glob.glob('mus/*')) if m in cfg]
assert us,'nenhuma música do visual.json encontrada em mus/'
nome=lambda s:s.replace('_-_',' - ').replace('_',' ')
y=(R/'youtube.md').read_text();y=re.sub(r'(?s)\n*## 🎵 Music\n.*?(?=\n## |\Z)','',y).rstrip()
y+='\n\n## 🎵 Music\n\n'+', '.join(f'"{nome(u)}"' for u in us)+'\nKevin MacLeod (incompetech.com)\nLicensed under Creative Commons: By Attribution 4.0 License\nhttps://creativecommons.org/licenses/by/4.0/\n'
(R/'youtube.md').write_text(y);print(us)
