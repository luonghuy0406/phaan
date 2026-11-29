# Prompt ảnh: Bức thư đêm sương muối (bản 2)

Ảnh không có chữ. Sơ đồ ghi chữ sau bằng code. Mỗi prompt tạo một ảnh lưới, rồi cắt bằng `tools/crop-portraits.py`.

## 1. Chân dung (lưới 2 × 3) → id-hieu, id-quan, id-bich, id-hanh, id-minh, id-sau

```text
A 2x3 grid of six vintage Vietnamese identity-document portraits, Da Lat 1997. Each tile: head-and-shoulders, front-facing, plain pale blue-grey backdrop, soft flat studio light, slightly faded colour film, fine grain, thin white border between tiles, no text, no numbers, no watermark.
Row 1: (1) 61-year-old Vietnamese tea plantation owner of Hue origin, silver swept-back hair, stern dignified face, wire-rimmed glasses, brown wool cardigan over a white shirt. (2) 34-year-old Vietnamese man, well-groomed, slicked hair, handsome but tense, faint arrogance, grey V-neck wool sweater over a collared shirt. (3) 31-year-old Vietnamese female primary school teacher, long straight hair tied low, calm composed face, small earrings, pale blue blouse.
Row 2: (4) 55-year-old Vietnamese woman of Hue origin, short permed hair, elegant reserved expression, pearl necklace, dark green áo dài collar. (5) 47-year-old Vietnamese businessman, square face, short hair, sharp calculating eyes, dark suit jacket with a small cross pin. (6) 63-year-old Vietnamese house steward, thin weathered face, grey crew cut, gentle sad eyes, plain khaki shirt.
Realistic documentary photography, natural Vietnamese faces, no smiling.
```

## 2. Tang vật và bối cảnh (lưới 3 × 3)

Thứ tự ô → tên tệp: 1 `cover` (bìa + art), 2 `d01-bao-chi`, 3 `nen/so-do` (nền sơ đồ, ghi chữ bằng code),
4 `d14-o-kinh`, 5 `d15-tuong-dong`, 6 `d18-ao-len`, 7 `d20-giay-chay`, 8 `d24-va-li`, 9 dự phòng (cầu thang có ba tờ giấy).

```text
A 3x3 grid of nine separate images for a 1997 Da Lat (Vietnam highlands) crime case file, thin white gutters, every tile the same size, absolutely no text, letters, numbers, labels or watermarks anywhere (all paper must be blank or illegible).
(1) Cinematic dawn scene: an old French colonial villa with a steep roof among tall pine trees in Da Lat, the lawn completely white with hoarfrost, no footprints, one warm lamp glowing in a ground-floor window, cold blue mist, villa on the right third.
(2) 1997 Vietnamese newspaper press photo, faded colour with halftone grain: the same French villa seen from the gate in the morning, frost-white lawn, a police jeep parked outside, pine trees.
(3) Hand-drawn top-down site plan in blue ballpoint ink on squared paper, no lettering at all: a two-storey villa footprint with several rooms, a staircase, a small cellar under the stairs drawn dashed, a storeroom with a tiny window, a back porch with a small round fish pond, a separate small outbuilding about 30 m away across a lawn, a gate and a curved driveway, pine trees as small circles, plain north arrow.
(4) Daytime forensic photo from outside: a small barred ventilation window at ground level in an old cream stucco wall, broken glass shards lying on dark damp soil below, an intact pot of blue hydrangeas right under the window, frost melting on the grass.
(5) Forensic photo on a grey table: a 22 cm bronze horse statuette on a square base, wet, with a dark stain on one corner of the base, a plain ruler scale without numbers.
(6) Forensic photo: a grey V-neck wool cardigan laid flat on brown paper, small dark brown spatter marks on the right cuff and the front, plain evidence markers without numbers.
(7) Close-up of grey fireplace ash in an old stone fireplace, two small half-burned scraps of lined notebook paper with charred curled edges, nothing legible.
(8) Evidence photo: an open old brown suitcase under a bed, a coil of blue nylon parachute cord with a fresh cut end and a roll of wide brown packing tape inside.
(9) Interior: the bottom steps of a dark wooden staircase in an old villa, three blank sheets of lined paper lying on the bottom step, cold morning light.
Realistic analog 1997 photography except tile 3; muted colours, no people, no bodies, no gore.
```
