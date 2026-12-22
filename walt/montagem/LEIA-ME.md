# Vídeo do Walt sem Walt novo na câmera (modelo do 74)

Narração na CPU + clipes genéricos do Walt que já existem + cenas Mixkit + telas do iPhone + efeitos.
Tudo de graça, nada de RunPod, nada de GitHub Actions para mídia (o repo antigo foi bloqueado por isso).

## Onde está cada coisa (fora do repo, que é público)
- Vozes de referência: `/mnt/project-files/canal-walt/producao/vozes/` (walt-c.wav/.txt, walt-b.wav/.txt, walt-aprovada-longa.wav). Copie os .wav para `vozes/` do repo (o .gitignore já ignora *.wav). Nunca faça commit deles.
- Clipes do Walt 4K: `/mnt/project-files/canal-walt/walt-clipes-videos-4-a-8/vNN/fala-NNN-4k.mp4`, textos em `falas-texto.tsv`. Lista dos 37 genéricos: `canal-walt/videos/formatos-ate-15-01/proposta-trechos-genericos.md`.
- Efeitos: `/mnt/project-files/canal-walt/sfx/*.wav` (whoosh, hit, riser, ding, scratch, shutter, heartbeat, buzz, cash, lock, tick, typing, glass, swell).
- QR: `/mnt/project-files/canal-walt/qr-card-4k.png`.
- Cenas já conferidas (licença videoFree): `/mnt/project-files/canal-walt/producao/cenas/` + `indice.tsv` (id, nome, página, licença). Olhe ali ANTES de pedir à Mixkit.

## 1. Instalar (uma vez por máquina, ~10 min)
```bash
python3 -m venv /tmp/tts && . /tmp/tts/bin/activate
pip install torch==2.16.0 --index-url https://download.pytorch.org/whl/cpu
pip install qwen-tts==0.1.1 transformers==4.57.3 accelerate==1.12.0 soundfile librosa faster-whisper==1.2.1 speechbrain==1.1.2
apt-get install -y ffmpeg          # precisa do filtro rubberband (ffmpeg -filters | grep rubberband)
cp /mnt/project-files/canal-walt/producao/vozes/*.wav vozes/
```
Modelo: `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (baixa sozinho do Hugging Face na 1ª vez), float32, CPU, semente 1 (fixa no script).

## 2. Narrar (CPU, uma linha = um wav)
```bash
cd <repo>; . /tmp/tts/bin/activate
OUT=/mnt/project-files/canal-walt/narracao/vNN/linhas
VOZ=walt-c VOZ_MISTURA=walt-b:0.5 CLIPES=1 python motor/voz_hiroshi.py walt/videoNN/roteiro.txt $OUT
# só algumas linhas (refação):  LINHAS="3 17 40" VOZ=... (mesmo comando)
```
- Medido no 74 (4 CPUs): ~1 min de CPU por linha, ~2 h 10 min para 130 linhas (cerca de 4x o tempo real). Rode com `nohup` e um script que pule os fala-NNN.wav já prontos (ex.: /tmp/roda74.sh no texto do PR), porque o processo pode cair.
- O arquivo sai cru. Tom -0,7 st e ritmo 0,88 entram na montagem (montar_b.py, etapa audio). Não aplique duas vezes.
- O roteiro é lido UMA vez no início. Se você mudar linhas no meio da narração, a numeração dos arquivos é a do roteiro antigo: renomeie depois.

## 3. Conferir a voz
```bash
NT=2 python walt/montagem/confere.py NN            # todas; ou: confere.py NN 3 17 40
```
Grava `narracao/vNN/confere.json` e imprime "refazer: ...". Limites: transcrição (faster-whisper small.en) ≥ 0,90 de semelhança com o roteiro e voz (ECAPA contra walt-aprovada-longa.wav) ≥ 0,72. Refaça só essas linhas com LINHAS=... e confira de novo. No 74 a voz deu 0,81–0,83 e os clipes genéricos do Walt 0,75–0,80: combinam.

## 4. Cenas em vídeo (Mixkit)
- A Mixkit bloqueia (verificação Cloudflare) depois de ~20 páginas seguidas do mesmo endereço, mesmo a 6 s. NUNCA tente passar pela verificação: o script espera.
- Uma busca por máquina de cada vez, devagar: `cd walt/broll; PAUSA=30 ESPERAS=20 ESPERA=1800 MAXV=40 python3 pool.py NN`. Ele busca ~17 temas amplos, escolhe por nome, confere a licença só dos escolhidos (no máximo MAXV) e reusa um conferido longe (12+ cenas) quando passa do limite. Grava `walt/videoNN/broll.json` e baixa em `walt/videoNN/broll/`.
- Depois copie os clipes novos para `canal-walt/producao/cenas/` e acrescente ao `indice.tsv` (id, nome, página, licença).
- Licença: só `videoFree` (uso comercial e YouTube, sem crédito). A "Restricted" é só uso pessoal: não serve.

## 5. Montar e exportar
Crie `walt/videoNN/montagem.json` (exemplo: video74/montagem.json):
- `antes`: {linha: [clipes do Walt que tocam antes dela]}; `no_lugar`: {linha: [clipes que substituem a narração da linha]} (QR, pedido de comentário, despedida).
- `qr_em`: clipes que mostram o cartão do QR em tela cheia (6–8 s, perto dos 2 min).
- `cenas_busca`: {linha: "busca"} para linhas narradas sem [b:] e fora das telas do iPhone (abertura e final).
```bash
python walt/montagem/montar_b.py NN audio    # voz pós-processada, linha do tempo, pecas.json, trilha.wav, .srt
python walt/montagem/montar_b.py NN painel   # telas do iPhone só nos trechos delas (Playwright)
python walt/montagem/montar_b.py NN video    # segmentos 4K 30 fps e o MP4 final
```
Teste curto antes: `ATE=20 TMP_MONT=/tmp/teste python ... audio` (só as 20 primeiras linhas).
Saída: `/mnt/project-files/canal-walt/narracao/vNN/walt-vNN-4k.mp4`, `trilha-vNN.wav`, `vNN.srt`.

## Defeitos já achados (não repita)
- DURAÇÃO: a voz real dá ~0,354 s por palavra depois do ritmo 0,88; o viradas.py estima 0,384. Um roteiro estimado em 30:50 pode sair com ~29 min. Confira a duração impressa pela etapa audio; se der menos de 30:00, acrescente linhas antes de montar.
- A Mixkit (item 4). O 1º run do 74 perdeu tudo ao ser bloqueado; agora as páginas ficam em cache (/tmp/mixkit-cache) e a escolha é gravada a cada cena.
- montar_b.py ainda não rodou de ponta a ponta no 74 (está esperando a narração e as cenas). Atualizo este guia com o que aparecer.
- Fonte dos títulos de parte: /root/.fonts/ArchivoBlack-Regular.ttf (troque se a sua máquina não tiver).
- HeyGen: não usar (arquivo "-removed", 720p, outra voz). Nunca remover marca d'água.

## Antes de entregar
- `python walt/retencao/viradas.py NN` sem AVISO (modelo Foco: promessa na 1ª frase, cold open, gancho 0:25–0:40, placar, virada contraintuitiva).
- `python walt/motor-iphone/painel.py NN` sem AVISO.
- Capítulos do youtube.md batendo com o pecas.json real; descrição com o link da apostila e "📚 Sources".
- NÃO pôr na fila do YouTube antes de o Vinicius aprovar o 74.
