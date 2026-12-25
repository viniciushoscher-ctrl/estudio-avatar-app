# cinema-falas: vídeo longo do Walt com o tempo de cada palavra

Entrada: `walt/videoNN/roteiro.txt`, `cenas.txt` (cenas por fala, com letreiro e a palavra em que entra), `cinema.json` (clipes do Walt, partes, músicas, placares) e as falas em `producao/videoNN/linhas`. Pasta de trabalho: `~/amNN` (`TRAB` muda).

Ordem, uma coisa pesada por vez:
1. `voz.py NN` (tom, ritmo e tempo de cada palavra) → `trilha.py NN`
2. `cd ../motor-iphone && python painel.py NN --pecas ~/amNN/pecas.json`
3. `plano.py NN` → `confere_cenas.py NN` e `confere_walt.py NN` (clipe que congelaria)
4. `node telas.js ~/amNN ../motor-iphone/eventos-vNN.json 0 1` (`IDS=3,8` refaz só essas; o desenho fica em cache pelo texto: mudou o html, apague o PNG)
5. `gerador.sh NN` (imagens de `prompts.json`) → `profundidade.py NN`
6. `som.py NN`, `legenda.py NN saida.srt`, `capitulos.py NN`
7. `FOTOS=pasta montar.py NN 540 x 0 145` em 4 faixas → `folhas.sh NN`: olhar TODAS as cenas
8. `finaliza.sh NN`: 4K em pedaços que retomam, cópia leve de ~250 MB na pasta do projeto; `ENVIA4K=1` manda o 4K depois da aprovação
9. `guarda_img.py NN` (imagens em jpg para remontar)

Ajustes à mão no plano ficam em `walt/videoNN/ajustes.py` (rodar depois do `plano.py`).

O que olhar nas folhas: tela do iPhone que não tem a ver com a fala (trocar por imagem), letreiro que ficou pequeno por ser comprido, Walt parado no fim do clipe, conversa com letra miúda.

## Trecho novo dentro de um vídeo pronto (video79a, video86a)
Sem renderizar o vídeo de novo: uma pasta `videoNNa` só com as falas do trecho e, em cinema.json, `"encaixe"` com `video` (o original), `de`/`ate` (segundos do original onde o trecho entra e onde o original volta, sempre no começo de uma cena), `inicio`/`fim` (silêncio antes da primeira fala e depois da última), `troca` (segundo em que a música passa do compasso da entrada para o da volta) e, se preciso, `base` (volume da música). As falas já narradas vêm de amNN/voz e amNN/palavras.json. O som sai com a música no mesmo compasso do original nas duas emendas.
