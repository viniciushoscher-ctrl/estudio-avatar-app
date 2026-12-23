import sys as _s;_a=_s.argv[1:];_s.argv=['x','70'];
src=open('build.py').read().replace("exec(open('t2.py').read())",'');exec(src)
def O(*a): return '<svg class=o>'+''.join(a)+'</svg>'
wave=''.join(f'<rect x={20+i*28} y={110-h} width=16 height={2*h} rx=8 fill=#ff3b30 />' for i,h in enumerate([18,40,75,50,100,62,88,30,96,58,104,44,80,60,34,70,26,46,16]))
S={'voz':page(SB+f'<div style="text-align:center;margin-top:90px;font-size:74px;font-weight:800;letter-spacing:-3px;line-height:1.05">“It’s me,<br>Grandma”</div><svg width=560 height=230 style="margin:90px 20px 0">{wave}</svg><div style="display:flex;justify-content:space-between;padding:110px 74px"><i style="width:160px;height:160px;border-radius:50%;background:#ff3b30"></i><i style="width:160px;height:160px;border-radius:50%;background:#34c759"></i></div>','body{background:linear-gradient(#23273a,#07080d);color:#fff}')}
fone='<path d="M-34 10c20-17 48-17 68 0 5 4 6 10 2 15l-7 9c-3 4-8 5-12 2l-9-5c-3-2-5-5-4-9v-5c-3-1-5-1-8 0v5c0 4-1 7-4 9l-9 5c-4 3-9 2-12-2l-7-9c-4-5-3-11 2-15z" transform="translate(0 -20) scale(1.25)" fill=#fff />'
def t75(p):
    bt=lambda x,c,r:f'<g transform="translate({x} 560)"><circle r=78 fill={c} /><g transform="rotate({r})">{fone}</g></g>'
    scr=f'<div style="position:absolute;left:0;right:0;top:112px;text-align:center;font:500 40px Inter;opacity:.75">mobile</div><div style="position:absolute;left:0;right:0;top:160px;text-align:center;font:900 104px Inter Display;letter-spacing:-4px">Grandson</div><svg style="position:absolute;left:0;top:-130px" width=620 height=720>{bt(150,"#ff3b30",0)}{bt(452,"#34c759",-135)}</svg>'
    return P(40,190,640,1200,scr,'linear-gradient(#3c4666,#12151f)',-4,'#fff')+T(30,20,170,'HANG <b class=x>UP!</b>')+O(ring(196,634,104,100,0,13))
def t76(p):
    mapa=f'<svg style="position:absolute;left:0;top:300px" width=640 height=420 viewBox="0 0 640 420"><rect width=640 height=420 fill=#dfe8d8 /><path d="M-10 120L650 40M-10 300L650 230M120 -10L200 430M430 -10L500 430" stroke=#fff stroke-width=34 /><path d="M-10 120L650 40M-10 300L650 230" stroke=#ffd36b stroke-width=10 /><rect x=190 y=210 width=60 height=46 rx=6 fill=#c9c3b6 /><rect x=330 y=250 width=70 height=0 /><g transform="translate(330 108)"><path d="M0 62C-46 6-56-12-56-32a56 56 0 0 1 112 0c0 20-10 38-56 94z" fill={R} stroke=#fff stroke-width=7 /><path d="M-26-30L0-54 26-30V-6H-26z" fill=#fff /></g></svg>'
    scr=f'<img src="fam.png" style="position:absolute;left:0;top:78px;width:100%;height:240px;object-fit:cover;object-position:50% 30%">{mapa}'
    return P(30,176,640,1200,scr)+T(28,18,146,'YOUR <b class=x>HOUSE?</b>')+O(ring(371,574,104,104,0,13))
def t77(p):
    x,y=p(0,300,600);return T(20,70,186,'not<br>him!','h','transform:rotate(-5deg)')+O(ring(x,y,166,78,20,12),arrow(150,440,190,610,x-150,y+50,14))
exec(open('t2.py').read().split('def go(')[1].join(['def go(','']).split('def O(')[0])
A=[('75','14',[],1.42,-290,-30,(255,246,214),t75),('76','13',[],1.36,-440,-40,(226,244,228),t76),('77','17',['voz'],1.0,235,-15,(255,236,232),t77,1)]
for k,v in S.items(): open(f's_{k}.html','w').write(v)
shots([dict(w=600,h=1300,html=os.path.abspath(f's_{k}.html'),out=f's_{k}.png') for k in S])
for a in A: go(*a)
shots([dict(w=1280,h=720,html=os.path.abspath(f'{a[0]}.html'),out=f'{a[0]}.png') for a in A])
G=Image.new('RGB',(3*640,360))
for i,a in enumerate(A): G.paste(Image.open(f'{a[0]}.png').convert('RGB').resize((632,355)),(i*640,0))
G.save('g3.jpg',quality=90)
