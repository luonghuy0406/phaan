"""Ghi chữ tiếng Việt lên nền sơ đồ vẽ tay nen/so-do.webp → images/d05-so-do.webp.
Chạy: python3 authoring/buc-thu-dem-tuyet-trang/label_so_do.py   (toạ độ theo ảnh nền gốc 332×331)"""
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


def tag(x, y, lines, size=7.0, col=INK, first_bold=True, align='mm'):
    fs = [font('Arial Bold.ttf' if (first_bold and i == 0) else 'Arial.ttf', size if i == 0 else size - 1.1) for i in range(len(lines))]
    hs = [f.getbbox(t)[3] - f.getbbox(t)[1] for f, t in zip(fs, lines)]
    W = max(f.getlength(t) for f, t in zip(fs, lines))
    H = sum(hs) + (len(lines) - 1) * 2.1 * K
    cx, cy = x * K, y * K
    d.rounded_rectangle(
        [cx - W / 2 - 3.2 * K, cy - H / 2 - 2.1 * K, cx + W / 2 + 3.2 * K, cy + H / 2 + 2.1 * K],
        radius=2 * K, fill=PAPER + (235,), outline=col + (200,), width=max(1, round(0.7 * K)),
    )
    yy = cy - H / 2
    for i, (f, t, h) in enumerate(zip(fs, lines, hs)):
        if align == 'lm' and i > 0:
            d.text((cx - W / 2, yy + h / 2), t, font=f, fill=col, anchor='lm')
        else:
            d.text((cx, yy + h / 2), t, font=f, fill=col, anchor='mm')
        yy += h + 2.1 * K


def marker(x, y, n):
    r = 5.0 * K
    d.ellipse([x * K - r, y * K - r, x * K + r, y * K + r], fill=PAPER + (242,), outline=RED, width=round(1.1 * K))
    d.text((x * K, y * K), str(n), font=font('Arial Bold.ttf', 6.5), fill=RED, anchor='mm')


tag(142, 44, ['SƠ ĐỒ BIỆT THỰ HOA ĐÀO', 'ngày 25/12/1997 · không theo tỷ lệ'], 7.4)
tag(62, 70, ['NHÀ NGANG (~30 m)', 'phòng ông Sáu'], 6.2)
tag(214, 71, ['HIÊN SAU'], 6.2)
tag(268, 46, ['HỒ CÁ'], 6.5)

# Nhà chính
tag(154, 102, ['PHÒNG', 'LÀM VIỆC'], 5.8)
tag(218, 102, ['BẾP'], 6.0)
tag(246, 102, ['PHÒNG', 'KHO'], 5.5)
marker(265, 102, 2)
tag(148, 144, ['CẦU THANG'], 5.4, first_bold=False)
tag(156, 168, ['HẦM RƯỢU'], 5.6, col=RED)
marker(162, 182, 1)
tag(158, 204, ['PHÒNG KHÁCH', 'lò sưởi'], 5.6)
tag(220, 200, ['SẢNH · PHÒNG ĂN'], 5.4, first_bold=False)
tag(172, 234, ['CỬA CHÍNH'], 5.8)

# Sân và cổng
tag(172, 272, ['SÂN CỎ PHỦ SƯƠNG MUỐI', 'chỉ có dấu ủng ông Sáu'], 6.0, col=GREEN)
tag(86, 303, ['CỔNG CHÍNH'], 6.2)
tag(280, 214, ['B'], 6.2)

tag(66, 134, [
    'GHI CHÚ',
    '(1) nơi phát hiện tử thi',
    '(2) ô kính phòng kho bị vỡ',
], 5.6, col=RED, align='lm')

tag(248, 305, ['CÔNG AN TỈNH LÂM ĐỒNG · 25/12/1997'], 5.1, col=RED)

out = HERE.parents[1] / 'public/cases/buc-thu-dem-tuyet-trang/images/d05-so-do.webp'
im.save(out, 'WEBP', quality=86, method=6)
print('ok', im.size)
