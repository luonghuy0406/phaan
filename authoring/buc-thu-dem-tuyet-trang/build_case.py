"""Dựng public/cases/buc-thu-dem-tuyet-trang/case.json (bản 2: hư cấu hoá, Đà Lạt 1997, khó, có đồng phạm).
Chạy ở thư mục gốc: python3 authoring/buc-thu-dem-tuyet-trang/build_case.py

Lời giải: Tôn Thất Quân (con trai, ra tay) + Lê Ngọc Bích (vợ Quân, viết thư đòi tiền, dàn dựng). Xem bible.md.
"""
import json
import os

CID = 'buc-thu-dem-tuyet-trang'
CA = ['Công an tỉnh Lâm Đồng', 'Phòng Cảnh sát hình sự']
DTV = 'Điều tra viên'
DTV_NAME = 'Thiếu tá Lê Quang Vinh'
KHHS = ['Phân viện Khoa học hình sự tại TP Hồ Chí Minh', 'Bộ Công an']


def tl(name, *pairs):
    return [{'n': i + 1, 'speaker': s or name, 'text': t} for i, (s, t) in enumerate(pairs)]


D = []
add = D.append

# ───────────── Vòng 1: buổi sáng Giáng sinh ─────────────
add({'id': 'd00', 'stage': 1, 'type': 'people', 'title': 'Nạn nhân và những người có mặt đêm 24/12',
     'paragraphs': ['Danh sách lập trưa 25/12/1997 tại biệt thự Hoa Đào, đường Trần Hưng Đạo, Đà Lạt.']})

add({'id': 'd01', 'stage': 1, 'type': 'newspaper', 'title': 'Báo Tin Cao Nguyên: Bức thư đòi tiền trong biệt thự Hoa Đào',
     'masthead': 'Tin Cao Nguyên', 'issue': 'Số 812', 'date': 'Thứ Sáu, 26/12/1997',
     'headline': 'Chủ đồn điền chè chết trong hầm rượu nhà mình, sau một bức thư đòi tiền chuộc',
     'deck': 'Đà Lạt có sương muối đêm Giáng sinh. Quanh biệt thự, mặt cỏ trắng xoá không một dấu chân lạ.',
     'image': 'images/d01-bao-chi.webp', 'imageCaption': 'Biệt thự Hoa Đào sáng 25/12, sân cỏ còn phủ sương muối.',
     'paragraphs': [
         'Sáng 25/12, bà Nguyễn Thị Diệu Hạnh phát hiện ba tờ giấy viết tay trên cầu thang biệt thự Hoa Đào, tự xưng là thư của "nhóm người" đang giữ chồng bà, ông Tôn Thất Hiếu (61 tuổi), chủ đồn điền chè Trà Lâm Viên ở Cầu Đất. Thư đòi 347.500.000 đồng và dặn không được báo công an.',
         'Bà Hạnh báo công an lúc 6 giờ 12. Gần 10 giờ, khi khám xét ngôi nhà, công an tìm thấy thi thể ông Hiếu trong hầm rượu dưới cầu thang, tay bị trói, miệng dán băng keo.',
         'Đêm Giáng sinh, Đà Lạt xuống 4 độ, sương muối phủ trắng các bãi cỏ. Công an tỉnh Lâm Đồng đã lập chuyên án.']})

add({'id': 'd02', 'stage': 1, 'type': 'report', 'title': 'Biên bản khám nghiệm hiện trường biệt thự Hoa Đào',
     'header': CA, 'heading': 'Biên bản khám nghiệm hiện trường', 'code': '118/KNHT', 'date': '07 giờ 00 đến 11 giờ 30 ngày 25/12/1997',
     'fields': [{'label': 'Địa điểm', 'value': 'Biệt thự Hoa Đào, đường Trần Hưng Đạo, thành phố Đà Lạt'},
                {'label': 'Người chết', 'value': 'Tôn Thất Hiếu, 61 tuổi, chủ nhà'}],
     'sections': [
         {'heading': '1. Cửa', 'paragraphs': [
             'Cửa chính và cửa sau của nhà chính đều **cài then bên trong**, không có dấu cạy. Các cửa sổ tầng trệt có chấn song sắt, cài chốt trong.',
             'Ô cửa thông gió của phòng kho tầng trệt (khung 30 × 40 cm) bị vỡ kính. Phần lớn mảnh kính **nằm trên đất bên ngoài** cửa. Chậu cẩm tú cầu ngay dưới ô cửa còn nguyên, đất trong luống ẩm mềm, **không có dấu chân**.']},
         {'heading': '2. Sân', 'paragraphs': [
             'Sân cỏ quanh nhà chính phủ một lớp sương muối. Trên sân chỉ có **một hàng dấu chân** đi từ nhà ngang ra cổng và trở về, trùng đôi ủng của ông Võ Văn Sáu (quản gia). Nhà ngang cách nhà chính khoảng 30 m.']},
         {'heading': '3. Phòng làm việc của ông Hiếu', 'paragraphs': [
             'Đèn bàn còn bật. Trên bàn có một khoảng trống hình vuông khoảng 8 × 8 cm giữa các chồng sổ; bà Hạnh cho biết đó là chỗ đặt **tượng ngựa đồng** của ông Hiếu, nay không thấy.',
             'Két sắt khoá, bên trong còn nguyên 347.500.000 đồng tiền mặt.']},
         {'heading': '4. Hầm rượu', 'paragraphs': [
             'Lối xuống hầm rượu ở gầm cầu thang, chỉ đi được từ bên trong nhà. Tử thi nằm sau giá rượu, phủ một tấm chăn len của gia đình. Hai cổ tay bị trói bằng dây dù xanh, miệng dán băng keo bản to.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd03', 'stage': 1, 'type': 'letter', 'title': 'Bức thư đòi tiền tìm thấy trên cầu thang (chép lại)',
     'date': 'Ba trang viết tay bằng bút dạ xanh, chữ in hoa nghiêng ngả. Tìm thấy lúc 6 giờ sáng 25/12/1997.',
     'greeting': 'Bà Hạnh,',
     'paragraphs': [
         'Hãy nghe cho kỹ. Chúng tôi là một nhóm người không ưa những kẻ giàu lên nhờ đất của người khác. Ông Hiếu đang ở trong tay chúng tôi và hiện vẫn còn sống.',
         'Bà lấy đúng 347.500.000 đồng, đúng số tiền ông nhà bà vừa nhận, toàn tiền trong két, bỏ vào bao tải dứa. Mười giờ sáng nay chúng tôi sẽ gọi điện chỉ chỗ đặt tiền.',
         'Không được báo công an. Không được nói với ai, kể cả người trong nhà. Chúng tôi biết nhà bà có mấy cửa và ai ngủ ở đâu.',
         'Nếu bà làm đúng, ông ấy sẽ về nhà trước Tết dương lịch. Nếu không, bà sẽ không bao giờ gặp lại ông ấy.'],
     'signature': 'Những người bạn của đồi chè'})

add({'id': 'd04', 'stage': 1, 'type': 'report', 'title': 'Kết quả giám định pháp y tử thi ông Tôn Thất Hiếu',
     'header': ['Trung tâm Pháp y', 'Sở Y tế Lâm Đồng'], 'heading': 'Kết quả giám định pháp y', 'code': '141/PY', 'date': 'Ngày 26 tháng 12 năm 1997',
     'sections': [
         {'heading': '1. Nguyên nhân chết', 'paragraphs': [
             'Vỡ xương vùng thái dương – đỉnh bên trái, dập não. Vết thương hình góc vuông, cạnh thẳng, do **vật tày nặng có cạnh vuông** tác động mạnh một lần.']},
         {'heading': '2. Dây trói và băng keo', 'paragraphs': [
             'Vết dây trói ở hai cổ tay và vết băng keo quanh miệng **không có phản ứng sống**: nạn nhân đã chết khi bị trói và dán miệng.']},
         {'heading': '3. Thời gian chết', 'paragraphs': [
             'Căn cứ thức ăn trong dạ dày (bữa tiệc Giáng sinh khoảng 21 giờ) và hoen tử thi, thời gian chết ước tính từ 23 giờ ngày 24/12 đến 1 giờ ngày 25/12.']},
         {'heading': '4. Nhóm máu', 'paragraphs': ['Nạn nhân nhóm máu A.']}],
     'signature': 'Giám định viên: BS. Phạm Đình Lộc'})

add({'id': 'd05', 'stage': 1, 'type': 'scan', 'title': 'Sơ đồ biệt thự Hoa Đào',
     'image': 'images/d05-so-do.webp', 'caption': 'Sơ đồ lập khi khám nghiệm: nhà chính hai tầng, hầm rượu, phòng kho, nhà ngang, hồ cá và cổng.'})

add({'id': 'd06', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của bà Nguyễn Thị Diệu Hạnh (vợ nạn nhân)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '08 giờ 00 ngày 25/12/1997',
     'fields': [{'label': 'Người khai', 'value': 'Nguyễn Thị Diệu Hạnh, 55 tuổi, vợ kế của ông Hiếu (kết hôn năm 1990)'}],
     'lines': tl('Nguyễn Thị Diệu Hạnh',
         (DTV, 'Bà phát hiện bức thư lúc nào?'),
         (None, 'Sáu giờ sáng tôi xuống nhà, thấy ba tờ giấy đặt trên bậc cầu thang cuối. Tôi chạy lên thì ông nhà tôi không có trong phòng. 6 giờ 12 tôi gọi công an.'),
         (DTV, 'Tối qua bà đi ngủ lúc nào?'),
         (None, 'Mười giờ rưỡi. Tôi uống một viên thuốc ngủ như mọi tối. Ông nhà tôi còn ngồi phòng làm việc. Tôi không nghe gì hết.'),
         (DTV, 'Thư đòi đúng 347.500.000 đồng. Bà có biết số tiền ấy không?'),
         (None, 'Tôi không biết. Chuyện tiền nong làm ăn ông nhà tôi không bao giờ nói với tôi.'),
         (DTV, 'Giấy viết thư lấy từ đâu?'),
         (None, 'Nhìn thì giống giấy cuốn sổ chép món ăn của tôi, để trên bàn bếp. Có ai đó cố ý dùng đồ của tôi.')),
     'signature': 'Người khai: Nguyễn Thị Diệu Hạnh'})

add({'id': 'd07', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của Tôn Thất Quân (con trai nạn nhân)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '09 giờ 00 ngày 25/12/1997',
     'fields': [{'label': 'Người khai', 'value': 'Tôn Thất Quân, 34 tuổi, con trai riêng của ông Hiếu, phụ trách bán hàng của Trà Lâm Viên'}],
     'lines': tl('Tôn Thất Quân',
         (DTV, 'Tối 24/12 anh làm gì?'),
         (None, 'Ăn Noel với gia đình và anh Minh. 22 giờ 30 tôi với vợ tôi lên phòng, ngủ một mạch tới lúc nghe dì Hạnh la lên.'),
         (DTV, 'Lần cuối anh gặp bố lúc nào?'),
         (None, 'Lúc 22 giờ 30, bố còn ngồi phòng làm việc. Sau đó tôi không xuống nhà dưới nữa.'),
         (DTV, 'Bố anh có giận ai không?'),
         (None, 'Tối đó bố to tiếng với anh Minh chuyện mua bán đồi chè. Còn chuyện di chúc thì chắc dì Hạnh rõ hơn tôi.')),
     'signature': 'Người khai: Tôn Thất Quân'})

add({'id': 'd08', 'stage': 1, 'type': 'testimony', 'title': 'Lời khai của ông Võ Văn Sáu (quản gia)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '10 giờ 30 ngày 25/12/1997',
     'fields': [{'label': 'Người khai', 'value': 'Võ Văn Sáu, 63 tuổi, quản gia nhà ông Hiếu từ năm 1968, ở nhà ngang'}],
     'lines': tl('Võ Văn Sáu',
         (DTV, 'Tối 24/12 ông làm gì?'),
         (None, 'Khoảng 22 giờ tôi bưng trà vô phòng làm việc, nghe anh Minh nói với ông chủ: "Ông mà không giải quyết thì ông sẽ hối hận." 22 giờ 40 tôi tiễn anh Minh ra cổng.'),
         (DTV, 'Sau đó?'),
         (None, '22 giờ 50 tôi đi một vòng khoá cửa sổ, nghe trong phòng làm việc ông chủ quát: "Mày giả chữ ký tao!" Gió to, tôi không biết ông quát ai.'),
         (DTV, 'Ông rời nhà chính lúc nào?'),
         (None, '23 giờ tôi khoá cửa chính, ra bằng cửa sau. Ông chủ ra tận nơi cài then cửa sau, còn mặc áo len nâu. Hiên sau lúc đó trống trơn. Tôi về nhà ngang ngủ.'),
         (DTV, 'Sáng nay thì sao?'),
         (None, '5 giờ 30 tôi xách túi đồ giặt để ở hiên sau, mang ra tiệm giặt ủi đầu dốc như mọi sáng thứ Năm. 6 giờ 05 về tới cổng thì nghe bà chủ la.')),
     'signature': 'Người khai: Võ Văn Sáu'})

# ───────────── Vòng 2: con số trong két ─────────────
add({'id': 'd09', 'stage': 2, 'type': 'report', 'title': 'Biên nhận tiền đặt cọc mua đồi chè ngày 23/12',
     'header': ['Trà Lâm Viên', 'Đồn điền chè Cầu Đất'], 'heading': 'Biên nhận tiền đặt cọc', 'date': 'Đà Lạt, ngày 23 tháng 12 năm 1997',
     'fields': [{'label': 'Bên nhận', 'value': 'Ông Tôn Thất Hiếu'},
                {'label': 'Bên đặt cọc', 'value': 'Ông Trần Đức Minh, giám đốc Công ty TNHH Chè Langbiang'},
                {'label': 'Số tiền', 'value': '347.500.000 đồng (tiền mặt), đặt cọc mua đồi chè 12 ha tại Cầu Đất'}],
     'sections': [
         {'heading': 'Điều kiện', 'paragraphs': ['Bên bán cam kết giải chấp sổ đỏ đồi chè trước ngày 15/1/1998. Nếu không, bên bán hoàn trả gấp đôi tiền cọc.']},
         {'heading': 'Chữ ký', 'paragraphs': ['Bên nhận: Tôn Thất Hiếu. Bên đặt cọc: Trần Đức Minh. **Người làm chứng: Nguyễn Thị Diệu Hạnh.**']}],
     'signature': 'Biên nhận lập thành 2 bản (thu trong két sắt phòng làm việc ngày 25/12)'})

add({'id': 'd10', 'stage': 2, 'type': 'testimony', 'title': 'Lời khai của ông Trần Đức Minh (giám đốc Công ty Chè Langbiang)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '14 giờ 00 ngày 25/12/1997',
     'fields': [{'label': 'Người khai', 'value': 'Trần Đức Minh, 47 tuổi, giám đốc Công ty TNHH Chè Langbiang'}],
     'lines': tl('Trần Đức Minh',
         (DTV, 'Tối 24/12 anh tới nhà ông Hiếu làm gì?'),
         (None, 'Ông Hiếu mời ăn Noel. Hôm trước tôi vừa đặt cọc 347 triệu rưỡi mua đồi chè 12 ha ở Cầu Đất.'),
         (DTV, 'Hai người có to tiếng không?'),
         (None, 'Không. Anh em bàn chuyện giấy tờ vui vẻ, tôi về lúc 22 giờ 40.'),
         (DTV, 'Giấy tờ có vấn đề gì?'),
         (None, 'Sổ đỏ đồi chè đang bị thế chấp ở ngân hàng mà ông Hiếu nói ông không hề ký. Ông hứa tự giải quyết trước Tết.'),
         (DTV, 'Sau 22 giờ 40 anh ở đâu?'),
         (None, 'Tôi về đón vợ đi lễ nửa đêm ở nhà thờ chánh toà, gần 2 giờ sáng mới về.')),
     'signature': 'Người khai: Trần Đức Minh'})

add({'id': 'd11', 'stage': 2, 'type': 'report', 'title': 'Biên bản xác minh nơi ở của ông Trần Đức Minh đêm 24/12',
     'header': CA, 'heading': 'Biên bản xác minh', 'code': '61/XM', 'date': 'Ngày 26/12/1997',
     'sections': [
         {'heading': 'Nội dung', 'paragraphs': [
             'Tài xế của ông Minh cho biết đưa ông về nhà lúc 22 giờ 55, đón vợ chồng ông tới nhà thờ lúc 23 giờ 15.',
             'Hai người trong ban hành giáo ngồi cùng hàng ghế và một nhân viên giữ xe xác nhận ông Minh có mặt trong nhà thờ từ khoảng 23 giờ 20 đến 1 giờ 45, không rời đi.',
             'Từ nhà thờ chánh toà tới biệt thự Hoa Đào đi ô tô khoảng 10 phút.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd12', 'stage': 2, 'type': 'testimony', 'title': 'Lời khai của Lê Ngọc Bích (vợ của Quân)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '15 giờ 30 ngày 25/12/1997',
     'fields': [{'label': 'Người khai', 'value': 'Lê Ngọc Bích, 31 tuổi, giáo viên tiểu học, vợ của Tôn Thất Quân'}],
     'lines': tl('Lê Ngọc Bích',
         (DTV, 'Chị lên phòng lúc mấy giờ?'),
         (None, 'Mười giờ rưỡi, cùng anh Quân. Tôi chấm bài cho học trò tới 11 giờ rồi ngủ.'),
         (DTV, 'Trong đêm chị có thức dậy lần nào không?'),
         (None, 'Không. Tôi ngủ say, sáng nghe dì Hạnh la mới dậy.'),
         (DTV, 'Chị có xuống bếp trong đêm không?'),
         (None, 'Không, tôi không xuống nhà dưới lần nào.'),
         (DTV, 'Túi đồ giặt ở hiên sau là ai để?'),
         (None, 'Đồ giặt cả nhà thì bác Sáu lo. Tôi không để ý.')),
     'signature': 'Người khai: Lê Ngọc Bích'})

add({'id': 'd13', 'stage': 2, 'type': 'report', 'title': 'Kết luận giám định sơ bộ bức thư đòi tiền',
     'header': KHHS, 'heading': 'Kết luận giám định sơ bộ', 'code': '502/GĐ', 'date': 'Ngày 27 tháng 12 năm 1997',
     'sections': [
         {'heading': '1. Giấy', 'paragraphs': [
             'Ba tờ giấy được xé từ **cuốn sổ chép món ăn bìa hoa trên bàn bếp**: mép xé khớp với ba cuống giấy còn trong sổ. Ngay trước ba cuống ấy, sổ còn thiếu thêm **hai tờ** bị xé.']},
         {'heading': '2. Bút', 'paragraphs': ['Mực của thư khớp với chiếc bút dạ xanh trong ống cắm bút trên bàn bếp.']},
         {'heading': '3. Cách viết', 'paragraphs': [
             'Ba trang viết chậm, đều tay, ít tẩy xoá; ước tính mất **20 đến 30 phút**, ngồi viết trên mặt phẳng.',
             'Chữ in hoa bị cố ý biến dạng. Chưa đủ căn cứ kết luận người viết; cần thêm mẫu chữ đối chiếu.']}],
     'signature': 'Giám định viên: Thượng tá Đỗ Thị Kim Oanh'})

# ───────────── Vòng 3: tượng ngựa đồng ─────────────
add({'id': 'd14', 'stage': 3, 'type': 'report', 'title': 'Kết luận giám định ô kính phòng kho',
     'header': KHHS, 'heading': 'Kết luận giám định', 'code': '511/GĐ', 'date': 'Ngày 28 tháng 12 năm 1997',
     'sections': [
         {'heading': '1. Hướng lực', 'paragraphs': ['Vết nứt hình nón trên các mảnh kính mở rộng ra phía ngoài, mảnh rơi chủ yếu ra ngoài: **kính bị đập từ bên trong** phòng kho.']},
         {'heading': '2. Dụng cụ', 'paragraphs': ['Chiếc búa đầu tròn treo trên tường phòng kho còn mắc vụn kính trong khe cán, cùng loại kính với ô cửa.']},
         {'heading': '3. Lối vào', 'paragraphs': ['Khung ô cửa 30 × 40 cm, chấn song giữa còn nguyên: người lớn không chui lọt.']}],
     'signature': 'Giám định viên: Thượng tá Đỗ Thị Kim Oanh'})

add({'id': 'd15', 'stage': 3, 'type': 'report', 'title': 'Biên bản thu giữ tượng ngựa đồng dưới hồ cá',
     'header': CA, 'heading': 'Biên bản thu giữ', 'code': '62/TG', 'date': 'Ngày 27/12/1997',
     'sections': [
         {'heading': '1. Thu giữ', 'paragraphs': ['Tháo cạn hồ cá trước hiên sau, thu được **tượng ngựa đồng** cao 22 cm, nặng 3,2 kg, đế vuông 8 × 8 cm. Bà Hạnh xác nhận là tượng trên bàn làm việc của ông Hiếu.']},
         {'heading': '2. Dấu vết', 'paragraphs': ['Một góc đế còn dính máu khô và tóc người. Nước đã xoá hết vân tay.',
                                                  'Kết quả nhanh: máu **nhóm A**. Góc đế vuông phù hợp hình dạng vết thương vùng thái dương – đỉnh của nạn nhân.']},
         {'heading': '3. Ghi nhận', 'paragraphs': ['Hồ cá chỉ ra được từ hiên sau của nhà chính. Mặt hồ có lưới che lá thông, lưới bị vén một góc.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd16', 'stage': 3, 'type': 'report', 'title': 'Giấy tờ thu trong ngăn kéo bàn làm việc của ông Hiếu',
     'header': CA, 'heading': 'Biên bản trích sao tài liệu', 'code': '63/TS', 'date': 'Ngày 27/12/1997',
     'sections': [
         {'heading': '1. Thư của ngân hàng ngày 22/12/1997', 'paragraphs': [
             'Gửi ông Tôn Thất Hiếu: hợp đồng thế chấp ngày 5/9/1997 dùng sổ đỏ đồi chè 12 ha Cầu Đất để bảo đảm khoản vay **400 triệu đồng của ông Tôn Thất Quân**. Chữ ký bên thế chấp đứng tên ông Hiếu **không khớp mẫu chữ ký lưu**. Đề nghị ông tới ngân hàng xác minh.']},
         {'heading': '2. Thư của văn phòng luật sư ngày 24/12/1997', 'paragraphs': [
             'Xác nhận lịch hẹn 9 giờ ngày 26/12 để soạn lại di chúc theo yêu cầu của ông Hiếu: **không để phần tài sản nào cho anh Tôn Thất Quân**.']},
         {'heading': '3. Ghi chú tay của ông Hiếu', 'paragraphs': ['Trên lề thư ngân hàng: "Q. Sau Noel báo công an."']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd17', 'stage': 3, 'type': 'testimony', 'title': 'Lời khai lần hai của Tôn Thất Quân',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '09 giờ 00 ngày 29/12/1997',
     'fields': [{'label': 'Người khai', 'value': 'Tôn Thất Quân'}],
     'lines': tl('Tôn Thất Quân',
         (DTV, 'Khoản vay 400 triệu thế chấp đồi chè đứng tên anh. Ai ký thay bố anh?'),
         (None, 'Bố tôi ký, rồi giờ bố quên. Ông già rồi, hay quên.'),
         (DTV, 'Anh có biết bố định đổi di chúc ngày 26/12?'),
         (None, 'Không. Bố chưa bao giờ nói với tôi chuyện di chúc.'),
         (DTV, 'Anh nợ ai không?'),
         (None, 'Làm ăn thì ai chả có lúc thiếu. Tôi tự lo được.')),
     'signature': 'Người khai: Tôn Thất Quân'})

add({'id': 'd18', 'stage': 3, 'type': 'report', 'title': 'Biên bản thu giữ áo len tại tiệm giặt ủi Hồng Phúc',
     'header': CA, 'heading': 'Biên bản thu giữ', 'code': '64/TG', 'date': 'Ngày 28/12/1997',
     'sections': [
         {'heading': '1. Nguồn tin', 'paragraphs': ['Chiều 27/12, chủ tiệm giặt ủi Hồng Phúc (đầu dốc Trần Hưng Đạo) đọc báo, tự mang tới công an một chiếc áo len vì thấy vết lạ khi phân loại đồ.']},
         {'heading': '2. Mô tả', 'paragraphs': ['Áo len cổ tim màu xám, cỡ L, lai áo thêu chữ "Q". Ở **cổ tay áo phải và vạt trước** có nhiều vết nâu nhỏ dạng bắn tóe.']},
         {'heading': '3. Nguồn gốc', 'paragraphs': ['Áo nằm trong túi đồ giặt của nhà ông Hiếu, ông Võ Văn Sáu mang tới lúc 5 giờ 35 sáng 25/12. Bà Hạnh và ông Sáu đều xác nhận là áo của Quân, Quân mặc trong bữa tiệc tối 24/12.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd19', 'stage': 3, 'type': 'testimony', 'title': 'Lời khai lần hai của ông Võ Văn Sáu',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '14 giờ 00 ngày 29/12/1997',
     'fields': [{'label': 'Người khai', 'value': 'Võ Văn Sáu, quản gia'}],
     'lines': tl('Võ Văn Sáu',
         (DTV, 'Lúc 22 giờ 50, ông chủ quát ai trong phòng làm việc?'),
         (None, '(im lặng lâu) Là cậu Quân. Tôi bồng cậu từ hồi cậu mới đẻ, giọng cậu tôi nghe là biết. Tôi sợ hại cậu nên không dám nói.'),
         (DTV, 'Túi đồ giặt sáng 25/12 ai để ở hiên sau?'),
         (None, 'Lúc 23 giờ ông chủ cài then, hiên sau trống trơn. Sáng 5 giờ 30 thì túi đã nằm đó, buộc sẵn, trên có mảnh giấy chữ cô Bích: "Bác đưa sớm giùm con."'),
         (DTV, 'Mọi tuần ai gom đồ giặt?'),
         (None, 'Cô Bích gom từ chiều thứ Tư, để trong phòng giặt, sáng thứ Năm tôi vô lấy. Chưa bao giờ cô để ngoài hiên.')),
     'signature': 'Người khai: Võ Văn Sáu'})

# ───────────── Vòng 4: người viết thư ─────────────
add({'id': 'd20', 'stage': 4, 'type': 'report', 'title': 'Biên bản thu giữ giấy cháy dở trong lò sưởi phòng khách',
     'header': CA, 'heading': 'Biên bản thu giữ', 'code': '65/TG', 'date': 'Ngày 29/12/1997',
     'sections': [
         {'heading': '1. Thu giữ', 'paragraphs': ['Trong lớp tro lò sưởi phòng khách (gia đình cho biết lò cháy tới khuya 24/12, chưa dọn) có hai mẩu giấy kẻ dòng cháy dở, cùng loại giấy sổ chép món ăn.']},
         {'heading': '2. Chữ còn đọc được', 'paragraphs': ['Mẩu 1: "Bà Hạ…", "…ông ấy đang ở…". Mẩu 2: "…ba trăm bốn mươi bảy…", "…không được báo…".',
                                                             'Nét chữ thường, **không cố ý biến dạng** như ở bức thư.']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd21', 'stage': 4, 'type': 'report', 'title': 'Kết luận giám định chữ viết bức thư và bản nháp',
     'header': KHHS, 'heading': 'Kết luận giám định', 'code': '533/GĐ', 'date': 'Ngày 3 tháng 1 năm 1998',
     'sections': [
         {'heading': '1. Mẫu so sánh', 'paragraphs': ['Chữ viết của bà Nguyễn Thị Diệu Hạnh, Tôn Thất Quân, Lê Ngọc Bích, Võ Văn Sáu (sổ sách, thư từ, giáo án).']},
         {'heading': '2. Bản nháp trong lò sưởi', 'paragraphs': ['Chữ viết trên hai mẩu giấy cháy **là chữ của Lê Ngọc Bích**.']},
         {'heading': '3. Bức thư', 'paragraphs': [
             'Chữ in hoa bị cố ý biến dạng, nhưng chữ thường và dấu thanh giữ thói quen của người viết: chữ "q" và "g" móc kiểu chữ mẫu tiểu học, dấu ngã viết sóng ngắn. Các đặc điểm này **trùng với chữ Lê Ngọc Bích**.',
             'Loại trừ bà Hạnh (chữ nghiêng kiểu trường Pháp, dấu ngã dài), Quân và ông Sáu.']}],
     'signature': 'Giám định viên: Thượng tá Đỗ Thị Kim Oanh'})

add({'id': 'd22', 'stage': 4, 'type': 'testimony', 'title': 'Lời khai lần hai của Lê Ngọc Bích',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '09 giờ 00 ngày 4/1/1998',
     'fields': [{'label': 'Người khai', 'value': 'Lê Ngọc Bích'}],
     'lines': tl('Lê Ngọc Bích',
         (DTV, 'Giám định nói bức thư và bản nháp là chữ của chị.'),
         (None, 'Giáo viên tiểu học ai chẳng viết chữ mẫu. Có hàng trăm người viết giống tôi.'),
         (DTV, 'Mảnh giấy dặn bác Sáu trên túi đồ giặt?'),
         (None, 'Tôi viết từ chiều, để quên trong phòng giặt. Ai mang túi ra hiên thì tôi không biết.'),
         (DTV, 'Chiếc áo len trong túi?'),
         (None, 'Áo anh Quân bị đổ rượu vang trong bữa tiệc, tôi bỏ vô túi giặt từ chiều.')),
     'signature': 'Người khai: Lê Ngọc Bích'})

add({'id': 'd23', 'stage': 4, 'type': 'testimony', 'title': 'Lời khai của bà Lữ Thị Thu (hàng xóm)',
     'header': CA, 'heading': 'Biên bản ghi lời khai', 'date': '15 giờ 00 ngày 4/1/1998',
     'fields': [{'label': 'Người khai', 'value': 'Lữ Thị Thu, 68 tuổi, ở biệt thự liền kề, cửa sổ phòng ngủ nhìn sang bếp nhà ông Hiếu'}],
     'lines': tl('Lữ Thị Thu',
         (DTV, 'Đêm 24/12 bà thấy gì?'),
         (None, 'Tôi mất ngủ, ngồi bên cửa sổ. Khoảng 0 giờ 20 đèn bếp nhà ông Hiếu bật sáng. Một người đàn bà tóc dài buộc thấp ngồi ở bàn bếp, cúi viết, thỉnh thoảng ngẩng lên. Gần 1 giờ đèn mới tắt.'),
         (DTV, 'Bà có nhận ra ai không?'),
         (None, 'Không thấy rõ mặt. Nhưng bà Hạnh tóc ngắn uốn, không phải bà ấy.'),
         (DTV, 'Còn nghe gì nữa?'),
         (None, 'Khoảng 0 giờ 40 có tiếng kính vỡ "chát" một cái phía sau nhà. Tôi tưởng mèo làm rơi chậu.')),
     'signature': 'Người khai: Lữ Thị Thu'})

# ───────────── Vòng 5: dây dù xanh ─────────────
add({'id': 'd24', 'stage': 5, 'type': 'report', 'title': 'Biên bản khám xét phòng ngủ của vợ chồng Quân',
     'header': CA, 'heading': 'Biên bản khám xét', 'code': '07/KX', 'date': 'Ngày 5/1/1998',
     'sections': [
         {'heading': '1. Va li dưới gầm giường', 'paragraphs': ['Một cuộn **dây dù xanh**, đầu cuộn có vết cắt mới; một cuộn **băng keo bản to** còn dở.']},
         {'heading': '2. Bàn làm việc', 'paragraphs': ['Sổ giáo án và tập chấm bài của Lê Ngọc Bích. Tập bài chấm dở dừng ở bài thứ 4, ngày 24/12.']},
         {'heading': '3. Túi áo khoác của Quân', 'paragraphs': ['Giấy báo nợ của một sòng bài ở Phan Thiết: "Anh Quân còn nợ 380 triệu, hạn chót 31/12/1997."']}],
     'signers': [{'role': DTV, 'name': DTV_NAME}]})

add({'id': 'd25', 'stage': 5, 'type': 'report', 'title': 'Kết luận giám định tổng hợp',
     'header': KHHS, 'heading': 'Kết luận giám định', 'code': '541/GĐ', 'date': 'Ngày 9 tháng 1 năm 1998',
     'sections': [
         {'heading': '1. Áo len', 'paragraphs': ['Vết nâu trên cổ tay áo phải và vạt trước là **máu người nhóm A**, cùng nhóm máu ông Hiếu. Quân nhóm máu O. Dạng vết bắn tóe phù hợp người cầm vật nặng đánh mạnh bằng tay phải.']},
         {'heading': '2. Dây và băng keo', 'paragraphs': ['Đầu dây trói cổ tay ông Hiếu khớp vết cắt ở đầu cuộn dây dù trong va li. Mép băng keo dán miệng nạn nhân khớp mép cuộn băng keo.']},
         {'heading': '3. Bút dạ', 'paragraphs': ['Trên thân chiếc bút dạ xanh ở bếp có **vân tay của Lê Ngọc Bích**. Không có vân tay bà Hạnh.']}],
     'signature': 'Giám định viên: Thượng tá Đỗ Thị Kim Oanh'})

CARDS = ['quan', 'bich', 'hanh', 'minh', 'sau']
NAMES = ['Tôn Thất Quân', 'Lê Ngọc Bích', 'Nguyễn Thị Diệu Hạnh', 'Trần Đức Minh', 'Võ Văn Sáu']
Q = [
    {'id': 'q1', 'stage': 1, 'type': 'choice', 'title': 'Một vụ bắt cóc?',
     'prompt': 'Bức thư nói ông Hiếu đang bị giữ và vẫn còn sống. Theo hồ sơ đang mở, nhận định nào đứng vững?',
     'options': ['Bọn bắt cóc đã đưa ông Hiếu xuống hầm rượu để giấu tạm, trói tay dán miệng cho ông khỏi kêu, nhưng ông lên cơn đau tim mà chết trong đêm lạnh.',
                 'Ông Hiếu đã chết trước khi bị trói; dây trói, băng keo và bức thư được dựng lên sau đó để biến cái chết trong nhà thành một vụ bắt cóc đòi tiền.',
                 'Bọn bắt cóc vào nhà bằng ô cửa kho, đánh ông Hiếu ngất để trói lại, nhưng vì hoảng sợ đánh quá tay nên bỏ ông lại trong hầm rồi trốn đi.'],
     'answer': [1],
     'nudges': {'0': {'message': 'Pháp y tìm thấy vết thương gì? Vết dây trói có phản ứng sống không?'},
                '2': {'message': 'Vết dây trói và băng keo có phản ứng sống không? Ông bị trói lúc còn sống hay đã chết?'}},
     'hints': ['Đọc kết quả pháp y.', 'Nguyên nhân chết là gì? Ông bị trói lúc còn sống hay đã chết?',
               'd04: dập não do vật tày cạnh vuông; vết trói và băng keo không có phản ứng sống. d02: thi thể ở hầm rượu trong nhà, két còn nguyên tiền.'],
     'solved': 'Không có vụ bắt cóc nào. Ông Hiếu bị đánh chết, rồi người ta dựng hiện trường quanh cái xác.',
     'explanation': [{'title': 'Nguyên nhân', 'body': ['d04: dập não do một cú đánh bằng vật tày nặng cạnh vuông.']},
                     {'title': 'Dây trói', 'body': ['d04: vết trói và băng keo không có phản ứng sống: trói sau khi chết.']},
                     {'title': 'Thư', 'body': ['d03: "hiện vẫn còn sống". d02: thi thể ở ngay trong nhà, két còn nguyên tiền.']}]},
    {'id': 'q2', 'stage': 1, 'type': 'choice', 'multiple': True, 'cards': CARDS, 'title': 'Ai ở trong nhà chính?',
     'prompt': 'Chọn **tất cả** những người (trong danh sách) đã ở bên trong nhà chính suốt đêm, sau khi cửa sau được cài then lúc 23 giờ.',
     'options': NAMES, 'answer': [0, 1, 2],
     'nudges': {'3': {'message': 'Ông Minh ra về lúc 22:40 (d08).'},
                '4': {'message': 'Ông Sáu ra bằng cửa sau lúc 23:00, ông Hiếu cài then sau lưng ông (d08); sáng ra mọi then đều cài trong (d02).'}},
     'hints': ['Đọc biên bản khám nghiệm và lời ông Sáu.', 'Cửa nào cài then? Sân có dấu chân ai? Ai ngủ ở nhà ngang?',
               'd02: cửa cài then trong, ô kính kho người lớn không lọt, sân chỉ có dấu chân ông Sáu. d08: ông Sáu ra lúc 23:00, ông Minh về 22:40. d06, d07: bà Hạnh, Quân và Bích ngủ trên lầu.'],
     'solved': 'Sau 23 giờ, trong nhà chính chỉ còn ông Hiếu, bà Hạnh, Quân và Bích.',
     'explanation': [{'title': 'Cửa', 'body': ['d02: cửa chính, cửa sau cài then trong; cửa sổ có chấn song.']},
                     {'title': 'Sân', 'body': ['d02: sương muối, chỉ một hàng dấu chân của ông Sáu từ nhà ngang ra cổng và về.']},
                     {'title': 'Ra khỏi nhà', 'body': ['d08: ông Minh về 22:40; ông Sáu ra 23:00, ông Hiếu cài then sau lưng.']}]},
    {'id': 'q3', 'stage': 2, 'type': 'line', 'title': 'Người làm chứng',
     'prompt': 'Chỉ ra dòng khai bị tờ biên nhận đặt cọc bác bỏ.',
     'answer': ['d06:006'],
     'nudges': {'d06:008': {'message': 'Chuyện cuốn sổ chép món ăn là đúng (d13). Tìm câu về số tiền.'}},
     'hints': ['Ai ký trên biên nhận?', 'Bà Hạnh nói gì về số tiền 347,5 triệu?',
               'd06 dòng 6: không biết số tiền. d09: bà Hạnh ký với tư cách người làm chứng.'],
     'solved': 'Bà Hạnh biết số tiền: chính bà làm chứng việc giao cọc.',
     'explanation': [{'title': 'Câu khai', 'body': ['d06 dòng 6: không biết, ông Hiếu không bao giờ nói chuyện tiền.']},
                     {'title': 'Bị bác', 'body': ['d09: "Người làm chứng: Nguyễn Thị Diệu Hạnh".']},
                     {'title': 'Nhưng', 'body': ['Biết số tiền chưa phải là viết thư. Còn ai biết nữa?']}]},
    {'id': 'q4', 'stage': 2, 'type': 'line', 'title': 'Bàn chuyện vui vẻ',
     'prompt': 'Chỉ ra dòng khai của ông Minh bị lời một người làm trong nhà bác bỏ.',
     'answer': ['d10:004'],
     'nudges': {'d10:008': {'message': 'Chuyện đi lễ đã được xác minh (d11). Tìm câu về cuộc nói chuyện tối 24/12.'}},
     'hints': ['Ông Sáu nghe gì khi bưng trà vào lúc 22 giờ?', 'Ông Minh tả cuộc nói chuyện thế nào?',
               'd10 dòng 4: bàn chuyện vui vẻ. d08 dòng 2: ông Minh nói "Ông mà không giải quyết thì ông sẽ hối hận".'],
     'solved': 'Ông Minh có đe doạ. Nhưng từ 23 giờ 20 ông ngồi trong nhà thờ, và trước đó cửa sau đã cài then.',
     'explanation': [{'title': 'Câu khai', 'body': ['d10 dòng 4: anh em bàn chuyện vui vẻ.']},
                     {'title': 'Bị bác', 'body': ['d08 dòng 2: "Ông mà không giải quyết thì ông sẽ hối hận."']},
                     {'title': 'Ngoại phạm', 'body': ['d11: ở nhà thờ 23:20–1:45, có người không quen biết xác nhận. d02: sáng ra mọi then cài trong.']}]},
    {'id': 'q5', 'stage': 2, 'type': 'evidence', 'need': 2, 'title': 'Bức thư viết ở đâu?',
     'prompt': 'Ghim 2 tài liệu cho thấy bức thư được viết ngay trong căn nhà, bằng đồ của nhà, bởi người đã thong thả ngồi viết.',
     'answer': ['d06', 'd13'],
     'nudges': [{'any': ['d03'], 'near': True, 'message': 'Bức thư chỉ cho biết nội dung. Cần biết giấy, bút lấy từ đâu và viết mất bao lâu.'}],
     'hints': ['Một lời khai, một kết luận giám định.', 'Giấy lấy từ cuốn sổ nào, để ở đâu? Bút từ đâu? Viết mất bao lâu?',
               'd06 dòng 8: giấy giống sổ chép món ăn trên bàn bếp. d13: ba tờ khớp cuống sổ ấy, bút dạ xanh ở bếp, viết 20–30 phút, sổ còn thiếu thêm hai tờ.'],
     'solved': 'Kẻ "bắt cóc" ngồi ở bàn bếp nửa tiếng, viết bằng giấy bút của nhà, và còn viết hỏng một bản trước.',
     'explanation': [{'title': 'Giấy', 'body': ['d13: ba tờ xé từ sổ chép món ăn trên bàn bếp; d06 dòng 8: sổ của bà Hạnh.']},
                     {'title': 'Bút', 'body': ['d13: bút dạ xanh trong ống bút trên bàn bếp.']},
                     {'title': 'Thời gian', 'body': ['d13: 20–30 phút, ít tẩy xoá; còn thiếu hai tờ nữa ngay trước đó.']}]},
    {'id': 'q6', 'stage': 3, 'type': 'evidence', 'need': 2, 'title': 'Ô kính và tượng đồng',
     'prompt': 'Ghim 2 tài liệu cho thấy "kẻ đột nhập" chỉ là dàn dựng, và hung khí được giấu từ phía bên trong nhà.',
     'answer': ['d14', 'd15'],
     'nudges': [{'any': ['d02'], 'near': True, 'message': 'Biên bản khám nghiệm tả mảnh kính. Cần kết luận giám định và nơi tìm thấy hung khí.'},
                {'any': ['d04'], 'near': True, 'message': 'Pháp y tả vết thương. Cần biết hung khí là gì, tìm thấy ở đâu.'}],
     'hints': ['Một kết luận về ô kính, một biên bản thu giữ.', 'Kính bị đập từ phía nào? Tượng đồng nằm ở đâu, ra đó bằng lối nào?',
               'd14: kính đập từ bên trong bằng búa của phòng kho, người lớn không lọt. d15: tượng ngựa đồng dưới hồ cá, máu nhóm A, đế vuông khớp vết thương; hồ chỉ ra được từ hiên sau.'],
     'solved': 'Ô kính bị đập từ trong. Tượng ngựa đồng trên bàn ông Hiếu là hung khí, bị thả xuống hồ cá từ hiên sau.',
     'explanation': [{'title': 'Ô kính', 'body': ['d14: vết nứt mở ra ngoài, búa của phòng kho, khung không lọt người.']},
                     {'title': 'Hung khí', 'body': ['d15: tượng ngựa đồng 3,2 kg, đế vuông, máu nhóm A. d04: vết thương cạnh vuông.']},
                     {'title': 'Lối ra', 'body': ['d15: hồ cá chỉ ra được từ hiên sau; d02: cửa sau cài then trong.']}]},
    {'id': 'q7', 'stage': 3, 'type': 'line', 'title': 'Giọng nói lúc 22 giờ 50',
     'prompt': 'Chỉ ra dòng khai bị lời khai lần hai của ông quản gia bác bỏ.',
     'answer': ['d07:004'],
     'nudges': {'d07:002': {'near': True, 'message': 'Câu này cũng có phần sai, nhưng hãy chỉ câu nói về lần cuối gặp bố.'},
                'd17:002': {'near': True, 'message': 'Câu này bị thư ngân hàng làm lung lay. Ông Sáu nói về giọng trong phòng làm việc.'}},
     'hints': ['Lúc 22:50 ông Sáu nghe ai trong phòng làm việc?', 'Quân nói gặp bố lần cuối lúc nào?',
               'd07 dòng 4: 22:30 là lần cuối, không xuống nhà dưới nữa. d19 dòng 2: giọng lúc 22:50 là cậu Quân. d08 dòng 4: ông Hiếu quát "Mày giả chữ ký tao!".'],
     'solved': 'Lúc 22:50 Quân ở trong phòng làm việc, bị bố quát vì chữ ký giả.',
     'explanation': [{'title': 'Câu khai', 'body': ['d07 dòng 4: sau 22:30 không xuống nhà dưới nữa.']},
                     {'title': 'Bị bác', 'body': ['d19 dòng 2: giọng lúc 22:50 là cậu Quân.']},
                     {'title': 'Lời quát', 'body': ['d08 dòng 4: "Mày giả chữ ký tao!" d16: chữ ký thế chấp không khớp, khoản vay của Quân.']}]},
    {'id': 'q8', 'stage': 3, 'type': 'evidence', 'need': 2, 'title': 'Túi đồ giặt sáng thứ Năm',
     'prompt': 'Ghim 2 tài liệu cho thấy có người đã tìm cách tẩu tán một vật chứng dính máu, và người đó là ai.',
     'answer': ['d18', 'd19'],
     'nudges': [{'any': ['d08'], 'near': True, 'message': 'Ông Sáu chỉ mang túi đi. Cần biết trong túi có gì, và ai đặt túi ra hiên.'},
                {'any': ['d12'], 'near': True, 'message': 'Bích nói không để ý. Ai bác lời ấy?'}],
     'hints': ['Một biên bản của tiệm giặt ủi, một lời khai của ông quản gia.', 'Trong túi có áo của ai, dính gì? Túi xuất hiện ở hiên sau lúc nào, kèm lời dặn của ai?',
               'd18: áo len xám thêu "Q" của Quân, vết bắn tóe ở cổ tay phải và vạt trước. d19: 23:00 hiên trống; 5:30 túi buộc sẵn với mảnh giấy chữ cô Bích "Bác đưa sớm giùm con"; mọi tuần cô không để ngoài hiên.'],
     'solved': 'Trong đêm, Bích đặt túi đồ giặt có áo len dính máu của Quân ra hiên sau và nhờ ông Sáu mang đi sớm.',
     'explanation': [{'title': 'Chiếc áo', 'body': ['d18: áo len của Quân, mặc trong bữa tiệc, vết bắn tóe ở cổ tay phải và vạt trước.']},
                     {'title': 'Chiếc túi', 'body': ['d19: 23:00 hiên trống, 5:30 túi buộc sẵn, mảnh giấy chữ cô Bích.']},
                     {'title': 'Khác thường', 'body': ['d19: mọi tuần cô Bích để túi trong phòng giặt, chưa bao giờ để ngoài hiên.']}]},
    {'id': 'q9', 'stage': 4, 'type': 'line', 'title': 'Đèn bếp lúc nửa đêm',
     'prompt': 'Chỉ ra dòng khai bị lời bà hàng xóm và kết luận giám định chữ viết cùng bác bỏ.',
     'answer': ['d12:006'],
     'nudges': {'d12:004': {'near': True, 'message': 'Gần đúng. Nhưng hãy chỉ câu Bích nói về việc xuống bếp.'},
                'd22:002': {'near': True, 'message': 'Câu này chỉ chối chung chung. Tìm câu nói về nơi Bích ở trong đêm.'}},
     'hints': ['Bà Thu thấy ai ở bàn bếp, lúc mấy giờ?', 'Bích nói gì về việc xuống nhà dưới?',
               'd12 dòng 6: không xuống nhà dưới lần nào. d23: 0:20–gần 1:00 người đàn bà tóc dài ngồi viết ở bàn bếp. d21: thư và bản nháp là chữ Bích.'],
     'solved': 'Bích ngồi ở bàn bếp từ 0 giờ 20, viết bức thư đòi tiền.',
     'explanation': [{'title': 'Câu khai', 'body': ['d12 dòng 6: không xuống nhà dưới lần nào.']},
                     {'title': 'Bị bác', 'body': ['d23: người đàn bà tóc dài ngồi viết ở bàn bếp 0:20–1:00. d21: chữ của Bích.']},
                     {'title': 'Tiếng kính', 'body': ['d23: 0:40 tiếng kính vỡ phía sau nhà. d14: kính đập từ bên trong.']}]},
    {'id': 'q10', 'stage': 4, 'type': 'evidence', 'need': 2, 'title': 'Hai tờ giấy thiếu',
     'prompt': 'Ghim 2 tài liệu chứng minh ai đã viết bức thư đòi tiền.',
     'answer': ['d20', 'd21'],
     'nudges': [{'any': ['d13'], 'near': True, 'message': 'Giám định sơ bộ chưa kết luận người viết. Hai tờ giấy thiếu đã đi đâu?'},
                {'any': ['d23'], 'near': True, 'message': 'Bà Thu không thấy rõ mặt. Cần chứng cứ về nét chữ.'}],
     'hints': ['Một biên bản thu giữ, một kết luận giám định chữ viết.', 'Hai tờ thiếu của cuốn sổ nằm ở đâu? Chữ trên đó của ai?',
               'd20: hai mẩu giấy cháy trong lò sưởi, nội dung giống thư, chữ không biến dạng. d21: bản nháp là chữ Bích; chữ thường và dấu ngã trong thư cũng trùng chữ Bích; loại trừ bà Hạnh.'],
     'solved': 'Bích viết một bản nháp bằng chữ thật, đốt đi, rồi chép lại bằng chữ in hoa biến dạng.',
     'explanation': [{'title': 'Bản nháp', 'body': ['d20: "Bà Hạ…", "…ba trăm bốn mươi bảy…", chữ thường không biến dạng.']},
                     {'title': 'Giám định', 'body': ['d21: bản nháp là chữ Bích; thư giữ kiểu "q", "g" chữ mẫu và dấu ngã sóng ngắn của Bích.']},
                     {'title': 'Đổ cho ai', 'body': ['d06, d13: giấy và bút lấy từ đồ của bà Hạnh. d21: loại trừ bà Hạnh.']}]},
    {'id': 'q11', 'stage': 4, 'type': 'choice', 'title': 'Vì sao lại là đêm Giáng sinh?',
     'prompt': 'Theo hồ sơ đang mở, điều gì khiến cuộc cãi vã trong phòng làm việc lúc 22:50 thành án mạng đúng đêm ấy?',
     'options': ['Quân giả chữ ký của bố để thế chấp đồi chè vay 400 triệu; việc bán đồi chè làm lộ chuyện, ông Hiếu định báo công an sau Noel và sáng 26/12 sẽ đổi di chúc, không để gì cho Quân.',
                 'Ông Hiếu vừa biết bà Hạnh lén rút tiền trong két chuyển cho người nhà, định ly hôn và sáng 26/12 sẽ đổi di chúc, nên mẹ kế cùng con dâu tìm cách ra tay trước.',
                 'Ông Minh muốn ép giá đồi chè nhưng bị từ chối, nên đã nhờ người trong nhà ra tay để ông Hiếu không thể hoàn trả gấp đôi tiền cọc, rồi dựng chuyện bắt cóc.'],
     'answer': [0],
     'nudges': {'1': {'message': 'Két còn nguyên 347,5 triệu (d02). Thư luật sư nói di chúc mới bỏ phần của ai (d16)?'},
                '2': {'message': 'Ông Minh ở nhà thờ từ 23:20 (d11). Thư ngân hàng nói khoản vay là của ai (d16)?'}},
     'hints': ['Đọc giấy tờ trong ngăn kéo bàn làm việc.', 'Khoản vay thế chấp đồi chè là của ai? Di chúc mới bỏ phần của ai?',
               'd16: chữ ký thế chấp không khớp, khoản vay 400 triệu của Quân; hẹn luật sư 26/12 bỏ phần của Quân; ghi chú "Q. Sau Noel báo công an". d10 dòng 6: sổ đỏ bị thế chấp mà ông Hiếu không hề ký.'],
     'solved': 'Ông Hiếu đã phát hiện chữ ký giả của Quân. Chỉ còn hai ngày trước khi ông báo công an và đổi di chúc.',
     'explanation': [{'title': 'Chữ ký giả', 'body': ['d16: thế chấp đồi chè cho khoản vay 400 triệu của Quân, chữ ký không khớp. d10 dòng 6: ông Hiếu không hề ký.']},
                     {'title': 'Hạn chót', 'body': ['d16: "Q. Sau Noel báo công an"; luật sư hẹn 9 giờ 26/12, bỏ phần của Quân.']},
                     {'title': 'Lời quát', 'body': ['d08 dòng 4, d19: 22:50 ông Hiếu quát Quân "Mày giả chữ ký tao!".']}]},
    {'id': 'q-accuse', 'stage': 5, 'type': 'choice', 'multiple': True, 'cards': CARDS, 'title': 'Chỉ mặt hung thủ và đồng phạm',
     'prompt': 'Cái chết của ông Hiếu và vụ "bắt cóc" là việc của hơn một người. Chọn **đúng hai** người đã gây ra và dàn dựng.',
     'options': NAMES, 'answer': [0, 1],
     'nudges': {'2': {'message': 'Giấy và bút là đồ của bà Hạnh, nhưng chữ và vân tay trên bút không phải của bà (d21, d25).'},
                '3': {'message': 'Ông Minh ở nhà thờ từ 23:20 (d11); cửa sau cài then từ 23:00 (d08, d02).'},
                '4': {'message': 'Ông Sáu ở nhà ngang sau 23:00 và chỉ mang túi đồ giặt đi theo lời dặn (d19).'}},
     'hints': ['Một người cầm tượng đồng. Một người viết thư và lo phần dàn dựng.', 'Máu trên áo len của ai? Vân tay trên bút dạ của ai?',
               'Quân: áo len máu nhóm A (d18, d25), giọng lúc 22:50 (d19), chữ ký giả (d16). Bích: viết thư (d21), ngồi ở bếp (d23), đặt túi đồ giặt (d19), vân tay trên bút (d25); dây dù, băng keo trong va li phòng hai người (d24, d25).'],
     'solved': 'Tôn Thất Quân và Lê Ngọc Bích.',
     'explanation': [{'title': 'Quân', 'body': ['Bị bố quát vì chữ ký giả lúc 22:50 (d08, d19); máu nhóm A bắn lên áo len (d18, d25); tượng đồng dưới hồ cá (d15).']},
                     {'title': 'Bích', 'body': ['Viết thư và bản nháp (d20, d21, d23); vân tay trên bút dạ (d25); đặt túi có áo len ra hiên (d19).']},
                     {'title': 'Cùng nhau', 'body': ['Dây dù và băng keo trói, dán miệng ông Hiếu khớp cuộn trong va li phòng hai người (d24, d25).']}]},
    {'id': 'q12', 'stage': 5, 'type': 'choice', 'title': 'Kết luận điều tra',
     'prompt': 'Chọn bản kết luận đúng với hồ sơ ở mọi chi tiết: ai, bằng cách nào, và vì sao.',
     'options': [
         'Quân nợ sòng bài, giả chữ ký bố thế chấp đồi chè. Lúc 22:50 bị bố phát hiện, Quân đánh ông bằng tượng ngựa đồng. Hai vợ chồng đưa xác xuống hầm, trói tay, dán miệng; Bích ngồi bàn bếp viết thư bằng sổ và bút của bà Hạnh, đốt bản nháp; Quân đập ô kính kho từ bên trong, thả tượng xuống hồ cá; Bích đặt áo len dính máu vào túi đồ giặt cho ông Sáu mang đi.',
         'Bà Hạnh sợ chồng đổi di chúc nên sau khi uống thuốc ngủ giả vờ, xuống phòng làm việc đánh ông bằng tượng ngựa đồng rồi kéo xác xuống hầm. Bà viết thư bằng chính sổ chép món ăn của mình cho giống bị vu oan, nhờ ông Sáu đập ô kính kho và mang chiếc áo len của Quân đi giặt để đổ tội cho con chồng.',
         'Ông Minh ép giá không được nên tối 24/12 quay lại biệt thự, được ông Sáu mở cửa sau cho vào, đánh ông Hiếu rồi cùng ông Sáu dựng chuyện bắt cóc để đòi lại tiền cọc; Bích chỉ tình cờ xuống bếp chấm bài lúc nửa đêm, còn áo len của Quân dính rượu vang đổ trong bữa tiệc.',
         'Một nhóm người lạ biết nhà ông Hiếu vừa nhận tiền cọc đã đột nhập qua ô kính kho, đánh ông Hiếu, giấu xác trong hầm rồi bỏ thư đòi tiền; vì sương muối dày nên dấu chân bị phủ kín. Quân và Bích chỉ nói dối vì sợ lộ món nợ sòng bài và chữ ký giả trên hợp đồng thế chấp.'],
     'answer': [0],
     'exam': {'examiner': 'Kiểm sát viên Hồ Thị Thanh Vân',
              'intro': 'Trình bày kết luận trước kiểm sát viên: trả lời lần lượt từng câu hỏi bằng lời của mình. Không dùng được AI thì bấm “Trả lời bằng trắc nghiệm” để chọn bản kết luận đúng.'},
     'nudges': {'1': {'message': 'Chữ trong thư và vân tay trên bút không phải của bà Hạnh (d21, d25). Mảnh giấy trên túi đồ giặt là chữ Bích (d19).'},
                '2': {'message': 'Ông Minh ở nhà thờ 23:20–1:45 (d11). Máu nhóm A trên áo len Quân (d25), không phải rượu vang.'},
                '3': {'message': 'Kính đập từ bên trong, khung không lọt người (d14). Ông Hiếu chết trước khi bị trói (d04).'}},
     'hints': ['Đối chiếu: ai cãi nhau với ông Hiếu lúc 22:50 (d19), ai viết thư (d21), ai giấu áo (d19, d25).', 'Chỉ một phương án có chữ ký giả, bản nháp đốt trong lò sưởi và túi đồ giặt.', 'Phương án A.'],
     'solved': 'Hồ sơ khép lại với tên Tôn Thất Quân và Lê Ngọc Bích.',
     'explanation': [{'title': 'Án mạng', 'body': ['d08, d16, d19: 22:50 bị phát hiện chữ ký giả. d15, d25: tượng ngựa đồng, máu nhóm A trên áo len Quân.']},
                     {'title': 'Dàn dựng', 'body': ['d04, d24, d25: trói sau khi chết bằng dây dù trong va li. d20, d21, d23: Bích viết thư ở bàn bếp. d14: kính đập từ trong.']},
                     {'title': 'Vì sao', 'body': ['d16, d24: nợ sòng bài 380 triệu, khoản vay 400 triệu bằng chữ ký giả, di chúc sắp đổi.']}]},
]

case = {
    'id': CID, 'no': 14, 'status': 'available',
    'title': 'Bức thư đêm sương muối',
    'subtitle': 'Ba trang giấy trên cầu thang, một hầm rượu dưới chân, và mặt cỏ trắng không dấu chân',
    'tagline': 'Đêm Giáng sinh ở Đà Lạt, một bức thư đòi tiền chuộc nằm trên cầu thang biệt thự. Ngoài sân, sương muối trắng xoá không một dấu chân lạ.',
    'difficulty': 4, 'players': '2–6', 'duration': '100–130 phút',
    'setting': 'Biệt thự Hoa Đào (hư cấu), đường Trần Hưng Đạo, Đà Lạt', 'era': 'Tháng 12/1997',
    'tags': ['Án mạng', 'Hiện trường dàn dựng', 'Đà Lạt 1997', 'Có đồng phạm'], 'cover': 'images/cover.webp',
    'contentWarning': 'Hồ sơ có mô tả một vụ án mạng trong gia đình. Biệt thự, nhân vật và sự việc đều hư cấu.',
    'synopsis': ['Sáng Giáng sinh 25/12/1997, bà chủ biệt thự Hoa Đào ở Đà Lạt thấy ba trang thư viết tay trên cầu thang: chồng bà đã bị bắt cóc, bọn chúng đòi 347.500.000 đồng.',
                 'Vài giờ sau, ông Tôn Thất Hiếu được tìm thấy trong hầm rượu của chính ngôi nhà. Mọi cửa cài then từ bên trong, và sương muối ngoài sân không có dấu chân lạ.'],
    'intro': {'title': 'Bức thư đêm sương muối',
              'paragraphs': ['Đêm Giáng sinh năm 1997, Đà Lạt xuống bốn độ. Sương muối phủ trắng sân cỏ biệt thự Hoa Đào.',
                             'Sáu giờ sáng, bà Diệu Hạnh thấy ba tờ giấy trên bậc cầu thang. Thư nói chồng bà đang bị giữ, đòi đúng ba trăm bốn mươi bảy triệu rưỡi, và dặn không được báo công an. Gần mười giờ, ông Tôn Thất Hiếu được tìm thấy dưới hầm rượu của chính ngôi nhà.',
                             'Bạn là điều tra viên Phòng Cảnh sát hình sự Công an tỉnh Lâm Đồng. Bọn "bắt cóc" đã ngồi viết thư rất lâu, rồi biến mất mà không để lại một dấu chân. Hãy bắt đầu từ câu hỏi: ông Hiếu có thật bị bắt cóc không?'],
              'objective': 'Tìm ra ai đã giết ông Hiếu, ai đã dựng vụ bắt cóc, bằng cách nào và vì sao.'},
    'victim': {'id': 'hieu', 'name': 'Tôn Thất Hiếu', 'age': 61, 'role': 'Chủ đồn điền chè Trà Lâm Viên, Cầu Đất', 'image': 'images/id-hieu.webp',
               'note': 'Tìm thấy trong hầm rượu biệt thự Hoa Đào sáng 25/12/1997, sau một bức thư đòi tiền chuộc.'},
    'suspects': [
        {'id': 'quan', 'name': 'Tôn Thất Quân', 'age': 34, 'role': 'Con trai riêng của ông Hiếu, phụ trách bán hàng', 'image': 'images/id-quan.webp',
         'suspicion': 'Ngủ trong nhà chính đêm ấy; là người thừa kế lớn nhất theo di chúc hiện hành.'},
        {'id': 'bich', 'name': 'Lê Ngọc Bích', 'age': 31, 'role': 'Vợ của Quân, giáo viên tiểu học', 'image': 'images/id-bich.webp',
         'suspicion': 'Ngủ trong nhà chính đêm ấy; lo việc giặt giũ và bếp núc cùng bà Hạnh.'},
        {'id': 'hanh', 'name': 'Nguyễn Thị Diệu Hạnh', 'age': 55, 'role': 'Vợ kế của ông Hiếu', 'image': 'images/id-hanh.webp',
         'suspicion': 'Người phát hiện bức thư; thư viết trên giấy xé từ chính cuốn sổ của bà.'},
        {'id': 'minh', 'name': 'Trần Đức Minh', 'age': 47, 'role': 'Giám đốc Công ty Chè Langbiang', 'image': 'images/id-minh.webp',
         'suspicion': 'Vừa đặt cọc mua đồi chè; to tiếng với ông Hiếu trong bữa tiệc Giáng sinh.'},
        {'id': 'sau', 'name': 'Võ Văn Sáu', 'age': 63, 'role': 'Quản gia, ở nhà ngang', 'image': 'images/id-sau.webp',
         'suspicion': 'Giữ chìa khoá các cửa; là người duy nhất để lại dấu chân trên sân sáng 25/12.'}],
    'aiInterrogation': True,
    'audio': {'intro': 'audio/intro.mp3', 'finale': 'audio/finale.mp3'},
    'documents': D,
    'questions': Q,
    'beats': [
        {'stage': 2, 'kicker': 'Ngày 25–27/12/1997 · Két sắt phòng làm việc', 'title': 'Đúng số tiền trong két', 'voice': 'audio/beat-2.mp3',
         'paragraphs': ['Không có kẻ bắt cóc nào đi qua sân cỏ đêm ấy. Nhưng bức thư biết đúng con số trong két sắt.',
                        'Thiếu tá Vinh mở két, gọi người đã giao tiền đặt cọc tới, và gửi ba trang thư cùng cuốn sổ chép món ăn đi giám định.']},
        {'stage': 3, 'kicker': 'Ngày 27–29/12/1997 · Hồ cá trước hiên sau', 'title': 'Tượng ngựa đồng', 'voice': 'audio/beat-3.mp3',
         'paragraphs': ['Hồ cá được tháo cạn. Ngăn kéo bàn làm việc được mở. Ở đầu dốc, chủ một tiệm giặt ủi mang tới một chiếc áo len.',
                        'Lúc 22 giờ 50, ông Hiếu đã quát ai trong phòng làm việc?']},
        {'stage': 4, 'kicker': 'Ngày 29/12/1997–4/1/1998 · Lò sưởi phòng khách', 'title': 'Hai tờ giấy thiếu', 'voice': 'audio/beat-4.mp3',
         'paragraphs': ['Cuốn sổ chép món ăn còn thiếu hai tờ. Lớp tro trong lò sưởi chưa ai dọn.',
                        'Ở biệt thự bên cạnh, một bà cụ mất ngủ nhớ lại ánh đèn bếp lúc nửa đêm.']},
        {'stage': 5, 'kicker': 'Ngày 5–9/1/1998 · Phòng ngủ tầng lầu', 'title': 'Cuộn dây dù xanh', 'voice': 'audio/beat-5.mp3',
         'paragraphs': ['Lệnh khám xét được ký. Dưới gầm giường một phòng ngủ trên lầu có một chiếc va li.',
                        'Chỉ mặt những người đã giết ông Hiếu và viết nên bức thư. Và giải thích vì sao.']}],
    'finale': {'title': 'Bức thư đêm sương muối',
               'paragraphs': ['Lê Ngọc Bích khai trước, khi bản nháp cháy dở và cuốn tập chấm bài của cô được đặt cạnh nhau.',
                              'Lúc 22 giờ 50, ông Hiếu ném thư ngân hàng lên bàn. Quân xin bố thêm một tháng. Ông Hiếu chỉ nói: "Sau Noel tao báo công an." Quân bỏ lên lầu.',
                              'Hơn 23 giờ, khi ông Sáu đã về nhà ngang và then cửa sau đã cài, Quân quay xuống phòng làm việc xin bố lần nữa. Lần này, anh cầm lấy con ngựa đồng.',
                              'Bích nghe tiếng động, chạy xuống. Hai vợ chồng ngồi trên sàn phòng làm việc gần một tiếng. Rồi Bích nói: phải có một kẻ lạ.',
                              'Họ đưa ông xuống hầm, trói tay, dán miệng. Bích ngồi vào bàn bếp, lấy cuốn sổ chép món ăn của bà Hạnh, viết một bản, đốt đi, rồi chép lại bằng chữ in hoa xiêu vẹo. Quân đập ô kính kho từ bên trong. Chiếc áo len được nhét vào túi đồ giặt.',
                              'Họ không biết rằng đêm ấy Đà Lạt có sương muối. Sáng ra, mặt cỏ trắng xoá chỉ có một hàng dấu chân của ông Sáu, người đã bế Quân từ ngày cậu mới chào đời.',
                              'Ở phiên toà, ông Sáu ngồi hàng ghế cuối. Ông chỉ nói một câu: "Tôi mang cái túi đi mà không biết trong đó có gì."']},
    'epilogue': [
        {'title': 'Tôn Thất Quân', 'text': 'Bị truy tố về tội giết người và tội làm giả tài liệu để vay ngân hàng.'},
        {'title': 'Lê Ngọc Bích', 'text': 'Bị truy tố với vai trò đồng phạm che giấu tội phạm và làm sai lệch hồ sơ vụ án.'},
        {'title': 'Nguyễn Thị Diệu Hạnh', 'text': 'Hoàn trả gấp đôi tiền cọc cho ông Minh và giữ lại đồi chè Cầu Đất.'},
        {'title': 'Võ Văn Sáu', 'text': 'Vẫn ở nhà ngang biệt thự Hoa Đào. Mỗi sáng thứ Năm, ông vẫn mang túi đồ giặt ra đầu dốc.'}],
}

# biên bản kèm ảnh tang vật: chuyển sang kiểu "evidence" (ảnh + các đoạn)
PHOTOS = {
    'd14': ('images/d14-o-kinh.webp', 'Ô cửa thông gió phòng kho nhìn từ ngoài: mảnh kính trên luống đất ẩm, chậu cẩm tú cầu còn nguyên.'),
    'd15': ('images/d15-tuong-dong.webp', 'Tượng ngựa đồng vớt dưới hồ cá (thước tỷ lệ cm).'),
    'd18': ('images/d18-ao-len.webp', 'Áo len xám thu tại tiệm giặt ủi Hồng Phúc.'),
    'd20': ('images/d20-giay-chay.webp', 'Hai mẩu giấy cháy dở trong tro lò sưởi phòng khách.'),
    'd24': ('images/d24-va-li.webp', 'Cuộn dây dù xanh và cuộn băng keo trong va li dưới gầm giường.'),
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
