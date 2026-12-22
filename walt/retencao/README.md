# Viradas nos 3 primeiros minutos (regra do Vinicius, 22/12/2026)

Retenção ruim. Regra: nos 3 primeiros minutos o vídeo tem viradas; gancho perto dos 30 s com efeito sonoro + virada.
Referência: canal brasileiro Foco (o modelo adaptado vem de outra conversa; quando chegar, ajustar por cima).

## Como fica marcado no roteiro
No começo da linha (o áudio ignora tags no começo da linha; o painel ignora tags que não conhece):

    [sfx: hit @0:25] [virada: revelação | o diário não é o pior] [w: fala-1637] That diary is number four...

- `sfx` = efeito sonoro que toca no começo da linha. O `@m:ss` é escrito por `viradas.py` (não editar à mão).
- `virada` = tipo da virada | o que vira (em português, para a edição).
- Efeitos permitidos: whoosh, hit, riser, ding, scratch, shutter, heartbeat, buzz, cash, lock, tick, typing, glass, swell.
  Fonte grátis: efeitos da Mixkit (licença free, uso comercial sem crédito) ou gerados; volume -18 dB abaixo da voz, até 1,2 s.

## Conferência
    python3 walt/retencao/viradas.py 60 61 ...
Regrava os segundos, imprime a tabela e dá AVISO se: 1ª virada fora de 0:25–0:40; menos de 4 viradas até 3:00;
buraco de mais de 60 s sem virada; virada sem efeito; vídeo com menos de 30 min.

## Regras de escrita
- Walt abre falando direto para a câmera; a 1ª virada cai no fim do gancho (~0:25–0:35).
- Virada é verdadeira: o vídeo entrega o que ela promete (conferir na parte do roteiro citada).
- Não repetir a fórmula: cada vídeo abre com um tipo diferente (revelação, culpa trocada, resposta honesta,
  conselho invertido, erro de ordem, paradoxo, vilão inesperado, dinheiro, mito derrubado, você foi comprado,
  segredo simples, confissão, ninguém abre, permissão para ignorar, o alvo não é o celular...).
- Depois de mexer no roteiro: `recapitula.py` (capítulos do youtube.md) e `broll_tabela.py` (cenas do broll.md).
- Os scripts vNN.py guardam o que foi trocado em cada abertura (60–74).
