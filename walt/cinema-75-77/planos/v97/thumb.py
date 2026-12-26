"""Thumb do 97 (na pasta com build.py): iPhone apontado para o parquímetro com o QR torto circulado, Walt com a palma. imgt/ vem de t.json."""
import sys
src=open('build.py').read().split("exec(open(")[0];sys.argv=['x'];exec(src)
D='/home/user/c97/'
O=lambda *a:'<svg class=o>'+''.join(a)+'</svg>'
m=f'<div style="position:absolute;left:-40px;top:70px;width:720px;height:1000px;overflow:hidden;background:#dfe9f2"><img src="file://{D}imgt/th_meter.png" style="position:absolute;left:-170px;top:-60px;width:1060px;mix-blend-mode:multiply"></div>'
m+=f'<div style="position:absolute;left:105px;top:118px;width:380px;height:380px;background:#fff;transform:rotate(-9deg);padding:24px;box-shadow:0 10px 30px #0006"><img src="file://{D}fq1.png" style="width:332px;display:block;image-rendering:pixelated"></div>'
w='<img src="file:///mnt/project-files/canal-walt/walt-avatar/poses-novas-23-12/stop.png" style="position:absolute;left:492px;top:-30px;width:1010px;filter:drop-shadow(0 0 12px #0003)">'
h=P(40,176,590,1000,m,rot=-4)+w+T(26,10,132,'DON’T <b class=x>SCAN!</b>')
h+=O(ring(352,462,232,222,0,16))
open('97.html','w').write(f'<html><head><style>{CT}body{{background:#fff3c9}}</style></head><body>{h}</body></html>')
shots([dict(w=1280,h=720,html=os.path.abspath('97.html'),out='97.png')])
im=Image.open('97.png').convert('RGB');im.save('thumb-v97.jpg',quality=93)
G=Image.new('RGB',(1280,820),'#888');G.paste(im,(0,0));G.paste(im.resize((160,90),Image.LANCZOS),(20,725));G.save('v.jpg')
