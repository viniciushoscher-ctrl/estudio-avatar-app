# Walt: vídeos de 30+ minutos (22/12/2026)

Regra do Vinicius (22/12): todo vídeo, de todos os canais, com no mínimo 30 minutos.

## Formato
- Título e thumb da parasita da 1ª parte (o original de 1M+ views). A 1ª parte entrega exatamente o que o título promete, nos primeiros ~9 min.
- Gancho de ~1 min do Walt + uma fala que lista as partes ("o guia completo, cerca de meia hora, capítulos na descrição").
- 4 ou 5 partes de 5–10 min, cada uma com gancho próprio, passo a passo e um resumo no fim (o espectador pode entrar e sair).
- No fim de cada parte, uma fala do Walt que anuncia a próxima (laço aberto, segura quem assiste).
- QR da apostila só na parte 1 (~2 min); quadro da apostila só na parte 2 (~meio do vídeo); fecho único no fim.
- 25–45 capítulos na descrição (vira índice e ajuda o YouTube a pôr anúncios no meio).
- Duração pela voz real do Walt (0,384 s/palavra + 0,45 s por linha, medido no vídeo 20).

## Os 9 vídeos (todas as telas validadas, painel.py sem AVISO)
| Vídeo | Título | Partes (roteiros) | Duração | Walt na tela | RunPod (Walt) |
|---|---|---|---|---|---|
| 64 | How to Reset iPhone to Factory Settings (Seniors Edition) | 31, 29, 28, 30 | 39:44 | 554 s | ~US$7,0 |
| 65 | iPhone 17 - First 13 Things To Do! (Seniors Edition) | 53, 20, 46, 40, 45 | 33:25 | 475 s | ~US$6,0 |
| 60 | 7 iPhone Settings You Need To Turn Off Now (Seniors Edition) | 49, 57, 56, 26 | 34:45 | 482 s | ~US$6,1 |
| 62 | iPhone Users Over 60: Turn This OFF Immediately! (your phone is listening) | 51, 25, 21, 35 | 36:02 | 532 s | ~US$6,8 |
| 61 | 13 iPhone Settings You Should Change Now! (Seniors Edition) | 50, 22, 34, 47, 39 | 36:23 | 521 s | ~US$6,6 |
| 63 | iOS 27 Settings You NEED To Turn Off NOW! (Seniors Edition) | 52, 42, 36, 32, 33 | 38:39 | 477 s | ~US$6,1 |
| 66 | 15 Signs Someone Is TRACKING Your iPhone & How To Stop It (Seniors Edition) | 54, 24, 44, 38, 43 | 34:48 | 487 s | ~US$6,2 |
| 67 | Your iPhone Is Tracking You And Listening - TURN THIS OFF (Seniors Edition) | 55, 19, 27, 37 | 34:00 | 473 s | ~US$6,0 |
| 68 | If You Fell Right Now, Would Your iPhone Get You Help in Time? | 18, 17, 13, 23 | 39:59 | 542 s | ~US$6,9 |

Sobram como reserva: 41 (conta do celular) e 48 (álbum de Natal).

## 13, 17 e 18
Os MP4 prontos só existiam na Release do GitHub (bloqueado). No computador há só o áudio (v13 10:16, v17 10:36, v18 10:01 = 30:53), sem o vídeo do Walt. Juntos dariam 30:53, no limite. Por isso entram no vídeo 68 com o 23, cortando aberturas e fins repetidos: 39:59.

## Voz sem GitHub
- Grátis: Kaggle (30 h de GPU por semana) ou Colab grátis rodando o mesmo Qwen3-TTS. Precisa de uma conta Kaggle criada por você.
- Pago, junto com o Walt: no mesmo pod da RunPod (4090), cerca de 1 h por vídeo, ~US$0,70 cada, ~US$6 os 9.
- O computador (i5 sem NVIDIA, 8 GB) não aguenta.

## Custo na RunPod (estimado)
Base: US$1,90 por ~150 s de Walt na tela (teto US$2,40). Os longos têm ~470–550 s de Walt.
- Walt dos 9 vídeos: ~US$57 (teto ~US$73). Com a voz no mesmo pod: ~US$63 (teto ~US$80).
- Teste com os 2 primeiros (64 e 65): ~US$14 (teto ~US$18).

## Calendário (se a RunPod for liberada hoje, 22/12)
Um vídeo longo a cada 2 dias, 10h de NY:
24/12 vídeo 64 (Reset, Natal) · 26/12 vídeo 65 (iPhone novo) · 28/12 vídeo 60 · 30/12 vídeo 62 · 01/01 vídeo 61 · 03/01 vídeo 63 · 05/01 vídeo 66 · 07/01 vídeo 67 · 09/01 vídeo 68.
Cada dia sem liberação empurra tudo um dia.

## Como montar e conferir
- Specs: walt/longos/L01–L09.json (L01=60 … L09=68). Montar: `python3 walt/longos/montar_longo.py walt/longos/L05.json`, depois `cd walt/motor-iphone && python3 painel.py 64` e `python3 walt/longos/youtube_longo.py walt/longos/L05.json`.
- Textos novos do Walt (aberturas e pontes): walt/longos/specs.py (L02–L09), L01.json e L05.json.
