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
