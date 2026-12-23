# folhas.sh NN : quadro de cada corte (540p) e folhas de 56
V=$1; cd /home/user/am$V; N=$(python3 -c "import json;print(len(json.load(open('shots.json'))))"); T=$((N/3)); 
for p in "0 $((T-1))" "$T $((2*T-1))" "$((2*T)) $((N-1))"; do set -- $p; QUADROS=1 TODOS=1 OPENCV_LOG_LEVEL=ERROR ../venv/bin/python cinema_l.py 540 chk $1 $2 > /tmp/chk$V-$1.log 2>&1 & done; wait; cat /tmp/chk$V-*.log | sort | uniq -c
rm -f /tmp/s$V-*; ls chk/*.jpg | split -l 56 - /tmp/s$V-; for f in /tmp/s$V-a?; do ../venv/bin/python ../folha.py $f.jpg 8 250 $(cat $f); done; ls /tmp/s$V-*.jpg; echo FOLHAS
