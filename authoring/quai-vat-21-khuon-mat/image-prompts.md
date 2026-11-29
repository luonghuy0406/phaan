# Prompt ảnh: Lá thư ký tên Mặt Nạ (bản 2)

Ảnh không có chữ. Sơ đồ ghi chữ sau bằng code. Mỗi prompt tạo một ảnh lưới, rồi cắt bằng `tools/crop-portraits.py`.

## 1. Chân dung (lưới 2 × 3) → id-phuong, id-khang, id-luc, id-bao, id-dung, (ô 6 dự phòng)

```text
A 2x3 grid of six vintage Vietnamese identity-document portraits, Saigon 1999. Each tile: head-and-shoulders, front-facing, plain pale blue-grey backdrop, soft flat studio light, slightly faded colour film, fine grain, thin white border between tiles, no text, no numbers, no watermark.
Row 1: (1) 63-year-old Vietnamese businesswoman, owner of a family confectionery company, grey hair in a neat low bun, jade earrings, dignified tired eyes, dark purple áo bà ba style blouse. (2) 41-year-old Vietnamese company deputy director, well-groomed, side-parted hair, thin gold-rimmed glasses, polite composed face, white long-sleeve shirt and dark tie. (3) 34-year-old Vietnamese delivery truck driver, sun-tanned, short spiky hair, nervous half smile, light blue work uniform shirt with a small plain pocket.
Row 2: (4) 45-year-old Vietnamese former food lab chief, thin face, receding hair, thick black-framed glasses, stern bitter expression, worn grey shirt. (5) 38-year-old Vietnamese female sales director, sharp confident look, shoulder-length permed hair, small pearl earrings, cream blazer. (6) 52-year-old Vietnamese wholesale merchant, round face, short grey hair, plain white polo shirt.
Realistic documentary photography, natural Vietnamese faces, no smiling except a slight nervous one on (3).
```

## 2. Tang vật và bối cảnh (lưới 3 × 3)

Thứ tự ô → tên tệp: 1 `cover` (bìa + art), 2 `d01-bao-chi`, 3 `nen/so-do` (nền sơ đồ, ghi chữ bằng code),
4 `d02-hop-banh`, 5 `d09-vet-han`, 6 `d15-den-bao`, 7 `d27-may-chu`, 8 `d28-tien`, 9 dự phòng (kệ hàng).

```text
A 3x3 grid of nine separate images for a 1999 Saigon crime case file, thin white gutters, every tile the same size, absolutely no text, letters, numbers, logos, labels or watermarks anywhere (all packaging and paper must be blank or plain).
(1) Cinematic moody still life: a red-and-gold Vietnamese Tet biscuit gift box on a supermarket shelf at night, a small blank white paper slip taped on the front, a shadow of a person's hand reaching in, cold fluorescent light mixed with warm red Tet decorations, shallow depth of field, box placed on the right third.
(2) 1999 Vietnamese newspaper press photo, slightly faded colour with halftone grain: shop staff in a small Saigon minimart removing biscuit boxes from shelves into cardboard cartons, red Tet lanterns in the background, faces turned away or blurred.
(3) Hand-drawn top-down street sketch map in blue ballpoint ink on squared paper, no lettering at all: a grid of city streets, a canal running across, a factory compound with a few long buildings in the lower-left, six small circled dots scattered across the streets, a dashed route line connecting the six dots back to the factory, a plain north arrow.
(4) Forensic evidence photo on a grey table: a plain red rectangular biscuit gift box (blank, no printing) with a small blank typed-paper slip taped on its front, the lid slightly open showing butter cookies in a clear plastic inner bag, plain yellow evidence marker without numbers.
(5) Macro photograph under a magnifier: the heat-sealed edge of a clear plastic food bag, the seal line showing small regular notches at equal intervals, a plain metal ruler edge without numbers, lab lighting.
(6) Night photo with flash: an old kerosene hurricane lantern tied with a strip of white cloth on a bamboo stake next to a railway track, gravel and wild grass, the rails vanishing into darkness, a distant faint light.
(7) Evidence photo on a wooden floor: an old grey portable mechanical typewriter half wrapped in a jute sack, next to an open blue canvas travel bag full of newspaper cut into banknote-sized rectangles, a few dry grass stalks mixed in.
(8) Evidence photo: an opened cardboard box packed with stacks of Vietnamese-style banknote bundles shown only as plain blue-green paper bricks with plain white paper bands, nothing legible, overhead light in a dim garage.
(9) A small Saigon grocery shelf with rows of blank red and gold biscuit boxes, red Tet decorations, daylight, no people.
Realistic analog 1999 photography except tile 3; muted colours, no gore, no faces visible.
```
