# Pedido de inscrição do Walt (perto de 5:00)

Seis pedidos diferentes, com a voz aprovada, em 4K (3840x2160, 25 q/s), já com som.
Uma variação por vídeo. Não repetir a mesma em dias seguidos.

| Clipe | Duração | Ideia | Clique em | Reservado para |
|---|---|---|---|---|
| sub-1.mp4 | 12,36 s | "Uma liçãozinha": olhar embaixo do vídeo e tocar | 6,77 s | 82 |
| sub-2.mp4 | 13,40 s | "Ache a minha foto", tela escura | 9,52 s | 88 |
| sub-3.mp4 | 15,72 s | Um, dois, três, com números gigantes | 11,26 s | 84 |
| sub-4.mp4 | 13,76 s | Para quem vê na TV, com controle remoto | 11,26 s | 89 |
| sub-5.mp4 | 14,80 s | "Não custa nada" | 9,58 s | 80 |
| sub-6.mp4 | 16,28 s | Teste do antes e depois | ver marcas.json | 81 |

Cada um tem `sub-N.srt`. Em `som/`: voz e clique separados (`sub-N-voz.wav`, `sub-N-clique.wav`), começando no zero do clipe.

## Vídeo ainda em montagem
1. Ponha o clipe inteiro perto de 5:00, numa troca de assunto, num corte de cena, depois do QR.
2. Voz já está em -17 LUFS, no tom e no ritmo do canal: não mexer no tom nem na velocidade.
3. A música do vídeo segue por baixo, no mesmo volume do resto. Se usar a mixagem de vocês, use os dois wav separados.
4. Tudo o que vem depois anda a duração do clipe: imagem, som, legenda e capítulos (e o QR, se vier depois).
5. Sem outro pedido de inscrição logo antes ou logo depois. Um lembrete curto após 15 min pode ficar.

## Vídeo já pronto
`python3 codigo/encaixa.py VIDEO.mp4 VIDEO.srt N SAIDA.mp4 --em 4:53 --texto youtube.md --musica MUSICA.wav`
Copia a imagem sem gerar de novo, encaixa num quadro-chave que caia numa pausa, e entrega legenda e capítulos corrigidos. O original não muda. Precisa de espaço livre igual ao tamanho do vídeo (umas 2,3 GB). Leia as frases "antes" e "depois" que ele mostra: se não for troca de assunto, passe outra hora em `--em`. Sem `--musica`, a música para durante o clipe. Só foi testado com 4K H.264 High, 25 q/s, x264.

## Fatos e licenças
- Passos conferidos na Ajuda do YouTube: https://support.google.com/youtube/answer/4489286 e, na TV, https://support.google.com/youtube/answer/7583931
- Inscrever-se exige estar conectado a uma conta do Google; na TV os botões variam um pouco entre aparelhos.
- Clique: FSD50K / Freesound 428634, CC0 (sem crédito obrigatório). O resto foi feito por nós.

## Falas
1. Let me show you one little button. Look right under this video. See the word Subscribe? Put one finger on it, and tap once. There. Now it says Subscribed. That's the whole lesson, and it's free.
2. Can you find my picture? It's the small, round one, just below the video. On that same line there's a button, and it says Subscribe. Tap it one time. When the word changes to Subscribed, you did it right.
3. This takes three seconds. One. Look under the video. Two. Find the button that says Subscribe. It's black, or it's white if your screen is dark. Three. Touch it. That's all. You just told YouTube you'd like to see more from me.
4. If you're watching on the big TV, pick up the remote. Press the down arrow. If nothing shows up, press the up arrow. You'll see the word Subscribe. Move to it, and press the button in the middle. Now it says Subscribed.
5. Some folks think Subscribe means you have to pay. It doesn't. On this channel it costs nothing, not one penny. Tap the Subscribe button, right under the video. The word turns into Subscribed. And you can take it back any time you like.
6. Before we go on, here's a tiny test. This is the button before you touch it. Subscribe. And this is the same button after. Subscribed. Now check yours, right under the video. If it still says Subscribe, give it one tap.
