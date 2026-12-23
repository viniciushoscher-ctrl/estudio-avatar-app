# Vídeo 92, pronto para narrar e gerar imagens

Título: The Hidden iPhone Menu Every Senior Should Know. Identidade: voo de avião (cartão de embarque por capítulo, 24 botões redondos, cor de destaque #63d4ff).

O que já existe
- `roteiro.txt`: 126 linhas (a linha 9 é clipe do Walt), já SEM a fala antiga de inscrição. É a numeração usada por `plano.py`. Narrar esta versão, não a de walt/video92.
- `plano.py`: 489 cenas com média de 3,7 s, cada uma presa a uma frase; clipes do Walt em `ANTES` e `LUGAR` (a chave "antes" do montagem.json está superada).
- `prompts.py`: 169 imagens (FLUX.2 klein, 1344x768). As `w_*` usam a foto oficial do Walt como referência.
- `telas.py`: Central de Controle do iPhone (desenhada em `../../cc.py`) mudando na hora da fala. Lê `eventos-v92.json` do `painel.py 92 --pecas pecas.json` e grava `eventos.json`.
- `../../fone/graf.html` ganhou os quadros `bordo` (cartão de embarque) e `botoes` (os 24); `quadros2.js` lê a cor em `cor.txt`.

Ordem: narrar; voz2.py (NARRA=pasta da narração, se ela não estiver na pasta do projeto) com os clipes de ANTES e LUGAR; prompts.py e gera.py; prof.py; plano.py; painel.py; telas.py; quadros2.js; mix2.py; cinema2.py; render.sh.
Depois do render: kit de inscrição sub-3 com encaixa.py, na troca de assunto perto de 5:44 (antes da linha 27).
Testado com tempos simulados: todas as âncoras batem e as telas foram olhadas. Falta conferir com a voz real.
Músicas pensadas: Airport_Lounge, Bossa_Antigua, Carefree, Life_of_Riley, Local_Forecast_-_Elevator (Kevin MacLeod, crédito obrigatório). Conferir no aparelho: lista em producao/fila-roteiros.md.
