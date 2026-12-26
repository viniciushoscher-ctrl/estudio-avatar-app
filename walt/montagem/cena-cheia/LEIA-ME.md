# Vídeo longo em cena cheia (66, 67, 81 e 82)

Padrão da amostra aprovada do 74: Walt abre falando e volta muitas vezes, imagem em tela
cheia sempre, plano novo a cada 3 s em média, iPhone grande com zoom no ajuste.
Tudo roda na CPU, sem custo. Rodar de dentro da pasta do vídeo, com a pasta `nucleo` ao lado.

| Passo | Comando | Sai |
|---|---|---|
| voz | `python ../nucleo/voz.py NN` | voz/, palavras.json |
| trilha de voz | `python ../nucleo/audio.py NN` | voz.wav, tempos.json |
| planos | `python ../nucleo/plano.py NN` | shots.json, eventos.json e avisos |
| telas do iPhone | `node ../nucleo/motor.js 0 1` | fr/m*.png |
| letreiros e cartões | `node ../nucleo/quadros.js` | fr/t, c, f |
| imagens | `python est.py && python ../nucleo/gera.py p.json img 1152 656` | img/ |
| profundidade | `python ../nucleo/prof.py` | prof/ |
| som | `python ../nucleo/mix.py NN` | mix.wav (-14 LUFS) |
| vídeo | `python ../nucleo/cinema.py 2160 saida.mp4 ID0 ID1` | trecho em 4K |

- `plano.txt`: uma linha por fala; `palavra: ` prende o plano ao instante em que a palavra é dita. `s nome` abre capítulo com a animação seq/nome.mp4.
- Mudou o plano: rodar de novo quadros.js (os cartões são numerados pelo plano).
- Não rodar a narração junto com a geração de imagens: falta memória.
- `config.json`: clipes do Walt (`antes`, `no_lugar`, `abre`; `#palavra` começa o clipe nessa palavra, `#a~b` vai de uma palavra até antes da outra).

Imagens: FLUX.2-klein-4B (Apache 2.0). Efeitos: FSD50K (CC0). Música: "I Can Feel it Coming",
Kevin MacLeod (incompetech.com), CC BY 4.0, com crédito obrigatório na descrição.

## Conferir as telas do iPhone contra a fala
1. `python ../nucleo/telas_folha.py /tmp/folhas` monta folhas com a tela de cada trecho e a fala embaixo. Tela parada, fora de hora ou diferente do que a fala diz aparece na hora.
2. `ajuste.json` na pasta do vídeo corrige os tempos sem mexer no motor. Chaves: `limpa` ([[t0,t1]] apaga os eventos do intervalo), `mapa` ([t0,t1,n0,n1] leva os eventos para outro intervalo), `poe` ([t,op,tela,destaque] acrescenta) e `tira`.
3. `telas_extra.json` traz telas próprias do vídeo e substitui as de mesmo nome. Exemplo de gerador: `v81/telas81.py` (menus de segurar o dedo, Central de Controle, tela bloqueada, câmera, Safari).
4. `node ../nucleo/ver_telas.js` fotografa todas as telas de `telas_extra.json` em /tmp/vt.
5. Depois de mudar, tire de `fr/` os `m*` antigos, rode `plano.py`, `motor.js` e `quadros.js` de novo e confira as folhas.

## Do plano à cópia de aprovação, sem parar
`bash cadeia.sh NN "imagem1 imagem2"` espera a fila de imagens, refaz as citadas, calcula a profundidade, renderiza o 4K e fecha a cópia 720p (`leve.sh`). Tudo retoma de onde parou. O 4K só sobe para a pasta (`partes.sh`) depois de aprovado. O QR code precisa ficar de 6 a 8 s seguidos: use `q` em trechos vizinhos (`cont` evita o piscar entre eles).

## QR perto dos 2 minutos (regra)
O cartão do QR entra entre 2:00 e 2:30 e fica de 6 a 8 s. Já escreva o roteiro assim. Num vídeo com o som pronto, `python muda_qr.py P A B [QR0]` move a fala e o cartão para o instante P sem gerar nada de novo (ver o cabeçalho). Depois rode mix.py, entrega.py, render.py (só refaz os blocos mudados) e leve.sh. Não rode plano.py nem audio.py de novo depois dele sem repetir a mudança.

## Encaixar um trecho num vídeo já montado
`python insere.py T0 trecho.wav trecho.mp4|planos.json "texto"` abre espaço em T0 (início de um plano) e encaixa um trecho pronto, como o pedido de inscrição de ferramentas/pedido-inscricao, ou uma fala nova sobre imagens que já existem. Só o bloco cortado e o novo são renderizados. Com vários trechos, comece pelo mais tarde. Depois: quadros.js com os ids novos (se houver letreiro), mix.py, entrega.py, render.py e leve.sh.

`python poe_linhas.py NN novas.json` acrescenta falas a um roteiro já narrado (lista de [linha anterior, "[tags] texto", "plano"]) e renumera roteiro, plano, listas e áudios. Depois: narrar só as novas, voz.py, audio.py e plano.py. Ritmo real da voz: cerca de 0,31 s por palavra, então 30 minutos pedem perto de 5.600 palavras.

Pouco disco: o quadro com disco cheio some sem erro; confira se o número de fr/m*.png bate com os planos.

## Antes de calcular a profundidade
`python ../nucleo/borda.py corta` tira a moldura clara de foto impressa que algumas imagens trazem. Desenhos nossos (mostradores, relógios) não levam profundidade: apague o arquivo deles em prof/.
Para conferir tudo antes do 4K: `render.py NN 540` fica pronto em ~6 min e mostra letreiro por letreiro.
