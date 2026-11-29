# Prompt ảnh: Gác đèn Hòn Dáu (bản 2)

Ảnh không có chữ, trừ phần chữ trên sơ đồ, được ghi sau bằng code. Mỗi prompt tạo một ảnh lưới, sau đó cắt bằng `tools/crop-portraits.py`.

## 1. Chân dung (lưới 2 × 3) → id-quyet, id-thang, id-nghia, id-tung, id-hai, (ô 6 dự phòng)

```text
A 2x3 grid of six vintage Vietnamese identity-document portraits, 1998, northern Vietnam coastal province (Hải Phòng). Each tile: head-and-shoulders, front-facing, plain pale blue-grey backdrop, soft flat studio light, slightly faded colour film, subtle grain, thin white border between tiles, no text, no numbers, no watermark.
Row 1: (1) 56-year-old Vietnamese lighthouse keeper, weathered tanned face, deep wrinkles, short grey crew cut, kind but stern eyes, faded navy work jacket over white undershirt. (2) 42-year-old Vietnamese marine mechanic, broad square face, thick neck, short black hair, heavy brows, confident hard stare, khaki work shirt with oil stains on the collar. (3) 38-year-old Vietnamese radio operator, thin face, metal-rimmed glasses, neatly parted hair, calm careful expression, pale blue short-sleeve shirt with pen in the pocket.
Row 2: (4) 25-year-old Vietnamese young lighthouse worker, boyish round face, messy short hair, shy nervous look, faded green army-style shirt. (5) 47-year-old Vietnamese fishing boat owner, very dark sun-burnt skin, salt-and-pepper stubble, squinting shrewd eyes, open-collar checked shirt, small gold chain. (6) 50-year-old Vietnamese fisherman, lean face, grey hair, plain brown shirt.
Realistic photography, documentary, natural Vietnamese faces, no smiling.
```

## 2. Tang vật và bối cảnh (lưới 3 × 3)

Thứ tự ô → tên tệp: 1 `cover` (bìa + art), 2 `d01-bao-chi`, 3 `nen/so-do-tram` (nền sơ đồ, ghi chữ bằng code),
4 `d02-hien-sau`, 5 `d10-moc-ao`, 6 `d15-cau-chi`, 7 `d17-tang-vat`, 8 `d19-vet-han`, 9 `d23-giay-chay`.

```text
A 3x3 grid of nine separate images for a 1998 Vietnamese crime case file, thin white gutters between tiles, every tile the same size, absolutely no text, letters, numbers, labels or watermarks anywhere.
(1) Cinematic night scene: an old white French-colonial stone lighthouse on a small rocky island in a typhoon, the lantern at the top completely dark, huge waves smashing the cliffs, sheets of rain, one cold flash of lightning, low moody navy-blue palette, lighthouse placed on the right third.
(2) Black-and-white 1990s newspaper press photograph with halftone grain: the same small rocky island with its lighthouse and low keeper buildings seen from a rescue boat on grey choppy sea the morning after a storm, overcast sky.
(3) Hand-drawn top-down site plan in blue ink on squared graph paper, no lettering at all: a round lighthouse tower with a small generator room at its foot, a covered walkway to an L-shaped one-storey living block, a narrow rear terrace with a railing along a cliff edge, a small rectangular vegetable bed beside the railing, a winding dashed footpath going down to a small cove on the left with two tiny boat shapes, a short jetty at the bottom, contour lines of rocky slopes, compass rose drawn as a plain arrow.
(4) Daytime crime-scene photo, overcast after a storm: a narrow concrete rear terrace with a corrugated metal roof, a grey metal electrical box mounted on the wall, an old iron railing about 1 m high at the edge of a sheer cliff, the grey sea far below, a small bed of red soil with a few battered vegetable plants and a fresh layer of grey ash, trampled at the edge, wet concrete.
(5) Interior photo: the back of a worn wooden door in a simple keeper's office, a metal hook holding a yellow vinyl rain jacket and an old three-battery metal torch hanging by its strap, flat window light, 1998 analog film.
(6) Forensic close-up on a steel table: an old white porcelain cartridge fuse holder opened, a thick lead fuse wire cut into two pieces with clean flat pinched ends (no melting, no soot), a plain yellow ruler scale without numbers beside it.
(7) Forensic evidence photo on a grey table: an L-shaped steel hand crank for starting a diesel engine with a round grip, a pair of black rubber boots lying on their side with red clay and grey ash caked on the soles, a pair of red-handled cutting pliers, plain evidence markers without numbers.
(8) Close-up of a blank lined page of an old cloth-bound notebook photographed under strong raking side light, faint indented grooves of handwriting visible only as shadows, nothing legible, torn paper stubs visible at the spine.
(9) Close-up of a metal bucket of grey coal-briquette ash, a small half-burned scrap of lined notebook paper with charred curled edges resting on top, nothing legible.
Realistic analog 1998 photography for tiles 1, 2, 4, 5, 6, 7, 8, 9; muted colours, natural light, no people, no bodies, no blood.
```
