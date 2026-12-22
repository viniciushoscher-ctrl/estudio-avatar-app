# Edição em tela cheia (amostra do 74, 22/12). SÓ usar em outros vídeos depois que o Vinicius aprovar a amostra
Rodar tudo em /tmp/am (caminhos fixos), nesta ordem:
1. voz.py: narração no tom do canal + tempo de cada palavra (voz/, palavras.json).
2. gera.py prompts.json img 1344 768: cenas com FLUX.2-klein-4B na CPU (~90 s cada). Pare a narração antes. Bibliotecas numa pasta à parte (/tmp/imgpkgs2: diffusers, transformers 5, tokenizers 0.23, kernels 0.19.1).
   - Não escreva "realistic hands" em cena sem gente: aparecem mãos soltas. Use "Nobody in the picture".
   - Olhe todas: refiz 9 de 32 (mãos a mais, dois laptops).
3. prof.py: profundidade, para a câmera se mover dentro da foto.
4. audio.py: junta as falas, encurta pausas > 0,34 s (nunca nos clipes do Walt, senão perde a boca). SEQ = ordem das falas.
5. plano.py: lista de cenas, cada uma presa a uma palavra ("n06a:unlock"). shots.json.
6. node fone/quadros.js: telas do iPhone, letreiros e placar em PNG (fone.html e graf.html ficam em fone/, com links apps/ e icones/ para walt/motor-iphone).
7. mix.py: voz, ambiente, efeitos e música. Os números das cenas (i(13) etc.) são os ids do plano: conferir se a lista mudar.
8. QUADROS=5 TODOS=1 python cinema.py 540 q: um quadro de cada cena para conferir. Depois python cinema.py 2160 saida.mp4 ID0 ID1 em 4 processos (3 min de vídeo em ~8 min).
A pasta do projeto recusa arquivo > 500 MB: 4K a 13 Mb/s.
