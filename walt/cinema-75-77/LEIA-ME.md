# Vídeo inteiro no padrão aprovado (amostra nova do 74, 22/12)
Motor para vídeos de 30+ min. Exemplos completos: c75 (uma frase por golpe, ficha "SAY THIS"), c76 (aula de câmera, tela da câmera do iPhone), c77 (ligação ouvida 3 vezes, fita cassete). Caminhos fixos: código em /home/user/cine, vídeo NN em /home/user/cNN, repo de produção em /home/user/prod/walt.
Ordem (nunca narração, imagens e render ao mesmo tempo, são só 4 núcleos):
1. prompts.py -> p.json: ~140 cenas {nome: prompt}. Personagens com descrição repetida. Sem gente: acabar com "Nobody in the picture". Não escrever "realistic hands".
2. plano.py: cada linha do roteiro vira A(linha, cena, ('frase âncora', cena), ...). A troca de cena cai na palavra falada. lib.py tem I (foto), F (tela do iPhone), S (tela dos Ajustes, do painel), WL (Walt), G (gráfico), ficha. Avisa âncora que não existe, corte curto e longo. Clipes do Walt entram na função seq().
3. voz.sh -> voz2.py NN PASTA clipes: voz no tom do canal e tempo de cada palavra (~10 min).
4. gera.py p.json img 1344 768: ~90 s por cena, retoma. Olhar TODAS e refazer as ruins (apagar o png e mudar o prompt).
5. prepara.sh NN musicas: profundidade, plano, telas, som.
6. QUADROS=5 TODOS=1 python cinema2.py 540 q: um quadro de cada corte. Olhar todos.
7. render.sh NN: 4K em 16 partes (retoma), junta com o som e faz a cópia 720p.
Telas novas em fone/fone.html: ligação chegando (liga), em ligação (emc), mensagem (sms), página falsa (web), câmera (cam: foco, sol, zoom, modos, grade, timer). Gráficos em fone/graf.html: t, ficha, lista, marcas, gt, fita, voz.
Cada vídeo precisa da SUA marca visual e de outra abertura. Música: Kevin MacLeod (CC BY 4.0), crédito obrigatório na descrição. Efeitos: FSD50K CC0.
Vídeo 97 (jogo dos QR codes): gráficos `sq` (placa com QR falso), `voto` (dois botões e contagem 3-2-1 no silêncio), `env` (placar no envelope), `url` (mostra o dono do endereço) e `selo`. QR de cena sai de planos/v97/fq.py: parece QR, mas nenhum leitor abre. Pedido de inscrição: cena `sub`, chave `sub/N`, com planos/v97/sub.py pondo as palavras no palavras.json. Falas a mais entram como x01, x02... pelo DEPOIS do plano.
