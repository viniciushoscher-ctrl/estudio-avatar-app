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

- `plano.txt`: uma linha por fala; `palavra: ` prende o plano ao instante em que a palavra é dita.
- Mudou o plano: rodar de novo quadros.js (os cartões são numerados pelo plano).
- Não rodar a narração junto com a geração de imagens: falta memória.
- `config.json`: clipes do Walt (`antes`, `no_lugar`, `abre`; `#palavra` começa o clipe nessa palavra).

Imagens: FLUX.2-klein-4B (Apache 2.0). Efeitos: FSD50K (CC0). Música: "I Can Feel it Coming",
Kevin MacLeod (incompetech.com), CC BY 4.0, com crédito obrigatório na descrição.
