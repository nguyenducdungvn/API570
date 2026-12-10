#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M0 (BOK và Effectivity Sheet API 570, 2/2027 và 6/2027) -> content/certs/api570/questions/M0.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m0.py
"""
import json, os, random

random.seed(5700)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M0.json')
Q = []
R = "API 570 BOK 2027"


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='V', verify=False):
    pos = len(Q) % 4
    ds, seen = [], {correct[0]}
    for x in distract:
        if x[0] not in seen: ds.append(x); seen.add(x[0])
    ds = ds[:3]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    assert len(set(o[0] for o in opts)) == 4, stem
    Q.append({'id': f'M0-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': verify})


def same(x):
    return (x, x)

E = "API 570 Effectivity Sheet 2027"
def qe(lesson, topic, stem, stem_vi, c, d, ex, ref, book='closed', diff=1):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{E} {ref}', book=book, diff=diff, bok='Chung')
def qb(lesson, topic, stem, stem_vi, c, d, ex, ref, book='closed', diff=1, v=False):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R} {ref}', book=book, diff=diff, bok='Chung', verify=v)

L = 'M0.1'
qb(L, 'bok', 'Exam questions are based only on:', 'Câu hỏi thi chỉ dựa trên:',
   ('the BOK references in the editions on the effectivity sheet', 'tài liệu BOK theo phiên bản trong Effectivity Sheet'), [('the latest edition of each referenced code published at exam time', 'bản mới nhất của mỗi bộ luật được ban hành vào lúc thi'), ('the editions used by local jurisdictions', 'bản mà cơ quan quản lý địa phương dùng'), ('any API or ASME standard on piping', 'bất kỳ tiêu chuẩn API, ASME nào về ống')], 'BOK: chỉ tài liệu BOK, đúng phiên bản trong Effectivity Sheet.', 'Introduction')
qb(L, 'bok', 'When the BOK cites a paragraph as an example (e.g. API 570 7.1.2), this means:', 'Khi BOK nêu một điều khoản làm ví dụ (như API 570 7.1.2), nghĩa là:',
   ('it shows where the item is; other paragraphs are not excluded', 'chỉ chỗ có nội dung đó; các điều khác không bị loại'), [('only that paragraph may be tested; the rest of the section is excluded', 'chỉ điều khoản đó được thi; phần còn lại của mục bị loại'), ('that paragraph is excluded from the exam', 'điều khoản đó bị loại khỏi đề'), ('the paragraph is open-book only', 'điều khoản đó chỉ thi mở sách')], 'BOK, phần giới thiệu.', 'Introduction', diff=2)
qb(L, 'bok', 'Where API 570 and B31.3 both give welding rules on the same subject:', 'Khi API 570 và B31.3 cùng có quy tắc hàn cho một nội dung:',
   ('API 570 takes precedence', 'API 570 được ưu tiên'), [('B31.3 takes precedence', 'B31.3 được ưu tiên'), ('the more conservative rule always applies', 'luôn dùng quy tắc khắt khe hơn'), ('the owner chooses either one freely', 'chủ sở hữu tự chọn tuỳ ý')], 'BOK II.C.', 'II.C', diff=2)
qb(L, 'bok', 'Which B31.3 topic is excluded from the API 570 exam?', 'Nội dung B31.3 nào bị loại khỏi đề API 570?',
   ('304.3 branch connections', '304.3 mối nối nhánh'), [('304.5.3 blanks', '304.5.3 tấm bịt'), ('302.3.4 weld joint quality factor', '302.3.4 hệ số chất lượng mối hàn'), ('345.4 hydrostatic leak test', '345.4 thử rò thủy lực')], 'BOK I.B.', 'I.B', diff=2)
qb(L, 'bok', 'Which B31.3 chapter is excluded?', 'Chương nào của B31.3 bị loại?',
   ('Chapter VIII, Category M fluid service', 'Chương VIII, môi chất Category M'), [('Chapter V, fabrication, assembly and erection', 'Chương V, chế tạo, lắp ráp và lắp dựng'), ('Chapter VI, inspection and testing', 'Chương VI, kiểm tra và thử'), ('Chapter III, materials', 'Chương III, vật liệu')], 'BOK I.B.', 'I.B', diff=2)
qb(L, 'bok', 'Which B31.3 calculation IS in the API 570 BOK?', 'Phép tính B31.3 nào CÓ trong BOK API 570?',
   ('thermal expansion from Table C-1', 'giãn nở nhiệt theo Table C-1'), [('flexibility analysis per 319.4', 'phân tích mềm dẻo theo 319.4'), ('branch connection reinforcement per 304.3', 'gia cường mối nối nhánh theo 304.3'), ('external pressure per 304.1.3', 'áp ngoài theo 304.1.3')], 'BOK I.A.7.', 'I.A.7', diff=2)
qb(L, 'bok', 'Welding procedure review on the exam is limited to base metals:', 'Rà soát quy trình hàn trong đề giới hạn kim loại gốc:',
   same('P-No. 1, 3, 4, 5 and 8'), [same('P-No. 1 and 8 only'), same('P-No. 1 through 11'), same('P-No. 1, 4, 10H, 43 and 45')], 'BOK II.A(e).', 'II.A', diff=2)
qb(L, 'bok', 'For the exam, the lower transformation temperature of P-No. 1, 3, 4 and 5 is taken as:', 'Trong đề, nhiệt độ chuyển biến dưới của P-No. 1, 3, 4, 5 lấy bằng:',
   same('1,330 °F (720 °C)'), [same('1,100 °F (593 °C)'), same('1,600 °F (871 °C)'), same('1,400 °F (760 °C)')], 'BOK II.A(h); trên là 1 600 °F.', 'II.A', diff=2)
qb(L, 'bok', 'Supplementary essential variables on the exam WPS/PQR:', 'Biến số thiết yếu bổ sung trong WPS/PQR của đề:',
   ('are not part of the WPS/PQR', 'không có trong WPS/PQR'), [('are always included', 'luôn có'), ('apply only to GTAW', 'chỉ áp dụng cho GTAW'), ('apply only when impact testing is required', 'chỉ áp dụng khi có yêu cầu thử va đập')], 'BOK II.A(b).', 'II.A', diff=2)
qb(L, 'bok', 'The number of welding processes on one exam WPS, PQR or WPQ is at most:', 'Số quá trình hàn tối đa trên một WPS, PQR, WPQ của đề:',
   same('one'), [same('two'), same('three'), same('no limit')], 'BOK II.A(a).', 'II.A')
qb(L, 'bok', 'Which editorial item must the inspector still know for welding records?', 'Mục "hành chính" nào thanh tra vẫn phải biết với hồ sơ hàn?',
   ('PQR and WPQ must be signed and dated', 'PQR và WPQ phải ký và ghi ngày'), [('the WPS revision level', 'số phiên bản WPS'), ('the testing laboratory name', 'tên phòng thí nghiệm'), ('the company name and logo shown on the WPS', 'tên và logo công ty ghi trên WPS')], 'BOK II, Note.', 'II Note', diff=2)
qb(L, 'bok', 'Magnetic particle techniques covered on the exam:', 'Kỹ thuật MT có trong đề:',
   ('yoke and prod only', 'chỉ yoke và prod'), [('coil and central conductor only', 'chỉ cuộn dây và dây dẫn giữa'), ('all Article 7 techniques', 'mọi kỹ thuật Article 7'), ('wet fluorescent only', 'chỉ huỳnh quang ướt')], 'BOK III.A.D.', 'III.A', diff=2)
qb(L, 'bok', 'Calculation questions on the exam use:', 'Câu tính toán trong đề dùng:',
   ('both US customary and SI units', 'cả đơn vị Mỹ và SI'), [('SI units only', 'chỉ đơn vị SI'), ('US customary units only', 'chỉ đơn vị Mỹ'), ('whichever unit the candidate selects', 'đơn vị thí sinh tự chọn')], 'BOK I.A Note.', 'I.A', diff=1)
qb(L, 'bok', 'Calculation questions are oriented toward:', 'Câu tính toán hướng vào:',
   ('existing in-service piping', 'đường ống đang vận hành'), [('new piping design and construction only', 'chỉ thiết kế và xây dựng ống mới'), ('pipelines under B31.4', 'đường ống dẫn theo B31.4'), ('pressure vessels', 'bình áp lực')], 'BOK I.A.', 'I.A')
qb(L, 'bok', 'The formulas for corrosion rate, remaining life and intervals may be:', 'Công thức tốc độ ăn mòn, tuổi thọ còn lại, chu kỳ có thể:',
   ('closed-book', 'thi đóng sách'), [('open-book only', 'chỉ thi mở sách'), ('excluded', 'bị loại'), ('provided on a formula sheet', 'cho sẵn trên tờ công thức')], 'BOK I.A.1.', 'I.A.1', diff=2)
for doc, ed, ds in [('API 570', '5th Edition, February 2024', ['4th Edition, February 2016', '5th Edition with Addendum 2, 2026', '3rd Edition, November 2009']),
                    ('API RP 571', '3rd Edition, March 2020', ['2nd Edition, April 2011', '4th Edition, March 2025', '3rd Edition, March 2023']),
                    ('API RP 577', '3rd Edition, October 2020', ['2nd Edition, December 2013', '4th Edition, October 2025', '3rd Edition, October 2023']),
                    ('ASME B16.5', '2020 Edition', ['2017 Edition', '2025 Edition', '2013 Edition']),
                    ('ASME B31.3', '2024 Edition', ['2020 Edition', '2022 Edition', '2018 Edition']),
                    ('ASME PCC-2', '2022 Edition', ['2018 Edition', '2025 Edition', '2015 Edition'])]:
    qe(L, 'eff', f'Effective edition of {doc} for the February/June 2027 exams:', f'Phiên bản {doc} dùng cho kỳ thi 2/2027 và 6/2027:',
       same(ed), [same(x) for x in ds], 'Effectivity Sheet 2/2027, 6/2027.', 'list', diff=2)
qe(L, 'eff', 'Which RP 576 sections are on the exam?', 'Các mục RP 576 nào được thi?',
   same('5, 6.1–6.5 and 7'), [same('entire document including annexes'), same('4, 5 and 6 only'), same('6 and 7 only')], 'Effectivity Sheet.', 'RP 576')
qe(L, 'eff', 'Section V Article 23 is tested for:', 'Section V Article 23 được thi phần:',
   ('SE-797 only', 'chỉ SE-797'), [('SE-213 and SE-797', 'SE-213 và SE-797'), ('all SE standards', 'mọi tiêu chuẩn SE'), ('SA materials only', 'chỉ vật liệu SA')], 'Effectivity Sheet.', 'ASME V')
qe(L, 'eff', 'Which Section V Article is NOT on the API 570 exam?', 'Article nào của Section V KHÔNG có trong đề API 570?',
   ('Article 4, ultrasonic examination of welds', 'Article 4, siêu âm mối hàn'), [('Article 2, radiography', 'Article 2, chụp ảnh phóng xạ'), ('Article 9, visual examination', 'Article 9, kiểm tra bằng mắt'), ('Article 10, leak testing including bubble test', 'Article 10, thử rò gồm thử bọt')], 'Effectivity Sheet: Art. 1, 2, 6, 7, 9, 10, 23.', 'ASME V', diff=2)
qe(L, 'eff', 'Which RP 571 damage mechanism is NOT on the API 570 exam?', 'Cơ chế RP 571 nào KHÔNG có trong đề API 570?',
   ('high temperature hydrogen attack', 'tấn công hydro nhiệt độ cao'), [('corrosion under insulation', 'ăn mòn dưới bảo ôn'), ('sulfidation', 'sunfua hoá'), ('chloride stress corrosion cracking', 'nứt ăn mòn ứng suất clorua')], 'Effectivity Sheet: 15 cơ chế.', 'RP 571', diff=2)
qe(L, 'eff', 'How many PCC-2 Articles are listed for the exam?', 'Có bao nhiêu Article PCC-2 trong đề?',
   same('12'), [same('8'), same('15'), same('all Articles')], 'Effectivity Sheet: 101, 201, 206, 209, 210, 211, 212, 304, 305, 306, 501, 502.', 'PCC-2', diff=2)
qe(L, 'eff', 'Which PCC-2 Article is NOT listed for the API 570 exam?', 'Article PCC-2 nào KHÔNG có trong đề API 570?',
   ('Article 401, nonmetallic composite repair', 'Article 401, sửa composite phi kim'), [('Article 210, in-service welding', 'Article 210, hàn khi vận hành'), ('Article 305, flange repair', 'Article 305, sửa mặt bích'), ('Article 502, NDE in lieu of pressure testing', 'Article 502, NDE thay cho thử áp')], 'Effectivity Sheet.', 'PCC-2', diff=2)
qe(L, 'eff', 'Section IX coverage on the exam:', 'Phạm vi Section IX trong đề:',
   ('welding only, no brazing', 'chỉ hàn, không hàn vảy'), [('welding, brazing and fusing', 'hàn, hàn vảy và hàn nóng chảy'), ('fusing of plastics only', 'chỉ hàn nhựa'), ('brazing only', 'chỉ hàn vảy')], 'Effectivity Sheet; BOK II.', 'ASME IX')
qb(L, 'exam', 'The closed-book portion tests:', 'Phần đóng sách kiểm tra:',
   ('everyday working knowledge of API 570 and references', 'kiến thức làm việc hằng ngày về API 570 và tài liệu'), [('detailed table lookups and dimensional data', 'tra bảng chi tiết và số liệu kích thước'), ('only calculations', 'chỉ tính toán'), ('only B16.5 ratings', 'chỉ định mức B16.5')], 'BOK, phần giới thiệu.', 'Introduction')
qb(L, 'exam', 'Unscored pretest questions on the exam (per course framework):', 'Số câu pretest không tính điểm (theo khung khoá học):',
   same('30'), [same('10'), same('20'), same('50')], 'Khung PHATECO: 170 câu = 140 tính điểm + 30 pretest (cần kiểm chứng với Candidate Handbook).', 'format', v=True, diff=2)

L = 'M0.2'
qb(L, 'study', 'For the open-book portion, the most useful preparation is:', 'Chuẩn bị hiệu quả nhất cho phần mở sách:',
   ('knowing where tables and paragraphs are', 'biết vị trí bảng và điều khoản'), [('memorizing every value in every code table', 'thuộc lòng mọi giá trị trong mọi bảng'), ('bringing personal notes', 'mang ghi chú cá nhân'), ('skipping calculations', 'bỏ qua phần tính toán')], 'BOK: phần mở sách đòi hỏi biết tra thông tin chi tiết.', 'Introduction')
qb(L, 'study', 'In a question containing "EXCEPT", the correct answer is:', 'Câu có chữ "EXCEPT", đáp án đúng là:',
   ('the statement that is not true', 'phát biểu không đúng'), [('the longest statement', 'phát biểu dài nhất'), ('the first true statement', 'phát biểu đúng đầu tiên'), ('always the option "all of the above"', 'luôn là phương án "tất cả các ý trên"')], 'Kỹ năng làm bài.', 'strategy')
qb(L, 'study', 'A common source of wrong-answer options in thickness calculations is:', 'Nguồn phổ biến của phương án nhiễu trong câu tính chiều dày:',
   ('forgetting the corrosion allowance', 'quên dư ăn mòn'), [('using the correct weld joint quality factor', 'dùng đúng hệ số chất lượng mối hàn'), ('checking units', 'kiểm tra đơn vị'), ('reading the table header', 'đọc tiêu đề bảng')], 'BOK I.A.3: cộng hoặc trừ dư ăn mòn theo đề.', 'I.A.3', diff=1)
qb(L, 'study', 'For in-service piping questions, when API 570 and B31.3 differ, the governing document is usually:', 'Câu về ống đang vận hành, khi API 570 và B31.3 khác nhau, tài liệu chi phối thường là:',
   same('API 570'), [same('ASME B31.3'), same('ASME B16.5'), same('API RP 574')], 'BOK II.C; API 570 là bộ luật sau xây dựng.', 'II.C', diff=1)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
