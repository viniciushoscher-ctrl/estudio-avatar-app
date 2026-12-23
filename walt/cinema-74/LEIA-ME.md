# Vídeo 74 completo (30:20, 507 cenas) no padrão aprovado em 22/12

Feito a partir da amostra de 3 minutos (walt/cinema). Para vídeos novos use `walt/cinema-longo` (um cenas.txt por vídeo).
Tudo roda em /tmp/am2: `audio.py` (falas, clipes do Walt, tempo de cada palavra) → `gera.py p74.json img 1344 768` → `prof.py`
→ `plano2.py` (cenas, shots.json) → `node fone/quadros.js` → `mix.py` → `QUADROS=999 TODOS=1 python cinema.py 540 st` (um quadro por cena)
→ `lote.sh` (4K em blocos de 45 s; depois de uma queda é só rodar de novo).

- `nota.py` escreve os seis passos de verdade no papel da geladeira: o modelo de imagem não sabe escrever.
- Ver TODAS as cenas em folhas de contato antes do 4K. Erros achados: homem com três mãos ou dois telefones, ajuste "Off" depois de já ligado.
- 4K a ~16 Mb/s: a pasta do projeto recusa arquivo acima de 500 MB, guardar em blocos.
- Imagens, sons e músicas não entram no repositório. Músicas de Kevin MacLeod pedem crédito na descrição.
