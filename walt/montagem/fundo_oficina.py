"""Fundo da oficina do Walt, desfocado e sem ele, para as telas do iPhone (3840x2160). A parte central (1920) vai
atrás do celular no palco.html; as laterais entram na montagem. Assim não aparece emenda entre painel e fundo.
  python fundo_oficina.py saida.jpg [--espelha] [--tom r,g,b]"""
import sys
from PIL import Image, ImageFilter, ImageOps
F = Image.open("/mnt/project-files/canal-walt/walt-avatar/fotos-originais/walt-07.jpg").convert("RGB")
w, h = F.size; k = 1376 / w
esq, dirt = F.crop((0, 0, int(380 / k), h)), F.crop((int(960 / k), 0, w, h))
T = Image.new("RGB", (960, 540)); x = 0      # o desfoque é largo: feito em 1/4 do tamanho
for p, l in ((esq, 280), (ImageOps.mirror(dirt), 370), (dirt, 310)): T.paste(p.resize((l, 540), Image.LANCZOS), (x, 0)); x += l
if "--espelha" in sys.argv: T = ImageOps.mirror(T)
T = T.filter(ImageFilter.GaussianBlur(9))
tom = [float(v) for v in sys.argv[sys.argv.index("--tom") + 1].split(",")] if "--tom" in sys.argv else (.5, .5, .5)
T = Image.merge("RGB", [c.point(lambda v, t=t: int(v * t)) for c, t in zip(T.split(), tom)])
T.resize((3840, 2160), Image.BICUBIC).save(sys.argv[1], quality=95)
# vídeo de 1 quadro feito pelo mesmo caminho do render.js (jpeg -> x264): as cores batem com o painel
import subprocess
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", sys.argv[1], "-c:v", "libx264",
                "-crf", "12", "-pix_fmt", "yuv420p", sys.argv[1].replace(".jpg", ".mp4")], check=True)
