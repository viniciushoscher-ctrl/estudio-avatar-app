# estudio-avatar-app

Repositório que substitui o `estudio-avatar`, desativado pelo GitHub em 20/12/2026.

## Regras (valem para todos os projetos e sessões)

1. **Só código.** Scripts, roteiros em texto, configurações e documentação.
2. **Nenhum arquivo de mídia.** Nada de .mp4, .mov, .wav, .mp3, .png, .jpg, .safetensors, pesos de modelo ou zips de assets. Mídia fica na pasta do projeto (Claude) e no Google Drive.
3. **Nada de renderizar no GitHub Actions.** Proibido gerar voz, imagem, vídeo, lipsync ou baixar modelos em workflows. Se existir um workflow, ele só pode rodar teste ou lint de código.
4. **Nada de Releases com mídia.** Releases não guardam vídeos nem áudios.
5. **Sem segredos no código.** Chaves (RunPod, YouTube, etc.) nunca entram em arquivo; ficam no ambiente de quem roda.
6. **Onde a produção roda:** notebook do Vinicius, Kaggle grátis ou RunPod (gasto só com o ok dele).

## Branches

- `main`: código do estúdio (Walter e comum), vindo do backup `canal-walt/backup-github/estudio-avatar-22-12.bundle` do projeto Walter Harper.
- `kaien`: pipeline da Kaien Roshi, vindo de `kaien-roshi/pipeline-backup/kaien-roshi.bundle` do projeto Monja Kaien Roshi.

Ao subir: um commit novo, sem o histórico antigo (o histórico pode carregar mídia), e sem `.github/workflows` que gerem mídia.
