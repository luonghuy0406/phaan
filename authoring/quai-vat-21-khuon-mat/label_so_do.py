"""Ghi chữ tiếng Việt lên nền sơ đồ vẽ tay nen/so-do.webp → images/d08-so-do.webp.
Chạy: python3 authoring/quai-vat-21-khuon-mat/label_so_do.py   (toạ độ theo ảnh nền gốc 332×331)"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

HERE = Path(__file__).resolve().parent
K = 3.8
F = '/System/Library/Fonts/Supplemental/'
INK, RED, GREEN, PAPER = (28, 48, 110), (175, 30, 30), (40, 100, 60), (244, 244, 240)
im = Image.open(HERE / 'nen' / 'so-do.webp').convert('RGB')
im = im.resize((round(im.width * K), round(im.height * K)), Image.LANCZOS)
d = ImageDraw.Draw(im, 'RGBA')


def font(name, size):
    return ImageFont.truetype(F + name, round(size * K))


def tag(x, y, lines, size=7.2, col=INK, first_bold=True, align='mm'):
    fs = [font('Arial Bold.ttf' if (first_bold and i == 0) else 'Arial.ttf', size if i == 0 else size - 1.1) for i in range(len(lines))]
    hs = [f.getbbox(t)[3] - f.getbbox(t)[1] for f, t in zip(fs, lines)]
    W = max(f.getlength(t) for f, t in zip(fs, lines))
    H = sum(hs) + (len(lines) - 1) * 2.2 * K
    cx, cy = x * K, y * K
    d.rounded_rectangle(
        [cx - W / 2 - 3.4 * K, cy - H / 2 - 2.2 * K, cx + W / 2 + 3.4 * K, cy + H / 2 + 2.2 * K],
        radius=2 * K, fill=PAPER + (235,), outline=col + (200,), width=max(1, round(0.7 * K)),
    )
    yy = cy - H / 2
    for i, (f, t, h) in enumerate(zip(fs, lines, hs)):
        if align == 'lm' and i > 0:
            d.text((cx - W / 2, yy + h / 2), t, font=f, fill=col, anchor='lm')
        else:
            d.text((cx, yy + h / 2), t, font=f, fill=col, anchor='mm')
        yy += h + 2.2 * K


def marker(x, y, n):
    r = 5.2 * K
    d.ellipse([x * K - r, y * K - r, x * K + r, y * K + r], fill=PAPER + (242,), outline=RED, width=round(1.1 * K))
    d.text((x * K, y * K), str(n), font=font('Arial Bold.ttf', 6.8), fill=RED, anchor='mm')


tag(226, 20, ['SƠ ĐỒ CÁC ĐIỂM PHÁT HIỆN BÁNH ĐỘC', 'lập ngày 15/1/1999 · không theo tỷ lệ'], 7.4)
tag(29, 55, ['B'], 6.5)

tag(46, 190, ['XƯỞNG KIM PHƯỢNG', 'Bình Phú · Q.6'], 6.6)
tag(52, 100, ['QUẬN 6'], 6.8, col=GREEN)
tag(246, 62, ['QUẬN 11'], 6.8, col=GREEN)
tag(278, 128, ['Kênh Lò Gốm'], 6.0, first_bold=False)
tag(290, 210, ['QUẬN 8'], 6.8, col=GREEN)

# 6 điểm phát hiện dọc hai bên kênh
marker(126, 174, 1)  # CH Bình Phú (Q.6)
marker(152, 145, 2)  # ST Phú Lâm (Q.6)
marker(174, 125, 3)  # ST Sao Mai (Q.6)
marker(206, 94, 4)   # CH Hồng Ân (Q.11)
marker(182, 222, 5)  # CH Ngọc Lan (Q.8)
marker(210, 214, 6)  # Tạp hoá Út Mai (Q.8, 2 hộp)

tag(266, 269, [
    'CÁC ĐIỂM THU GIỮ (tổng 7 hộp)',
    '(1) CH Bình Phú · Q.6 (1 hộp)',
    '(2) ST Phú Lâm · Q.6 (1 hộp)',
    '(3) ST Sao Mai · Q.6 (1 hộp)',
    '(4) CH Hồng Ân · Q.11 (1 hộp)',
    '(5) CH Ngọc Lan · Q.8 (1 hộp)',
    '(6) Tạp hoá Út Mai · Q.8 (2 hộp)',
], 5.9, col=RED, align='lm')

tag(266, 315, ['CÔNG AN TP HỒ CHÍ MINH · 15/1/1999'], 5.3, col=RED)

out = HERE.parents[1] / 'public/cases/quai-vat-21-khuon-mat/images/d08-so-do.webp'
im.save(out, 'WEBP', quality=86, method=6)
print('ok', im.size)
