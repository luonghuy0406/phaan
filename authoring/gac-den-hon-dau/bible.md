# Kịch bản gốc: Gác đèn Hòn Dáu (Hồ sơ 08, bản 2)

Viết lại 11/2026. Bản 1 chỉ có 3 nghi phạm, đề bài lộ thủ phạm, mẹo "lưỡng kim nung 100 phút" sai kỹ thuật; ảnh cũ in chữ sẵn, đã gỡ.
Trạm hải đăng Hòn Dáu là địa danh thật; mọi nhân vật, tàu, cơ quan cụ thể (Tin Đất Cảng, Đài TTDH Đồ Sơn…) đều hư cấu.

5 vòng, 25 tài liệu, 13 câu hỏi, 100–130 phút, **độ khó 4, có đồng phạm**. Nội dung dựng bằng `build_case.py`. **Chứa lời giải.**

## 1. Sự thật
**Ra tay: Vũ Văn Thắng** (42, phó trạm, máy và điện). **Đồng phạm: Hoàng Đức Nghĩa** (38, điện đài).
- Từ 3/7 Thắng rút dầu bán cho tàu HP-9127 (Phạm Văn Hải): 16 chuyến, 3.200 lít, giao ở cầu cảng Nam lúc 1 giờ sáng.
  Nghĩa hẹn giờ tàu vào, ghi sổ đài "liên lạc thử máy", lấy 100–150 nghìn/chuyến.
- 21/9 ông Quyết điện báo xí nghiệp (Nghĩa đánh điện): hao dầu, phiếu do Thắng ký, nghi tàu HP-9127; đề nghị cắt hợp đồng Tùng. 23/9 xí nghiệp trả lời (d12).
- 24/9 (thứ Năm, bão số 5): 19:00 Nghĩa xin nghỉ phép, bị từ chối. 21:30 ông Quyết soát sổ đài, khớp các đêm hao dầu, hỏi Nghĩa;
  định 6 giờ sáng điện bổ sung. 21:55 ở phòng máy Thắng dặn Nghĩa "Phần sổ sách mày lo, ghi đúng như tao dặn. Phần còn lại để tao" (Tùng nghe được).
- 22:45 Hải lên xin thuốc, về tàu 23:05 (tàu HP-8840 xác nhận, VHF 23:18). 23:00 ông Quyết ký sổ trực đèn. ~23:10 Tùng ngủ gật.
- 23:15 Thắng báo tủ điện hiên sau bị nước tạt; ông Quyết ghi sổ, ra cùng, không cầm đèn pin (đèn pha hiên còn sáng).
  ~23:20 Thắng đánh bằng tay quay máy phụ, đẩy qua lan can cạnh luống rau (đất đỏ, tro rắc chiều 23/9). Nghĩa lên tầng đèn xem Tùng ngủ.
  ~23:25 Thắng xé trang 60, đưa Nghĩa đốt ở bếp than tổ ong. 23:30 Nghĩa gọi đất liền "bình thường".
- 23:43 Thắng cắt dây chì cầu chì tổng bằng kìm cán đỏ; giả vờ máy phụ lọt khí. 23:46 Tùng xuống. Nghĩa viết chen "23:47 TT Quyết báo mất điện,
  ra kiểm tra tủ điện hiên sau" bằng bút bi đen trong túi áo. 0:00 đèn sáng. 0:05 Nghĩa báo đất liền.

**Nghi phạm giả:** Tùng (bị đề nghị đuổi việc; nói dối không ngủ, ghi bù dòng 23:30), Hải (mua dầu, nói dối; ở trên tàu suốt).

## 2. Chuỗi suy luận
- **Vòng 1 (9):** d00–d08. q1 án mạng (d03). q2 line d07:006 (căn cứ duy nhất của giờ 23:47).
- **Vòng 2 (6):** d09 Hải, d10 phòng trạm trưởng (đèn pin còn treo, trang 60 bị xé), d11 sổ Đài duyên hải, d12 điện văn, d13 hai tàu, d14 Nghĩa lần 2.
  q3 evidence (d02, d10). q4 line d08:004. q5 thẻ: bị điện báo đe doạ (Thắng, Tùng, Hải). q6 thẻ: ngoại phạm có người ngoài xác nhận (Hải).
- **Vòng 3 (4):** d15 giám định điện, d16 Thắng lần 2, d17 khám xét phòng máy, d18 giám định tay quay/ủng/kìm. q7 evidence (d15, d18). q8 line d16:002.
- **Vòng 4 (4):** d19 vết hằn trang 61, d20 sổ tay chủ tàu, d21 Tùng lần 2, d22 Nghĩa lần 3. q9 line d22:002. q10 line d09:004. q11 evidence (d19, d20).
- **Vòng 5 (2):** d23 khám xét bếp, phòng Nghĩa, sổ đài; d24 giám định giấy cháy và mực. q-accuse (Thắng, Nghĩa). q12 kết luận + kiểm sát viên AI.
