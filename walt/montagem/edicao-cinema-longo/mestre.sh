# fila mestre: cada passo deixa uma marca em /home/user/feito e é pulado se já terminou
mkdir -p /home/user/feito; PY=/home/user/ve/bin/python; C=/home/user/cine
passo(){ local m=/home/user/feito/$1; shift; [ -f $m ] && return 0; "$@" && touch $m; }
gera(){ cd /home/user/v$1 && env LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF="oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:60000,muzzy_decay_ms:60000,narenas:1" $PY $C/gera.py $2 $3 $4 $5 >> /tmp/img$1.log 2>&1; }
refaz2(){ cd /home/user/v$1; [ -f refaz2.json ] || return 0; gera $1 refaz2.json img_r2 $2 $3 || return 1; mkdir -p img_antes2; for f in img_r2/*.png; do cp -n img/$(basename $f) img_antes2/; cp $f img/; done; true; }
refaz(){ cd /home/user/v$1; [ -f refaz.json ] || return 0; gera $1 refaz.json img_r $2 $3 || return 1; mkdir -p img_antes; for f in img_r/*.png; do cp -n img/$(basename $f) img_antes/; cp $f img/; done; true; }
prof(){ cd /home/user/v$1 && $PY $C/prof.py > /tmp/prof$1.log 2>&1; }
render(){ cd /home/user/v$1 && PRE=veryfast CRF=24 MAXR=10M $PY $C/render.py 2160 r4k $([ $1 = 69 ] && echo 24 || echo 60) >> /tmp/render$1.log 2>&1 && [ -f r4k/video.mp4 ]; }
voz(){ cd /home/user/v$1 && $PY $C/voz2.py $1 /home/user/v$1 "$($PY $C/clipes.py $1)" >> /tmp/voz$1-c.log 2>&1; }
entrega(){ $PY $C/entrega.py $1 >> /tmp/entrega$1.log 2>&1; }
passo i69 gera 69 p.json img 1344 768
passo z69 refaz 69 1344 768
passo p69 prof 69
passo r69 render 69
passo e69 entrega 69
passo v85 voz 85
passo v89 voz 89
for v in 72 85 89; do passo i$v gera $v p.json img 1152 656; passo z$v refaz $v 1152 656; passo y$v refaz2 $v 1152 656; passo p$v prof $v; [ -f /home/user/v$v/pronto ] && passo r$v render $v && [ -f /home/user/feito/r$v ] && passo e$v entrega $v; done
touch /home/user/mestre.sh.fim
