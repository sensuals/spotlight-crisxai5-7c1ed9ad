"""Original spotlight card for @crisxai5, drawn in-session with PIL.
1200x675, dark gradient, big handle, three topic chips, no stock photo."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1200, 675
# vertical gradient navy -> deep teal
img = Image.new("RGB", (W, H))
px = img.load()
top = (10, 18, 38)
bot = (6, 60, 72)
for y in range(H):
    t = y / H
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    for x in range(W):
        px[x, y] = c
d = ImageDraw.Draw(img, "RGBA")

def font(sz, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

# accent bar + glow circles
d.rectangle([70, 62, 150, 74], fill=(0, 212, 170))
d.ellipse([980, -120, 1300, 200], fill=(0, 212, 170, 28))
d.ellipse([900, 480, 1150, 730], fill=(56, 130, 246, 40))

d.text((70, 95), "SPOTLIGHT  •  MUST-FOLLOW ON X", font=font(30), fill=(0, 212, 170))
d.text((70, 150), "@crisxai5", font=font(110), fill=(255, 255, 255))
d.text((70, 285), "AI meets Crypto.", font=font(64), fill=(255, 255, 255))
d.text((70, 365), "Sharp takes on AI agents, crypto alpha", font=font(36), fill=(210, 225, 235))
d.text((70, 410), "& Web3 tooling. No noise, just signal.", font=font(36), fill=(210, 225, 235))

# chips
chips = ["AI AGENTS", "CRYPTO ALPHA", "WEB3 TOOLING"]
x = 70
for chip in chips:
    f = font(28)
    w = d.textlength(chip, font=f) + 44
    d.rounded_rectangle([x, 480, x + w, 540], radius=30, outline=(0, 212, 170), width=3)
    d.text((x + 22, 496), chip, font=f, fill=(0, 212, 170))
    x += w + 18

d.text((70, 585), "Follow  →  x.com/crisxai5", font=font(32), fill=(255, 255, 255))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "crisxai5-card.png")
img.save(out, "PNG")
print(out, img.size)
