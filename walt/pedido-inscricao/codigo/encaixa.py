#!/usr/bin/env python3
"""Encaixa um clipe de inscrição num vídeo JÁ PRONTO, sem gerar o vídeo de novo.

  python3 encaixa.py VIDEO.mp4 VIDEO.srt N SAIDA.mp4 [--em 5:00] [--musica M.wav] [--texto youtube.md]

Procura perto de --em um ponto que seja quadro-chave E pausa entre frases; escolha
antes o trecho na legenda (troca de assunto) e passe a hora dele em --em.
O VIDEO original não é alterado. A imagem é copiada, só o som é codificado de novo.
"""
import argparse, os, re, subprocess as sp, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__))
a = argparse.ArgumentParser(); a.add_argument('video'); a.add_argument('srt'); a.add_argument('n'); a.add_argument('saida')
a.add_argument('--em', default='5:00'); a.add_argument('--janela', type=float, default=40)
a.add_argument('--musica'); a.add_argument('--texto'); a = a.parse_args()
clipe = os.path.join(AQUI, '..', f'sub-{a.n}.mp4')

def seg(t):
    s = 0.0
    for p in t.replace(',', '.').split(':'): s = s * 60 + float(p)
    return s
def srt(t):
    ms = round(t * 1000); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
def probe(f, *x): return sp.check_output(['ffprobe', '-v', 'error', *x, '-of', 'csv=p=0', f], text=True).split()

assert os.path.abspath(a.video) != os.path.abspath(a.saida)
def bl(f):
    r = []
    for b in re.split(r'\n\s*\n', open(f, encoding='utf-8-sig').read().strip()):
        l = b.split('\n'); i, f_ = l[1].split(' --> '); r.append([seg(i), seg(f_), '\n'.join(l[2:])])
    return r
B = bl(a.srt); alvo = seg(a.em)
K = [float(x.strip(',')) for x in probe(a.video, '-select_streams', 'v', '-skip_frame', 'nokey', '-read_intervals',
     f'{max(0, alvo-a.janela)}%{alvo+a.janela}', '-show_entries', 'frame=pts_time')]
ok = [k for k in K if not any(i + .05 < k < f - .05 for i, f, _ in B)
      and re.search(r'[.?!"”]$', [t for i, f, t in B if f - .05 <= k][-1].strip())]
if not ok: raise SystemExit(f'Nenhum corte em pausa perto de {a.em}. Quadros-chave: {K}')
c = min(ok, key=lambda k: abs(k - alvo))
d = float(probe(clipe, '-select_streams', 'v', '-show_entries', 'stream=duration')[0].strip(','))
print('pontos possíveis:', ok, '| escolhido:', c, '| clipe:', d)
print('  antes :', [t for i, f, t in B if f - .05 <= c][-1].replace('\n', ' '))
print('  depois:', [t for i, f, t in B if i + .05 >= c][0].replace('\n', ' '))

# o corte da lista usa o tempo de decodificação (dts), que vem um pouco antes do quadro-chave
P = [x.split(',') for x in probe(a.video, '-select_streams', 'v', '-read_intervals', f'{c-1}%{c+1}', '-show_entries', 'packet=pts_time,dts_time')]
dts = next(float(x[1]) for x in P if abs(float(x[0]) - c) < .001)

with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(a.saida))) as T:
    L = f'{T}/l.txt'
    open(L, 'w').write(f"file '{os.path.abspath(a.video)}'\noutpoint {dts-0.001}\nduration {c}\nfile '{os.path.abspath(clipe)}'\nduration {d}\n"
                       f"file '{os.path.abspath(a.video)}'\ninpoint {c}\n")
    fmt = 'aformat=sample_rates=48000:channel_layouts=stereo'
    ent = ['-i', a.video, '-i', clipe]; mus = ''; ins = f'[1:a]{fmt},apad,atrim=0:{d}[b]'
    if a.musica:
        ent += ['-stream_loop', '-1', '-i', a.musica]
        ins = f'[1:a]{fmt},apad,atrim=0:{d}[b0];[2:a]{fmt},atrim=0:{d},afade=t=in:d=0.4,afade=t=out:st={d-.4}:d=0.4[m];[b0][m]amix=2:normalize=0:duration=first[b]'
    fc = (f'[0:a]{fmt},asplit[x][y];[x]atrim=0:{c},afade=t=out:st={c-.25}:d=0.25[a];{ins};'
          f'[y]atrim={c},asetpts=PTS-STARTPTS,afade=t=in:d=0.25[c];[a][b][c]concat=n=3:v=0:a=1[o]')
    sp.check_call(['ffmpeg', '-v', 'error', '-y', *ent, '-filter_complex', fc, '-map', '[o]', '-c:a', 'aac', '-b:a', '256k', f'{T}/a.m4a'])
    sp.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', L, '-i', f'{T}/a.m4a',
                   '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', a.saida])
N = [b for b in B if b[0] + .05 < c] + [[i + c, f + c, t] for i, f, t in bl(os.path.join(AQUI, '..', f'sub-{a.n}.srt'))] \
    + [[i + d, f + d, t] for i, f, t in B if i + .05 >= c]
open(re.sub(r'\.mp4$', '.srt', a.saida), 'w').write('\n'.join(f'{n}\n{srt(i)} --> {srt(f)}\n{t}\n' for n, (i, f, t) in enumerate(N, 1)))
if a.texto:
    def anda(m):
        t = seg(m[1])
        if t < c - .5: return m[0]
        t = int(t + d); return (f'{t//3600}:{t//60%60:02d}:{t%60:02d}' if t >= 3600 else f'{t//60}:{t%60:02d}') + ' '
    x = open(a.texto).read(); open(re.sub(r'\.mp4$', '.md', a.saida), 'w').write(re.sub(r'^(\d+(?::\d\d){1,2}) ', anda, x, flags=re.M))
q = lambda f: int(probe(f, '-select_streams', 'v', '-show_entries', 'stream=nb_frames')[0].strip(','))
print('quadros:', q(a.saida), 'esperado:', q(a.video) + q(clipe))
