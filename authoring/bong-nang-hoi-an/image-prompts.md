# Prompt ảnh: Bóng nắng giếng Bá Lễ (bản 2)

Ảnh không có chữ. Sơ đồ ghi chữ sau bằng code. Mỗi prompt tạo một ảnh lưới, rồi cắt bằng `tools/crop-portraits.py`.

## 1. Chân dung (lưới 2 × 3) → id-hoa, id-bao, id-truc, id-dinh, id-huong, (ô 6 dự phòng)

```text
A 2x3 grid of six Vietnamese identity-document portraits, Hoi An, central Vietnam, 2005. Each tile: head-and-shoulders, front-facing, plain pale blue-grey backdrop, soft flat light, slightly faded colour film, fine grain, thin white border between tiles, no text, no numbers, no watermark.
Row 1: (1) 72-year-old Vietnamese clan elder, thin white hair, wispy white goatee, deep wrinkles, dignified stern gaze, traditional dark blue áo dài for men. (2) 28-year-old Vietnamese young man, car salesman, styled gelled hair, slightly arrogant uneasy look, striped dress shirt. (3) 45-year-old Vietnamese carpenter, lean weathered face, short greying hair, calloused look, quiet guarded eyes, faded grey work shirt with wood dust.
Row 2: (4) 50-year-old Vietnamese antique dealer, round glasses, neatly combed grey-black hair, smooth polite expression, beige linen shirt. (5) 40-year-old Vietnamese woman, hair in a low bun, gentle tired face, small gold earrings, light cream áo bà ba. (6) 33-year-old Vietnamese cyclo driver, sun-tanned, friendly face, worn white T-shirt.
Realistic documentary photography, natural Vietnamese faces, no smiling.
```

## 2. Tang vật và bối cảnh (lưới 3 × 3)

Thứ tự ô → tên tệp: 1 `cover` (bìa + art), 2 `d01-bao-chi`, 3 `nen/so-do` (nền sơ đồ, ghi chữ bằng code),
4 `d02-cua-hong`, 5 `d09-anh-com-ga`, 6 `d13-ong-nhua`, 7 `d18-tang-vat`, 8, 9 dự phòng (giếng cổ, bàn thờ).

```text
A 3x3 grid of nine separate images for a 2005 Hoi An (Vietnam) theft case file, thin white gutters, every tile the same size, absolutely no text, letters, numbers, signs or watermarks anywhere.
(1) Cinematic midday scene: an old square stone well with mossy laterite walls in a narrow yellow-walled alley of Hoi An ancient town, harsh vertical noon sunlight, very short shadows, a conical straw hat left on the well rim, a faint black fishing line tied inside, warm ochre palette, well on the right third.
(2) 2005 Vietnamese newspaper press photo, faded colour with halftone grain: a narrow alley between old yellow houses of Hoi An leading to an old well, a few onlookers seen from behind.
(3) Hand-drawn top-down sketch map in blue ink on squared paper, no lettering: a row of old townhouses along a street with one larger house (ancestral hall) having a side door on a small side alley, a winding narrow lane from that alley to a small square well, a river along the bottom edge, a small covered bridge drawn on the left, a small eatery on another street to the right, a plain north arrow.
(4) Daytime photo from a narrow side alley: an old dark wooden side door of a Hoi An ancestral house, above it an empty rectangular transom opening where a carved wooden panel was removed, covered with a woven bamboo mat with one corner pulled loose.
(5) Faded 10x15 cm colour film snapshot (2005 point-and-shoot look): a man in a grey shirt sitting at a table in a small Vietnamese chicken-rice eatery beside a window with vertical wooden bars, an old French pendulum wall clock behind him, a long slanted band of afternoon sunlight falling through the bars across the tiled floor; clock hands not legible, no date imprint text.
(6) Forensic evidence photo on a wet stone slab: a grey PVC pipe about one metre long with screw caps on both ends wrapped in waterproof tape, a coil of thin black fishing line attached, water droplets, plain yellow evidence marker without numbers.
(7) Evidence photo in a carpenter's workshop: a pair of worn plastic sandals with yellow clay and green moss on the soles, a spool of black fishing line, a box cutter, and a carved wooden transom panel leaning against the wall, clearly unpainted with old flaking finish.
(8) Spare: interior of an old Vietnamese ancestral altar room with an empty silk-painting frame hanging only by its top wooden rod, incense smoke, dim light.
(9) Spare: a rolled antique silk painting with faded ink figures of a herdsman and ox partly unrolled on a table, gloved hands, museum lighting.
Realistic analog photography except tile 3; warm muted colours, no gore.
```
