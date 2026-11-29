"""Dựng public/cases/gac-den-hon-dau/case.json (bản 2: khó, có đồng phạm). Chạy ở thư mục gốc:
python3 authoring/gac-den-hon-dau/build_case.py

Lời giải: Vũ Văn Thắng (phó trạm, ra tay) + Hoàng Đức Nghĩa (điện đài, làm giả giờ trong sổ đài). Xem bible.md.
"""
import json
import os

CID = 'gac-den-hon-dau'
CA = ['Công an thành phố Hải Phòng', 'Phòng Cảnh sát hình sự']
DTV = 'Điều tra viên'
DTV_NAME = 'Thiếu tá Nguyễn Hữu Long'
TRAM = ['Xí nghiệp Bảo đảm hàng hải Hải Phòng', 'Trạm hải đăng Hòn Dáu']


def tl(name, *pairs):
    return [{'n': i + 1, 'speaker': s or name, 'text': t} for i, (s, t) in enumerate(pairs)]


D = []
add = D.append

# ───────────── Vòng 1: tai nạn trong 17 phút tối đèn? ─────────────
add({'id': 'd00', 'stage': 1, 'type': 'people', 'title': 'Nạn nhân và những người trên đảo đêm bão',
     'paragraphs': ['Đêm 24/9/1998, trên đảo Hòn Dáu có bốn cán bộ, công nhân trạm hải đăng và hai tàu cá neo tránh bão ở vụng Tây. Dưới đây là những người được đưa vào diện xác minh chiều 25/9.']})

add({'id': 'd01', 'stage': 1, 'type': 'newspaper', 'title': 'Báo Tin Đất Cảng: Hải đăng Hòn Dáu tắt 17 phút giữa bão',
     'masthead': 'Tin Đất Cảng', 'issue': 'Số 1.412', 'date': 'Thứ Bảy, 26/9/1998',
     'headline': 'Hải đăng Hòn Dáu tắt 17 phút giữa bão, trạm trưởng tử nạn',
     'deck': 'Người gác đèn ba mươi năm được tìm thấy dưới chân vách đá sau trạm.',
     'image': 'images/d01-bao-chi.webp', 'imageCaption': 'Đảo Hòn Dáu sáng 25/9, chụp từ tàu cứu hộ.',
     'paragraphs': [
         'Đêm 24/9, cơn bão số 5 quét qua vùng biển Hải Phòng với gió giật cấp 11. Từ 23 giờ 43 đến 0 giờ ngày 25/9, ngọn hải đăng Hòn Dáu bị tắt do sự cố máy phát điện. Tàu hàng Hồng Hà 05 đang tránh bão ngoài phao số 0 đã báo về đất liền việc mất đèn.',
         'Sáng 25/9, thi thể ông Đỗ Đình Quyết (56 tuổi), trạm trưởng, được phát hiện dưới chân vách đá phía sau khu nhà trạm. Theo anh em trên đảo, lúc mất điện ông ra hiên sau kiểm tra tủ điện rồi không trở về.',
         'Ông Quyết có ba mươi năm gác đèn trên các đảo vịnh Bắc Bộ. Công an thành phố đã ra đảo làm rõ vụ việc.']})

add({'id': 'd02', 'stage': 1, 'type': 'report', 'title': 'Biên bản khám nghiệm hiện trường hiên sau và chân vách đá',
     'header': CA, 'heading': 'Biên bản khám nghiệm hiện trường', 'code': '211/KNHT', 'date': '14 giờ 30 ngày 25/9/1998',
     'fields': [{'label': 'Địa điểm', 'value': 'Hiên sau khu nhà ở trạm hải đăng Hòn Dáu và chân vách đá phía dưới'},
                {'label': 'Người chết', 'value': 'Đỗ Đình Quyết, 56 tuổi, trạm trưởng'}],
     'sections': [
         {'heading': '1. Hiên sau', 'paragraphs': [
             'Hiên sau nối với hành lang khu nhà ở, mái tôn che rộng 2 m. Phía ngoài là lan can sắt cao 1 m chạy sát mép vách đá. Lan can không gãy, không cong.',
             'Dưới mái hiên gắn **hai đèn pha 500 W** chạy chung nguồn máy phát chính. Khi trạm mất điện, cả hiên tối hẳn.',
             'Tủ điện ngoài trời gắn tường dưới mái che: khoá móc nguyên, **bên trong khô ráo**, các áp-tô-mát ở vị trí đóng, không có dấu hiệu chập cháy.']},
         {'heading': '2. Luống rau', 'paragraphs': [
             'Sát chân lan can có một luống rau dài 4 m, đất đỏ chở từ đất liền. Mặt luống phủ một lớp tro bếp còn mới (anh Bùi Xuân Tùng cho biết trạm trưởng rắc chiều 23/9).',
             'Đoạn mép luống sát lan can bị giẫm nát. Mưa đã xoá hết dấu giày.',
             'Toàn bộ sân trạm, lối đi và hành lang có mái che từ khu nhà ở sang chân tháp đều **lát xi măng**. Trên đảo, đất đỏ chỉ có ở luống rau này.']},
         {'heading': '3. Chân vách đá', 'paragraphs': [
             'Tử thi mắc trên ghềnh đá sát mép nước, thẳng dưới đoạn lan can cạnh luống rau, cách mặt hiên khoảng 22 m.',
             'Nạn nhân mặc áo len, quần dài, đi dép nhựa. **Không mặc áo mưa. Không tìm thấy đèn pin** trên người, trên ghềnh đá hay dọc lan can.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd03', 'stage': 1, 'type': 'report', 'title': 'Kết quả giám định pháp y tử thi ông Đỗ Đình Quyết',
     'header': ['Trung tâm Pháp y', 'Sở Y tế Hải Phòng'], 'heading': 'Kết quả giám định pháp y', 'code': '96/PY', 'date': 'Ngày 26 tháng 9 năm 1998',
     'sections': [
         {'heading': '1. Thương tích vùng chẩm', 'paragraphs': [
             'Một vết lõm vỡ xương hình cung, đường kính khoảng 2,5 cm, bờ gọn, do **vật tày bằng kim loại có đầu tròn** tác động mạnh từ phía sau.',
             'Thương tích này không phù hợp với va đập vào ghềnh đá: đá ghềnh sắc cạnh để lại vết rách bờ nham nhở, như các vết ở vai và hông.']},
         {'heading': '2. Thương tích do rơi', 'paragraphs': [
             'Gãy xương đùi, xương sườn và nhiều vết rách da. Các thương tích này có phản ứng sống rất yếu: **khi rơi, nạn nhân đã bất tỉnh sâu hoặc đã chết**.']},
         {'heading': '3. Thời gian chết', 'paragraphs': [
             'Căn cứ thức ăn trong dạ dày (bữa tối khoảng 19 giờ), thời gian chết ước tính từ 22 giờ 30 ngày 24/9 đến 0 giờ 30 ngày 25/9.']}],
     'signature': 'Giám định viên: BS. Lê Thị Hồng'})

add({'id': 'd04', 'stage': 1, 'type': 'scan', 'title': 'Sơ đồ trạm hải đăng Hòn Dáu',
     'image': 'images/d04-so-do-tram.webp', 'caption': 'Sơ đồ lập khi khám nghiệm: tháp đèn, phòng máy, khu nhà ở, hiên sau, vụng Tây và cầu cảng Nam.'})

add({'id': 'd05', 'stage': 1, 'type': 'report', 'title': 'Sổ trực đèn đêm 24/9 (trích)',
     'header': TRAM, 'heading': 'Sổ trực đèn', 'date': 'Ca đêm 24/9/1998',
     'fields': [{'label': 'Người trực', 'value': 'Bùi Xuân Tùng, công nhân vận hành đèn'}],
     'sections': [
         {'heading': '22:00', 'paragraphs': ['Nhận ca. Đèn quay đều, chớp đúng chu kỳ. Gió cấp 8, mưa to. (Tùng)']},
         {'heading': '23:00', 'paragraphs': ['Trạm trưởng lên kiểm tra đèn. Đèn tốt. (Chữ ký: Đỗ Đình Quyết)']},
         {'heading': '23:30', 'paragraphs': ['Đèn quay bình thường. Gió cấp 9. (Tùng)']},
         {'heading': '23:43', 'paragraphs': ['Mất điện. Đèn tắt, mô-tơ quay dừng. Xuống phòng máy. (Tùng)']},
         {'heading': '00:00', 'paragraphs': ['Phó trạm đóng máy phụ, đèn sáng lại. Tổng thời gian tắt: 17 phút. (Tùng)']}],
     'signature': 'Người trực: Bùi Xuân Tùng'})

add({'id': 'd06', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của Phó trạm trưởng Vũ Văn Thắng',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '16 giờ 00 ngày 25/9/1998',
     'fields': [{'label': 'Người khai', 'value': 'Vũ Văn Thắng, 42 tuổi, phó trạm trưởng, phụ trách máy và điện'}],
     'lines': tl('Vũ Văn Thắng',
         (DTV, 'Tối 24/9 anh ở đâu?'),
         (None, 'Từ 22 giờ 30 tôi xuống phòng máy dưới chân tháp, trực máy chính vì bão. Tôi không ra khỏi phòng máy đến sáng.'),
         (DTV, 'Lần cuối anh gặp trạm trưởng là lúc nào?'),
         (None, 'Lúc 22 giờ 30, anh Quyết xuống phòng máy dặn tôi trực máy cả đêm. Sau đó tôi không gặp anh ấy nữa.'),
         (DTV, 'Anh kể lại lúc 23 giờ 43.'),
         (None, 'Cầu chì tổng nổ đánh "bụp" một cái, máy chính mất tải, cả trạm tối om. Tôi chuyển sang máy phụ.'),
         (DTV, 'Vì sao 17 phút sau đèn mới sáng?'),
         (None, 'Máy phụ không nổ. Đường dầu lọt khí, tôi phải xả e từng đoạn ống, mất mười mấy phút. Đúng 0 giờ máy phụ mới nổ.'),
         (DTV, 'Có ai xuống phòng máy với anh không?'),
         (None, 'Tùng chạy xuống lúc 23 giờ 46, đứng cầm đèn pin soi cho tôi làm.')),
     'signature': 'Người khai: Vũ Văn Thắng'})

add({'id': 'd07', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của nhân viên điện đài Hoàng Đức Nghĩa',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '17 giờ 00 ngày 25/9/1998',
     'fields': [{'label': 'Người khai', 'value': 'Hoàng Đức Nghĩa, 38 tuổi, nhân viên điện đài vô tuyến'}],
     'lines': tl('Hoàng Đức Nghĩa',
         (DTV, 'Tối 24/9 anh làm gì?'),
         (None, 'Tôi trực điện đài. Cứ ba mươi phút tôi gọi Đài thông tin duyên hải Đồ Sơn một lần, báo thời tiết và tình trạng đèn.'),
         (DTV, 'Bữa tối anh có to tiếng với trạm trưởng?'),
         (None, 'Vợ tôi sắp sinh, tôi xin về Kiến An. Anh ấy không cho vì bão, không có người thay. Tôi có nói nặng mấy câu, chỉ thế thôi.'),
         (DTV, 'Lần cuối anh biết trạm trưởng còn sống là lúc nào?'),
         (None, 'Lúc 23 giờ 47, ngay sau khi mất điện. Anh ấy đi ngang cửa phòng đài, nói: "Mất điện rồi, tôi ra xem tủ điện hiên sau." Tôi ghi ngay vào sổ đài.'),
         (DTV, 'Sau đó thì sao?'),
         (None, '0 giờ 05 tôi báo đất liền. Ba anh em cầm đèn pin ra hiên sau tìm, gió quá, không thấy gì, đành chờ sáng.')),
     'signature': 'Người khai: Hoàng Đức Nghĩa'})

add({'id': 'd08', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của công nhân trực đèn Bùi Xuân Tùng',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '18 giờ 00 ngày 25/9/1998',
     'fields': [{'label': 'Người khai', 'value': 'Bùi Xuân Tùng, 25 tuổi, công nhân vận hành đèn'}],
     'lines': tl('Bùi Xuân Tùng',
         (DTV, 'Anh trực ca nào?'),
         (None, 'Em trực ca đêm trên tầng đèn, từ 22 giờ đến 6 giờ sáng.'),
         (DTV, 'Đêm ấy có gì khác thường?'),
         (None, '23 giờ bác Quyết lên kiểm tra đèn, ký sổ, dặn bão to phải thức. Bác xuống rồi em ngồi ngay bàn trực nhìn đèn, không chợp mắt phút nào.'),
         (DTV, 'Lúc mất điện?'),
         (None, '23 giờ 43 đèn tắt phụt, mô-tơ quay dừng. Em ghi sổ rồi chạy xuống phòng máy. 23 giờ 46 em tới nơi, thấy anh Thắng cầm cờ-lê đứng cạnh máy.'),
         (DTV, 'Anh có biết trạm trưởng đề nghị cho anh nghỉ việc?'),
         (None, 'Em biết. Em ngủ gật trong ca một lần, em hứa sửa rồi. Em không oán bác.'),
         (DTV, 'Sáng nay ai thấy thi thể?'),
         (None, '6 giờ 10 em ra hiên sau, nhìn xuống ghềnh đá thì thấy bác.')),
     'signature': 'Người khai: Bùi Xuân Tùng'})

# ───────────── Vòng 2: khi đèn hiên còn sáng ─────────────
add({'id': 'd09', 'stage': 2, 'type': 'testimony', 'title': 'Lời khai của chủ tàu cá HP-9127 Phạm Văn Hải',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '08 giờ 00 ngày 26/9/1998',
     'fields': [{'label': 'Người khai', 'value': 'Phạm Văn Hải, 47 tuổi, chủ tàu cá HP-9127, neo tránh bão ở vụng Tây'}],
     'lines': tl('Phạm Văn Hải',
         (DTV, 'Tối 24/9 ông lên trạm làm gì?'),
         (None, 'Thằng cháu thuyền viên bị dây neo cứa đứt tay. 22 giờ 45 tôi lên trạm xin thuốc cầm máu. Anh Quyết cho thuốc, tôi về ngay.'),
         (DTV, 'Trạm trưởng có nói gì khác không?'),
         (None, 'Ông ấy hỏi vặn chuyện dầu. Tôi bảo tàu tôi đổ dầu ở cảng cá Hạ Long, có hoá đơn, chưa từng mua giọt dầu nào của trạm.'),
         (DTV, 'Ông về tàu lúc mấy giờ?'),
         (None, 'Khoảng 23 giờ. Rồi neo trôi, hai tàu buộc áp mạn vật lộn với sóng tới gần sáng.')),
     'signature': 'Người khai: Phạm Văn Hải'})

add({'id': 'd10', 'stage': 2, 'type': 'report', 'title': 'Biên bản khám nghiệm phòng làm việc của trạm trưởng',
     'header': CA, 'heading': 'Biên bản khám nghiệm', 'code': '212/KN', 'date': '19 giờ 00 ngày 25/9/1998',
     'sections': [
         {'heading': '1. Sau cửa ra vào', 'paragraphs': [
             'Trên móc treo sau cửa: áo mưa bộ màu vàng của ông Quyết (khô) và **một đèn pin ba pin, bật thử sáng tốt**. Các nhân viên xác nhận ông Quyết chỉ có một đèn pin, ra ngoài ban đêm lúc nào cũng cầm.']},
         {'heading': '2. Bàn làm việc', 'paragraphs': [
             'Cốc chè uống dở, bút máy mở nắp. Sổ nhật ký công tác của trạm trưởng mở ở trang 61, còn trắng.',
             '**Trang 60 bị xé mất**, mép xé ở gáy sổ còn mới. Các trang trước ghi đến hết ngày 23/9.']},
         {'heading': '3. Ghi nhận', 'paragraphs': ['Không có dấu vết lục lọi. Ngăn kéo khoá. Cửa sổ đóng chốt trong.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd11', 'stage': 2, 'type': 'report', 'title': 'Sổ liên lạc của Đài thông tin duyên hải Đồ Sơn đêm 24/9 (trích)',
     'header': ['Đài thông tin duyên hải Đồ Sơn'], 'heading': 'Trích sổ liên lạc vô tuyến', 'code': '41/TTDH', 'date': 'Ngày 26 tháng 9 năm 1998',
     'sections': [
         {'heading': '23:00', 'paragraphs': ['Hòn Dáu (người gọi: Nghĩa). Gió cấp 9, giật cấp 11. Đèn bình thường.']},
         {'heading': '23:18–23:26', 'paragraphs': ['Tàu cá HP-9127 (người gọi: chủ tàu Phạm Văn Hải) báo đang neo ở vụng Tây đảo Hòn Dáu, neo trôi, buộc áp mạn tàu HP-8840. Đài hướng dẫn thả thêm neo phụ.']},
         {'heading': '23:30', 'paragraphs': ['Hòn Dáu (Nghĩa). Gió cấp 10, giật cấp 11. Đèn bình thường.']},
         {'heading': '23:44', 'paragraphs': ['Tàu Hồng Hà 05 báo không thấy đèn Hòn Dáu.']},
         {'heading': '00:05', 'paragraphs': ['Hòn Dáu (Nghĩa). Mất điện từ 23:43 đến 00:00 do nổ cầu chì tổng, đã sáng lại bằng máy phụ. Trạm trưởng ra kiểm tra tủ điện hiên sau từ 23:47, chưa thấy về.']},
         {'heading': '00:40', 'paragraphs': ['Hòn Dáu (Nghĩa). Chưa tìm thấy trạm trưởng. Gió quá mạnh, chờ sáng.']}],
     'signature': 'Trưởng ca: Đinh Thị Loan'})

add({'id': 'd12', 'stage': 2, 'type': 'report', 'title': 'Điện văn của Xí nghiệp gửi trạm Hòn Dáu ngày 23/9',
     'header': ['Xí nghiệp Bảo đảm hàng hải Hải Phòng'], 'heading': 'Điện văn', 'code': '58/ĐV-XN', 'date': 'Ngày 23 tháng 9 năm 1998',
     'fields': [{'label': 'Gửi', 'value': 'Đồng chí Đỗ Đình Quyết, trạm trưởng trạm hải đăng Hòn Dáu'}],
     'sections': [
         {'heading': '1. Đã nhận', 'paragraphs': ['Xí nghiệp đã nhận điện báo số 07 ngày 21/9 của đồng chí về hai việc sau.']},
         {'heading': '2. Hao hụt dầu', 'paragraphs': [
             'Từ tháng 7 đến tháng 9, trạm hao hụt **3.200 lít dầu diesel** so với giờ chạy máy. Các phiếu xuất dầu đều do phó trạm **Vũ Văn Thắng** ký. Có dấu hiệu dầu được bán cho tàu cá, nghi là tàu **HP-9127** (chủ tàu Phạm Văn Hải) thường neo ở vụng Tây.']},
         {'heading': '3. Nhân sự', 'paragraphs': [
             'Xí nghiệp ghi nhận đề nghị **chấm dứt hợp đồng** với công nhân **Bùi Xuân Tùng** vì ngủ gật trong ca trực đèn lần thứ hai.']},
         {'heading': '4. Chỉ đạo', 'paragraphs': ['Đoàn kiểm tra sẽ ra đảo ngay sau bão. Đề nghị giữ nguyên sổ máy, phiếu xuất dầu và sổ đài.',
                                                    'Điện văn do đài trạm Hòn Dáu thu lúc 14 giờ 20 ngày 23/9. Người thu: Hoàng Đức Nghĩa.']}],
     'signature': 'Giám đốc Xí nghiệp: Trần Đình Khôi'})

add({'id': 'd13', 'stage': 2, 'type': 'report', 'title': 'Biên bản xác minh hai tàu cá neo ở vụng Tây',
     'header': CA, 'heading': 'Biên bản xác minh', 'code': '73/XM', 'date': 'Ngày 26/9/1998',
     'sections': [
         {'heading': '1. Hai tàu', 'paragraphs': [
             'Tàu HP-9127 (chủ tàu Phạm Văn Hải, 2 thuyền viên) và tàu HP-8840 (chủ tàu Phạm Văn Tư, 3 thuyền viên) neo tránh bão ở vụng Tây từ chiều 24/9, buộc áp mạn nhau.']},
         {'heading': '2. Lời xác nhận', 'paragraphs': [
             'Ông Tư và ba thuyền viên tàu HP-8840 (không quen biết ông Hải trước đó) cùng xác nhận: ông Hải về tới tàu khoảng 23 giờ 05. Từ khoảng 23 giờ 10 đến 1 giờ sáng, hai tàu trôi neo, ông Hải đứng mũi tàu cầm đèn pha, gọi bờ bằng máy VHF, **không rời tàu lúc nào**.']},
         {'heading': '3. Quãng đường', 'paragraphs': [
             'Đường mòn từ vụng Tây lên hiên sau trạm dài khoảng 900 m, dốc đá. Thực nghiệm đêm 25/9 (gió cấp 6): đi một chiều mất 22 phút.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd14', 'stage': 2, 'type': 'testimony', 'title': 'Lời khai lần hai của Hoàng Đức Nghĩa',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '10 giờ 00 ngày 26/9/1998',
     'fields': [{'label': 'Người khai', 'value': 'Hoàng Đức Nghĩa, nhân viên điện đài'}],
     'lines': tl('Hoàng Đức Nghĩa',
         (DTV, 'Từ 23 giờ đến lúc mất điện anh ở đâu?'),
         (None, 'Ở phòng đài. 23 giờ và 23 giờ 30 tôi gọi đất liền, sổ của Đài duyên hải có ghi.'),
         (DTV, 'Anh có rời phòng đài lúc nào không?'),
         (None, 'Khoảng 23 giờ 20 tôi lên tầng đèn đưa bản tin thời tiết cho Tùng chép vào sổ. Nó gục đầu xuống bàn ngủ say, đèn vẫn quay. Tôi không gọi, để tờ tin trên bàn rồi xuống.'),
         (DTV, 'Rồi anh đi đâu?'),
         (None, 'Tôi xuống bếp lấy nước sôi pha chè, về phòng đài trước 23 giờ 30.'),
         (DTV, 'Anh có biết nội dung điện báo ngày 21/9 của trạm trưởng?'),
         (None, 'Tôi là người đánh điện thì phải biết. Chuyện dầu là chuyện phòng máy, tôi không dính vào.')),
     'signature': 'Người khai: Hoàng Đức Nghĩa'})

# ───────────── Vòng 3: phòng máy ─────────────
add({'id': 'd15', 'stage': 3, 'type': 'report', 'title': 'Kết luận giám định kỹ thuật sự cố mất điện đêm 24/9',
     'header': ['Phòng Kỹ thuật hình sự', 'Công an thành phố Hải Phòng'], 'heading': 'Kết luận giám định', 'code': '305/KTHS', 'date': 'Ngày 28/9/1998',
     'sections': [
         {'heading': '1. Cầu chì tổng 100 A', 'paragraphs': [
             'Dây chì đứt làm hai đoạn. Hai đầu đứt **phẳng, có vết ép của hai lưỡi kìm**, không có giọt kim loại nóng chảy. Hộp sứ không ám khói.',
             'Dây chì đứt do quá tải hay chập mạch luôn để lại đầu chảy tròn và vết khói. **Dây chì này bị cắt.**']},
         {'heading': '2. Máy phát chính', 'paragraphs': ['Cách điện tốt, không có dấu hiệu quá tải hay chập mạch.']},
         {'heading': '3. Máy phát phụ', 'paragraphs': [
             'Đường dầu kín, các đầu nối không có vết xì dầu, không có chỗ để khí lọt vào. Theo sổ máy, máy phụ chạy thử lúc 17 giờ ngày 24/9 bình thường (người ký: Vũ Văn Thắng).',
             'Với loại máy này, kể cả khi đường dầu có khí, xả e chỉ mất 2–3 phút.']}],
     'signature': 'Giám định viên: Trung tá Phan Văn Lực'})

add({'id': 'd16', 'stage': 3, 'type': 'testimony', 'title': 'Lời khai lần hai của Vũ Văn Thắng',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '09 giờ 00 ngày 29/9/1998',
     'fields': [{'label': 'Người khai', 'value': 'Vũ Văn Thắng, phó trạm trưởng'}],
     'lines': tl('Vũ Văn Thắng',
         (DTV, 'Đế ủng của anh dính đất đỏ. Trên đảo đất đỏ chỉ có ở luống rau hiên sau.'),
         (None, 'Tuần trước tôi xới luống rau giúp anh Quyết, đất bám vào khe đế, chưa rửa.'),
         (DTV, 'Tay quay khởi động máy phụ vì sao mới được lau sạch?'),
         (None, 'Dính dầu thì lau. Thợ máy nào chả lau đồ nghề.'),
         (DTV, 'Dây chì cầu chì tổng bị cắt bằng kìm.'),
         (None, 'Tôi không cắt. Cầu chì nổ thì tôi tháo ra để đấy, chưa rõ nguyên nhân thì không dám đóng lại máy chính. Ai cắt thì tôi không biết.'),
         (DTV, 'Đêm ấy anh có ra hiên sau không?'),
         (None, 'Không. Tôi nói rồi, cả tối tôi ở phòng máy.')),
     'signature': 'Người khai: Vũ Văn Thắng'})

add({'id': 'd17', 'stage': 3, 'type': 'report', 'title': 'Biên bản khám xét phòng máy và đồ dùng của Vũ Văn Thắng',
     'header': CA, 'heading': 'Biên bản khám xét', 'code': '88/KX', 'date': 'Ngày 27/9/1998',
     'sections': [
         {'heading': '1. Tay quay khởi động máy phụ', 'paragraphs': [
             'Thanh thép gập hình chữ L, đầu tay cầm hình tròn đường kính 2,5 cm. Toàn thân mới được lau bằng giẻ tẩm dầu. **Trong khe khớp gập còn vết màu nâu.** Đã niêm phong gửi giám định.']},
         {'heading': '2. Đôi ủng cao su của Thắng', 'paragraphs': [
             'Để dưới gầm bàn phòng máy. Đế và mũi ủng **bám đất đỏ còn ẩm lẫn tro xám**. Đã lấy mẫu.']},
         {'heading': '3. Túi đồ nghề', 'paragraphs': ['Một kìm cắt cán đỏ, một bộ cờ-lê, cuộn dây chì dự phòng. Đã thu kìm cắt.']},
         {'heading': '4. Áo mưa', 'paragraphs': ['Áo mưa bộ màu vàng của Thắng treo trong phòng máy, mặt ngoài còn đọng cát và đất đỏ ở gấu quần.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd18', 'stage': 3, 'type': 'report', 'title': 'Kết luận giám định tay quay, ủng và kìm cắt',
     'header': ['Phân viện Khoa học hình sự', 'Bộ Công an'], 'heading': 'Kết luận giám định', 'code': '1214/GĐ', 'date': 'Ngày 2/10/1998',
     'sections': [
         {'heading': '1. Tay quay', 'paragraphs': [
             'Vết màu nâu trong khe khớp là **máu người, nhóm O**, cùng nhóm máu ông Đỗ Đình Quyết (các nhân viên khác trên trạm: Thắng nhóm A, Nghĩa nhóm B, Tùng nhóm A).',
             'Đầu tay cầm tròn 2,5 cm **phù hợp với hình dạng và kích thước vết lõm** ở vùng chẩm nạn nhân.']},
         {'heading': '2. Đất trên ủng', 'paragraphs': [
             'Đất đỏ trên đế ủng cùng thành phần với đất luống rau hiên sau. **Lớp tro xám lẫn trong đất cùng loại tro phủ mặt luống**, còn ẩm, chưa bị nước rửa trôi.']},
         {'heading': '3. Kìm cắt', 'paragraphs': ['Vết ép trên hai đầu dây chì cầu chì tổng **trùng khớp với hai lưỡi kìm cắt cán đỏ** thu trong túi đồ nghề của Thắng.']}],
     'signature': 'Giám định viên: Thượng tá Lê Hữu Nghĩa'})

# ───────────── Vòng 4: trang sổ bị xé ─────────────
add({'id': 'd19', 'stage': 4, 'type': 'evidence', 'title': 'Phục hồi vết hằn trên trang 61 sổ nhật ký của trạm trưởng',
     'code': 'TV-07', 'image': 'images/d19-vet-han.webp', 'imageCaption': 'Trang 61 chụp dưới ánh sáng xiên: vết hằn từ trang 60 bị xé.',
     'fields': [{'label': 'Phương pháp', 'value': 'Chiếu sáng xiên, chụp tăng tương phản (Phòng Kỹ thuật hình sự, 30/9/1998)'},
                {'label': 'Nét chữ', 'value': 'Nét bút máy của ông Đỗ Đình Quyết'}],
     'paragraphs': [
         'Các dòng đọc được:',
         '"**24/9. 19h** — N. xin nghỉ phép về Kiến An, vợ sắp sinh. Bão, không người thay. Không duyệt."',
         '"**21h30** — Soát sổ đài. Các đêm 7/8, 22/8, 5/9, 19/9 tàu HP-9127 gọi vào trạm lúc gần nửa đêm, sổ chỉ ghi \'liên lạc thử máy\'. Đúng các đêm hao dầu. Hỏi N., N. chối. 6h sáng mai điện bổ sung cho xí nghiệp."',
         '"**22h45** — Hải (HP-9127) lên xin thuốc cầm máu. Hỏi chuyện dầu, chối."',
         '"**23h15** — Thắng báo tủ điện hiên sau bị nước tạt. Ra xem cùng T."',
         'Dòng cuối dừng ở chữ "T.". Không có dòng nào sau 23h15.']})

add({'id': 'd20', 'stage': 4, 'type': 'note', 'title': 'Sổ tay của chủ tàu HP-9127 (thu khi khám xét tàu)',
     'paragraphs': [
         '(Trang cuối, chữ ông Phạm Văn Hải. Thu ngày 30/9/1998.)',
         '**7/8** — 10 can (200 l). A. Thắng giao ở cầu cảng Nam, 1 giờ sáng. Trả 600 nghìn. A. N. đài hẹn giờ: 100 nghìn.',
         '**22/8** — 15 can (300 l). Cầu cảng Nam. 900 nghìn. A. N. 120 nghìn.',
         '**5/9** — 20 can (400 l). 1 tr 200. A. N. 150 nghìn.',
         '**19/9** — 20 can (400 l). 1 tr 200. A. N. 150 nghìn.',
         'Cộng từ 3/7: 16 chuyến, 160 can.',
         '(Ghi chú bên lề: "Tàu vào vụng thì gọi đài trạm, kênh riêng. A. N. báo giờ ông trạm ngủ.")']})

add({'id': 'd21', 'stage': 4, 'type': 'testimony', 'title': 'Lời khai lần hai của Bùi Xuân Tùng',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '14 giờ 00 ngày 30/9/1998',
     'fields': [{'label': 'Người khai', 'value': 'Bùi Xuân Tùng, công nhân vận hành đèn'}],
     'lines': tl('Bùi Xuân Tùng',
         (DTV, 'Anh Nghĩa khai 23 giờ 20 anh đang ngủ ở bàn trực.'),
         (None, 'Em xin khai thật. Bác Quyết xuống được một lúc thì em gục xuống bàn, đến lúc đèn tắt, trời tối om em mới giật mình dậy.'),
         (DTV, 'Còn dòng 23 giờ 30 trong sổ trực đèn?'),
         (None, 'Em ghi bù sau khi đèn sáng lại. Em sợ bị đuổi việc thật.'),
         (DTV, 'Trước ca trực, anh có thấy gì lạ không?'),
         (None, 'Khoảng 21 giờ 55 em đi qua cửa phòng máy để lên tháp. Anh Nghĩa đang ở trong với anh Thắng. Em nghe anh Thắng nói: "Phần sổ sách mày lo, ghi đúng như tao dặn. Phần còn lại để tao."'),
         (DTV, 'Họ thấy anh không?'),
         (None, 'Thấy em thì hai anh im bặt. Em tưởng là chuyện phiếu xuất dầu.')),
     'signature': 'Người khai: Bùi Xuân Tùng'})

add({'id': 'd22', 'stage': 4, 'type': 'testimony', 'title': 'Lời khai lần ba của Hoàng Đức Nghĩa',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '16 giờ 00 ngày 30/9/1998',
     'fields': [{'label': 'Người khai', 'value': 'Hoàng Đức Nghĩa, nhân viên điện đài'}],
     'lines': tl('Hoàng Đức Nghĩa',
         (DTV, 'Lúc 23 giờ 47 anh thấy trạm trưởng hay chỉ nghe tiếng?'),
         (None, 'Tối om, tôi chỉ nghe. Nhưng đúng giọng anh Quyết: "Mất điện rồi, tôi ra xem tủ điện hiên sau." Tôi nhìn đồng hồ dạ quang, 23 giờ 47, ghi luôn vào sổ đài.'),
         (DTV, 'Ông ấy có cầm đèn pin không?'),
         (None, 'Tối thế thì phải cầm. Tôi thấy loáng ánh đèn ngoài hành lang.'),
         (DTV, 'Anh có liên lạc riêng với tàu HP-9127?'),
         (None, 'Tôi biết đó là tàu hay neo vụng Tây. Tôi chưa từng liên lạc riêng gì với tàu ấy.')),
     'signature': 'Người khai: Hoàng Đức Nghĩa'})

# ───────────── Vòng 5: tro trong bếp ─────────────
add({'id': 'd23', 'stage': 5, 'type': 'report', 'title': 'Biên bản khám xét bếp tập thể, phòng ở và sổ đài của Hoàng Đức Nghĩa',
     'header': CA, 'heading': 'Biên bản khám xét', 'code': '91/KX', 'date': 'Ngày 1/10/1998',
     'sections': [
         {'heading': '1. Bếp tập thể', 'paragraphs': [
             'Trong xô tro bếp than tổ ong (chưa đổ từ đêm 24/9) có **một mẩu giấy kẻ dòng cháy dở** khoảng 4 × 6 cm. Còn đọc được: "…ra xem cùng T." và "…HP-9127 gọi vào…".']},
         {'heading': '2. Phòng ở của Nghĩa', 'paragraphs': [
             'Dưới đáy va li: phong bì ghi "9127" đựng 1.150.000 đồng.',
             'Trong túi áo khoác treo đầu giường: một bút bi **mực đen**.']},
         {'heading': '3. Sổ nhật ký đài trạm', 'paragraphs': [
             'Dòng "23:47 – TT Quyết báo mất điện, ra kiểm tra tủ điện hiên sau" **viết chen** giữa dòng 23:30 và dòng 00:05, chữ nhỏ hơn, **mực đen**.',
             'Mọi dòng khác trong ngày 24/9 viết bằng mực xanh của chiếc bút bi buộc dây cạnh máy đài.',
             'Các ngày 7/8, 22/8, 5/9, 19/9 đều có dòng "liên lạc thử máy" lúc gần nửa đêm, không ghi đài đối phương.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd24', 'stage': 5, 'type': 'report', 'title': 'Kết luận giám định mẩu giấy cháy và mực sổ đài',
     'header': ['Phân viện Khoa học hình sự', 'Bộ Công an'], 'heading': 'Kết luận giám định', 'code': '1251/GĐ', 'date': 'Ngày 5/10/1998',
     'sections': [
         {'heading': '1. Mẩu giấy cháy', 'paragraphs': [
             'Cùng loại giấy với sổ nhật ký công tác của ông Quyết. **Mép xé còn lại khớp với cuống trang 60.** Chữ trên mẩu giấy là chữ ông Quyết.']},
         {'heading': '2. Dòng 23:47 trong sổ đài', 'paragraphs': [
             'Mực dòng 23:47 **cùng loại với mực chiếc bút bi đen** thu trong túi áo khoác của Nghĩa. Các dòng 23:30 và 00:05 viết bằng chiếc bút buộc dây cạnh máy đài.',
             'Chữ viết dòng 23:47 là chữ Hoàng Đức Nghĩa.']}],
     'signature': 'Giám định viên: Thượng tá Lê Hữu Nghĩa'})

CARDS = ['thang', 'nghia', 'tung', 'hai']
NAMES = ['Vũ Văn Thắng', 'Hoàng Đức Nghĩa', 'Bùi Xuân Tùng', 'Phạm Văn Hải']
Q = [
    {'id': 'q1', 'stage': 1, 'type': 'choice', 'title': 'Trượt chân trong bóng tối?',
     'prompt': 'Báo chí viết trạm trưởng ra hiên sau kiểm tra tủ điện lúc mất điện rồi không trở về. Theo hồ sơ đang mở, nhận định nào đứng vững?',
     'options': ['Ông Quyết ra hiên sau trong bóng tối, gió bão giật mạnh làm ông trượt chân trên mặt hiên ướt, lộn qua lan can và va đầu vào ghềnh đá.',
                 'Ông Quyết bị đánh mạnh vào sau đầu bằng một vật kim loại đầu tròn, bất tỉnh hoặc chết, rồi mới bị đưa qua lan can rơi xuống ghềnh đá.',
                 'Ông Quyết lên cơn đau tim khi đang kiểm tra tủ điện ngoài hiên, ngã gục qua lan can thấp rồi rơi xuống, đầu va phải mỏm đá tròn.'],
     'answer': [1],
     'nudges': {'0': {'message': 'Vết thương vùng chẩm có giống vết va vào đá không? Khi rơi, ông còn sống không?'},
                '2': {'message': 'Pháp y nói gì về hình dạng vết lõm vùng chẩm?'}},
     'hints': ['Đọc kết quả pháp y.', 'Vết lõm vùng chẩm do vật gì? Các vết do rơi có phản ứng sống không?',
               'd03: vết lõm hình cung 2,5 cm do vật kim loại đầu tròn, không phù hợp ghềnh đá; các vết do rơi gần như không có phản ứng sống.'],
     'solved': 'Đây là án mạng: ông Quyết bị đánh từ phía sau rồi mới rơi.',
     'explanation': [{'title': 'Vết lõm', 'body': ['d03: hình cung 2,5 cm, bờ gọn, do vật kim loại đầu tròn; đá ghềnh để lại vết rách nham nhở.']},
                     {'title': 'Khi rơi', 'body': ['d03: thương tích do rơi có phản ứng sống rất yếu.']},
                     {'title': 'Lan can', 'body': ['d02: lan can cao 1 m, không gãy, không cong.']}]},
    {'id': 'q2', 'stage': 1, 'type': 'line', 'title': 'Căn cứ của giờ 23:47',
     'prompt': 'Giả thuyết "ra kiểm tra lúc mất điện" chỉ dựa vào một dòng khai, dòng cho biết ông Quyết còn sống sau khi đèn tắt. Chỉ ra dòng đó.',
     'answer': ['d07:006'],
     'nudges': {'d06:004': {'message': 'Thắng nói về lúc 22:30. Tìm người nói đã gặp ông sau 23:43.'}},
     'hints': ['Ai nói đã gặp hoặc nghe ông Quyết sau 23:43?', 'Đọc lời khai của người trực điện đài.',
               'd07 dòng 6: 23:47 ông Quyết đi ngang cửa phòng đài, nói ra xem tủ điện hiên sau.'],
     'solved': 'Chỉ có lời anh Nghĩa đặt ông Quyết còn sống sau 23:43. Dòng khai ấy cần được kiểm tra.',
     'explanation': [{'title': 'Dòng khai', 'body': ['d07 dòng 6: 23:47 ông Quyết đi ngang phòng đài, nói ra xem tủ điện.']},
                     {'title': 'Còn lại', 'body': ['d05: ông Quyết ký sổ trực đèn lúc 23:00. Ngoài lời anh Nghĩa, không ai thấy ông sau giờ ấy.']},
                     {'title': 'Cần kiểm tra', 'body': ['Nếu dòng này sai, ông Quyết có thể đã ra hiên sau trước khi mất điện.']}]},
    {'id': 'q3', 'stage': 2, 'type': 'evidence', 'need': 2, 'title': 'Khi đèn hiên còn sáng',
     'prompt': 'Ghim 2 tài liệu cho thấy ông Quyết không ra hiên sau trong lúc mất điện, mà ra khi đèn còn sáng.',
     'answer': ['d02', 'd10'],
     'nudges': [{'any': ['d07', 'd11'], 'near': True, 'message': 'Hai tài liệu này chỉ chép lại lời anh Nghĩa. Cần vật chứng: ông mang theo gì, để lại gì?'}],
     'hints': ['Một biên bản ở hiên sau, một biên bản trong phòng ông Quyết.', 'Mất điện thì hiên sau sáng hay tối? Ông Quyết ra ngoài ban đêm thường cầm theo gì?',
               'd02: mất điện là cả hiên tối hẳn; trên người và quanh ông không có đèn pin. d10: đèn pin duy nhất của ông vẫn treo sau cửa, bật sáng tốt.'],
     'solved': 'Ông Quyết ra hiên sau khi đèn pha còn sáng, nghĩa là trước 23:43. Lời khai lúc 23:47 không đứng vững.',
     'explanation': [{'title': 'Hiên tối', 'body': ['d02: hai đèn pha chạy chung nguồn máy chính; mất điện là cả hiên tối hẳn.']},
                     {'title': 'Đèn pin', 'body': ['d02: không có đèn pin bên thi thể. d10: đèn pin duy nhất vẫn treo sau cửa, bật sáng tốt.']},
                     {'title': 'Vậy', 'body': ['Ông ra ngoài khi đèn hiên còn sáng, sau 23:00 (d05) và trước 23:43.']}]},
    {'id': 'q4', 'stage': 2, 'type': 'line', 'title': 'Người trực đèn',
     'prompt': 'Chỉ ra dòng khai bị lời anh Nghĩa ở vòng này bác bỏ.',
     'answer': ['d08:004'],
     'nudges': {'d08:006': {'near': True, 'message': 'Chuyện lúc mất điện có anh Thắng xác nhận. Tìm câu về khoảng 23:00–23:43.'}},
     'hints': ['Lúc 23:20 anh Nghĩa thấy gì trên tầng đèn?', 'Tùng khai gì về khoảng thời gian sau khi ông Quyết xuống?',
               'd08 dòng 4: không chợp mắt phút nào. d14 dòng 4: 23:20 Tùng gục xuống bàn ngủ say.'],
     'solved': 'Tùng ngủ gật trong ca, đúng điều khiến anh bị đề nghị đuổi việc.',
     'explanation': [{'title': 'Câu khai', 'body': ['d08 dòng 4: ngồi bàn trực nhìn đèn, không chợp mắt phút nào.']},
                     {'title': 'Bị bác', 'body': ['d14 dòng 4: 23:20 anh Nghĩa lên tầng đèn thấy Tùng ngủ say.']},
                     {'title': 'Nhưng', 'body': ['Người ngủ trên tầng đèn cũng không thấy gì ở hiên sau. Vì sao anh Nghĩa lên đó đúng lúc ấy?']}]},
    {'id': 'q5', 'stage': 2, 'type': 'choice', 'multiple': True, 'cards': CARDS, 'title': 'Điện báo ngày 21/9',
     'prompt': 'Chọn **tất cả** những người bị điện báo ngày 21/9 của ông Quyết đe doạ trực tiếp, theo văn bản xí nghiệp trả lời.',
     'options': NAMES, 'answer': [0, 2, 3],
     'nudges': {'1': {'message': 'Điện văn d12 chỉ ghi anh Nghĩa là người thu điện. Chuyện nghỉ phép là bất hoà riêng, không nằm trong điện báo.'}},
     'hints': ['Đọc điện văn của xí nghiệp.', 'Điện văn nêu tên ai trong việc dầu, ai trong việc nhân sự?',
               'd12: phiếu xuất dầu do Thắng ký; nghi bán cho tàu HP-9127 của Hải; đề nghị chấm dứt hợp đồng với Tùng.'],
     'solved': 'Ba người có tên trong điện báo: Thắng, Hải và Tùng. Anh Nghĩa thì biết hết nội dung, vì chính anh thu điện.',
     'explanation': [{'title': 'Thắng', 'body': ['d12: 3.200 lít dầu hao hụt, phiếu xuất do Thắng ký.']},
                     {'title': 'Hải', 'body': ['d12: nghi tàu HP-9127 mua dầu.']},
                     {'title': 'Tùng', 'body': ['d12: đề nghị chấm dứt hợp đồng vì ngủ gật lần hai.']}]},
    {'id': 'q6', 'stage': 2, 'type': 'choice', 'multiple': True, 'cards': CARDS, 'title': 'Ai ở xa hiên sau?',
     'prompt': 'Ông Quyết ra hiên sau sau 23:00 và trước 23:43. Chọn **tất cả** những người có người **không liên quan** xác nhận ở nơi khác suốt khoảng thời gian ấy.',
     'options': NAMES, 'answer': [3],
     'nudges': {'0': {'message': 'Thắng ở phòng máy một mình cho tới 23:46. Ai xác nhận trước giờ đó?'},
                '1': {'message': 'Sổ Đài duyên hải chỉ ghi hai cuộc gọi lúc 23:00 và 23:30. Giữa hai cuộc gọi, chính anh Nghĩa khai đã lên tầng đèn và xuống bếp.'},
                '2': {'message': 'Tùng ngủ trên tầng đèn, chỉ có lời anh Nghĩa nói vậy, và không phải suốt khoảng thời gian ấy.'}},
     'hints': ['Đọc biên bản xác minh hai tàu cá.', 'Người xác nhận có quen người được xác nhận không? Đi từ vụng Tây lên hiên sau mất bao lâu?',
               'd13: ông Tư và ba thuyền viên HP-8840, không quen Hải, xác nhận Hải ở trên tàu từ 23:05 đến 1:00; đường lên hiên sau mất 22 phút. d11: 23:18–23:26 Hải gọi VHF từ vụng Tây.'],
     'solved': 'Chỉ ông Hải có người ngoài xác nhận ở trên tàu. Ba người trong trạm đều có những khoảng không ai thấy.',
     'explanation': [{'title': 'Hải', 'body': ['d13: tàu HP-8840 xác nhận Hải không rời tàu từ 23:05; d11: gọi VHF 23:18–23:26.']},
                     {'title': 'Quãng đường', 'body': ['d13: 900 m dốc đá, 22 phút một chiều.']},
                     {'title': 'Trong trạm', 'body': ['Thắng một mình ở phòng máy, Nghĩa đi lại giữa phòng đài, tầng đèn và bếp, Tùng ngủ.']}]},
    {'id': 'q7', 'stage': 3, 'type': 'evidence', 'need': 2, 'title': '17 phút do người làm',
     'prompt': 'Ghim 2 tài liệu cho thấy 17 phút tối đèn là do người cố ý gây ra, và chỉ ra người đó.',
     'answer': ['d15', 'd18'],
     'nudges': [{'any': ['d17'], 'near': True, 'message': 'Biên bản khám xét cho biết thu được những gì. Cần kết quả giám định trên chúng.'},
                {'any': ['d06', 'd16'], 'near': True, 'message': 'Đó là lời Thắng. Cần kết luận kỹ thuật.'}],
     'hints': ['Hai kết luận giám định.', 'Dây chì đứt vì quá tải hay bị cắt? Bằng chiếc kìm nào?',
               'd15: dây chì có vết ép của lưỡi kìm, không có giọt kim loại chảy; máy phụ không lọt khí. d18: vết ép trùng khớp kìm cắt cán đỏ trong túi đồ nghề của Thắng.'],
     'solved': 'Cầu chì tổng bị cắt bằng kìm của Thắng. Thắng còn bịa chuyện máy phụ lọt khí để kéo dài bóng tối.',
     'explanation': [{'title': 'Cầu chì', 'body': ['d15: hai đầu đứt phẳng, có vết ép lưỡi kìm, không có giọt chảy, không ám khói.']},
                     {'title': 'Chiếc kìm', 'body': ['d18: trùng khớp với kìm cắt cán đỏ của Thắng.']},
                     {'title': 'Máy phụ', 'body': ['d15: đường dầu kín, xả e chỉ 2–3 phút. d06 dòng 8: Thắng khai mất mười mấy phút.']}]},
    {'id': 'q8', 'stage': 3, 'type': 'line', 'title': 'Đất đỏ và tro',
     'prompt': 'Chỉ ra dòng khai bị kết luận giám định và biên bản hiện trường cùng bác bỏ.',
     'answer': ['d16:002'],
     'nudges': {'d16:008': {'near': True, 'message': 'Đúng là Thắng nói dối ở đây, nhưng hãy chỉ câu giải thích về đất đỏ trên ủng.'},
                'd16:004': {'message': 'Lau đồ nghề chưa bị bác thẳng. Tìm câu về đôi ủng.'}},
     'hints': ['Tro trên luống rau được rắc khi nào?', 'Thắng giải thích đất trên ủng thế nào?',
               'd16 dòng 2: xới luống rau tuần trước. d02: tro rắc chiều 23/9. d18: tro trên ủng còn ẩm, cùng loại tro phủ luống.'],
     'solved': 'Đất trên ủng Thắng là đất của đêm 24/9, không phải của tuần trước.',
     'explanation': [{'title': 'Câu khai', 'body': ['d16 dòng 2: đất bám từ hôm xới luống rau tuần trước.']},
                     {'title': 'Tro', 'body': ['d02: lớp tro mới rắc chiều 23/9. d18: tro cùng loại, còn ẩm, lẫn trong đất trên ủng.']},
                     {'title': 'Tay quay', 'body': ['d18: máu nhóm O trong khe khớp; đầu tròn 2,5 cm khớp vết lõm vùng chẩm.']}]},
    {'id': 'q9', 'stage': 4, 'type': 'line', 'title': 'Trang 60',
     'prompt': 'Chỉ ra dòng khai bị trang sổ được phục hồi bác bỏ trực tiếp.',
     'answer': ['d22:002'],
     'nudges': {'d22:004': {'near': True, 'message': 'Câu về ánh đèn pin đã bị đèn pin treo sau cửa làm lung lay (d10). Trang sổ phục hồi nói về giờ ông Quyết ra ngoài.'},
                'd07:006': {'near': True, 'message': 'Đúng nội dung, nhưng anh Nghĩa đã khai lại chi tiết hơn ở lần khai thứ ba.'}},
     'hints': ['Dòng cuối trên trang 60 ghi giờ nào, ra ngoài cùng ai?', 'Anh Nghĩa nói đã nghe ông Quyết lúc mấy giờ?',
               'd19: 23h15 Thắng báo tủ điện, "ra xem cùng T.", không có dòng nào sau đó. d22 dòng 2: 23:47 nghe đúng giọng ông Quyết.'],
     'solved': 'Ông Quyết ra hiên sau cùng Thắng lúc 23:15. Dòng 23:47 là bịa.',
     'explanation': [{'title': 'Câu khai', 'body': ['d22 dòng 2: 23:47 nghe đúng giọng ông Quyết, ghi luôn vào sổ đài.']},
                     {'title': 'Bị bác', 'body': ['d19: 23h15 ông ra xem tủ điện "cùng T.", không có dòng nào sau đó.']},
                     {'title': 'Cái cớ', 'body': ['d02: tủ điện hiên sau khô ráo, áp-tô-mát nguyên. Chuyện "nước tạt" là cái cớ.']}]},
    {'id': 'q10', 'stage': 4, 'type': 'line', 'title': 'Hoá đơn cảng cá Hạ Long',
     'prompt': 'Chỉ ra dòng khai bị cuốn sổ thu trên tàu cá bác bỏ.',
     'answer': ['d09:004'],
     'nudges': {'d09:006': {'message': 'Giờ về tàu có người ngoài xác nhận (d13). Tìm câu về dầu.'}},
     'hints': ['Sổ tay ghi những gì?', 'Hải nói gì về dầu của trạm?',
               'd09 dòng 4: chưa từng mua giọt dầu nào của trạm. d20: 16 chuyến, 160 can, Thắng giao ở cầu cảng Nam.'],
     'solved': 'Hải là người mua dầu. Nhưng đêm 24/9 ông ở trên tàu.',
     'explanation': [{'title': 'Câu khai', 'body': ['d09 dòng 4: đổ dầu ở cảng cá Hạ Long, chưa từng mua dầu của trạm.']},
                     {'title': 'Bị bác', 'body': ['d20: 16 chuyến từ 3/7, Thắng giao ở cầu cảng Nam lúc 1 giờ sáng.']},
                     {'title': 'Vai trò', 'body': ['d13: Hải không rời tàu từ 23:05. Hải mua dầu, không ở hiên sau.']}]},
    {'id': 'q11', 'stage': 4, 'type': 'evidence', 'need': 2, 'title': 'Người hẹn giờ tàu',
     'prompt': 'Ghim 2 tài liệu cho thấy anh Nghĩa cũng có tên trong đường dây dầu, và ông Quyết đã phát hiện ra tối 24/9.',
     'answer': ['d19', 'd20'],
     'nudges': [{'any': ['d12'], 'near': True, 'message': 'Điện văn ngày 23/9 chưa nhắc tới anh Nghĩa. Ông Quyết phát hiện thêm điều gì sau đó?'},
                {'any': ['d21'], 'near': True, 'message': 'Tùng nghe được Thắng và Nghĩa nói chuyện, nhưng chưa nói tới tiền dầu.'}],
     'hints': ['Một trang sổ được phục hồi, một cuốn sổ tay thu trên tàu.', 'Ai hẹn giờ tàu vào? Ông Quyết soát sổ đài lúc mấy giờ, định làm gì?',
               'd20: "A. N. đài hẹn giờ", mỗi chuyến có phần tiền. d19: 21h30 ông Quyết soát sổ đài, hỏi N., định 6h sáng điện bổ sung.'],
     'solved': 'Anh Nghĩa hẹn giờ cho tàu nhận dầu. Tối 24/9 ông Quyết đã biết, và sáng hôm sau sẽ báo lên xí nghiệp.',
     'explanation': [{'title': 'Đường dây', 'body': ['d20: mỗi chuyến "A. N. đài hẹn giờ" có phần tiền; "A. N. báo giờ ông trạm ngủ".']},
                     {'title': 'Bị lộ', 'body': ['d19: 21h30 ông Quyết soát sổ đài, khớp các đêm hao dầu, hỏi N.; 6h sáng mai điện bổ sung.']},
                     {'title': 'Tối ấy', 'body': ['d21: 21:55 Thắng dặn Nghĩa "phần sổ sách mày lo, ghi đúng như tao dặn".']}]},
    {'id': 'q-accuse', 'stage': 5, 'type': 'choice', 'multiple': True, 'cards': CARDS, 'title': 'Chỉ mặt hung thủ và đồng phạm',
     'prompt': 'Cái chết của ông Quyết là việc của hơn một người. Chọn **đúng hai** người đã cùng bàn bạc, thực hiện và che giấu.',
     'options': NAMES, 'answer': [0, 1],
     'nudges': {'2': {'message': 'Tùng nói dối để giữ việc: anh ngủ gật trên tầng đèn (d14, d21). Không có vật chứng nào đặt anh ở hiên sau.'},
                '3': {'message': 'Hải mua dầu (d20) nhưng không rời tàu từ 23:05 (d13).'}},
     'hints': ['Một người ra tay ở hiên sau. Một người lo "phần sổ sách".', 'Dòng 23:47 trong sổ đài viết bằng bút của ai?',
               'Thắng: tay quay, ủng, kìm (d18). Nghĩa: dòng 23:47 mực bút bi của mình (d23, d24), mẩu trang 60 cháy trong bếp (d23, d24).'],
     'solved': 'Vũ Văn Thắng và Hoàng Đức Nghĩa.',
     'explanation': [{'title': 'Thắng', 'body': ['Dụ ông Quyết ra hiên sau lúc 23:15 (d19), đánh bằng tay quay (d18), cắt dây chì bằng kìm của mình (d15, d18).']},
                     {'title': 'Nghĩa', 'body': ['Viết chen dòng 23:47 bằng bút bi đen (d23, d24), lên tầng đèn xem Tùng ngủ (d14), đốt trang 60 trong bếp (d23, d24).']},
                     {'title': 'Bàn trước', 'body': ['d21: 21:55 "phần sổ sách mày lo, ghi đúng như tao dặn. Phần còn lại để tao."']}]},
    {'id': 'q12', 'stage': 5, 'type': 'choice', 'title': 'Kết luận điều tra',
     'prompt': 'Chọn bản kết luận đúng với hồ sơ ở mọi chi tiết: ai, bằng cách nào, và vì sao.',
     'options': [
         'Thắng và Nghĩa cùng bán 3.200 lít dầu cho tàu HP-9127. Tối 24/9 ông Quyết soát sổ đài, định sáng hôm sau báo lên. 23:15 Thắng lấy cớ tủ điện bị nước tạt, dụ ông ra hiên sau khi đèn còn sáng, đánh vào sau đầu bằng tay quay máy phụ rồi đẩy qua lan can, xé trang 60 đưa Nghĩa đốt. 23:43 Thắng cắt dây chì, giả vờ xả e 17 phút; Nghĩa viết chen dòng 23:47 vào sổ đài.',
         'Tùng sắp bị đuổi việc vì ngủ gật nên oán ông Quyết. Khoảng 23:20, lợi dụng lúc không ai để ý, Tùng xuống hiên sau đánh ông Quyết bằng chiếc tay quay lấy trộm từ phòng máy, rồi quay lên ghi bù sổ trực đèn lúc 23:30. Thắng chỉ bị oan vì đôi ủng xới đất tuần trước, còn anh Nghĩa ghi giờ 23:47 theo trí nhớ nên nhầm.',
         'Hải sợ bị báo lên vì mua dầu nên lên trạm lúc 22:45 cãi nhau với ông Quyết, rồi quay lại lúc mất điện, đánh ông ở hiên sau trong bóng tối và đẩy xuống vực. Thắng cắt dây chì chỉ để che việc bán dầu khỏi bị đoàn kiểm tra phát hiện, còn mẩu giấy cháy trong bếp là giấy nháp của ông Quyết bị vứt nhầm.',
         'Ông Quyết ra hiên sau lúc 23:47 kiểm tra tủ điện như anh Nghĩa khai, bị Thắng đi theo đánh vào đầu trong bóng tối rồi đẩy xuống. Nghĩa không biết gì về việc dầu hay việc giết người, chỉ ghi sổ đài bằng bút khác vì bút buộc dây hết mực, và đôi ủng của Thắng dính đất khi đi tìm ông Quyết sau 0 giờ.'],
     'answer': [0],
     'exam': {'examiner': 'Kiểm sát viên Trần Thu Hằng',
              'intro': 'Trình bày kết luận trước kiểm sát viên: trả lời lần lượt từng câu hỏi bằng lời của mình. Không dùng được AI thì bấm “Trả lời bằng trắc nghiệm” để chọn bản kết luận đúng.'},
     'nudges': {'1': {'message': 'Tùng ngủ trên tầng đèn (d14). Tro trên ủng là của Thắng (d18), và Thắng không xới đất tuần trước.'},
                '2': {'message': 'Hải không rời tàu từ 23:05 (d13). Mẩu giấy cháy khớp cuống trang 60 (d24).'},
                '3': {'message': 'Lúc mất điện hiên sau tối hẳn mà đèn pin của ông Quyết vẫn treo sau cửa (d02, d10). Trang 60 ghi ông ra hiên lúc 23h15 (d19).'}},
     'hints': ['Đối chiếu: ông Quyết ra hiên lúc nào (d10, d19), ai đánh (d18), ai viết dòng 23:47 (d24).', 'Chỉ một phương án có 23:15, tay quay, dây chì bị cắt và dòng sổ đài viết chen.', 'Phương án A.'],
     'solved': 'Hồ sơ khép lại với tên Vũ Văn Thắng và Hoàng Đức Nghĩa.',
     'explanation': [{'title': 'Ra tay', 'body': ['d19, d18: 23:15 Thắng dụ ông Quyết ra hiên sau, đánh bằng tay quay rồi đẩy qua lan can.']},
                     {'title': 'Dàn dựng', 'body': ['d15, d18: 23:43 cắt dây chì, bịa chuyện máy phụ lọt khí. d23, d24: Nghĩa viết chen dòng 23:47, đốt trang 60.']},
                     {'title': 'Vì sao', 'body': ['d12, d19, d20: đường dây bán 3.200 lít dầu bị ông Quyết phát hiện, sáng 25/9 ông sẽ điện báo bổ sung.']}]},
]

case = {
    'id': CID, 'no': 8, 'status': 'available',
    'title': 'Gác đèn Hòn Dáu',
    'subtitle': 'Một đêm bão, mười bảy phút tối đèn và một dòng chữ viết chen trong sổ',
    'tagline': 'Bão số 5 ập vào vịnh Bắc Bộ, ngọn hải đăng vụt tắt 17 phút. Sáng hôm sau, người gác đèn ba mươi năm nằm dưới chân vách đá.',
    'difficulty': 4, 'players': '2–6', 'duration': '100–130 phút',
    'setting': 'Trạm hải đăng Hòn Dáu, Đồ Sơn, Hải Phòng (nhân vật và sự việc hư cấu)', 'era': 'Tháng 9/1998',
    'tags': ['Án mạng', 'Đảo bão', 'Hải đăng', 'Có đồng phạm'], 'cover': 'images/cover.webp',
    'contentWarning': 'Hồ sơ có mô tả một vụ án mạng. Trạm hải đăng Hòn Dáu là địa danh thật; mọi nhân vật và sự việc đều hư cấu.',
    'synopsis': ['Đêm 24/9/1998, bão số 5 quét qua vùng biển Hải Phòng. Lúc 23:43, ngọn hải đăng Hòn Dáu tắt phụt và chỉ sáng lại sau 17 phút.',
                 'Sáng hôm sau, trạm trưởng Đỗ Đình Quyết được tìm thấy dưới chân vách đá sau trạm. Anh em trên đảo nói ông ra kiểm tra tủ điện lúc mất điện rồi trượt chân.'],
    'intro': {'title': 'Gác đèn Hòn Dáu',
              'paragraphs': ['Đêm 24/9/1998, gió giật cấp 11 quất vào đảo Hòn Dáu. Trên đảo có bốn người của trạm hải đăng, dưới vụng Tây có hai tàu cá neo tránh bão.',
                             'Lúc 23:43, ngọn đèn tắt phụt. Mười bảy phút sau nó sáng lại. Sáng hôm sau, trạm trưởng Đỗ Đình Quyết nằm trên ghềnh đá dưới chân hiên sau, cách mặt hiên hai mươi hai mét.',
                             'Bạn là điều tra viên Phòng Cảnh sát hình sự Công an thành phố Hải Phòng, ra đảo theo chuyến tàu đầu tiên sau bão. Mọi người đều nói ông ngã trong bóng tối. Hãy bắt đầu từ câu hỏi: ông ra hiên sau lúc nào?'],
              'objective': 'Tìm ra ai đã giết ông Quyết, ai đã giúp che giấu, bằng cách nào và vì sao.'},
    'victim': {'id': 'quyet', 'name': 'Đỗ Đình Quyết', 'age': 56, 'role': 'Trạm trưởng trạm hải đăng Hòn Dáu', 'image': 'images/id-quyet.webp',
               'note': 'Tìm thấy dưới chân vách đá sau trạm sáng 25/9/1998. Ba mươi năm gác đèn trên các đảo vịnh Bắc Bộ.'},
    'suspects': [
        {'id': 'thang', 'name': 'Vũ Văn Thắng', 'age': 42, 'role': 'Phó trạm trưởng, phụ trách máy và điện', 'image': 'images/id-thang.webp',
         'suspicion': 'Một mình trong phòng máy lúc cầu chì tổng đứt; ký các phiếu xuất dầu bị nghi hao hụt.'},
        {'id': 'nghia', 'name': 'Hoàng Đức Nghĩa', 'age': 38, 'role': 'Nhân viên điện đài vô tuyến', 'image': 'images/id-nghia.webp',
         'suspicion': 'Cãi nhau với trạm trưởng ở bữa tối vì không được nghỉ phép về với vợ sắp sinh.'},
        {'id': 'tung', 'name': 'Bùi Xuân Tùng', 'age': 25, 'role': 'Công nhân trực đèn', 'image': 'images/id-tung.webp',
         'suspicion': 'Bị trạm trưởng đề nghị chấm dứt hợp đồng vì ngủ gật trong ca trực.'},
        {'id': 'hai', 'name': 'Phạm Văn Hải', 'age': 47, 'role': 'Chủ tàu cá HP-9127', 'image': 'images/id-hai.webp',
         'suspicion': 'Lên trạm lúc 22:45 đêm bão; tàu của ông bị nghi mua dầu của trạm.'}],
    'aiInterrogation': True,
    'audio': {'intro': 'audio/intro.mp3', 'finale': 'audio/finale.mp3'},
    'documents': D,
    'questions': Q,
    'beats': [
        {'stage': 2, 'kicker': 'Ngày 25–26/9/1998 · Đảo Hòn Dáu', 'title': 'Đèn pin sau cánh cửa', 'voice': 'audio/beat-2.mp3',
         'paragraphs': ['Vết lõm sau đầu không phải do đá. Nhưng giờ ông Quyết ra hiên sau chỉ dựa vào lời một người.',
                        'Thiếu tá Long mở cửa phòng trạm trưởng, gọi điện về Đài duyên hải Đồ Sơn xin sổ liên lạc, rồi xuống vụng Tây gặp hai chủ tàu cá.',
                        'Ông Quyết ra hiên sau khi trời tối hay khi đèn còn sáng?']},
        {'stage': 3, 'kicker': 'Ngày 27/9–2/10/1998 · Phòng máy', 'title': 'Dây chì không chảy', 'voice': 'audio/beat-3.mp3',
         'paragraphs': ['Nếu ông Quyết chết trước khi mất điện, thì 17 phút tối đèn để làm gì?',
                        'Đoạn dây chì cầu chì tổng, chiếc tay quay máy phụ và một đôi ủng cao su được niêm phong, gửi về đất liền.']},
        {'stage': 4, 'kicker': 'Ngày 30/9/1998 · Trang 61', 'title': 'Vết hằn', 'voice': 'audio/beat-4.mp3',
         'paragraphs': ['Trang 60 trong sổ nhật ký đã bị xé. Nhưng ông Quyết viết bút máy, nét chữ hằn sâu xuống trang sau.',
                        'Cùng ngày, tổ khám xét lên tàu HP-9127. Tùng xin được khai lại.',
                        'Ai còn có tên trên trang sổ ấy?']},
        {'stage': 5, 'kicker': 'Ngày 1–5/10/1998 · Bếp tập thể', 'title': 'Xô tro chưa đổ', 'voice': 'audio/beat-5.mp3',
         'paragraphs': ['Từ đêm bão, chưa ai đổ xô tro bếp than tổ ong. Cuốn sổ đài vẫn nằm cạnh máy, chiếc bút bi buộc dây vẫn ở đó.',
                        'Chỉ mặt những người đã gây ra cái chết trên hiên sau. Và giải thích vì sao.']}],
    'finale': {'title': 'Gác đèn Hòn Dáu',
               'paragraphs': ['Hoàng Đức Nghĩa khai nhận trước, khi mẩu giấy cháy dở và chiếc bút bi đen được đặt cạnh nhau trên bàn.',
                              'Từ tháng Bảy, Thắng rút dầu, Nghĩa hẹn giờ cho tàu vào vụng Tây và báo những đêm ông trạm ngủ say. Mười sáu chuyến, ba nghìn hai trăm lít.',
                              'Tối 24/9, ông Quyết lật cuốn sổ đài, gọi Nghĩa lên hỏi. Nghĩa chối, rồi xuống phòng máy. Thắng chỉ dặn: "Phần sổ sách mày lo. Phần còn lại để tao."',
                              '23 giờ 15, Thắng gõ cửa phòng trạm trưởng, nói tủ điện hiên sau bị nước tạt. Ông Quyết ghi một dòng vào sổ, không kịp lấy áo mưa, không cần đèn pin, vì đèn pha hiên sau vẫn sáng.',
                              'Hai mươi tám phút sau, Thắng cắt dây chì cầu chì tổng. Nghĩa viết thêm một dòng vào sổ đài bằng chiếc bút trong túi áo mình. Ngọn đèn Hòn Dáu tắt mười bảy phút, đủ để mọi người tin một người gác đèn ba mươi năm đã trượt chân trong bóng tối.',
                              'Thắng chỉ nhận tội khi nghe đọc lời khai của Nghĩa. Anh ta nói: "Ông ấy cầm đèn cả đời. Tôi chỉ cần một lúc ông ấy không có đèn."']},
    'epilogue': [
        {'title': 'Vũ Văn Thắng', 'text': 'Bị truy tố về tội giết người và tội tham ô tài sản.'},
        {'title': 'Hoàng Đức Nghĩa', 'text': 'Bị truy tố với vai trò đồng phạm giúp sức và tội tham ô tài sản. Con anh chào đời khi anh đang bị tạm giam.'},
        {'title': 'Phạm Văn Hải', 'text': 'Bị xử lý về hành vi mua dầu do người khác phạm tội mà có. Tàu HP-9127 bị tạm giữ.'},
        {'title': 'Bùi Xuân Tùng', 'text': 'Được giữ lại trạm. Trong sổ trực đèn từ đêm ấy, không còn dòng nào ghi bù.'}],
}

# biên bản kèm ảnh tang vật: chuyển sang kiểu "evidence" (ảnh + các đoạn)
PHOTOS = {
    'd02': ('images/d02-hien-sau.webp', 'Hiên sau khu nhà trạm chiều 25/9: lan can sát mép vách đá, tủ điện ngoài trời và luống rau đất đỏ.'),
    'd10': ('images/d10-moc-ao.webp', 'Áo mưa và đèn pin của ông Quyết trên móc sau cửa phòng làm việc.'),
    'd15': ('images/d15-cau-chi.webp', 'Hộp cầu chì tổng và đoạn dây chì bị đứt (thước tỷ lệ cm).'),
    'd17': ('images/d17-tang-vat.webp', 'Tay quay khởi động máy phụ, đôi ủng cao su và kìm cắt thu trong phòng máy.'),
    'd23': ('images/d23-giay-chay.webp', 'Mẩu giấy cháy dở trong xô tro bếp tập thể.'),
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
