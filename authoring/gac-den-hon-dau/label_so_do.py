"""Ghi chữ tiếng Việt lên nền sơ đồ vẽ tay nen/so-do-tram.webp → images/d04-so-do-tram.webp.
Chạy: python3 authoring/gac-den-hon-dau/label_so_do.py   (toạ độ theo ảnh nền gốc 317×316)"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

HERE = Path(__file__).resolve().parent
K = 3.8
F = '/System/Library/Fonts/Supplemental/'
INK, RED, GREEN, PAPER = (28, 48, 110), (175, 30, 30), (40, 100, 60), (244, 244, 240)
im = Image.open(HERE / 'nen' / 'so-do-tram.webp').convert('RGB')
im = im.resize((round(im.width * K), round(im.height * K)), Image.LANCZOS)
d = ImageDraw.Draw(im, 'RGBA')


def font(name, size):
    return ImageFont.truetype(F + name, round(size * K))


def tag(x, y, lines, size=7.5, col=INK, first_bold=True):
    fs = [font('Arial Bold.ttf' if (first_bold and i == 0) else 'Arial.ttf', size if i == 0 else size - 1.2) for i in range(len(lines))]
    hs = [f.getbbox(t)[3] - f.getbbox(t)[1] for f, t in zip(fs, lines)]
    W = max(f.getlength(t) for f, t in zip(fs, lines))
    H = sum(hs) + (len(lines) - 1) * 2.2 * K
    cx, cy = x * K, y * K
    d.rounded_rectangle(
        [cx - W / 2 - 3.2 * K, cy - H / 2 - 2.2 * K, cx + W / 2 + 3.2 * K, cy + H / 2 + 2.2 * K],
        radius=2 * K, fill=PAPER + (232,), outline=col + (200,), width=max(1, round(0.7 * K)),
    )
    yy = cy - H / 2
    for f, t, h in zip(fs, lines, hs):
        d.text((cx, yy + h / 2), t, font=f, fill=col, anchor='mm')
        yy += h + 2.2 * K


def marker(x, y, n):
    r = 5.5 * K
    d.ellipse([x * K - r, y * K - r, x * K + r, y * K + r], fill=PAPER + (242,), outline=RED, width=round(1.1 * K))
    d.text((x * K, y * K), str(n), font=font('Arial Bold.ttf', 7), fill=RED, anchor='mm')


tag(104, 17, ['SƠ ĐỒ TRẠM HẢI ĐĂNG HÒN DÁU', 'đêm 24/9/1998 · không theo tỷ lệ'], 8)
marker(222, 23, 1)
tag(132, 41, ['lan can sắt mép vách đá'], 6.2, col=RED, first_bold=False)
tag(222, 66, ['luống rau đất đỏ'], 6.2, col=GREEN, first_bold=False)
tag(224, 96, ['HIÊN SAU · tủ điện'], 6.8)
tag(162, 87, ['hành lang có mái'], 5.8, first_bold=False)
tag(111, 78, ['THÁP ĐÈN'], 7)
tag(113, 126, ['PHÒNG MÁY'], 6.8)
tag(236, 136, ['KHU NHÀ Ở', 'trạm trưởng · đài · bếp'], 7)
tag(172, 198, ['đường mòn (~900 m)'], 6.2, col=GREEN, first_bold=False)
tag(98, 200, ['VỤNG TÂY', 'HP-9127 & HP-8840'], 6.8)
tag(92, 306, ['CẦU CẢNG NAM'], 6.8)
tag(294, 240, ['B'], 6.5)
tag(242, 266, ['GHI CHÚ', '(1) nơi phát hiện tử thi', 'dưới chân vách đá (~22 m)'], 6.2, col=RED)
tag(242, 303, ['CÔNG AN TP HẢI PHÒNG · 25/9/1998'], 5.5, col=RED)

out = HERE.parents[1] / 'public/cases/gac-den-hon-dau/images/d04-so-do-tram.webp'
im.save(out, 'WEBP', quality=86, method=6)
print('ok', im.size)
