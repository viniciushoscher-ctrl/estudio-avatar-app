# Vídeo longo no padrão "cinema" (amostra nova do 74, aprovada em 22/12)

Tudo sai de um texto por vídeo, `walt/videoNN/cenas.txt`: cada fala do roteiro ganha uma ou mais cenas em tela cheia
(imagem, celular, clipe do Walt, lista, placar, número, carimbo), com o letreiro e a palavra em que a cena entra.
A linguagem está no começo de `plano.py`; exemplos prontos: 61 (dia claro), 63 (filme, luz de fim de tarde), 78 (detetive dos anos 70), 80 (tarde de outono).
O bloco `[estilo]` muda a cara do vídeo inteiro; `[imagens]`, `[listas]`, `[sons]` e `[musicas]` completam.

Ordem (T = pasta de trabalho fora do repositório, KIT = pasta com sfx/ e mus/):

1. `python3 plano.py NN` confere tudo; `python3 gatilhos.py NN` acerta as palavras repetidas.
2. `python gera.py NN T/img`: imagens com FLUX.2-klein (Apache 2.0) na CPU, ~100 s cada, ~130 s as do Walt. Retoma sozinho. Não rodar com narração.
3. `python som.py NN T`: tempos de cada palavra, voz final, legenda .srt.
4. `python telas.py NN T` e `node telas.js T 0 1`: telas do iPhone. No roteiro.txt, prenda cada toque à palavra falada: `[a: tap General @General]` (`@palavra#1` = segunda vez que ela aparece). Sem isso o toque cai no começo da fala e a tela não acompanha a voz.
5. `python grafs.py NN T` e `node grafs.js T`: letreiros. Refaz só o que mudou.
6. `python prof.py T`: profundidade das imagens, para o movimento de câmera.
7. `python mix.py NN T KIT`: voz, ambiente, efeitos e música, a -14 LUFS.
8. Conferir quadros: `QUADROS=.6 python cinema.py T 540 T/q 0 20`. Final: `python cinema.py T 2160 saida.mp4 id0 id1`, em partes.

Sons: FSD50K, só os CC0. Músicas: Kevin MacLeod (incompetech.com), CC BY 4.0, com crédito na descrição.
Mídia não entra no repositório. `capa.png` é a capa da apostila, copiada da pasta do projeto.

## Pedido de inscrição (perto de 5:00)
Copie `sub-N.mp4`, `sub-N.srt`, `sub-N-voz.wav` e `sub-N-clique.wav` (pasta producao/ferramentas/pedido-inscricao) para `pasta/ins/` e ponha no cenas.txt, depois de uma fala que fecha um assunto: `23+ . sub sub-3`. O clipe entra inteiro num quadro exato; voz, clique, legenda e tempos seguintes se ajustam sozinhos.

## QR
Usar sempre com "+" (`13+ . qr v05/fala-029`): sem o "+" ele fica pouco mais de 1 s na tela.

## Tela do iPhone certa para a fala
O celular fica na última tela aberta. Toda fala com `fone` precisa abrir a sua: `[a: go tela]` no começo e `[a: corta tela @palavra]` para trocar no meio (corte seco). Conferir todas as cenas `fone` em folha antes do 4K.
