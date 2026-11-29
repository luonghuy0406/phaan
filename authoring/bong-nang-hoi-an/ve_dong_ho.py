"""Vẽ kim đồng hồ 12:15 lên nen/anh-com-ga.webp → images/d09-anh-com-ga.webp (khớp lời tả trong d09).
Chạy: python3 authoring/bong-nang-hoi-an/ve_dong_ho.py"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
CX, CY, R = 441, 104, 26          # tâm và bán kính mặt số trên ảnh gốc 600×864
im = Image.open(HERE / 'nen' / 'anh-com-ga.webp').convert('RGB')
K = 4
big = im.resize((im.width * K, im.height * K), Image.LANCZOS)
d = ImageDraw.Draw(big)
cx, cy, r = CX * K, CY * K, R * K
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 190, 165), outline=(70, 55, 40), width=K)
for i in range(12):
    a = math.radians(i * 30)
    d.line([cx + math.sin(a) * r * 0.82, cy - math.cos(a) * r * 0.82, cx + math.sin(a) * r * 0.95, cy - math.cos(a) * r * 0.95],
           fill=(50, 40, 30), width=int(K * (1.6 if i % 3 == 0 else 0.9)))
def hand(deg, length, width):
    a = math.radians(deg)
    d.line([cx, cy, cx + math.sin(a) * r * length, cy - math.cos(a) * r * length], fill=(25, 20, 15), width=width)
hand(7.5, 0.5, int(K * 2.2))    # kim giờ: 12 giờ 15
hand(90, 0.78, int(K * 1.4))    # kim phút: số 3
d.ellipse([cx - K * 1.5, cy - K * 1.5, cx + K * 1.5, cy + K * 1.5], fill=(25, 20, 15))
out = big.resize(im.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.5))
out.save(HERE.parents[1] / 'public/cases/bong-nang-hoi-an/images/d09-anh-com-ga.webp', 'WEBP', quality=86)
print('ok')
