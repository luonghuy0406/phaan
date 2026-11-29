"""Dựng public/cases/quai-vat-21-khuon-mat/case.json (bản 2: hư cấu hoá, bối cảnh Sài Gòn 1999, khó, có đồng phạm).
Chạy ở thư mục gốc: python3 authoring/quai-vat-21-khuon-mat/build_case.py

Lời giải: phó giám đốc Châu Minh Khang (dựng vụ tống tiền) + tài xế giao hàng Phùng Văn Lực. Xem bible.md.
"""
import json
import os

CID = 'quai-vat-21-khuon-mat'
CA = ['Công an Thành phố Hồ Chí Minh', 'Phòng Cảnh sát hình sự']
DTV = 'Điều tra viên'
DTV_NAME = 'Thiếu tá Trần Ngọc Hân'
KP = ['Công ty TNHH Bánh kẹo Kim Phượng']


def tl(name, *pairs):
    return [{'n': i + 1, 'speaker': s or name, 'text': t} for i, (s, t) in enumerate(pairs)]


D = []
add = D.append

# ───────────── Vòng 1: lá thư thứ nhất ─────────────
add({'id': 'd00', 'stage': 1, 'type': 'people', 'title': 'Người bị hại và những người liên quan',
     'paragraphs': ['Danh sách lập ngày 15/1/1999, sau khi bánh quy bơ Kim Phượng tẩm độc xuất hiện trên kệ ở quận 6, quận 8 và quận 11.']})

add({'id': 'd01', 'stage': 1, 'type': 'newspaper', 'title': 'Báo Sài Gòn Tin Chiều: Bánh Tết tẩm độc trên kệ hàng',
     'masthead': 'Sài Gòn Tin Chiều', 'issue': 'Số 3.027', 'date': 'Thứ Sáu, 15/1/1999',
     'headline': 'Bánh quy bơ tẩm độc xuất hiện trên kệ hàng Tết',
     'deck': 'Một bé gái bảy tuổi phải cấp cứu. Kẻ gây án dán giấy ký tên "Mặt Nạ".',
     'image': 'images/d01-bao-chi.webp', 'imageCaption': 'Nhân viên một siêu thị ở quận 6 dỡ bánh Kim Phượng khỏi kệ sáng 15/1.',
     'paragraphs': [
         'Trong hai ngày 13 và 14/1, bảy hộp bánh quy bơ hiệu Kim Phượng có chứa chất độc được phát hiện tại sáu cửa hàng, siêu thị ở quận 6, quận 8 và quận 11. Sáu hộp có dán mẩu giấy đánh máy: "CÓ ĐỘC. ĂN LÀ CHẾT. MẶT NẠ".',
         'Hộp thứ bảy không có giấy cảnh báo. Chiều 14/1, bé Nguyễn Ngọc Thảo (7 tuổi, quận 8) ăn một miếng, thấy đắng nên nhổ ra, sau đó co giật và được đưa đi cấp cứu. Bé đã qua cơn nguy kịch.',
         'Công ty Bánh kẹo Kim Phượng đã thu hồi toàn bộ hàng Tết trên thị trường. Công an thành phố đã lập chuyên án.']})

add({'id': 'd02', 'stage': 1, 'type': 'report', 'title': 'Biên bản thu giữ bảy hộp bánh quy bơ tẩm độc',
     'header': CA, 'heading': 'Biên bản thu giữ', 'code': '35/TG', 'date': 'Ngày 14 tháng 1 năm 1999',
     'sections': [
         {'heading': '1. Nơi thu giữ', 'paragraphs': [
             'Siêu thị Sao Mai (quận 6): 1 hộp. Siêu thị Phú Lâm (quận 6): 1 hộp. Cửa hàng Hồng Ân (quận 11): 1 hộp. Cửa hàng Ngọc Lan (quận 8): 1 hộp. Cửa hàng Bình Phú (quận 6): 1 hộp.',
             'Tạp hoá Út Mai (quận 8): 2 hộp, gồm 1 hộp có giấy cảnh báo thu trên kệ và 1 hộp không có giấy, đã bán cho mẹ bé Thảo chiều 14/1 (thu lại tại nhà).']},
         {'heading': '2. Mô tả', 'paragraphs': [
             'Hộp giấy bánh quy bơ Kim Phượng 400 g, in ngày sản xuất 26/12/1998. Bên trong là túi nhựa hàn kín mép. Vỏ hộp nguyên, nắp hộp dán lại bằng hồ.',
             'Giấy cảnh báo khổ 5 × 8 cm, chữ đánh máy, dán bằng hồ lên mặt trước hộp.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd03', 'stage': 1, 'type': 'report', 'title': 'Kết quả giám định chất độc trong bánh',
     'header': ['Phân viện Khoa học hình sự tại TP Hồ Chí Minh', 'Bộ Công an'], 'heading': 'Kết luận giám định', 'code': '061/GĐ', 'date': 'Ngày 16 tháng 1 năm 1999',
     'sections': [
         {'heading': '1. Chất độc', 'paragraphs': ['Trong cả bảy hộp, mặt bánh được rắc **kali xyanua** dạng bột, khoảng 2 g mỗi hộp. Lượng này đủ gây tử vong cho người lớn.',
                                                   'Kali xyanua thường dùng trong nghề xi mạ vàng, bạc; không bán tự do.']},
         {'heading': '2. Túi nhựa bên trong', 'paragraphs': ['Mép trên của túi nhựa bị cắt rồi **hàn lại bằng máy hàn nhiệt**. Đường hàn mới nằm thấp hơn đường hàn gốc của nhà máy khoảng 1 cm.']},
         {'heading': '3. Bé Nguyễn Ngọc Thảo', 'paragraphs': ['Bé ăn phải một lượng nhỏ, nhổ ra ngay vì vị đắng, nên qua khỏi.']}],
     'signature': 'Giám định viên: Thượng tá Võ Thành Nhân'})

add({'id': 'd04', 'stage': 1, 'type': 'letter', 'title': 'Lá thư thứ nhất ký tên "Mặt Nạ" (gửi ngày 11/1)',
     'date': 'Thư đánh máy, bưu điện quận 5 đóng dấu ngày 11/1/1999',
     'greeting': 'Gửi bà Lý Thị Kim Phượng,',
     'paragraphs': [
         'Bánh quy bơ lô KP-1228 của bà đã có thêm thứ gia vị đặc biệt của chúng tôi. Vài ngày nữa nó sẽ nằm trên kệ, có dán giấy báo trước, vì chúng tôi chưa muốn ai chết. Lần sau thì chưa chắc.',
         'Bà chuẩn bị hai tỷ đồng, toàn tờ năm mươi nghìn. Chờ thư sau.',
         'Báo công an thì cứ báo. Công an không bắt được người không có mặt.'],
     'signature': 'MẶT NẠ'})

add({'id': 'd05', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của bà Lý Thị Kim Phượng (giám đốc Công ty Kim Phượng)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '09 giờ 00 ngày 15/1/1999',
     'fields': [{'label': 'Người khai', 'value': 'Lý Thị Kim Phượng, 63 tuổi, giám đốc Công ty TNHH Bánh kẹo Kim Phượng'}],
     'lines': tl('Lý Thị Kim Phượng',
         (DTV, 'Bà nhận lá thư khi nào?'),
         (None, 'Sáng 11/1, bưu điện đưa tới, đề gửi tận tay tôi. Tôi đưa liền cho Khang, con rể tôi, phó giám đốc lo tài chính.'),
         (DTV, 'Thư nhắc tới lô KP-1228. Những ai biết số lô ấy?'),
         (None, 'Mã lô chỉ in trên thùng carton trong kho và trên phiếu xuất kho nội bộ. Hộp bánh bán ngoài chợ chỉ in ngày sản xuất. Người ngoài mua bánh không thể biết lô KP-1228.'),
         (DTV, 'Công ty có ai bất mãn không?'),
         (None, 'Cậu Bảo, trưởng phòng kiểm nghiệm cũ, tháng 9 năm ngoái bị cho nghỉ sau vụ một lô kẹo dừa bị mốc. Cậu ấy viết mấy lá thư đòi minh oan. Còn bên Phương Nam thì giành khách của tôi mấy năm nay.'),
         (DTV, 'Công ty định làm gì nếu bị đòi tiền?'),
         (None, 'Tiền thì tôi chịu mất. Tôi chỉ sợ có đứa nhỏ nào nữa như bé Thảo.')),
     'signature': 'Người khai: Lý Thị Kim Phượng'})

add({'id': 'd06', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của phó giám đốc Châu Minh Khang',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '10 giờ 30 ngày 15/1/1999',
     'fields': [{'label': 'Người khai', 'value': 'Châu Minh Khang, 41 tuổi, phó giám đốc phụ trách tài chính, con rể bà Phượng'}],
     'lines': tl('Châu Minh Khang',
         (DTV, 'Anh làm gì khi nhận lá thư?'),
         (None, 'Tôi đề nghị báo công an liền, đồng thời thu hồi toàn bộ hàng Tết cho chắc. Mẹ tôi đồng ý.'),
         (DTV, 'Ai giữ phiếu xuất kho lô KP-1228?'),
         (None, 'Phòng kho với phòng kế toán. Nhưng phiếu xuất cũng đi theo xe ra cửa hàng, ai cầm cũng thấy.'),
         (DTV, 'Từ sau Tết dương lịch anh có ở lại xưởng buổi tối lần nào không?'),
         (None, 'Không. Từ 31/12 tới giờ tôi không ở lại xưởng buổi tối lần nào, tối nào cũng về ăn cơm với vợ con.'),
         (DTV, 'Anh nghĩ ai làm?'),
         (None, 'Tôi không dám nói bừa. Nhưng người hiểu máy móc, hiểu bao bì công ty thì không nhiều.')),
     'signature': 'Người khai: Châu Minh Khang'})

add({'id': 'd07', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của Lâm Quốc Bảo (nguyên trưởng phòng kiểm nghiệm)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '14 giờ 00 ngày 15/1/1999',
     'fields': [{'label': 'Người khai', 'value': 'Lâm Quốc Bảo, 45 tuổi, nguyên trưởng phòng kiểm nghiệm Công ty Kim Phượng (nghỉ việc 9/1998)'}],
     'lines': tl('Lâm Quốc Bảo',
         (DTV, 'Từ khi nghỉ việc anh làm gì?'),
         (None, 'Tôi dạy kèm hoá cho học sinh, tối chạy xe ôm ở Gò Vấp.'),
         (DTV, 'Anh có viết thư cho công ty?'),
         (None, 'Có, ba lá thư đánh máy đòi minh oan, ký tên tôi đàng hoàng. Lô kẹo mốc là do kho dột, không phải do tôi. Tôi không bao giờ viết thư nặc danh.'),
         (DTV, 'Từ khi nghỉ anh có quay lại công ty không?'),
         (None, 'Chưa lần nào. Thẻ ra vào bị thu từ tháng 9.'),
         (DTV, 'Tối 8/1 anh ở đâu?'),
         (None, 'Ở phòng trọ một mình ở Gò Vấp. Không ai làm chứng.')),
     'signature': 'Người khai: Lâm Quốc Bảo'})

add({'id': 'd08', 'stage': 1, 'type': 'scan', 'title': 'Sơ đồ các điểm phát hiện bánh tẩm độc',
     'image': 'images/d08-so-do.webp', 'caption': 'Sơ đồ lập ngày 15/1/1999: sáu điểm phát hiện ở quận 6, quận 8, quận 11 và xưởng Kim Phượng ở Bình Phú.'})

# ───────────── Vòng 2: máy hàn số 3 ─────────────
add({'id': 'd09', 'stage': 2, 'type': 'report', 'title': 'Kết luận giám định đường hàn và chữ đánh máy',
     'header': ['Phân viện Khoa học hình sự tại TP Hồ Chí Minh', 'Bộ Công an'], 'heading': 'Kết luận giám định', 'code': '074/GĐ', 'date': 'Ngày 20 tháng 1 năm 1999',
     'sections': [
         {'heading': '1. Đường hàn', 'paragraphs': [
             'Trên cả 7 túi nhựa, đường hàn mới có **một khía lõm 0,8 mm lặp lại đều mỗi 42 mm**, dấu của lưỡi hàn bị sứt.',
             'Đối chiếu mẫu túi hàn thử trên 5 máy hàn của xưởng đóng gói Kim Phượng: **chỉ máy số 3** để lại khía 0,8 mm mỗi 42 mm. Bốn máy còn lại cho đường hàn trơn.']},
         {'heading': '2. Chữ đánh máy', 'paragraphs': [
             'Thư ngày 11/1 và sáu mẩu giấy cảnh báo đánh trên **cùng một máy chữ cơ có dấu tiếng Việt**. Ở thư, mọi chữ "ư" đều in thiếu nửa móc trên.',
             'Ba lá thư ký tên Lâm Quốc Bảo gửi công ty năm 1998 đánh trên **một máy chữ khác**, chữ "ư" đầy đủ.']}],
     'signature': 'Giám định viên: Thượng tá Võ Thành Nhân'})

add({'id': 'd10', 'stage': 2, 'type': 'report', 'title': 'Sổ bảo trì máy hàn xưởng đóng gói (trích)',
     'header': KP, 'heading': 'Sổ bảo trì thiết bị', 'date': 'Xưởng đóng gói, Bình Phú, quận 6',
     'sections': [
         {'heading': '18/11/1998', 'paragraphs': ['Máy hàn số 3: lưỡi hàn sứt một chỗ, đường hàn có khía. Đã đặt lưỡi mới, vẫn cho chạy.']},
         {'heading': '31/12/1998', 'paragraphs': ['Ngừng máy số 3, rút điện, dán niêm "chờ thay lưỡi". Bộ đếm chu kỳ: **418.230**.']},
         {'heading': '12/1/1999', 'paragraphs': ['Thay lưỡi máy số 3. Bộ đếm trước khi thay: **418.244** (tăng 14 chu kỳ so với lúc dán niêm). Niêm dán bị rách một góc.']}],
     'signature': 'Tổ trưởng bảo trì: Hồ Văn Sang'})

add({'id': 'd11', 'stage': 2, 'type': 'report', 'title': 'Sổ bảo vệ: người ra vào ngoài giờ từ 31/12 đến 12/1 (trích)',
     'header': KP, 'heading': 'Sổ trực bảo vệ cổng xưởng', 'date': 'Trích từ 31/12/1998 đến 12/1/1999',
     'sections': [
         {'heading': '5/1 (ban ngày)', 'paragraphs': ['9:00–9:30: ông Lâm Quốc Bảo (nhân viên cũ) vào phòng hành chính lấy sổ bảo hiểm. Bảo vệ đi kèm suốt, không vào xưởng.']},
         {'heading': '8/1 (ngoài giờ)', 'paragraphs': [
             '20:30–23:50: tài xế **Phùng Văn Lực**, bốc hàng lên xe tuyến 4 tại kho.',
             '21:10–23:40: phó giám đốc **Châu Minh Khang**, ghi "kiểm kê", tự mở cửa xưởng đóng gói.']},
         {'heading': 'Các tối khác', 'paragraphs': ['Không có ai ra vào ngoài giờ.']},
         {'heading': 'Ghi chú', 'paragraphs': ['Chìa khoá xưởng đóng gói do phó giám đốc giữ. Kho và xưởng đóng gói thông nhau qua một cửa nội bộ.']}],
     'signature': 'Bảo vệ trưởng: Nguyễn Văn Ri'})

add({'id': 'd12', 'stage': 2, 'type': 'testimony', 'title': 'Lời khai của tài xế Phùng Văn Lực',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '08 giờ 00 ngày 21/1/1999',
     'fields': [{'label': 'Người khai', 'value': 'Phùng Văn Lực, 34 tuổi, tài xế xe tải giao hàng Công ty Kim Phượng'}],
     'lines': tl('Phùng Văn Lực',
         (DTV, 'Anh làm gì ở Kim Phượng?'),
         (None, 'Em lái xe tải giao hàng tuyến số 4: quận 6, quận 8, quận 11. Tối nào có hàng gấp thì ở lại bốc hàng.'),
         (DTV, 'Tối 8/1 anh làm gì trong công ty?'),
         (None, 'Bốc hàng lên xe cho chuyến sáng hôm sau, ở ngoài kho thôi, em không vô xưởng đóng gói.'),
         (DTV, 'Anh có nợ ai không?'),
         (None, 'Dạ không. Lương em đủ sống.')),
     'signature': 'Người khai: Phùng Văn Lực'})

add({'id': 'd13', 'stage': 2, 'type': 'testimony', 'title': 'Lời khai của bà Trịnh Mỹ Dung (giám đốc kinh doanh Công ty Phương Nam)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '14 giờ 00 ngày 21/1/1999',
     'fields': [{'label': 'Người khai', 'value': 'Trịnh Mỹ Dung, 38 tuổi, giám đốc kinh doanh Công ty Bánh kẹo Phương Nam'}],
     'lines': tl('Trịnh Mỹ Dung',
         (DTV, 'Phương Nam được lợi gì từ vụ này?'),
         (None, 'Hàng Tết Kim Phượng rút khỏi kệ thì khách mua hàng tụi tôi. Nói không lợi là nói dối. Nhưng không ai bên tôi mong chuyện độc hại.'),
         (DTV, 'Chị quen ông Tài, tổng đại lý chợ Bình Tây?'),
         (None, 'Quen sơ thôi. Tôi chỉ gặp ông ấy sau khi báo đăng tin bánh độc, ông ấy tự tìm tới hỏi lấy hàng.'),
         (DTV, 'Ngày 10/1 ông Tài đặt 3.000 thùng bánh Tết Phương Nam, ba ngày trước khi bánh độc xuất hiện. Chị giải thích sao?'),
         (None, 'Tôi không nhớ ngày. Đơn hàng Tết thì tháng nào chẳng có.')),
     'signature': 'Người khai: Trịnh Mỹ Dung'})

add({'id': 'd14', 'stage': 2, 'type': 'letter', 'title': 'Lá thư thứ hai ký tên "Mặt Nạ" (gửi ngày 20/1)',
     'date': 'Thư đánh máy, bưu điện quận 5 đóng dấu ngày 20/1/1999',
     'greeting': 'Gửi bà Phượng,',
     'paragraphs': [
         'Bà đã thấy chúng tôi giữ lời. Bây giờ đến lượt bà.',
         'Tối thứ Ba 2/2, ông Khang đi một mình, tàu Thống Nhất chiều ra Bắc, ngồi toa số 5. Hai tỷ đồng toàn tờ năm mươi nghìn, đựng trong một túi du lịch. Không đánh dấu tiền, không chép số sê-ri. Nếu có, hộp sau sẽ không có giấy dán.',
         'Qua ga Dĩ An, khi thấy một chiếc đèn bão buộc vải trắng bên trái đường ray thì ném túi xuống.'],
     'signature': 'MẶT NẠ'})

# ───────────── Vòng 3: chiếc túi du lịch ─────────────
add({'id': 'd15', 'stage': 3, 'type': 'report', 'title': 'Biên bản phục kích giao tiền đêm 2/2/1999',
     'header': CA, 'heading': 'Biên bản', 'code': '12/PK', 'date': 'Ngày 3 tháng 2 năm 1999',
     'sections': [
         {'heading': '1. Trên tàu', 'paragraphs': [
             'Bốn trinh sát mặc thường phục đi toa 5 và toa 6. Ông Khang lên tàu lúc 19:20 ở ga Sài Gòn, mang **một túi du lịch vải màu xanh**, tự đặt lên giá hành lý.',
             '20:12, quá ga Dĩ An khoảng 2 km, ông Khang mở cửa cuối toa ném túi xuống phía trái. Tàu không dừng.']},
         {'heading': '2. Dưới đất', 'paragraphs': [
             'Vì thư không cho biết điểm ném, tổ mặt đất từ ga Dĩ An đến nơi lúc 20:40. Chỉ thấy một đèn bão buộc vải trắng cắm trên cọc tre cạnh đường ray. **Không thấy túi.**',
             'Trên đường đất song song đường ray có vết bánh xe tải nhỏ còn mới.']},
         {'heading': '3. Tiền', 'paragraphs': ['Theo yêu cầu của ông Khang, công an không đánh dấu và không chép số sê-ri tờ tiền.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd16', 'stage': 3, 'type': 'testimony', 'title': 'Lời khai lần hai của Châu Minh Khang',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '09 giờ 00 ngày 3/2/1999',
     'fields': [{'label': 'Người khai', 'value': 'Châu Minh Khang, phó giám đốc Công ty Kim Phượng'}],
     'lines': tl('Châu Minh Khang',
         (DTV, 'Anh kể lại việc chuẩn bị tiền.'),
         (None, 'Sáng 1/2 tôi rút hai tỷ ở ngân hàng, mang về cất két công ty. Chiều 2/2 tôi tự tay xếp đủ hai tỷ vào túi du lịch, kéo khoá lại, không để ai đụng vào.'),
         (DTV, 'Vì sao anh không đồng ý cho công an đánh dấu tiền?'),
         (None, 'Thư dặn có dấu thì hộp sau không dán giấy. Tôi không dám đánh đổi mạng người.'),
         (DTV, 'Trên tàu thì sao?'),
         (None, 'Quá ga Dĩ An tôi thấy cái đèn bão buộc vải trắng bên trái, mở cửa cuối toa ném túi xuống đúng như thư dặn.')),
     'signature': 'Người khai: Châu Minh Khang'})

add({'id': 'd17', 'stage': 3, 'type': 'report', 'title': 'Xác nhận của ngân hàng về khoản chi tiền mặt ngày 1/2/1999',
     'header': ['Ngân hàng Ngoại thương Việt Nam', 'Chi nhánh TP Hồ Chí Minh'], 'heading': 'Giấy xác nhận', 'code': '27/XN', 'date': 'Ngày 4 tháng 2 năm 1999',
     'sections': [
         {'heading': '1. Khoản chi', 'paragraphs': ['Ngày 1/2/1999 chi tiền mặt **2.000.000.000 đồng** từ tài khoản Công ty TNHH Bánh kẹo Kim Phượng, người nhận: ông Châu Minh Khang.']},
         {'heading': '2. Mệnh giá và đóng gói', 'paragraphs': [
             'Toàn bộ tờ 50.000 đồng: **40.000 tờ**, 400 thếp, mỗi thếp có băng niêm phong của ngân hàng ghi ngày 01/02/1999.',
             'Đóng thành 4 bao. **Tổng trọng lượng khoảng 42 kg** (mỗi tờ khoảng 1 g). Hai bảo vệ ngân hàng khiêng ra xe.']}],
     'signature': 'Trưởng phòng ngân quỹ: Đặng Thị Bích'})

add({'id': 'd18', 'stage': 3, 'type': 'report', 'title': 'Biên bản xác minh lời nhân viên toa số 5',
     'header': CA, 'heading': 'Biên bản xác minh', 'code': '19/XM', 'date': 'Ngày 4/2/1999',
     'sections': [
         {'heading': 'Nội dung', 'paragraphs': [
             'Anh Lê Văn Hoà, nhân viên toa số 5 tàu Thống Nhất chiều 2/2, cho biết: hành khách mặc áo sơ mi trắng (đã nhận diện qua ảnh là ông Châu Minh Khang) **xách túi du lịch màu xanh bằng một tay**, tự nhấc lên giá hành lý trên đầu, không nhờ ai.',
             'Lúc 20:12 hành khách này đứng cuối toa, mở cửa, **một tay** ném túi ra ngoài.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd19', 'stage': 3, 'type': 'report', 'title': 'Biên bản xác minh lời bà bán nước cạnh đường ray Dĩ An',
     'header': CA, 'heading': 'Biên bản xác minh', 'code': '20/XM', 'date': 'Ngày 5/2/1999',
     'sections': [
         {'heading': 'Nội dung', 'paragraphs': [
             'Bà Võ Thị Lài, bán nước ở đầu con đường đất song song đường ray, cách ga Dĩ An khoảng 2 km, cho biết:',
             'Khoảng 19:50 tối 2/2, một **xe tải nhỏ thùng trắng, hông xe sơn chữ "Kim Phượng"** chạy vào đường đất rồi tắt đèn đậu. Một người đàn ông cắm cây đèn bão bên đường ray.',
             'Lúc tàu chạy qua, có cái túi văng xuống. Người đó chạy ra lượm, quăng lên thùng xe, xe chạy về hướng Sài Gòn.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd20', 'stage': 3, 'type': 'report', 'title': 'Sổ xe ra vào kho Kim Phượng ngày 2/2/1999 (trích)',
     'header': KP, 'heading': 'Sổ xe ra vào kho', 'date': 'Ngày 2/2/1999',
     'sections': [
         {'heading': 'Xe tải 51C-073.18 (tuyến 4)', 'paragraphs': [
             'Ra 18:35. Người lái: **Phùng Văn Lực**. Ghi: "giao hàng gấp quận 8".',
             'Vào 22:40. Đồng hồ cây số tăng **64 km**.',
             'Không có phiếu giao hàng nào của xe này trong tối 2/2. Từ kho Bình Phú tới quận 8 và quay về khoảng 12 km.']},
         {'heading': 'Ghi chú', 'paragraphs': ['Từ kho Bình Phú tới đoạn đường ray cách ga Dĩ An 2 km, đi và về khoảng 60 km.']}],
     'signature': 'Thủ kho: Trương Thị Mai'})

add({'id': 'd21', 'stage': 3, 'type': 'testimony', 'title': 'Lời khai lần hai của Phùng Văn Lực',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '14 giờ 00 ngày 4/2/1999',
     'fields': [{'label': 'Người khai', 'value': 'Phùng Văn Lực, tài xế giao hàng tuyến số 4'}],
     'lines': tl('Phùng Văn Lực',
         (DTV, 'Tối 2/2 anh ở đâu?'),
         (None, 'Em bị sốt, nằm ở nhà trọ quận 8 từ chiều tới sáng, không đi đâu hết.'),
         (DTV, 'Xe tải tuyến 4 tối đó ai lái?'),
         (None, 'Chiều em gửi xe ở kho rồi về. Ai lấy xe thì em không biết.'),
         (DTV, 'Anh có hay ra phía Dĩ An?'),
         (None, 'Em chạy nội thành, ra Dĩ An làm chi.')),
     'signature': 'Người khai: Phùng Văn Lực'})

# ───────────── Vòng 4: tuyến số 4 ─────────────
add({'id': 'd22', 'stage': 4, 'type': 'testimony', 'title': 'Lời khai của ông Ngô Văn Tài (tổng đại lý chợ Bình Tây)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '09 giờ 00 ngày 6/2/1999',
     'fields': [{'label': 'Người khai', 'value': 'Ngô Văn Tài, 52 tuổi, tổng đại lý bánh kẹo chợ Bình Tây, quận 6'}],
     'lines': tl('Ngô Văn Tài',
         (DTV, 'Ông đặt 3.000 thùng bánh Tết Phương Nam ngày 10/1. Ai báo trước cho ông chuyện bánh độc?'),
         (None, 'Không ai báo hết. Hợp đồng nguyên tắc với Phương Nam tôi ký từ 20/11 năm ngoái, chị Dung với tôi ngồi với nhau ba bận. Ngày 10/1 chỉ là đơn đặt theo lịch hợp đồng.'),
         (DTV, 'Vì sao năm nay ông chuyển sang lấy hàng Phương Nam?'),
         (None, 'Phương Nam chiết khấu cao hơn Kim Phượng hai phần trăm. Buôn bán thì vậy.'),
         (DTV, 'Ông có giấy tờ không?'),
         (None, 'Hợp đồng ngày 20/11/1998 đây, có chữ ký chị Dung, có mộc công ty.')),
     'signature': 'Người khai: Ngô Văn Tài'})

add({'id': 'd23', 'stage': 4, 'type': 'report', 'title': 'Đối chiếu các điểm phát hiện bánh độc với tuyến giao hàng',
     'header': CA, 'heading': 'Biên bản đối chiếu', 'code': '24/ĐC', 'date': 'Ngày 6/2/1999',
     'sections': [
         {'heading': '1. Tuyến giao hàng', 'paragraphs': ['Công ty Kim Phượng có 7 tuyến xe giao hàng. **Cả sáu điểm phát hiện bánh độc đều thuộc tuyến số 4**, do tài xế Phùng Văn Lực phụ trách. Không điểm nào thuộc tuyến khác.']},
         {'heading': '2. Ngày 13/1', 'paragraphs': ['Phiếu giao hàng cho thấy trưa 13/1 xe tuyến 4 giao bổ sung bánh quy bơ tới **cả sáu điểm**, chủ cửa hàng ký nhận. Các hộp độc được phát hiện từ chiều 13/1.']},
         {'heading': '3. Nguồn hàng', 'paragraphs': ['Sáu điểm này chỉ nhận bánh Kim Phượng từ xe công ty, không lấy qua đại lý.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd24', 'stage': 4, 'type': 'testimony', 'title': 'Lời khai của bà Nguyễn Thị Út (chủ tạp hoá Út Mai, quận 8)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '14 giờ 00 ngày 6/2/1999',
     'fields': [{'label': 'Người khai', 'value': 'Nguyễn Thị Út, 55 tuổi, chủ tạp hoá Út Mai, quận 8'}],
     'lines': tl('Nguyễn Thị Út',
         (DTV, 'Trưa 13/1 ai giao bánh Kim Phượng cho bà?'),
         (None, 'Cậu Lực lái xe Kim Phượng, như mọi tuần. Cậu tự xách thùng vô, tự xếp lên kệ.'),
         (DTV, 'Hôm đó có gì khác?'),
         (None, 'Xếp xong cậu còn đứng sửa lại kệ bánh quy bơ một hồi lâu, tôi kêu vô uống nước cậu cũng không vô. Mọi bữa cậu đi liền.'),
         (DTV, 'Bánh quy bơ của bà còn lấy từ ai khác không?'),
         (None, 'Không. Hàng Kim Phượng tôi chỉ nhận từ xe công ty.')),
     'signature': 'Người khai: Nguyễn Thị Út'})

add({'id': 'd25', 'stage': 4, 'type': 'report', 'title': 'Biên bản xác minh nguồn kali xyanua tại tiệm mạ Kim Long (quận 5)',
     'header': CA, 'heading': 'Biên bản xác minh', 'code': '26/XM', 'date': 'Ngày 7/2/1999',
     'sections': [
         {'heading': '1. Sổ bán hoá chất', 'paragraphs': ['Ngày 4/1/1999: "200 g kali xyanua. Người mua: **Lực**, mua giùm tiệm mạ người quen ở quận 8. 400.000 đồng."']},
         {'heading': '2. Nhận diện', 'paragraphs': ['Bà Lâm Ngọc Anh, chủ tiệm, nhận ra Phùng Văn Lực trong 6 ảnh: "Cậu mặc áo đồng phục có chữ KP trên túi ngực."']},
         {'heading': '3. Xác minh', 'paragraphs': ['Ở quận 8 không có tiệm mạ nào nhờ Lực mua hoá chất.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd26', 'stage': 4, 'type': 'report', 'title': 'Báo cáo kiểm toán sơ bộ Công ty Kim Phượng',
     'header': ['Công ty Kiểm toán Sài Gòn'], 'heading': 'Báo cáo sơ bộ', 'code': '08/KT', 'date': 'Ngày 8 tháng 2 năm 1999',
     'sections': [
         {'heading': '1. Lịch kiểm toán', 'paragraphs': ['Theo thư ngày 28/12/1998 gửi phó giám đốc Châu Minh Khang, đợt kiểm toán năm 1998 bắt đầu ngày 22/2/1999.']},
         {'heading': '2. Nhập khống', 'paragraphs': ['Từ tháng 3 đến tháng 11/1998, công ty trả **1,8 tỷ đồng** cho "Cơ sở Thành Đạt" để mua bơ và bột mì. Cơ sở này không có thật. Mọi phiếu nhập do ông Khang duyệt.']},
         {'heading': '3. Tiêu huỷ hàng thu hồi', 'paragraphs': ['Biên bản tiêu huỷ ngày 18/1 do ông Khang đề nghị ghi 38.000 thùng. Thẻ kho trước khi thu hồi chỉ có 31.200 thùng. **6.800 thùng chưa từng tồn tại** đã được ghi là tiêu huỷ, khớp với số nguyên liệu nhập khống.']}],
     'signature': 'Kiểm toán viên: Phan Thanh Tâm'})

# ───────────── Vòng 5: máy chữ và băng niêm phong ─────────────
add({'id': 'd27', 'stage': 5, 'type': 'report', 'title': 'Biên bản khám xét nhà trọ của Phùng Văn Lực',
     'header': CA, 'heading': 'Biên bản khám xét', 'code': '41/KX', 'date': 'Ngày 9/2/1999',
     'sections': [
         {'heading': '1. Gầm giường', 'paragraphs': ['Một **máy chữ cơ hiệu Olympia có dấu tiếng Việt**, bọc trong bao tải. Một túi du lịch vải màu xanh, bên trong là giấy báo cắt cỡ tờ tiền, lẫn đất đỏ và cỏ khô.']},
         {'heading': '2. Tủ quần áo', 'paragraphs': ['12 chỉ vàng nhẫn kèm hoá đơn tiệm vàng chợ Bình Tây ngày 5/2/1999.', 'Một tờ giấy ghi nợ "bao lô" 140 triệu, gạch chéo, ghi "đã trả 5/2".']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd28', 'stage': 5, 'type': 'report', 'title': 'Biên bản khám xét nhà để xe của gia đình Châu Minh Khang',
     'header': CA, 'heading': 'Biên bản khám xét', 'code': '42/KX', 'date': 'Ngày 9/2/1999',
     'sections': [
         {'heading': '1. Thu giữ', 'paragraphs': ['Sau dãy thùng sơn có 4 thùng giấy đựng **1.700.000.000 đồng, toàn tờ 50.000**, phần lớn còn nguyên **băng niêm phong ngân hàng ghi ngày 01/02/1999**.']},
         {'heading': '2. Đối chiếu', 'paragraphs': ['Số sê-ri tờ đầu và tờ cuối của 340 thếp trùng bảng kê ngân hàng lưu khi chi tiền cho ông Khang ngày 1/2.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd29', 'stage': 5, 'type': 'report', 'title': 'Kết luận giám định máy chữ Olympia',
     'header': ['Phân viện Khoa học hình sự tại TP Hồ Chí Minh', 'Bộ Công an'], 'heading': 'Kết luận giám định', 'code': '102/GĐ', 'date': 'Ngày 12 tháng 2 năm 1999',
     'sections': [
         {'heading': '1. Đối chiếu chữ', 'paragraphs': ['Máy chữ thu ở nhà trọ Phùng Văn Lực có phím "ư" gãy nửa móc. Đây là máy đã đánh hai lá thư "Mặt Nạ" và sáu mẩu giấy cảnh báo.']},
         {'heading': '2. Nguồn gốc', 'paragraphs': ['Số máy trùng với máy chữ phòng kế toán Kim Phượng được thanh lý ngày 15/12/1998. Biên bản thanh lý do ông **Châu Minh Khang** ký, ghi "bán phế liệu", không có tên người mua.']},
         {'heading': '3. Dấu vân tay', 'paragraphs': ['Vân tay của Phùng Văn Lực trên nhiều phím chữ. Vân tay của **Châu Minh Khang** ở mặt trong nắp hộp ruy-băng.']}],
     'signature': 'Giám định viên: Thượng tá Võ Thành Nhân'})

CARDS = ['khang', 'luc', 'bao', 'dung']
NAMES = ['Châu Minh Khang', 'Phùng Văn Lực', 'Lâm Quốc Bảo', 'Trịnh Mỹ Dung']
Q = [
    {'id': 'q1', 'stage': 1, 'type': 'choice', 'title': 'Kẻ đầu độc muốn gì?',
     'prompt': 'Theo hồ sơ đang mở, nhận định nào về mục đích của "Mặt Nạ" đứng vững?',
     'options': ['Mặt Nạ là kẻ thù hằn muốn giết thật nhiều người tiêu dùng; giấy cảnh báo chỉ là trò khoe khoang, rơi mất ở hộp thứ bảy là do cố ý.',
                 'Mặt Nạ muốn tống tiền công ty: bánh có giấy báo trước để gây hoảng loạn mà chưa giết ai, rồi đòi hai tỷ đồng tiền mặt.',
                 'Mặt Nạ là người của hãng đối thủ chỉ muốn đẩy Kim Phượng khỏi thị trường Tết, chuyện đòi tiền trong thư chỉ để đánh lạc hướng công an.'],
     'answer': [1],
     'nudges': {'0': {'message': 'Thư nói gì về việc dán giấy? Thư đòi gì?'},
                '2': {'message': 'Ở vòng này chưa có tài liệu nào nối Mặt Nạ với hãng đối thủ. Thư đòi cụ thể điều gì?'}},
     'hints': ['Đọc lá thư thứ nhất và biên bản thu giữ.', 'Vì sao có giấy cảnh báo? Thư đòi gì?',
               'd04: "có dán giấy báo trước, vì chúng tôi chưa muốn ai chết"; đòi hai tỷ toàn tờ năm mươi nghìn. d02: sáu trong bảy hộp có giấy.'],
     'solved': 'Đây là một vụ tống tiền. Câu hỏi tiếp theo: kẻ viết thư biết những gì?',
     'explanation': [{'title': 'Giấy cảnh báo', 'body': ['d02: sáu trong bảy hộp có giấy "CÓ ĐỘC. ĂN LÀ CHẾT". d04: "chúng tôi chưa muốn ai chết".']},
                     {'title': 'Đòi tiền', 'body': ['d04: hai tỷ đồng, toàn tờ năm mươi nghìn.']},
                     {'title': 'Hộp thứ bảy', 'body': ['d01, d02: một hộp không có giấy, bé Thảo phải cấp cứu.']}]},
    {'id': 'q2', 'stage': 1, 'type': 'evidence', 'need': 2, 'title': 'Lô KP-1228',
     'prompt': 'Ghim 2 tài liệu cho thấy người viết thư có nguồn tin từ bên trong Công ty Kim Phượng.',
     'answer': ['d04', 'd05'],
     'nudges': [{'any': ['d02'], 'near': True, 'message': 'Biên bản cho biết hộp in gì. Ai nói mã lô chỉ có ở đâu?'},
                {'any': ['d06'], 'near': True, 'message': 'Anh Khang nói phiếu xuất ai cũng thấy. Hãy tìm lời của người nắm rõ chuyện in mã lô.'}],
     'hints': ['Một lá thư, một lời khai.', 'Thư nhắc tới con số nào? Con số ấy in ở đâu?',
               'd04: "Bánh quy bơ lô KP-1228". d05 dòng 4: mã lô chỉ in trên thùng carton trong kho và phiếu xuất kho nội bộ, hộp bán ngoài chợ chỉ in ngày sản xuất.'],
     'solved': 'Kẻ viết thư biết mã lô nội bộ. Hắn có người, hoặc chính là người, ở trong Kim Phượng.',
     'explanation': [{'title': 'Lá thư', 'body': ['d04: gọi đúng "lô KP-1228".']},
                     {'title': 'Mã lô', 'body': ['d05 dòng 4: chỉ in trên thùng trong kho và phiếu xuất kho nội bộ.']},
                     {'title': 'Vậy', 'body': ['Người mua bánh ngoài chợ không thể biết mã lô.']}]},
    {'id': 'q3', 'stage': 2, 'type': 'evidence', 'need': 2, 'title': 'Máy hàn số 3',
     'prompt': 'Ghim 2 tài liệu cho thấy túi bánh được hàn lại ngay trong xưởng Kim Phượng, trong khoảng từ 31/12 đến 12/1.',
     'answer': ['d09', 'd10'],
     'nudges': [{'any': ['d03'], 'near': True, 'message': 'Kết quả này chỉ nói túi được hàn lại. Cần biết bằng máy nào, vào lúc nào.'},
                {'any': ['d11'], 'near': True, 'message': 'Sổ bảo vệ cho biết ai ra vào. Trước hết cần chứng minh việc hàn diễn ra trong xưởng.'}],
     'hints': ['Một kết luận giám định, một sổ bảo trì.', 'Khía 0,8 mm khớp máy nào? Máy ấy được dùng lúc nào dù đã dán niêm?',
               'd09: khía 0,8 mm mỗi 42 mm chỉ khớp máy số 3. d10: máy số 3 dán niêm từ 31/12, đến 12/1 bộ đếm tăng 14 chu kỳ, niêm rách góc.'],
     'solved': 'Ai đó đã bóc niêm, dùng máy hàn số 3 trong xưởng Kim Phượng sau ngày 31/12.',
     'explanation': [{'title': 'Khía hàn', 'body': ['d09: khía 0,8 mm lặp mỗi 42 mm, chỉ máy số 3 để lại.']},
                     {'title': 'Bộ đếm', 'body': ['d10: 31/12 dán niêm ở 418.230; 12/1 là 418.244, tăng 14, niêm rách một góc.']},
                     {'title': 'Mười bốn', 'body': ['Bảy túi, mỗi túi cắt mép rồi hàn lại.']}]},
    {'id': 'q4', 'stage': 2, 'type': 'choice', 'multiple': True, 'cards': CARDS, 'title': 'Ai ở trong xưởng ngoài giờ?',
     'prompt': 'Chọn **tất cả** những người hồ sơ cho thấy đã ở trong khu xưởng, kho Kim Phượng ngoài giờ làm việc trong khoảng 31/12 đến 12/1.',
     'options': NAMES, 'answer': [0, 1],
     'nudges': {'2': {'message': 'Anh Bảo có vào công ty, nhưng ban ngày, có bảo vệ đi kèm, không vào xưởng (d11).'},
                '3': {'message': 'Có tài liệu nào cho thấy bà Dung vào công ty Kim Phượng không?'}},
     'hints': ['Đọc sổ bảo vệ.', 'Tối nào có người ở lại? Kho và xưởng đóng gói có thông nhau không?',
               'd11: tối 8/1 có Lực (20:30–23:50, ở kho) và Khang (21:10–23:40, tự mở xưởng đóng gói); kho và xưởng thông nhau qua cửa nội bộ.'],
     'solved': 'Đêm 8/1, chỉ có anh Khang và anh Lực ở trong công ty.',
     'explanation': [{'title': 'Đêm 8/1', 'body': ['d11: Lực 20:30–23:50 ở kho; Khang 21:10–23:40 tự mở xưởng đóng gói.']},
                     {'title': 'Cửa nội bộ', 'body': ['d11: kho và xưởng đóng gói thông nhau. Chìa khoá xưởng do phó giám đốc giữ.']},
                     {'title': 'Anh Bảo', 'body': ['d11: 5/1 ban ngày, có bảo vệ đi kèm, không vào xưởng.']}]},
    {'id': 'q5', 'stage': 2, 'type': 'line', 'title': 'Tối nào cũng về ăn cơm',
     'prompt': 'Chỉ ra dòng khai bị sổ bảo vệ bác bỏ.',
     'answer': ['d06:006'],
     'nudges': {'d07:006': {'near': True, 'message': 'Anh Bảo cũng nói sai chuyện quay lại công ty, nhưng đó là ban ngày. Tìm câu khai về buổi tối.'},
                'd12:004': {'message': 'Lực có mặt ở kho đúng như anh khai. Tìm câu khai bị sổ bác thẳng.'}},
     'hints': ['Ai trong sổ bảo vệ đã nói mình không ở lại buổi tối?', 'Đọc lại lời khai của phó giám đốc.',
               'd06 dòng 6: từ 31/12 không ở lại xưởng buổi tối lần nào. d11: tối 8/1 Khang ở xưởng 21:10–23:40, ghi "kiểm kê".'],
     'solved': 'Anh Khang giấu việc mình ở xưởng đóng gói tối 8/1.',
     'explanation': [{'title': 'Câu khai', 'body': ['d06 dòng 6: không ở lại xưởng buổi tối lần nào từ 31/12.']},
                     {'title': 'Bị bác', 'body': ['d11: 8/1 từ 21:10 đến 23:40, tự mở cửa xưởng đóng gói.']},
                     {'title': 'Cùng lúc', 'body': ['d11: Lực ở kho 20:30–23:50.']}]},
    {'id': 'q6', 'stage': 3, 'type': 'evidence', 'need': 2, 'title': 'Bốn mươi hai ký',
     'prompt': 'Ghim 2 tài liệu cho thấy chiếc túi ném khỏi tàu không thể chứa hai tỷ đồng.',
     'answer': ['d17', 'd18'],
     'nudges': [{'any': ['d15'], 'near': True, 'message': 'Biên bản phục kích tả chiếc túi. Cần biết hai tỷ nặng bao nhiêu và người mang túi xách nó thế nào.'},
                {'any': ['d14'], 'near': True, 'message': 'Thư đòi toàn tờ năm mươi nghìn. Ngân hàng nói số tiền ấy nặng bao nhiêu?'}],
     'hints': ['Một giấy của ngân hàng, một lời nhân viên toa.', 'Hai tỷ tờ 50.000 nặng bao nhiêu? Anh Khang xách túi thế nào?',
               'd17: 40.000 tờ, khoảng 42 kg, hai bảo vệ khiêng. d18: Khang xách túi một tay, tự nhấc lên giá trên đầu, một tay ném xuống.'],
     'solved': 'Trong túi không có hai tỷ. Tiền chưa bao giờ rời Sài Gòn.',
     'explanation': [{'title': 'Trọng lượng', 'body': ['d17: 40.000 tờ 50.000, khoảng 42 kg, hai bảo vệ khiêng ra xe.']},
                     {'title': 'Chiếc túi', 'body': ['d18: một tay xách, một tay nhấc lên giá trên đầu, một tay ném.']},
                     {'title': 'Không đánh dấu', 'body': ['d15, d16: chính anh Khang không cho công an đánh dấu tiền.']}]},
    {'id': 'q7', 'stage': 3, 'type': 'line', 'title': 'Túi du lịch màu xanh',
     'prompt': 'Chỉ ra dòng khai bị giấy của ngân hàng và lời nhân viên toa cùng bác bỏ.',
     'answer': ['d16:002'],
     'nudges': {'d16:004': {'near': True, 'message': 'Việc không đánh dấu tiền rất đáng ngờ, nhưng chưa bị bác thẳng. Tìm câu về những gì có trong túi.'}},
     'hints': ['Anh Khang nói gì về chiếc túi?', 'Hai tỷ nặng bao nhiêu? Anh xách thế nào?',
               'd16 dòng 2: tự tay xếp đủ hai tỷ vào túi du lịch. d17: 42 kg. d18: xách một tay.'],
     'solved': 'Anh Khang nói dối về những gì có trong túi.',
     'explanation': [{'title': 'Câu khai', 'body': ['d16 dòng 2: tự tay xếp đủ hai tỷ vào túi, không ai đụng vào.']},
                     {'title': 'Bị bác', 'body': ['d17: hai tỷ nặng khoảng 42 kg. d18: túi xách một tay.']},
                     {'title': 'Còn lại', 'body': ['Vậy ai đứng chờ dưới đường ray để lượm chiếc túi?']}]},
    {'id': 'q8', 'stage': 3, 'type': 'line', 'title': 'Sáu mươi tư cây số',
     'prompt': 'Chỉ ra dòng khai bị sổ xe và lời bà bán nước bác bỏ.',
     'answer': ['d21:002'],
     'nudges': {'d21:004': {'near': True, 'message': 'Sổ xe ghi chính tên anh lái xe. Nhưng hãy chỉ câu anh nói mình ở đâu tối 2/2.'}},
     'hints': ['Sổ xe ghi ai lái xe tuyến 4 tối 2/2?', 'Người đó khai tối 2/2 ở đâu?',
               'd21 dòng 2: tối 2/2 sốt, ở nhà trọ. d20: Lực lái xe 51C-073.18 ra 18:35, vào 22:40, chạy 64 km, không phiếu giao hàng. d19: xe tải trắng chữ "Kim Phượng" chờ ở đường ray Dĩ An.'],
     'solved': 'Tối 2/2 Lực lái xe tuyến 4 tới đường ray Dĩ An, cắm đèn bão và lượm chiếc túi.',
     'explanation': [{'title': 'Câu khai', 'body': ['d21 dòng 2: tối 2/2 bị sốt, nằm ở nhà trọ quận 8.']},
                     {'title': 'Sổ xe', 'body': ['d20: ra 18:35, vào 22:40, 64 km, không có phiếu giao hàng. Đi về Dĩ An khoảng 60 km.']},
                     {'title': 'Bà Lài', 'body': ['d19: xe tải thùng trắng chữ "Kim Phượng", người cắm đèn bão, lượm túi.']}]},
    {'id': 'q9', 'stage': 4, 'type': 'line', 'title': 'Ba ngày trước',
     'prompt': 'Chỉ ra dòng khai bị lời ông tổng đại lý bác bỏ.',
     'answer': ['d13:004'],
     'nudges': {'d13:006': {'near': True, 'message': 'Câu này chỉ là "không nhớ". Tìm câu bà Dung nói về lúc quen ông Tài.'}},
     'hints': ['Ông Tài nói gì về hợp đồng với Phương Nam?', 'Bà Dung nói gặp ông Tài từ khi nào?',
               'd13 dòng 4: chỉ gặp ông Tài sau khi báo đăng tin. d22 dòng 2: hợp đồng ký từ 20/11/1998, ngồi với nhau ba bận.'],
     'solved': 'Bà Dung nói dối vì sợ bị nghi biết trước. Nhưng đơn hàng ngày 10/1 đã nằm trong hợp đồng từ tháng 11.',
     'explanation': [{'title': 'Câu khai', 'body': ['d13 dòng 4: chỉ gặp ông Tài sau khi báo đăng tin bánh độc.']},
                     {'title': 'Bị bác', 'body': ['d22: hợp đồng nguyên tắc ký 20/11/1998, ba lần gặp.']},
                     {'title': 'Ngày 10/1', 'body': ['d22: chỉ là đơn đặt theo lịch hợp đồng, chiết khấu cao hơn 2%.']}]},
    {'id': 'q10', 'stage': 4, 'type': 'evidence', 'need': 2, 'title': 'Người tự xếp kệ',
     'prompt': 'Ghim 2 tài liệu cho thấy ai đã đặt các hộp bánh tẩm độc lên kệ.',
     'answer': ['d23', 'd24'],
     'nudges': [{'any': ['d08'], 'near': True, 'message': 'Sơ đồ cho biết các điểm ở đâu. Cần biết chúng thuộc tuyến xe nào và hôm ấy ai xếp hàng.'},
                {'any': ['d25'], 'near': True, 'message': 'Tiệm mạ cho biết ai mua chất độc. Câu hỏi này hỏi ai đặt hộp lên kệ.'}],
     'hints': ['Một biên bản đối chiếu, một lời khai chủ tiệm.', 'Sáu điểm thuộc tuyến xe nào? Trưa 13/1 ai giao hàng, ai xếp kệ?',
               'd23: cả sáu điểm thuộc tuyến 4 của Lực; trưa 13/1 xe tuyến 4 giao bổ sung tới cả sáu điểm. d24: Lực tự xếp kệ, đứng sửa kệ bánh quy bơ rất lâu.'],
     'solved': 'Lực mang bánh độc ra kệ trong chuyến giao hàng trưa 13/1.',
     'explanation': [{'title': 'Tuyến 4', 'body': ['d23: cả sáu điểm thuộc tuyến 4, không điểm nào thuộc tuyến khác.']},
                     {'title': 'Ngày 13/1', 'body': ['d23: trưa 13/1 xe tuyến 4 giao bổ sung tới cả sáu điểm.']},
                     {'title': 'Tạp hoá Út Mai', 'body': ['d24: Lực tự xếp kệ, đứng sửa kệ bánh quy bơ rất lâu.']}]},
    {'id': 'q11', 'stage': 4, 'type': 'choice', 'title': 'Vì sao tống tiền chính công ty mình?',
     'prompt': 'Theo hồ sơ đang mở, vì sao phó giám đốc Kim Phượng lại dựng nên "Mặt Nạ"?',
     'options': ['Anh Khang muốn ép mẹ vợ giao lại ghế giám đốc: một vụ bê bối đầu độc sẽ khiến bà Phượng mất uy tín trước hội đồng thành viên, còn anh thì nổi lên như người xử lý khủng hoảng.',
                 'Anh Khang đã rút 1,8 tỷ qua một nhà cung cấp ma và sắp bị kiểm toán: vụ thu hồi cho phép ghi tiêu huỷ cả hàng chưa từng có, còn khoản "tiền chuộc" hai tỷ chui vào túi anh.',
                 'Anh Khang được hãng Phương Nam mua chuộc để phá mùa Tết của Kim Phượng: Phương Nam hứa trả anh một khoản lớn khi chiếm được thị phần, còn hai tỷ chỉ là tiền công thêm.'],
     'answer': [1],
     'nudges': {'0': {'message': 'Hồ sơ có nói gì về ghế giám đốc không? Kiểm toán viên phát hiện điều gì?'},
                '2': {'message': 'Đơn hàng Phương Nam đã có từ tháng 11 (d22). Báo cáo kiểm toán nói gì về anh Khang?'}},
     'hints': ['Đọc báo cáo kiểm toán.', 'Ai duyệt phiếu nhập cho "Cơ sở Thành Đạt"? Biên bản tiêu huỷ ghi bao nhiêu thùng?',
               'd26: 1,8 tỷ trả cho nhà cung cấp không có thật, phiếu do Khang duyệt; kiểm toán bắt đầu 22/2; tiêu huỷ ghi 38.000 thùng trong khi kho chỉ có 31.200.'],
     'solved': 'Vụ đầu độc là để che một lỗ hổng 1,8 tỷ trước ngày kiểm toán, và để lấy thêm hai tỷ của công ty.',
     'explanation': [{'title': 'Lỗ hổng', 'body': ['d26: 1,8 tỷ trả cho "Cơ sở Thành Đạt" không có thật, phiếu do Khang duyệt.']},
                     {'title': 'Hạn chót', 'body': ['d26: thư ngày 28/12 báo kiểm toán bắt đầu 22/2.']},
                     {'title': 'Tiêu huỷ', 'body': ['d26: 6.800 thùng chưa từng tồn tại được ghi là đã tiêu huỷ.']}]},
    {'id': 'q-accuse', 'stage': 5, 'type': 'choice', 'multiple': True, 'cards': CARDS, 'title': 'Chỉ mặt "Mặt Nạ"',
     'prompt': '"Mặt Nạ" không phải một người. Chọn **đúng hai** người đã cùng chuẩn bị và thực hiện vụ đầu độc, tống tiền.',
     'options': NAMES, 'answer': [0, 1],
     'nudges': {'2': {'message': 'Anh Bảo không vào xưởng sau tháng 9 (d11); thư của anh đánh trên máy chữ khác (d09).'},
                '3': {'message': 'Đơn hàng của bà Dung có từ tháng 11 (d22). Không tài liệu nào đặt bà ở xưởng, kho hay Dĩ An.'}},
     'hints': ['Một người có chìa khoá xưởng, ký thanh lý máy chữ và cầm chiếc túi. Một người mua chất độc, xếp kệ và lượm túi.', 'Vân tay trên máy chữ là của ai?',
               'Khang: tối 8/1 ở xưởng (d11), túi nhẹ (d17, d18), 1,7 tỷ trong nhà để xe (d28), vân tay trên hộp ruy-băng (d29). Lực: mua xyanua (d25), xếp kệ (d23, d24), lượm túi (d19, d20), máy chữ và túi xanh ở nhà trọ (d27).'],
     'solved': 'Châu Minh Khang và Phùng Văn Lực.',
     'explanation': [{'title': 'Khang', 'body': ['Tối 8/1 tự mở xưởng đóng gói (d11); ném chiếc túi nhẹ (d17, d18); giữ 1,7 tỷ còn băng ngân hàng (d28); ký thanh lý máy chữ, vân tay trên hộp ruy-băng (d29).']},
                     {'title': 'Lực', 'body': ['Mua 200 g kali xyanua (d25); đặt bánh lên kệ tuyến 4 (d23, d24); lượm túi ở Dĩ An (d19, d20); máy chữ, túi xanh ở nhà trọ (d27).']},
                     {'title': 'Vì sao', 'body': ['Khang lấp lỗ 1,8 tỷ trước kiểm toán (d26); Lực trả nợ 140 triệu (d27).']}]},
    {'id': 'q12', 'stage': 5, 'type': 'choice', 'title': 'Kết luận điều tra',
     'prompt': 'Chọn bản kết luận đúng với hồ sơ ở mọi chi tiết: ai, bằng cách nào, và vì sao.',
     'options': [
         'Khang rút 1,8 tỷ qua nhà cung cấp ma, sợ kiểm toán ngày 22/2. Anh lấy máy chữ thanh lý, cùng Lực dựng "Mặt Nạ": Lực mua kali xyanua; đêm 8/1 hai người rắc độc, hàn lại túi bằng máy số 3; trưa 13/1 Lực đặt bánh lên kệ tuyến 4. Ngày giao tiền, Khang ném túi giấy báo; Lực lượm ở Dĩ An để không ai thấy túi rỗng, còn 1,7 tỷ nằm trong nhà để xe của Khang.',
         'Bảo bị đuổi việc oan nên căm Kim Phượng, dùng kiến thức kiểm nghiệm để pha kali xyanua, nhờ người quen trong xưởng hàn lại túi bằng máy số 3. Anh đánh thư trên máy chữ cũ của mình và thuê tài xế Lực lượm túi tiền ở Dĩ An; Khang chỉ nói dối chuyện tối 8/1 để giấu việc kiểm kê sai sót.',
         'Bà Dung cài người vào xưởng Kim Phượng để rắc độc và viết thư nhằm phá mùa Tết của đối thủ, đồng thời báo trước cho ông Tài đặt hàng Phương Nam. Lực bị mua chuộc chỉ để lượm túi tiền; còn Khang thì tin lời thư, mang đủ hai tỷ ra tàu và bị cướp trắng.',
         'Lực nợ lô đề 140 triệu nên tự mình nghĩ ra "Mặt Nạ": lấy trộm máy chữ thanh lý, mua kali xyanua, lẻn vào xưởng rắc độc và đặt bánh lên kệ tuyến 4, rồi lượm được hai tỷ ở Dĩ An. Khang không biết gì, chỉ nói dối chuyện tối 8/1 vì ở lại xưởng với người tình.'],
     'answer': [0],
     'exam': {'examiner': 'Kiểm sát viên Nguyễn Hoàng Yến',
              'intro': 'Trình bày kết luận trước kiểm sát viên: trả lời lần lượt từng câu hỏi bằng lời của mình. Không dùng được AI thì bấm “Trả lời bằng trắc nghiệm” để chọn bản kết luận đúng.'},
     'nudges': {'1': {'message': 'Thư của Bảo đánh trên máy chữ khác (d09); Bảo không vào xưởng sau tháng 9 (d11).'},
                '2': {'message': 'Đơn hàng Phương Nam có từ tháng 11 (d22). Túi Khang ném nhẹ, xách một tay (d17, d18).'},
                '3': {'message': 'Khang tự mở xưởng tối 8/1 (d11), giữ 1,7 tỷ còn băng ngân hàng (d28), vân tay trên máy chữ (d29).'}},
     'hints': ['Đối chiếu: ai mở xưởng (d11), ai mua độc (d25), ai lượm túi (d19, d20), tiền ở đâu (d28).', 'Chỉ một phương án có nhà cung cấp ma, túi giấy báo và 1,7 tỷ trong nhà để xe.', 'Phương án A.'],
     'solved': 'Hồ sơ khép lại với tên Châu Minh Khang và Phùng Văn Lực.',
     'explanation': [{'title': 'Đầu độc', 'body': ['d11, d10, d25: đêm 8/1 rắc kali xyanua Lực mua, hàn lại bằng máy số 3; d23, d24: Lực đặt lên kệ trưa 13/1.']},
                     {'title': 'Tiền chuộc', 'body': ['d17, d18, d19, d20, d27, d28: túi giấy báo nhẹ, Lực lượm ở Dĩ An; 1,7 tỷ trong nhà để xe của Khang.']},
                     {'title': 'Vì sao', 'body': ['d26: 1,8 tỷ nhập khống, kiểm toán 22/2, ghi tiêu huỷ 6.800 thùng không có thật.']}]},
]

case = {
    'id': CID, 'no': 16, 'status': 'available',
    'title': 'Lá thư ký tên Mặt Nạ',
    'subtitle': 'Bánh Tết tẩm độc, hai tỷ tiền chuộc và một chiếc túi quá nhẹ',
    'tagline': 'Tháng Chạp năm Mậu Dần, bánh quy bơ tẩm xyanua xuất hiện trên kệ hàng Sài Gòn. Kẻ đòi tiền ký tên "Mặt Nạ" và biết cả những con số chỉ có trong kho.',
    'difficulty': 4, 'players': '2–6', 'duration': '100–130 phút',
    'setting': 'Công ty Bánh kẹo Kim Phượng (hư cấu), quận 6, TP Hồ Chí Minh', 'era': 'Tháng 1–2/1999',
    'tags': ['Tống tiền', 'Đầu độc', 'Sài Gòn 1999', 'Có đồng phạm'], 'cover': 'images/cover.webp',
    'contentWarning': 'Hồ sơ có tình tiết đầu độc thực phẩm và một em bé bị ngộ độc (đã qua khỏi). Công ty, nhân vật và sự việc đều hư cấu.',
    'synopsis': ['Giữa tháng 1/1999, chỉ một tháng trước Tết Kỷ Mão, bảy hộp bánh quy bơ Kim Phượng tẩm kali xyanua xuất hiện trên kệ hàng ở quận 6, quận 8 và quận 11. Sáu hộp có dán giấy cảnh báo ký tên "Mặt Nạ". Hộp thứ bảy thì không.',
                 'Kẻ gây án đòi hai tỷ đồng tiền mặt. Và hắn biết những điều chỉ người trong công ty mới biết.'],
    'intro': {'title': 'Lá thư ký tên Mặt Nạ',
              'paragraphs': ['Sáng 11/1/1999, bà Lý Thị Kim Phượng, giám đốc Công ty Bánh kẹo Kim Phượng, nhận một lá thư đánh máy ký tên "Mặt Nạ". Hai ngày sau, bánh quy bơ tẩm độc bắt đầu xuất hiện trên kệ hàng.',
                             'Chiều 14/1, bé Thảo bảy tuổi ở quận 8 cắn một miếng bánh từ chiếc hộp duy nhất không có giấy cảnh báo.',
                             'Bạn là điều tra viên Phòng Cảnh sát hình sự Công an Thành phố Hồ Chí Minh. Chỉ còn một tháng nữa là Tết. "Mặt Nạ" nói công an không bắt được người không có mặt. Hãy bắt đầu từ câu hỏi: hắn biết những gì?'],
              'objective': 'Tìm ra ai đứng sau "Mặt Nạ", ai đã giúp sức, bằng cách nào và vì sao.'},
    'victim': {'id': 'phuong', 'name': 'Lý Thị Kim Phượng', 'age': 63, 'role': 'Giám đốc Công ty Bánh kẹo Kim Phượng (người bị hại)', 'image': 'images/id-phuong.webp',
               'note': 'Nhận thư tống tiền ngày 11/1/1999. Công ty thu hồi toàn bộ hàng Tết.'},
    'suspects': [
        {'id': 'khang', 'name': 'Châu Minh Khang', 'age': 41, 'role': 'Phó giám đốc tài chính, con rể bà Phượng', 'image': 'images/id-khang.webp',
         'suspicion': 'Giữ phiếu xuất kho và chìa khoá xưởng; được "Mặt Nạ" chỉ định mang tiền chuộc.'},
        {'id': 'luc', 'name': 'Phùng Văn Lực', 'age': 34, 'role': 'Tài xế giao hàng tuyến số 4', 'image': 'images/id-luc.webp',
         'suspicion': 'Ở lại công ty buổi tối; lái xe giao hàng tới các quận có bánh độc.'},
        {'id': 'bao', 'name': 'Lâm Quốc Bảo', 'age': 45, 'role': 'Nguyên trưởng phòng kiểm nghiệm', 'image': 'images/id-bao.webp',
         'suspicion': 'Bị cho nghỉ việc tháng 9/1998, từng gửi thư đánh máy đòi minh oan; rành máy móc, bao bì của công ty.'},
        {'id': 'dung', 'name': 'Trịnh Mỹ Dung', 'age': 38, 'role': 'Giám đốc kinh doanh Công ty Bánh kẹo Phương Nam', 'image': 'images/id-dung.webp',
         'suspicion': 'Hãng đối thủ hưởng lợi khi hàng Tết Kim Phượng bị thu hồi; một tổng đại lý đặt hàng Phương Nam ba ngày trước vụ việc.'}],
    'aiInterrogation': True,
    'audio': {'intro': 'audio/intro.mp3', 'finale': 'audio/finale.mp3'},
    'documents': D,
    'questions': Q,
    'beats': [
        {'stage': 2, 'kicker': 'Ngày 16–21/1/1999 · Xưởng đóng gói Bình Phú', 'title': 'Khía lõm 0,8 mm', 'voice': 'audio/beat-2.mp3',
         'paragraphs': ['Kẻ viết thư biết mã lô chỉ có trong kho. Thiếu tá Hân cho lấy mẫu túi hàn thử trên cả năm máy hàn của xưởng, và xin sổ bảo vệ.',
                        'Cùng lúc, lá thư thứ hai tới: ngày giờ, toa tàu, và tên người phải mang tiền.']},
        {'stage': 3, 'kicker': 'Đêm 2/2/1999 · Ga Dĩ An', 'title': 'Chiếc đèn bão buộc vải trắng', 'voice': 'audio/beat-3.mp3',
         'paragraphs': ['Tàu Thống Nhất chiều ra Bắc. Toa số 5. Bốn trinh sát mặc thường phục.',
                        'Quá ga Dĩ An, một chiếc túi du lịch màu xanh văng khỏi cửa toa. Khi tổ mặt đất tới nơi, chỉ còn chiếc đèn bão.',
                        'Hai tỷ đồng nặng bao nhiêu?']},
        {'stage': 4, 'kicker': 'Ngày 6–8/2/1999 · Tuyến số 4', 'title': 'Người tự xếp kệ', 'voice': 'audio/beat-4.mp3',
         'paragraphs': ['Sáu cửa hàng, sáu chữ ký nhận hàng trưa 13/1. Ở chợ Bình Tây, ông tổng đại lý mang ra một bản hợp đồng. Ở quận 5, một tiệm mạ mở sổ bán hoá chất.',
                        'Và công ty kiểm toán gửi tới báo cáo sơ bộ.']},
        {'stage': 5, 'kicker': 'Ngày 9–12/2/1999 · Một tuần trước Tết', 'title': 'Băng niêm phong ngày 1/2', 'voice': 'audio/beat-5.mp3',
         'paragraphs': ['Hai tổ khám xét cùng lúc gõ cửa một phòng trọ ở quận 8 và một nhà để xe ở quận 6.',
                        'Chỉ mặt những người đứng sau "Mặt Nạ". Và giải thích vì sao.']}],
    'finale': {'title': 'Lá thư ký tên Mặt Nạ',
               'paragraphs': ['Phùng Văn Lực khai trước, khi chiếc túi du lịch màu xanh được đặt lên bàn, giấy báo cắt vụn còn lẫn cỏ khô ở Dĩ An.',
                              'Lực nợ lô đề một trăm bốn mươi triệu. Người tìm tới anh không phải chủ nợ, mà là phó giám đốc. Khang chỉ nói: "Không ai chết đâu. Có giấy dán đàng hoàng."',
                              'Đêm 8/1, trong xưởng đóng gói tắt đèn, hai người cắt mép bảy túi bánh, rắc bột trắng, hàn lại bằng chiếc máy đã dán niêm. Trưa 13/1, Lực xếp chúng lên kệ, như mọi tuần.',
                              'Ở tạp hoá Út Mai, mẩu giấy cảnh báo của hộp thứ bảy bong ra trong thùng xe. Lực đứng sửa kệ rất lâu mà không tìm thấy nó.',
                              'Châu Minh Khang không nói gì cho tới khi kiểm toán viên đọc con số 6.800 thùng. Anh chỉ hỏi: "Bé Thảo đi học lại chưa?"',
                              'Mùa Tết Kỷ Mão năm ấy, bánh Kim Phượng trở lại kệ hàng vào ngày 30 tháng Chạp, trong hộp có thêm một lớp màng niêm phong in chữ: "Nếu màng đã rách, xin đừng dùng."']},
    'epilogue': [
        {'title': 'Châu Minh Khang', 'text': 'Bị truy tố về các tội đầu độc, cưỡng đoạt tài sản và tham ô tài sản.'},
        {'title': 'Phùng Văn Lực', 'text': 'Bị truy tố với vai trò đồng phạm. 12 chỉ vàng bị thu làm tang vật.'},
        {'title': 'Lâm Quốc Bảo', 'text': 'Bà Phượng mời anh về làm trưởng phòng kiểm nghiệm. Anh là người thiết kế lớp màng niêm phong mới.'},
        {'title': 'Trịnh Mỹ Dung', 'text': 'Phương Nam rút lại các quảng cáo "bánh Tết an toàn tuyệt đối" ngay trong tuần.'}],
}

# biên bản kèm ảnh tang vật: chuyển sang kiểu "evidence" (ảnh + các đoạn)
PHOTOS = {
    'd02': ('images/d02-hop-banh.webp', 'Một trong bảy hộp bánh quy bơ thu giữ, mẩu giấy cảnh báo dán mặt trước.'),
    'd09': ('images/d09-vet-han.webp', 'Đường hàn trên túi nhựa dưới kính lúp: khía lõm lặp lại đều.'),
    'd15': ('images/d15-den-bao.webp', 'Chiếc đèn bão buộc vải trắng cắm cạnh đường ray, chụp lúc 21 giờ đêm 2/2.'),
    'd27': ('images/d27-may-chu.webp', 'Máy chữ Olympia và túi du lịch màu xanh thu ở nhà trọ của Phùng Văn Lực.'),
    'd28': ('images/d28-tien.webp', 'Tiền thu giữ trong nhà để xe, còn băng niêm phong ngân hàng.'),
}
for doc in D:
    if doc['id'] in PHOTOS and os.path.exists(f'public/cases/{CID}/' + PHOTOS[doc['id']][0]):
        paras = []
        for sec in doc.pop('sections', []):
            for k, p in enumerate(sec['paragraphs']):
                paras.append((f"**{sec['heading']}.** " if k == 0 else '') + p)
        for k in ('header', 'heading', 'date', 'signers', 'signature'):
            doc.pop(k, None)
        doc.update({'type': 'evidence', 'image': PHOTOS[doc['id']][0], 'imageCaption': PHOTOS[doc['id']][1], 'paragraphs': paras})

for person in [case['victim'], *case['suspects']]:
    if person.get('image') and not os.path.exists(f'public/cases/{CID}/' + person['image']):
        print('chưa có ảnh:', person['image']); del person['image']
for doc in D:
    if doc.get('image') and not os.path.exists(f'public/cases/{CID}/' + doc['image']):
        print('chưa có ảnh:', doc['image']); del doc['image']
        if doc['type'] in ('photo', 'scan'): doc['type'] = 'note'; doc['paragraphs'] = [doc.pop('caption', '')]
if case['cover'] and not os.path.exists(f'public/cases/{CID}/' + case['cover']):
    print('chưa có ảnh:', case['cover']); case['cover'] = None
json.dump(case, open(f'public/cases/{CID}/case.json', 'w'), ensure_ascii=False, indent=2)
open(f'public/cases/{CID}/case.json', 'a').write('\n')
print(len(D), 'docs', len(Q), 'questions')
