"""cartao_dale: cartão azul liso com o nome DALE sobre a mesa gerada (python cartao.py PASTA_IMG)"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = sys.argv[1]; bg = Image.open(f"{D}/cartao_dale.png").convert("RGB"); W, H = 960, 600
c = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(c); g = Image.linear_gradient("L").resize((W, H)).rotate(180)
az = Image.composite(Image.new("RGB", (W, H), (34, 66, 122)), Image.new("RGB", (W, H), (16, 36, 78)), g).convert("RGBA")
m = Image.new("L", (W, H)); ImageDraw.Draw(m).rounded_rectangle((0, 0, W - 1, H - 1), 44, fill=255); c.paste(az, (0, 0), m); d = ImageDraw.Draw(c)
d.rounded_rectangle((80, 190, 200, 285), 16, fill=(212, 186, 120), outline=(150, 125, 70), width=3)
for y in (222, 253): d.line((80, y, 200, y), fill=(150, 125, 70), width=3)
d.line((140, 190, 140, 285), fill=(150, 125, 70), width=3)
F = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)
for i in range(4): d.text((80 + i * 205, 335), "••••", font=F(50), fill=(150, 168, 200))   # número nunca aparece
for dx, dy, cor in ((3, 3, (8, 18, 40)), (0, 0, (236, 240, 248))): d.text((80 + dx, 445 + dy), "DALE", font=F(104), fill=cor)
c = c.resize((760, 475), Image.LANCZOS).rotate(5, expand=True, resample=Image.BICUBIC); x, y = (bg.width - c.width) // 2, (bg.height - c.height) // 2 - 40
s = Image.new("RGBA", bg.size); s.paste((0, 0, 0, 150), (x + 10, y + 18), c.getchannel("A")); bg = bg.convert("RGBA"); bg.alpha_composite(s.filter(ImageFilter.GaussianBlur(14))); bg.alpha_composite(c, (x, y))
bg.convert("RGB").save(f"{D}/cartao_dale-pronto.png")
