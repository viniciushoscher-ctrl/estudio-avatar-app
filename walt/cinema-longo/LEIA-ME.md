# Vídeo longo no padrão "cinema" (amostra nova do 74, aprovada em 22/12)

Tudo sai de um texto por vídeo, `walt/videoNN/cenas.txt`: cada fala do roteiro ganha uma ou mais cenas em tela cheia
(imagem, celular, clipe do Walt, lista, placar, número, carimbo), com o letreiro e a palavra em que a cena entra.
A linguagem está no começo de `plano.py`; exemplos prontos: 61 (dia claro), 63 (filme, luz de fim de tarde), 78 (detetive dos anos 70), 80 (tarde de outono).
O bloco `[estilo]` muda a cara do vídeo inteiro; `[imagens]`, `[listas]`, `[sons]` e `[musicas]` completam.

O cartão do QR entra 0,9 s depois do começo do clipe e deve ficar de 6 a 8 s; o QR vai perto de 2:00.

Ordem (T = pasta de trabalho fora do repositório, KIT = pasta com sfx/ e mus/):

1. `python3 plano.py NN` confere tudo; `python3 gatilhos.py NN` acerta as palavras repetidas.
2. `./imagens.sh NN T/img`: imagens com FLUX.2-klein (Apache 2.0) na CPU, 1 a 2 min cada. Retoma sozinho. Com `vert_` no nome sai em pé. Não rodar com narração.
3. `python som.py NN T`: tempos de cada palavra, voz final, legenda .srt.
4. O bloco `[fotos]` do cenas.txt põe fotos nas telas (FaceTime, foto aberta). `python telas.py NN T` e `node telas.js T k 4` (k de 0 a 3, juntos): telas do iPhone.
   No roteiro.txt, prenda cada toque à palavra falada: `[a: tap General @General]` (`@palavra#1` = segunda vez que ela aparece). Sem isso o toque cai no começo da fala e a tela não acompanha a voz.
5. `python grafs.py NN T` e `node grafs.js T`: letreiros. Refaz só o que mudou.
6. `python prof.py T`: profundidade das imagens, para o movimento de câmera.
7. `python mix.py NN T KIT`: voz, ambiente, efeitos e música, a -14 LUFS.
8. Conferir quadros: `QUADROS=.6 python cinema.py T 540 T/q 0 20`. Olhe TODAS as cenas antes do final.
9. `python rende.py T 4`: 4K em pedaços, continua de onde parou. `python entrega.py NN T destino`: confere, faz a cópia 1080p e corta o 4K em partes de menos de 500 MB. `python creditos.py NN`: crédito das músicas.
10. Capítulos: `TEMPOS=T/tempos.json DURACAO=seg python ../montagem/capitulos_partes.py NN --gravar`.

Sons: FSD50K, só os CC0. Músicas: Kevin MacLeod (incompetech.com), CC BY 4.0, com crédito na descrição.
Mídia não entra no repositório. `capa.png` é a capa da apostila, copiada da pasta do projeto.

Depois de mudar cenas.txt ou uma tela: `./refaz.sh NN`. telas.js só refotografa cena que mudou de horário: se mudou só o desenho da tela, tire antes pasta/fr/fID.json.

## Pedido de inscrição (perto de 5:00)
Copie `sub-N.mp4`, `sub-N.srt`, `sub-N-voz.wav` e `sub-N-clique.wav` (pasta producao/ferramentas/pedido-inscricao) para `pasta/ins/` e ponha no cenas.txt, depois de uma fala que fecha um assunto: `23+ . sub sub-3`. O clipe entra inteiro num quadro exato; voz, clique, legenda e tempos seguintes se ajustam sozinhos.

## QR
Usar sempre com "+" (`13+ . qr v05/fala-029`): sem o "+" ele fica pouco mais de 1 s na tela.

## Tela do iPhone certa para a fala
O celular fica na última tela aberta. Toda fala com `fone` precisa abrir a sua: `[a: go tela]` no começo e `[a: corta tela @palavra]` para trocar no meio (corte seco). Conferir todas as cenas `fone` em folha antes do 4K.

## Trecho de correção curto (sem refazer o vídeo)
Exemplo pronto: `walt/video63b` (duas falas e telas próprias em `telas/v63b.json`). Rode som, telas, grafs e cinema.py só nessas cenas; o encaixe entra no começo de uma cena do plano original (`ini`). Se esse ponto não for quadro-chave, refaça com cinema.py as cenas vizinhas até os quadros-chave.
iOS 27: Text Size, Bold Text, Display Zoom e Liquid Glass ficam em Settings > Appearance. Telas `settings27`, `appearance27` e `liquidglass27`; `[a: arrasta Barra @palavra]` desliza a barra.

## Fotos de verdade nas telas e pedido de inscrição no lugar da fala (vídeo 95)
- Tela com miniaturas do álbum: no html da tela, `background:url(FOTOS/nome.png)`; o telas.py troca FOTOS/ pela pasta de imagens do vídeo. Exemplo que gera 50 telas do app Fotos, busca, lixeira e Mensagens: `walt/video95/telas95.py` (rodar de novo depois de mudar).
- `24 . sub sub-6`: quando o roteiro já traz o texto do clipe, o clipe entra no lugar da fala (com `24+` ele entra depois dela).

## Novidades do vídeo 112 (zapeando canais)
- `neve img`: tela cheia de chuvisco de TV, com o som (a imagem só serve de fundo para o que vem depois).
- Letreiro que começa com `<i>CHANNEL ONE</i>` (até TEN): a cena entra com 9 quadros de chuvisco, clique, e o número do canal em verde no alto.
- `img nome in pisca`: a luz azul da imagem acende e apaga.
- Cena de foto com mais de 6,2 s corta sozinha para mais perto no meio (menos as de `[desenhos]`).
- `gera.py`: `TAM=1168x656 REFALT=384` faz a imagem em ~77 s em vez de ~200 s; `retocaNN.py` do vídeo conserta o que saiu com defeito.
- `[estilos]`: `nw = ...` troca o estilo das imagens `nw_*` e `w_nw_*`. `[desenhos]`: nomes das imagens feitas por script (telas de TV, em `video112/tvs112.py`), que o `gera.py` não faz.
- `[sons]`: `imagem = programa -22` toca uma campainha de programa de auditório, feita por conta.
