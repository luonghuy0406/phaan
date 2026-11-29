"""Dựng public/cases/bong-nang-hoi-an/case.json (bản 2: độ khó vừa). Chạy ở thư mục gốc:
python3 authoring/bong-nang-hoi-an/build_case.py

Lời giải: thợ mộc Nguyễn Văn Trực. Xem bible.md.
"""
import json
import os

CID = 'bong-nang-hoi-an'
CA = ['Công an thị xã Hội An', 'Đội Cảnh sát hình sự']
DTV = 'Điều tra viên'
DTV_NAME = 'Đại uý Phan Thanh Tùng'


def tl(name, *pairs):
    return [{'n': i + 1, 'speaker': s or name, 'text': t} for i, (s, t) in enumerate(pairs)]


D = []
add = D.append

# ───────────── Vòng 1: từ đường vắng người ─────────────
add({'id': 'd00', 'stage': 1, 'type': 'people', 'title': 'Người bị hại và những người liên quan',
     'paragraphs': ['Danh sách lập chiều 19/8/2005 (rằm tháng Bảy năm Ất Dậu), sau khi bức tranh lụa thờ tổ họ Lương bị mất khỏi từ đường.']})

add({'id': 'd01', 'stage': 1, 'type': 'newspaper', 'title': 'Báo Tin Phố Hội: Mất tranh lụa cổ giữa trưa rằm',
     'masthead': 'Tin Phố Hội', 'issue': 'Số 412', 'date': 'Thứ Bảy, 20/8/2005',
     'headline': 'Tranh lụa cổ biến mất khỏi từ đường giữa trưa rằm tháng Bảy',
     'deck': 'Cả nhà đi lễ Vu Lan ở chùa Cầu, khi về thì khung tranh trên bàn thờ chỉ còn trục treo.',
     'image': 'images/d01-bao-chi.webp', 'imageCaption': 'Ngõ nhỏ dẫn ra giếng Bá Lễ, cách từ đường họ Lương chừng tám mươi mét.',
     'paragraphs': [
         'Trưa thứ Sáu 19/8 (rằm tháng Bảy), trong lúc gia đình cụ Lương Quốc Hoà (72 tuổi) dự lễ Vu Lan ở chùa Cầu, bức tranh lụa "Thập mục ngưu đồ" hơn hai trăm năm tuổi, bảo vật thờ tổ của họ Lương, đã bị lấy khỏi từ đường trên phố Trần Phú.',
         'Cửa chính vẫn khoá nguyên. Theo một người bán hàng gần đó, khoảng giữa trưa có người ôm một ống nhựa dài đi về phía giếng Bá Lễ.',
         'Công an thị xã Hội An đang điều tra.']})

add({'id': 'd02', 'stage': 1, 'type': 'report', 'title': 'Biên bản khám nghiệm hiện trường từ đường họ Lương',
     'header': CA, 'heading': 'Biên bản khám nghiệm hiện trường', 'code': '47/KNHT', 'date': '14 giờ 10 ngày 19/8/2005',
     'fields': [{'label': 'Địa điểm', 'value': 'Từ đường họ Lương, phố Trần Phú, phường Minh An, thị xã Hội An'},
                {'label': 'Người báo tin', 'value': 'Cụ Lương Quốc Hoà, tộc trưởng'}],
     'sections': [
         {'heading': '1. Cửa', 'paragraphs': [
             'Cửa chính khoá móc nguyên, không có dấu cạy phá.',
             'Cửa hông (mở ra hẻm bên) khép, **then gỗ bên trong đã bị kéo ra**. Ổ khoá, bản lề nguyên vẹn.']},
         {'heading': '2. Ô bao lam phía trên cửa hông', 'paragraphs': [
             'Tấm bao lam gỗ đã được tháo đi, chỗ trống che bằng một tấm cót. **Tấm cót bị gỡ một góc.** Khe hở rộng khoảng 12 cm.',
             'Thực nghiệm: từ khe hở, một người đứng ở hẻm luồn tay xuống được tới then cửa (cách 55 cm) và kéo then ra. Mép gỗ khe hở có vết trầy mới.']},
         {'heading': '3. Bàn thờ', 'paragraphs': [
             'Khung treo tranh còn trục gỗ phía trên. Bức tranh lụa (90 × 60 cm, cuộn được) bị cắt rời khỏi trục bằng vật sắc, đường cắt thẳng. Đồ thờ bằng đồng và tiền công đức trong hòm không bị đụng tới.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd03', 'stage': 1, 'type': 'scan', 'title': 'Sơ đồ khu vực từ đường, giếng Bá Lễ và chùa Cầu',
     'image': 'images/d03-so-do.webp', 'caption': 'Sơ đồ lập khi khám nghiệm: từ đường họ Lương, hẻm bên, ngõ giếng Bá Lễ, chùa Cầu, quán cơm gà bà Tư.'})

add({'id': 'd04', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của cụ Lương Quốc Hoà (tộc trưởng)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '15 giờ 00 ngày 19/8/2005',
     'fields': [{'label': 'Người khai', 'value': 'Lương Quốc Hoà, 72 tuổi, tộc trưởng họ Lương'}],
     'lines': tl('Lương Quốc Hoà',
         (DTV, 'Trưa nay cả nhà đi đâu?'),
         (None, '11 giờ 30 cả nhà ra chùa Cầu dự lễ Vu Lan của hội đồng hương. Tôi cài then cửa hông từ bên trong, đi cửa chính, khoá móc ngoài. 13 giờ 20 về thì bức tranh không còn.'),
         (DTV, 'Ai giữ chìa khoá?'),
         (None, 'Chỉ tôi và con dâu tôi là Mai Hương. Cả hai chìa đều theo người lên chùa.'),
         (DTV, 'Tấm bao lam trên cửa hông vì sao bị tháo?'),
         (None, 'Thợ Trực tháo ra hôm 17/8, nói đem về xưởng sơn lại, chừng tuần sau lắp. Chỗ trống nó che tạm tấm cót.'),
         (DTV, 'Có ai hỏi mua bức tranh?'),
         (None, 'Ông Định bên Đà Nẵng trả ba trăm triệu hôm 15/8, tôi đuổi về. Thằng Bảo cháu đích tôn cũng nài tôi bán để trả nợ. Hôm đó thợ Trực đang làm ở hiên, nghe hết.'),
         (DTV, 'Cụ có giữ tiền công của ai không?'),
         (None, 'Tôi giữ lại mười lăm triệu tiền công của Trực, vì nghi nó tráo gỗ mít vô chỗ gỗ lim.')),
     'signature': 'Người khai: Lương Quốc Hoà'})

add({'id': 'd05', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của bà Lương Thị Mai Hương (con dâu cụ Hoà)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '15 giờ 40 ngày 19/8/2005',
     'fields': [{'label': 'Người khai', 'value': 'Lương Thị Mai Hương, 40 tuổi, con dâu trưởng, trông nom từ đường'}],
     'lines': tl('Lương Thị Mai Hương',
         (DTV, 'Trưa nay chị ở đâu?'),
         (None, 'Ở chùa Cầu từ 11 giờ 45, lo cỗ cúng với ban hội đồng hương, không rời một bước.'),
         (DTV, 'Trong nhà có ai rời chùa không?'),
         (None, 'Thằng Bảo. Khoảng mười hai giờ kém năm nó nghe điện thoại rồi đi ra, gần một giờ mới vô.'),
         (DTV, 'Nghe nói chị có tiệm tranh?'),
         (None, 'Tôi bán tranh lụa lưu niệm trên phố Nguyễn Thái Học, tranh vẽ mới cho khách Tây. Tranh thờ tổ thì tôi không bao giờ đụng tới.'),
         (DTV, 'Cụ Hoà có định giao từ đường cho ai?'),
         (None, 'Cha tôi nói sang năm giao cho thằng Bảo, vì nó là cháu đích tôn. Tôi trông nom hai mươi năm nay, buồn thì có buồn.')),
     'signature': 'Người khai: Lương Thị Mai Hương'})

add({'id': 'd06', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của bà Võ Thị Sáu (bán chè đầu ngõ giếng Bá Lễ)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '16 giờ 30 ngày 19/8/2005',
     'fields': [{'label': 'Người khai', 'value': 'Võ Thị Sáu, 61 tuổi, bán chè ở đầu ngõ dẫn vào giếng Bá Lễ'}],
     'lines': tl('Võ Thị Sáu',
         (DTV, 'Trưa nay bà thấy gì?'),
         (None, 'Đồng hồ ở gánh chè tôi chỉ mười hai giờ mười, có một người đàn ông đội nón lá, áo sơ mi xám, ôm cái ống nhựa xám dài cỡ một thước, đi vô ngõ giếng.'),
         (DTV, 'Bà có thấy mặt không?'),
         (None, 'Nón sụp xuống, tôi không thấy mặt. Người tầm thước, đi dép nhựa.'),
         (DTV, 'Người đó ra lúc nào?'),
         (None, 'Chừng mười phút sau đi ra, tay không. Tôi tưởng người ta đi múc nước, mà múc nước thì phải có xô.')),
     'signature': 'Người khai: Võ Thị Sáu'})

# ───────────── Vòng 2: ống nhựa dưới giếng ─────────────
add({'id': 'd07', 'stage': 2, 'type': 'testimony', 'title': 'Lời khai của Lương Gia Bảo (cháu đích tôn)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '08 giờ 00 ngày 20/8/2005',
     'fields': [{'label': 'Người khai', 'value': 'Lương Gia Bảo, 28 tuổi, cháu đích tôn cụ Hoà, làm ở Đà Nẵng'}],
     'lines': tl('Lương Gia Bảo',
         (DTV, 'Trưa 19/8 anh ở đâu?'),
         (None, 'Ở chùa Cầu với cả nhà từ đầu tới cuối lễ, không đi đâu hết.'),
         (DTV, 'Anh nợ bao nhiêu?'),
         (None, 'Hai trăm triệu, cá độ bóng đá. Tôi có xin ông nội bán tranh, ông không cho thì thôi.'),
         (DTV, 'Anh có liên lạc với ông Định?'),
         (None, 'Không. Tôi chỉ gặp ông ấy một lần ở nhà ông nội hôm 15/8.')),
     'signature': 'Người khai: Lương Gia Bảo'})

add({'id': 'd08', 'stage': 2, 'type': 'testimony', 'title': 'Lời khai của thợ mộc Nguyễn Văn Trực',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '10 giờ 00 ngày 20/8/2005',
     'fields': [{'label': 'Người khai', 'value': 'Nguyễn Văn Trực, 45 tuổi, thợ mộc phục chế nhà cổ'}],
     'lines': tl('Nguyễn Văn Trực',
         (DTV, 'Anh làm gì ở từ đường?'),
         (None, 'Phục chế bao lam, cột kèo từ tháng Sáu. Ngày 17/8 tôi tháo tấm bao lam cửa hông đem về xưởng sơn, đã che cót lại cẩn thận.'),
         (DTV, 'Trưa 19/8 anh ở đâu?'),
         (None, 'Mười hai giờ mười lăm tôi đang ngồi ăn cơm gà ở quán bà Tư phố Phan Chu Trinh với thằng Châu xích lô. Có tấm ảnh đây, đồng hồ quán chỉ rõ mười hai giờ mười lăm.'),
         (DTV, 'Cụ Hoà giữ tiền công của anh?'),
         (None, 'Cụ giữ mười lăm triệu vì nghi oan tôi tráo gỗ. Tôi giận, nhưng tôi không làm bậy.')),
     'signature': 'Người khai: Nguyễn Văn Trực'})

add({'id': 'd09', 'stage': 2, 'type': 'evidence', 'title': 'Tấm ảnh ngoại phạm do Nguyễn Văn Trực nộp',
     'code': 'TV-03', 'image': 'images/d09-anh-com-ga.webp', 'imageCaption': 'Ảnh màu 10 × 15 cm, máy ảnh phim, rửa ngày 20/8/2005.',
     'fields': [{'label': 'Người nộp', 'value': 'Nguyễn Văn Trực, 10 giờ ngày 20/8/2005'},
                {'label': 'Ngày in trên ảnh', 'value': '19 8 \'05 (máy ảnh phim chỉ in ngày, không in giờ)'}],
     'paragraphs': [
         'Trực (áo sơ mi xám) ngồi bàn sát cửa sổ song gỗ trong quán cơm gà bà Tư. **Đồng hồ quả lắc trên tường phía sau chỉ 12 giờ 15.**',
         'Nắng chiếu qua song cửa sổ, in một vệt sáng xiên trên nền gạch, **mép xa nhất cách chân tường khoảng 1,6 m**.']})

add({'id': 'd10', 'stage': 2, 'type': 'testimony', 'title': 'Lời khai của ông Trần Khắc Định (chủ tiệm đồ cổ ở Đà Nẵng)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '14 giờ 00 ngày 20/8/2005',
     'fields': [{'label': 'Người khai', 'value': 'Trần Khắc Định, 50 tuổi, chủ tiệm đồ cổ trên đường Trần Phú, Đà Nẵng'}],
     'lines': tl('Trần Khắc Định',
         (DTV, 'Ông hỏi mua bức tranh khi nào?'),
         (None, 'Ngày 15/8, tôi trả ba trăm triệu, cụ Hoà không bán. Mua bán thuận tình, tôi về.'),
         (DTV, 'Sau đó ông có liên lạc với ai trong nhà họ Lương, hay người làm ở từ đường?'),
         (None, 'Không ai cả. Cụ đã nói không thì tôi thôi.'),
         (DTV, 'Trưa 19/8 ông ở đâu?'),
         (None, 'Ở tiệm tôi ở Đà Nẵng, tiếp một đoàn khách Nhật, có hoá đơn.')),
     'signature': 'Người khai: Trần Khắc Định'})

add({'id': 'd11', 'stage': 2, 'type': 'report', 'title': 'Biên bản xác minh nơi ở trưa 19/8 của Bảo và bà Mai Hương',
     'header': CA, 'heading': 'Biên bản xác minh', 'code': '18/XM', 'date': 'Ngày 20/8/2005',
     'sections': [
         {'heading': '1. Lương Gia Bảo', 'paragraphs': [
             'Chủ quán cà phê ven sông Hoài (đường Bạch Đằng) và ông Lê Văn Tâm (người cho Bảo vay tiền) cùng xác nhận: Bảo ngồi ở quán **từ khoảng 12 giờ đến 12 giờ 45** để xin gia hạn nợ, không rời bàn.',
             'Quán cách giếng Bá Lễ khoảng 600 m, cách từ đường họ Lương khoảng 500 m.']},
         {'heading': '2. Lương Thị Mai Hương', 'paragraphs': [
             'Bà Nguyễn Thị Lựu, trưởng ban hội đồng hương, và hai người trong ban xác nhận: bà Mai Hương ở chùa Cầu lo cỗ **từ 11 giờ 45 đến 13 giờ 15**, không rời đi.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd12', 'stage': 2, 'type': 'report', 'title': 'Biên bản xác minh nơi ở trưa 19/8 của ông Trần Khắc Định',
     'header': CA, 'heading': 'Biên bản xác minh', 'code': '19/XM', 'date': 'Ngày 20/8/2005',
     'sections': [
         {'heading': 'Nội dung', 'paragraphs': [
             'Hai nhân viên tiệm và hướng dẫn viên đoàn khách Nhật xác nhận: ông Định có mặt ở tiệm tại Đà Nẵng **từ 10 giờ 30 đến 13 giờ 30** ngày 19/8. Hoá đơn bán một bình gốm lúc 12 giờ 05 có chữ ký của ông.',
             'Đà Nẵng cách Hội An khoảng 30 km.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd13', 'stage': 2, 'type': 'report', 'title': 'Biên bản trục vớt vật chứng dưới giếng Bá Lễ',
     'header': CA, 'heading': 'Biên bản trục vớt', 'code': '05/TV', 'date': '07 giờ 30 ngày 20/8/2005',
     'sections': [
         {'heading': '1. Thành giếng', 'paragraphs': ['Một sợi **cước câu màu đen, đường kính 0,8 mm**, buộc vào khe đá ong phía trong thành giếng, cách miệng giếng 40 cm, khó thấy từ trên nhìn xuống.']},
         {'heading': '2. Dưới nước', 'paragraphs': [
             'Đầu kia sợi cước buộc một **ống nhựa PVC màu xám, đường kính 90 mm, dài 1 m**, treo lơ lửng dưới mặt nước khoảng 3 m. Hai đầu bịt **nắp ren**, quấn **băng keo chống thấm**.',
             'Trong ống: bức tranh lụa "Thập mục ngưu đồ" cuộn tròn, khô ráo, nguyên vẹn.']},
         {'heading': '3. Quanh miệng giếng', 'paragraphs': ['Bậc đá và chân thành giếng phủ bùn vàng dẻo lẫn rêu xanh, có dấu dép nhựa bị nhoè.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

# ───────────── Vòng 3: bóng nắng ─────────────
add({'id': 'd14', 'stage': 3, 'type': 'report', 'title': 'Kết luận phân tích bóng nắng trên tấm ảnh ngoại phạm',
     'header': ['Phòng Kỹ thuật hình sự', 'Công an tỉnh Quảng Nam'], 'heading': 'Kết luận giám định', 'code': '88/KTHS', 'date': 'Ngày 23/8/2005',
     'sections': [
         {'heading': '1. Hiện trường chụp ảnh', 'paragraphs': [
             'Cửa sổ song gỗ của quán cơm gà bà Tư **quay về hướng tây** (đo la bàn: 268°). Bậu cửa cao 0,9 m, mép trên cao 1,9 m so với nền.']},
         {'heading': '2. Mặt trời ngày 19/8/2005 tại Hội An', 'paragraphs': [
             'Giữa trưa thật khoảng 11 giờ 50. **Lúc 12 giờ 15, mặt trời cao khoảng 83°**, gần đỉnh đầu, còn lệch về phía nam: nắng không thể rọi qua cửa sổ hướng tây vào sâu trong quán.',
             'Vệt nắng có mép xa cách chân tường 1,6 m đòi hỏi mặt trời đứng ở phía tây, cao khoảng 50°. Ngày 19/8 tại Hội An, điều đó chỉ xảy ra **khoảng từ 14 giờ 20 đến 14 giờ 40**.']},
         {'heading': '3. Kết luận', 'paragraphs': ['Tấm ảnh được chụp vào buổi chiều, khoảng 14 giờ 20 – 14 giờ 40. Kim đồng hồ trong ảnh (12 giờ 15) không phải giờ chụp.']}],
     'signature': 'Giám định viên: Thiếu tá Hồ Minh Quân'})

add({'id': 'd15', 'stage': 3, 'type': 'testimony', 'title': 'Lời khai của bà Huỳnh Thị Tư (chủ quán cơm gà)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '09 giờ 00 ngày 22/8/2005',
     'fields': [{'label': 'Người khai', 'value': 'Huỳnh Thị Tư, 58 tuổi, chủ quán cơm gà phố Phan Chu Trinh'}],
     'lines': tl('Huỳnh Thị Tư',
         (DTV, 'Trưa 19/8 cậu Trực có ăn ở quán bà không?'),
         (None, 'Trưa thì không. Trưa rằm quán đông, toàn người quen đi lễ về, tôi nhớ không có cậu. Gần hai giờ chiều quán vắng cậu mới tới, đi với thằng Châu xích lô.'),
         (DTV, 'Đồng hồ quán hôm đó chạy đúng không?'),
         (None, 'Đúng chớ, sáng nào tôi cũng lên dây. Cậu Trực ngồi ngay bàn dưới đồng hồ, còn đứng dậy mở cửa kính đồng hồ ra coi, khen đồng hồ Pháp đẹp. Lúc đó tôi đang trong bếp.'),
         (DTV, 'Bà có thấy chụp ảnh?'),
         (None, 'Có nghe "tách" một cái lúc tôi đang dọn. Ra thì thấy hai đứa đang cười.')),
     'signature': 'Người khai: Huỳnh Thị Tư'})

add({'id': 'd16', 'stage': 3, 'type': 'testimony', 'title': 'Lời khai của anh Lê Văn Châu (đạp xích lô)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '10 giờ 30 ngày 22/8/2005',
     'fields': [{'label': 'Người khai', 'value': 'Lê Văn Châu, 33 tuổi, đạp xích lô ở phố cổ'}],
     'lines': tl('Lê Văn Châu',
         (DTV, 'Ai rủ anh đi ăn hôm 19/8?'),
         (None, 'Anh Trực. Gần hai giờ chiều anh ghé bến xích lô rủ đi ăn cơm gà, nói anh bao.'),
         (DTV, 'Ai chụp tấm ảnh?'),
         (None, 'Anh Trực đưa máy cho tôi, dặn chụp sao cho thấy cái đồng hồ, nói để làm kỷ niệm cái đồng hồ đẹp. Tôi bấm một tấm.'),
         (DTV, 'Lúc đó đồng hồ chỉ mấy giờ?'),
         (None, 'Tôi không để ý. Chỉ thấy anh Trực vừa ngồi xuống sau khi đứng coi đồng hồ.')),
     'signature': 'Người khai: Lê Văn Châu'})

add({'id': 'd17', 'stage': 3, 'type': 'receipt', 'title': 'Hoá đơn tiệm kim khí Phước Thành ngày 18/8/2005',
     'shop': 'Tiệm kim khí – điện nước Phước Thành', 'address': 'Phố Lê Lợi, Hội An',
     'fields': [{'label': 'Ngày', 'value': '18/8/2005, 16 giờ'}, {'label': 'Khách', 'value': 'Anh Trực thợ mộc (ghi sổ nợ)'}],
     'items': [{'name': 'Ống nhựa PVC phi 90, cắt 1 m', 'qty': 1, 'price': '35.000'},
               {'name': 'Nắp bịt ren phi 90', 'qty': 2, 'price': '24.000'},
               {'name': 'Băng keo chống thấm', 'qty': 1, 'price': '8.000'},
               {'name': 'Cước câu đen 0,8 mm (cuộn 50 m)', 'qty': 1, 'price': '20.000'}],
     'total': '87.000 đồng',
     'footer': ['Chủ tiệm ghi chú: khách hỏi loại nắp nào "kín nước tuyệt đối".']})

# ───────────── Vòng 4: thợ mộc ─────────────
add({'id': 'd18', 'stage': 4, 'type': 'report', 'title': 'Biên bản khám xét nhà và xưởng của Nguyễn Văn Trực',
     'header': CA, 'heading': 'Biên bản khám xét', 'code': '22/KX', 'date': 'Ngày 23/8/2005',
     'sections': [
         {'heading': '1. Đôi dép', 'paragraphs': ['Một đôi dép nhựa cỡ 41, **đế bám bùn vàng lẫn rêu xanh** đã khô.']},
         {'heading': '2. Túi đồ nghề', 'paragraphs': ['Cuộn cước câu đen 0,8 mm còn khoảng 44 m; cuộn băng keo chống thấm cùng loại trên ống nhựa; một dao rọc giấy.']},
         {'heading': '3. Ống nhựa', 'paragraphs': ['Ở xưởng và ở công trình từ đường họ Lương **không có đoạn ống PVC phi 90 nào**, cũng không có máng thoát nước mới lắp.']},
         {'heading': '4. Tấm bao lam cửa hông', 'paragraphs': ['Để ở góc xưởng, **chưa cạo, chưa sơn**.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd19', 'stage': 4, 'type': 'testimony', 'title': 'Lời khai lần hai của Nguyễn Văn Trực',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '14 giờ 00 ngày 23/8/2005',
     'fields': [{'label': 'Người khai', 'value': 'Nguyễn Văn Trực, thợ mộc'}],
     'lines': tl('Nguyễn Văn Trực',
         (DTV, 'Anh mua ống nhựa phi 90, nắp ren và cước câu ngày 18/8 làm gì?'),
         (None, 'Làm máng thoát nước mái hiên từ đường, tôi lắp rồi. Cước thì để câu cá.'),
         (DTV, 'Đế dép anh bám bùn giếng Bá Lễ.'),
         (None, 'Giếng Bá Lễ cả phố ra múc nước, tôi múc nước pha trà mỗi ngày.'),
         (DTV, 'Tấm bao lam tháo về để sơn, bốn ngày rồi vẫn chưa sơn?'),
         (None, 'Mùa mưa, sơn không khô, tôi để đó.')),
     'signature': 'Người khai: Nguyễn Văn Trực'})

add({'id': 'd20', 'stage': 4, 'type': 'testimony', 'title': 'Lời khai lần hai của ông Trần Khắc Định',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '09 giờ 00 ngày 24/8/2005',
     'fields': [{'label': 'Người khai', 'value': 'Trần Khắc Định, chủ tiệm đồ cổ'}],
     'lines': tl('Trần Khắc Định',
         (DTV, 'Ông nói sau 15/8 không ai liên lạc với ông. Bưu điện có cuộc gọi từ Hội An tới tiệm ông tối 18/8.'),
         (None, 'Tôi xin khai lại. Tối 18/8 thợ Trực gọi tới tiệm, hỏi nếu có người mang tranh lụa nhà họ Lương tới, không giấy tờ, thì tôi trả bao nhiêu. Tôi nói đồ không giấy tờ tôi không mua, rồi cúp máy.'),
         (DTV, 'Sao ông giấu?'),
         (None, 'Tôi sợ dính vào. Buôn đồ cổ mà dính chuyện trộm thì mất nghề.'),
         (DTV, 'Trực còn hỏi gì nữa?'),
         (None, 'Nó hỏi ở Sài Gòn ai mua đồ không giấy tờ. Tôi không chỉ.')),
     'signature': 'Người khai: Trần Khắc Định'})

add({'id': 'd21', 'stage': 4, 'type': 'report', 'title': 'Kết luận giám định tranh, ống nhựa, cước và bùn',
     'header': ['Phòng Kỹ thuật hình sự', 'Công an tỉnh Quảng Nam'], 'heading': 'Kết luận giám định', 'code': '91/KTHS', 'date': 'Ngày 25/8/2005',
     'sections': [
         {'heading': '1. Bức tranh', 'paragraphs': ['Là bản gốc: lụa dệt tay cũ, son triện "Lương tộc", mép cắt khớp với phần lụa còn dính trên trục treo ở từ đường.']},
         {'heading': '2. Ống nhựa', 'paragraphs': ['**Vân tay của Nguyễn Văn Trực** trên mặt trong lớp băng keo chống thấm và trên một nắp ren.']},
         {'heading': '3. Sợi cước', 'paragraphs': ['Cước trong giếng cùng loại với cuộn trong túi đồ nghề của Trực; **đầu cắt của sợi cước khớp với đầu cắt của cuộn cước**.']},
         {'heading': '4. Bùn', 'paragraphs': ['Bùn trên đế dép của Trực cùng thành phần với bùn ở bậc đá giếng Bá Lễ (đất sét vàng lẫn rêu và vụn đá ong).']}],
     'signature': 'Giám định viên: Thiếu tá Hồ Minh Quân'})

CARDS = ['bao', 'truc', 'dinh', 'huong']
NAMES = ['Lương Gia Bảo', 'Nguyễn Văn Trực', 'Trần Khắc Định', 'Lương Thị Mai Hương']
Q = [
    {'id': 'q1', 'stage': 1, 'type': 'choice', 'title': 'Vào bằng lối nào?',
     'prompt': 'Cửa chính khoá nguyên, cả hai chìa theo người lên chùa. Theo hồ sơ, kẻ trộm đã vào từ đường bằng cách nào?',
     'options': ['Kẻ trộm có chìa khoá riêng, mở khoá móc cửa chính, vào lấy tranh rồi khoá lại như cũ, sau đó kéo then cửa hông để đánh lạc hướng.',
                 'Kẻ trộm đứng ở hẻm bên, gỡ góc tấm cót che ô bao lam đã tháo, luồn tay qua khe 12 cm xuống kéo then, rồi vào bằng cửa hông.',
                 'Kẻ trộm trèo qua mái ngói từ nhà bên cạnh, tụt xuống sân trong, lấy tranh rồi kéo then cửa hông từ bên trong để thoát ra hẻm.'],
     'answer': [1],
     'nudges': {'0': {'message': 'Cụ Hoà nói cả hai chìa đều theo người lên chùa. Biên bản ghi gì về ô bao lam?'},
                '2': {'message': 'Biên bản có ghi dấu vết nào trên mái hay sân trong không? Hãy xem ô bao lam.'}},
     'hints': ['Đọc biên bản khám nghiệm và lời cụ Hoà.', 'Ô bao lam trên cửa hông đang thế nào? Từ đó với tới đâu?',
               'd02: ô bao lam đã tháo, tấm cót bị gỡ một góc, khe 12 cm, luồn tay tới then cửa (55 cm), mép khe có vết trầy mới. d04 dòng 2: cụ cài then cửa hông từ bên trong.'],
     'solved': 'Kẻ trộm vào qua cửa hông, nhờ ô bao lam vừa bị tháo ra. Ai biết chỗ hở ấy?',
     'explanation': [{'title': 'Cửa chính', 'body': ['d02: khoá móc nguyên. d04 dòng 4: hai chìa đều ở chùa.']},
                     {'title': 'Ô bao lam', 'body': ['d02: tháo ra, che cót, cót gỡ một góc, khe 12 cm, luồn tay kéo được then.']},
                     {'title': 'Tháo khi nào', 'body': ['d04 dòng 6: thợ Trực tháo hôm 17/8.']}]},
    {'id': 'q2', 'stage': 1, 'type': 'evidence', 'need': 2, 'title': 'Mười hai giờ mười',
     'prompt': 'Ghim 2 tài liệu cho thấy bức tranh bị mang đi lúc nào và về hướng nào.',
     'answer': ['d04', 'd06'],
     'nudges': [{'any': ['d01'], 'near': True, 'message': 'Báo chỉ nhắc lại. Cần lời của chính người chứng kiến và người cho biết nhà vắng lúc nào.'},
                {'any': ['d05'], 'near': True, 'message': 'Bà Mai Hương nói về người rời chùa. Ai thấy chiếc ống nhựa?'}],
     'hints': ['Một lời khai của chủ nhà, một lời khai của người bán hàng.', 'Nhà vắng từ mấy giờ đến mấy giờ? Ai thấy gì lúc giữa trưa?',
               'd04 dòng 2: nhà vắng 11:30–13:20. d06 dòng 2: 12:10 người đội nón lá ôm ống nhựa dài một thước đi vào ngõ giếng Bá Lễ, mười phút sau ra tay không.'],
     'solved': 'Khoảng 12 giờ 10, bức tranh được mang trong một ống nhựa ra giếng Bá Lễ.',
     'explanation': [{'title': 'Nhà vắng', 'body': ['d04 dòng 2: từ 11:30 đến 13:20.']},
                     {'title': 'Ống nhựa', 'body': ['d06 dòng 2: 12:10, ống nhựa xám dài một thước, đi vào ngõ giếng.']},
                     {'title': 'Tay không', 'body': ['d06 dòng 6: mười phút sau đi ra tay không, không có xô múc nước.']}]},
    {'id': 'q3', 'stage': 2, 'type': 'line', 'title': 'Cuộc điện thoại giữa lễ',
     'prompt': 'Chỉ ra dòng khai bị lời người nhà và biên bản xác minh bác bỏ.',
     'answer': ['d07:002'],
     'nudges': {'d07:006': {'message': 'Câu này chưa có tài liệu nào bác ở vòng này. Tìm câu về trưa 19/8.'}},
     'hints': ['Bà Mai Hương thấy ai rời chùa?', 'Bảo nói gì về trưa 19/8?',
               'd07 dòng 2: ở chùa từ đầu tới cuối lễ. d05 dòng 4: Bảo đi ra lúc mười hai giờ kém năm. d11: Bảo ở quán cà phê sông Hoài 12:00–12:45.'],
     'solved': 'Bảo nói dối vì xấu hổ chuyện đi xin khất nợ. Nhưng chính lời xác minh ấy cho anh ngoại phạm.',
     'explanation': [{'title': 'Câu khai', 'body': ['d07 dòng 2: ở chùa suốt buổi lễ.']},
                     {'title': 'Bị bác', 'body': ['d05 dòng 4: rời chùa khoảng 11:55. d11: ngồi quán cà phê sông Hoài 12:00–12:45.']},
                     {'title': 'Nhưng', 'body': ['d11: chủ quán và người cho vay xác nhận Bảo không rời bàn.']}]},
    {'id': 'q4', 'stage': 2, 'type': 'choice', 'multiple': True, 'cards': CARDS, 'title': 'Ai có người làm chứng?',
     'prompt': 'Chọn **tất cả** những người được **người khác** xác nhận đang ở nơi khác lúc 12 giờ 10.',
     'options': NAMES, 'answer': [0, 2, 3],
     'nudges': {'1': {'message': 'Trực chỉ đưa ra một tấm ảnh. Đã có ai xác nhận anh ở quán lúc 12:10 chưa?'}},
     'hints': ['Đọc hai biên bản xác minh.', 'Ai được người khác xác nhận? Ai chỉ có một tấm ảnh?',
               'd11: Bảo ở quán cà phê 12:00–12:45, Mai Hương ở chùa 11:45–13:15. d12: Định ở Đà Nẵng 10:30–13:30. Trực chỉ có tấm ảnh (d09).'],
     'solved': 'Ba người có người làm chứng. Chỉ còn tấm ảnh của thợ Trực.',
     'explanation': [{'title': 'Bảo, Mai Hương', 'body': ['d11: chủ quán cà phê, người cho vay; ban hội đồng hương.']},
                     {'title': 'Định', 'body': ['d12: nhân viên, hướng dẫn viên, hoá đơn 12:05 ở Đà Nẵng.']},
                     {'title': 'Trực', 'body': ['d08, d09: chỉ có một tấm ảnh với chiếc đồng hồ chỉ 12:15.']}]},
    {'id': 'q5', 'stage': 3, 'type': 'evidence', 'need': 2, 'title': 'Vệt nắng trên nền gạch',
     'prompt': 'Trực nói 12 giờ 15 anh đang ngồi ăn cơm. Ghim 2 tài liệu cho thấy khoảnh khắc anh đưa ra làm bằng chứng thực ra xảy ra vào buổi chiều.',
     'answer': ['d09', 'd14'],
     'nudges': [{'any': ['d15', 'd16'], 'near': True, 'message': 'Lời khai này cho biết giờ Trực tới quán. Câu hỏi muốn chứng minh từ chính tấm ảnh.'}],
     'hints': ['Một tấm ảnh, một kết luận giám định.', 'Trong ảnh nắng in trên nền xa bao nhiêu? Cửa sổ quay hướng nào?',
               'd09: vệt nắng xa 1,6 m qua cửa sổ. d14: cửa sổ quay hướng tây; lúc 12:15 mặt trời cao 83°, nắng không rọi vào; vệt 1,6 m ứng với khoảng 14:20–14:40.'],
     'solved': 'Tấm ảnh được chụp sau hai giờ chiều. Ai đã vặn kim đồng hồ?',
     'explanation': [{'title': 'Trong ảnh', 'body': ['d09: đồng hồ 12:15, vệt nắng xiên dài tới 1,6 m.']},
                     {'title': 'Mặt trời', 'body': ['d14: cửa sổ hướng tây; 12:15 mặt trời gần đỉnh đầu, lệch nam.']},
                     {'title': 'Giờ thật', 'body': ['d14: khoảng 14:20–14:40.']}]},
    {'id': 'q6', 'stage': 3, 'type': 'line', 'title': 'Chiếc đồng hồ Pháp',
     'prompt': 'Chỉ ra dòng khai bị lời chủ quán cơm gà bác bỏ.',
     'answer': ['d08:004'],
     'nudges': {'d08:002': {'near': True, 'message': 'Chuyện tháo bao lam chưa bị bác ở đây. Tìm câu về giờ ăn cơm.'}},
     'hints': ['Bà Tư nói Trực tới lúc nào?', 'Trực nói trưa 19/8 mình ở đâu?',
               'd08 dòng 4: 12:15 đang ăn cơm gà ở quán bà Tư. d15 dòng 2: trưa không có, gần hai giờ chiều mới tới; dòng 4: Trực mở cửa kính đồng hồ.'],
     'solved': 'Trực tới quán gần hai giờ chiều, mở cửa kính đồng hồ, rồi bảo bạn chụp ảnh cho thấy cái đồng hồ.',
     'explanation': [{'title': 'Câu khai', 'body': ['d08 dòng 4: 12:15 đang ăn ở quán bà Tư.']},
                     {'title': 'Bị bác', 'body': ['d15 dòng 2: trưa không có cậu, gần hai giờ chiều mới tới.']},
                     {'title': 'Đồng hồ', 'body': ['d15 dòng 4: Trực mở cửa kính đồng hồ. d16 dòng 4: dặn chụp sao cho thấy đồng hồ.']}]},
    {'id': 'q7', 'stage': 3, 'type': 'evidence', 'need': 2, 'title': 'Nắp ren kín nước',
     'prompt': 'Ghim 2 tài liệu cho thấy ai đã mua đúng những thứ tìm thấy dưới giếng Bá Lễ.',
     'answer': ['d13', 'd17'],
     'nudges': [{'any': ['d06'], 'near': True, 'message': 'Bà Sáu thấy chiếc ống. Cần biết dưới giếng có gì và ai mua chúng.'}],
     'hints': ['Một biên bản trục vớt, một hoá đơn.', 'Dưới giếng có những gì? Ai mua đúng những thứ ấy ngày 18/8?',
               'd13: ống PVC phi 90 dài 1 m, hai nắp ren, băng keo chống thấm, cước đen 0,8 mm. d17: 18/8 anh Trực thợ mộc mua đủ bốn thứ, hỏi nắp "kín nước tuyệt đối".'],
     'solved': 'Một ngày trước rằm, thợ Trực đã mua đủ bộ đồ để giấu bức tranh dưới nước.',
     'explanation': [{'title': 'Dưới giếng', 'body': ['d13: ống phi 90 dài 1 m, hai nắp ren, băng keo, cước đen 0,8 mm.']},
                     {'title': 'Hoá đơn', 'body': ['d17: 18/8, anh Trực thợ mộc, đủ bốn món.']},
                     {'title': 'Kín nước', 'body': ['d17: khách hỏi loại nắp "kín nước tuyệt đối".']}]},
    {'id': 'q8', 'stage': 4, 'type': 'line', 'title': 'Máng thoát nước',
     'prompt': 'Chỉ ra dòng khai bị biên bản khám xét bác bỏ.',
     'answer': ['d19:002'],
     'nudges': {'d19:004': {'near': True, 'message': 'Bùn trên dép còn cần giám định. Tìm câu bị khám xét bác thẳng.'},
                'd19:006': {'near': True, 'message': 'Tấm bao lam chưa sơn rất đáng ngờ, nhưng câu ấy chỉ là lời giải thích. Tìm câu về ống nhựa.'}},
     'hints': ['Ống nhựa phi 90 có ở công trình không?', 'Trực nói đã dùng ống nhựa làm gì?',
               'd19 dòng 2: làm máng thoát nước mái hiên từ đường, đã lắp. d18: ở xưởng và công trình không có ống phi 90 nào, không có máng mới lắp.'],
     'solved': 'Ống nhựa Trực mua không ở công trình. Nó ở dưới giếng Bá Lễ.',
     'explanation': [{'title': 'Câu khai', 'body': ['d19 dòng 2: làm máng thoát nước, đã lắp.']},
                     {'title': 'Bị bác', 'body': ['d18: không có ống phi 90, không có máng mới.']},
                     {'title': 'Giám định', 'body': ['d21: vân tay Trực trên băng keo và nắp ren; đầu cắt cước khớp cuộn của Trực.']}]},
    {'id': 'q9', 'stage': 4, 'type': 'choice', 'title': 'Vì sao lại là thợ Trực?',
     'prompt': 'Theo hồ sơ, điều gì đẩy người thợ mộc tới việc lấy bức tranh?',
     'options': ['Trực bị cụ Hoà giữ mười lăm triệu tiền công, lại nghe ông Định trả ba trăm triệu; anh tháo bao lam tạo lối vào, rồi tối 18/8 gọi hỏi giá bán tranh không giấy tờ.',
                 'Trực được Bảo thuê lấy tranh để trả nợ cá độ; Bảo chia cho anh một nửa, còn việc gọi điện cho ông Định là do Bảo nhờ anh hỏi giá hộ.',
                 'Trực muốn trả thù việc bị nghi tráo gỗ, định giấu bức tranh một thời gian cho cụ Hoà khổ sở rồi trả lại, không hề có ý bán cho ai.'],
     'answer': [0],
     'nudges': {'1': {'message': 'Có tài liệu nào nối Bảo với Trực không? Trưa 19/8 Bảo ở đâu (d11)?'},
                '2': {'message': 'Ông Định kể Trực hỏi gì tối 18/8 (d20)?'}},
     'hints': ['Đọc lời cụ Hoà và lời khai lần hai của ông Định.', 'Trực nghe được gì hôm 15/8? Tối 18/8 Trực hỏi ông Định điều gì?',
               'd04: giữ mười lăm triệu tiền công; Trực nghe ông Định trả ba trăm triệu. d20: tối 18/8 Trực gọi hỏi giá tranh họ Lương không giấy tờ.'],
     'solved': 'Trực định bán bức tranh.',
     'explanation': [{'title': 'Tiền công', 'body': ['d04 dòng 10: cụ Hoà giữ mười lăm triệu.']},
                     {'title': 'Ba trăm triệu', 'body': ['d04 dòng 8: Trực nghe ông Định trả giá.']},
                     {'title': 'Hỏi giá', 'body': ['d20: tối 18/8 gọi hỏi giá tranh không giấy tờ, hỏi người mua ở Sài Gòn.']}]},
    {'id': 'q-accuse', 'stage': 4, 'type': 'choice', 'cards': CARDS, 'title': 'Chỉ mặt kẻ trộm',
     'prompt': 'Ai đã lấy bức tranh lụa khỏi từ đường họ Lương trưa rằm tháng Bảy?',
     'options': NAMES, 'answer': [1],
     'nudges': {'0': {'message': 'Bảo nói dối, nhưng 12:00–12:45 anh ngồi ở quán cà phê có người làm chứng (d11).'},
                '2': {'message': 'Ông Định ở Đà Nẵng cả trưa (d12), và đã từ chối mua đồ không giấy tờ (d20).'},
                '3': {'message': 'Bà Mai Hương ở chùa Cầu suốt buổi lễ (d11).'}},
     'hints': ['Ai biết chỗ hở trên cửa hông? Ai có tấm ảnh với chiếc đồng hồ?', 'Ai mua ống nhựa, nắp ren và cước câu?',
               'Trực: tháo bao lam (d04, d18), ảnh chụp sau 14:20 (d09, d14, d15), mua đồ (d17), vân tay, cước, bùn (d21).'],
     'solved': 'Nguyễn Văn Trực.',
     'explanation': [{'title': 'Lối vào', 'body': ['d02, d04, d18: tháo bao lam cửa hông "để sơn" nhưng không sơn.']},
                     {'title': 'Ngoại phạm giả', 'body': ['d09, d14, d15, d16: ảnh chụp sau 14:20, kim đồng hồ bị vặn.']},
                     {'title': 'Dưới giếng', 'body': ['d13, d17, d21: ống, nắp, cước mua ngày 18/8; vân tay, đầu cắt cước, bùn.']}]},
    {'id': 'q10', 'stage': 4, 'type': 'choice', 'title': 'Kết luận điều tra',
     'prompt': 'Chọn bản kết luận đúng với hồ sơ ở mọi chi tiết.',
     'options': [
         'Trực tháo bao lam cửa hông từ 17/8 để có lối vào, ngày 18/8 mua ống nhựa, nắp ren, cước câu. Trưa rằm, khi cả nhà ở chùa Cầu, anh luồn tay mở then, cắt tranh, cho vào ống, mang ra thả xuống giếng Bá Lễ lúc 12:10. Gần 14:30 anh vặn kim đồng hồ quán bà Tư về 12:15 và nhờ Châu chụp ảnh làm ngoại phạm.',
         'Bảo nợ cá độ hai trăm triệu nên lẻn khỏi chùa lúc 11:55, mở cửa hông bằng chìa của bà Mai Hương, lấy tranh giấu xuống giếng Bá Lễ rồi ra quán cà phê sông Hoài làm như đi khất nợ; thợ Trực chỉ bị oan vì tấm ảnh chụp nhầm giờ do đồng hồ quán chạy sai.',
         'Bà Mai Hương sợ mất quyền trông từ đường vào tay Bảo nên nhờ người lấy tranh trong lúc mình lo cỗ ở chùa, định thay bằng một bức chép ở tiệm tranh của mình; người đó giấu tranh dưới giếng chờ đêm, còn Trực chỉ vô tình mua ống nhựa làm máng nước.',
         'Ông Định không mua được tranh nên thuê một người ở Hội An lấy trộm, hẹn giấu dưới giếng Bá Lễ để mấy hôm sau chở về Đà Nẵng; người đó vào bằng mái ngói nhà bên, còn tấm ảnh của Trực chỉ là trò đùa của hai người bạn trong quán cơm gà.'],
     'answer': [0],
     'exam': {'examiner': 'Kiểm sát viên Đoàn Thị Hạnh',
              'intro': 'Trình bày kết luận trước kiểm sát viên: trả lời lần lượt từng câu hỏi bằng lời của mình. Không dùng được AI thì bấm “Trả lời bằng trắc nghiệm” để chọn bản kết luận đúng.'},
     'nudges': {'1': {'message': 'Bảo ngồi ở quán cà phê 12:00–12:45 có người làm chứng (d11); chìa của bà Mai Hương theo bà lên chùa (d04).'},
                '2': {'message': 'Bức tranh dưới giếng là bản gốc (d21); ống nhựa không ở công trình (d18).'},
                '3': {'message': 'Không có dấu vết trên mái (d02); ông Định từ chối đồ không giấy tờ (d20); ống nhựa có vân tay Trực (d21).'}},
     'hints': ['Đối chiếu: lối vào (d02), giờ chụp ảnh (d14), người mua đồ (d17), vân tay (d21).', 'Chỉ một phương án có bao lam, ống nhựa và chiếc đồng hồ bị vặn kim.', 'Phương án A.'],
     'solved': 'Hồ sơ khép lại với tên Nguyễn Văn Trực.',
     'explanation': [{'title': 'Chuẩn bị', 'body': ['d04, d17: tháo bao lam 17/8, mua ống, nắp, cước 18/8.']},
                     {'title': 'Trưa rằm', 'body': ['d02, d06, d13: luồn tay mở then, cắt tranh, 12:10 thả xuống giếng.']},
                     {'title': 'Ngoại phạm', 'body': ['d09, d14, d15, d16: ảnh chụp sau 14:20 với kim đồng hồ vặn về 12:15.']}]},
]

case = {
    'id': CID, 'no': 6, 'status': 'available',
    'title': 'Bóng nắng giếng Bá Lễ',
    'subtitle': 'Một bức tranh lụa, một giếng cổ và một vệt nắng không đúng giờ',
    'tagline': 'Trưa rằm tháng Bảy, bức tranh lụa thờ tổ biến mất khỏi từ đường. Kẻ bị nghi có tấm ảnh chụp đúng 12 giờ 15, nhưng vệt nắng trong ảnh thì không.',
    'difficulty': 3, 'players': '1–5', 'duration': '60–80 phút',
    'setting': 'Từ đường họ Lương (hư cấu), phố Trần Phú, phố cổ Hội An, Quảng Nam', 'era': 'Tháng 8/2005',
    'tags': ['Trộm cắp', 'Cổ vật', 'Phố cổ Hội An', 'Ngoại phạm giả'], 'cover': 'images/cover.webp',
    'synopsis': ['Trưa thứ Sáu 19/8/2005, rằm tháng Bảy, cả nhà cụ Lương Quốc Hoà ra chùa Cầu dự lễ Vu Lan. Khi về, bức tranh lụa thờ tổ hơn hai trăm năm tuổi đã bị cắt khỏi trục.',
                 'Cửa chính khoá nguyên. Một người bán chè thấy ai đó ôm ống nhựa đi về phía giếng Bá Lễ.'],
    'intro': {'title': 'Bóng nắng giếng Bá Lễ',
              'paragraphs': ['Trưa rằm tháng Bảy năm Ất Dậu, phố cổ Hội An đông người đi lễ. 11 giờ 30, cụ Lương Quốc Hoà khoá cửa từ đường, cùng con cháu ra chùa Cầu.',
                             'Hai giờ sau, trên bàn thờ chỉ còn trục treo của bức tranh lụa "Thập mục ngưu đồ", bảo vật họ Lương giữ hơn hai trăm năm.',
                             'Bạn là điều tra viên Công an thị xã Hội An. Bốn người có lý do muốn bức tranh. Hãy bắt đầu từ câu hỏi: kẻ trộm vào bằng lối nào?'],
              'objective': 'Tìm ra ai đã lấy bức tranh, bằng cách nào, và vạch trần ngoại phạm giả.'},
    'victim': {'id': 'hoa', 'name': 'Lương Quốc Hoà', 'age': 72, 'role': 'Tộc trưởng họ Lương (người bị hại)', 'image': 'images/id-hoa.webp',
               'note': 'Mất bức tranh lụa thờ tổ trưa rằm tháng Bảy (19/8/2005).'},
    'suspects': [
        {'id': 'bao', 'name': 'Lương Gia Bảo', 'age': 28, 'role': 'Cháu đích tôn cụ Hoà', 'image': 'images/id-bao.webp',
         'suspicion': 'Nợ cá độ hai trăm triệu, từng nài ông nội bán tranh; rời chùa giữa buổi lễ.'},
        {'id': 'truc', 'name': 'Nguyễn Văn Trực', 'age': 45, 'role': 'Thợ mộc phục chế từ đường', 'image': 'images/id-truc.webp',
         'suspicion': 'Bị cụ Hoà giữ mười lăm triệu tiền công; người đã tháo tấm bao lam trên cửa hông.'},
        {'id': 'dinh', 'name': 'Trần Khắc Định', 'age': 50, 'role': 'Chủ tiệm đồ cổ ở Đà Nẵng', 'image': 'images/id-dinh.webp',
         'suspicion': 'Trả ba trăm triệu mua bức tranh bốn ngày trước, bị cụ Hoà đuổi về.'},
        {'id': 'huong', 'name': 'Lương Thị Mai Hương', 'age': 40, 'role': 'Con dâu trưởng, giữ chìa khoá từ đường', 'image': 'images/id-huong.webp',
         'suspicion': 'Có tiệm bán tranh lụa; sắp phải giao việc trông từ đường cho Bảo.'}],
    'aiInterrogation': True,
    'audio': {'intro': 'audio/intro.mp3', 'finale': 'audio/finale.mp3'},
    'documents': D,
    'questions': Q,
    'beats': [
        {'stage': 2, 'kicker': 'Ngày 20/8/2005 · Giếng Bá Lễ', 'title': 'Sợi cước đen', 'voice': 'audio/beat-2.mp3',
         'paragraphs': ['Bảy giờ sáng, một thợ lặn được thả xuống giếng Bá Lễ. Cùng buổi sáng, bốn người được mời lên đồn.',
                        'Một trong số họ mang theo một tấm ảnh vừa rửa.']},
        {'stage': 3, 'kicker': 'Ngày 22–23/8/2005 · Phố Phan Chu Trinh', 'title': 'Chiếc đồng hồ Pháp', 'voice': 'audio/beat-3.mp3',
         'paragraphs': ['Trong ảnh, chiếc đồng hồ quả lắc chỉ 12 giờ 15. Trên nền gạch, một vệt nắng xiên qua song cửa.',
                        'Đại uý Tùng mang la bàn tới quán cơm gà, rồi ghé tiệm kim khí phố Lê Lợi.']},
        {'stage': 4, 'kicker': 'Ngày 23–25/8/2005 · Xưởng mộc', 'title': 'Tấm bao lam chưa sơn', 'voice': 'audio/beat-4.mp3',
         'paragraphs': ['Một xưởng mộc nhỏ cuối phố, một đôi dép nhựa, một cuộn cước câu.',
                        'Chỉ mặt kẻ trộm. Và giải thích vì sao.']}],
    'finale': {'title': 'Bóng nắng giếng Bá Lễ',
               'paragraphs': ['Nguyễn Văn Trực nhận tội khi hai đầu sợi cước được đặt khít vào nhau dưới kính lúp.',
                              'Hôm 15/8, anh đứng dưới hiên từ đường, tay cầm bào, nghe ông khách Đà Nẵng nói con số ba trăm triệu. Mười lăm triệu tiền công của anh vẫn nằm trong tủ cụ Hoà.',
                              'Hai ngày sau, anh tháo tấm bao lam trên cửa hông, che tạm tấm cót. Trưa rằm, khi chuông chùa Cầu đổ, anh chỉ cần luồn một cánh tay.',
                              'Anh tính kỹ tất cả, trừ một điều: chiếc đồng hồ thì vặn được, còn mặt trời thì không. Anh nói: "Tôi làm nhà cổ hai mươi năm, chưa bao giờ để ý nắng vào cửa nào."',
                              'Bức tranh được treo lại trên bàn thờ họ Lương vào ngày rằm tháng Tám. Tấm bao lam cửa hông do một người thợ khác lắp.']},
    'epilogue': [
        {'title': 'Nguyễn Văn Trực', 'text': 'Bị truy tố về tội trộm cắp tài sản. Cụ Hoà vẫn gửi mười lăm triệu tiền công cho vợ con anh.'},
        {'title': 'Lương Gia Bảo', 'text': 'Ông nội trả giúp một nửa món nợ, với điều kiện anh về Hội An học nghề giữ từ đường cùng cô Mai Hương.'},
        {'title': 'Trần Khắc Định', 'text': 'Bị nhắc nhở vì khai không đúng sự thật. Ông xin được chụp ảnh bức tranh để đưa vào sách về tranh thờ xứ Quảng.'},
        {'title': 'Lương Thị Mai Hương', 'text': 'Vẫn giữ chìa khoá từ đường. Cụ Hoà nói thêm mười năm nữa hẵng tính.'}],
}

# biên bản kèm ảnh tang vật: chuyển sang kiểu "evidence" (ảnh + các đoạn)
PHOTOS = {
    'd02': ('images/d02-cua-hong.webp', 'Cửa hông từ đường nhìn từ hẻm: ô bao lam phía trên đã tháo, tấm cót bị gỡ một góc.'),
    'd13': ('images/d13-ong-nhua.webp', 'Ống nhựa PVC phi 90 và sợi cước đen vớt lên từ giếng Bá Lễ sáng 20/8.'),
    'd18': ('images/d18-tang-vat.webp', 'Đôi dép bám bùn, cuộn cước câu và tấm bao lam chưa sơn thu ở xưởng của Trực.'),
}
for doc in D:
    if doc['id'] in PHOTOS and os.path.exists(f'public/cases/{CID}/' + PHOTOS[doc['id']][0]):
        paras = []
        for sec in doc.pop('sections', []):
            for k, p in enumerate(sec['paragraphs']):
                paras.append((f"**{sec['heading']}.** " if k == 0 else '') + p)
        for k in ('header', 'heading', 'date', 'signers', 'signature', 'fields'):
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
