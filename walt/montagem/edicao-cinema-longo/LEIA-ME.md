# Edição em tela cheia para vídeos longos (69, 72, 85 e 89)

Variação do padrão aprovado em 22/12 para vídeos de 30 minutos ou mais. Só código e textos: mídia fica fora do repositório.

Uma pasta de trabalho por vídeo (`vNN/`), com `planoNN.py` e `promptsNN.py` copiados como `plano.py` e `prompts.py`.

1. `voz2.py NN WD clipes` confere a voz e marca o tempo de cada palavra (`clipes.py NN` lista os clipes do Walt do plano).
2. `seco.py NN` testa as âncoras do plano sem a voz.
3. `plano.py` grava `voz.wav`, `tempos.json`, `shots.json` e `pecas.json`.
4. `../../motor-iphone/painel.py NN` gera os eventos do iPhone; o primeiro `show` entra 2 s antes para a tela não abrir preta.
5. `quadros2.js` fotografa telas e gráficos; `gera.py` gera as imagens; `prof.py` calcula a profundidade.
6. `mix2.py NN musica1,musica2` mistura voz, efeitos e música (Kevin MacLeod, CC BY 4.0: crédito obrigatório na descrição).
7. `cinema2.py ALTURA saida ID0 ID1` renderiza um trecho.

Gere as imagens sozinhas: narração ou render ao mesmo tempo deixa cada uma duas vezes mais lenta.

## Encaixar falas novas num vídeo já montado
1. Escreva `encaixes.py` na pasta do vídeo (exemplo: `encaixes89.py`): ponto de corte (início de uma cena), falas ou clipe pronto, e as cenas.
2. Falas novas: grave com `narrar_lote.py` e trate com `voz_enc.py PASTA chave=arquivo.wav=texto`.
3. `encaixa.py NN` anda tempos, cenas, som e eventos (os originais ficam em `base/`); depois `quadros2.js` só com os ids novos.
4. `blocos.py NN` refaz só os blocos cortados e escreve a lista; depois `mix2.py`, `capitulos.py` e `entrega.py`.
