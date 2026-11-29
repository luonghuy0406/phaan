"""Ghi chữ tiếng Việt lên nền sơ đồ vẽ tay nen/so-do.webp → images/d03-so-do.webp.
Chạy: python3 authoring/bong-nang-hoi-an/label_so_do.py   (toạ độ theo ảnh nền gốc 331×330)"""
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


def tag(x, y, lines, size=6.8, col=INK, first_bold=True, align='mm', alpha=236):
    fs = [font('Arial Bold.ttf' if (first_bold and i == 0) else 'Arial.ttf', size if i == 0 else size - 1.0) for i in range(len(lines))]
    hs = [f.getbbox(t)[3] - f.getbbox(t)[1] for f, t in zip(fs, lines)]
    W = max(f.getlength(t) for f, t in zip(fs, lines))
    H = sum(hs) + (len(lines) - 1) * 2.1 * K
    cx, cy = x * K, y * K
    d.rounded_rectangle(
        [cx - W / 2 - 3.4 * K, cy - H / 2 - 2.2 * K, cx + W / 2 + 3.4 * K, cy + H / 2 + 2.2 * K],
        radius=2 * K, fill=PAPER + (alpha,), outline=col + (200,), width=max(1, round(0.7 * K)),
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


tag(138, 14, ['SƠ ĐỒ KHU VỰC TỪ ĐƯỜNG HỌ LƯƠNG · Hội An 19/8/2005'], 6.8)
tag(300, 62, ['B'], 6.2)
tag(142, 82, ['PHỐ TRẦN PHÚ'], 6.4)
tag(98, 160, ['TỪ ĐƯỜNG', 'HỌ LƯƠNG'], 6.6)
tag(136, 128, ['HẺM', 'BÊN'], 5.2, first_bold=False)
marker(144, 178, 1)
tag(145, 248, ['NGÕ GIẾNG BÁ LỄ'], 5.8, col=GREEN, first_bold=False)
tag(246, 232, ['GIẾNG BÁ LỄ'], 5.8)
marker(202, 232, 2)
tag(52, 234, ['CHÙA CẦU'], 6.4)
tag(160, 296, ['SÔNG HOÀI'], 6.2, first_bold=False)

# Patch clean graph paper from directly above and redraw a clean little eatery box under the tag
patch = im.crop((round(282 * K), round(102 * K), round(319 * K), round(144 * K)))
im.paste(patch, (round(282 * K), round(169 * K)))
d.line([(282 * K, 185 * K), (291 * K, 185 * K)], fill=INK, width=round(1.0 * K))
d.line([(282 * K, 195 * K), (291 * K, 195 * K)], fill=INK, width=round(1.0 * K))
d.rectangle([291 * K, 173 * K, 315 * K, 207 * K], outline=INK, width=round(1.1 * K))
tag(296, 190, ['QUÁN CƠM GÀ', 'BÀ TƯ'], 5.8, col=GREEN, alpha=236)

tag(254, 266, [
    'GHI CHÚ',
    '(1) cửa hông tháo ô bao lam',
    '(2) giếng Bá Lễ',
], 5.6, col=RED, align='lm')

tag(254, 316, ['CÔNG AN TX HỘI AN · 19/8/2005'], 5.2, col=RED)

out = HERE.parents[1] / 'public/cases/bong-nang-hoi-an/images/d03-so-do.webp'
im.save(out, 'WEBP', quality=86, method=6)
print('ok', im.size)
