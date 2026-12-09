#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M3 (ASME B31.3-2024) -> content/certs/api570/questions/M3.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m4.py
"""
import json, math, os, random

random.seed(5703)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M3.json')
Q = []
R = 'API 570 (2024 + Add. 1)'


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='I'):
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    Q.append({'id': f'M3-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': False})


def same(x):
    return (x, x)


def f(x, d=3):
    return f'{x:.{d}f}'


def fv(x, d=3):
    return f'{x:.{d}f}'.replace('.', ',')


def q(lesson, topic, stem, stem_vi, c, d, ex, ref, book='closed', diff=1):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R} {ref}', book=book, diff=diff)

# ---------- M3.1 ----------
q('M3.1', 'auth', 'Before an alteration may be authorized by the inspector, there must be prior consultation with and approval by:',
  'Trước khi inspector uỷ quyền một cải tạo, phải tham vấn và được chấp thuận bởi:',
  ('the piping engineer', 'kỹ sư đường ống'), [('the owner-operator\'s operations manager', 'quản lý vận hành của chủ sở hữu'), ('the jurisdiction', 'cơ quan quản lý nhà nước'), ('the repair organization\'s welding engineer', 'kỹ sư hàn của tổ chức sửa chữa')],
  '§8.1.2.', '§8.1.2')
q('M3.1', 'auth', 'Repair work on a piping system shall be authorized by the inspector:', 'Công việc sửa chữa hệ ống được inspector uỷ quyền:',
  ('prior to its commencement', 'trước khi bắt đầu'), [('after completion, before start-up', 'sau khi xong, trước khi khởi động'), ('at the first hold point', 'tại điểm dừng đầu tiên'), ('only if the repair involves welding', 'chỉ khi sửa chữa có hàn')],
  '§8.1.2.', '§8.1.2')
q('M3.1', 'auth', 'Approval of on-stream welding requires the approval of:', 'Hàn khi ống đang vận hành cần sự phê duyệt của:',
  ('the owner-operator', 'chủ sở hữu–vận hành'), [('the piping engineer only', 'chỉ kỹ sư đường ống'), ('the authorized inspection agency', 'cơ quan kiểm tra được uỷ quyền'), ('the welder\'s supervisor', 'tổ trưởng thợ hàn')],
  '§8.1.3.', '§8.1.3')
q('M3.1', 'auth', 'The inspector may give prior general authorization for:', 'Inspector có thể uỷ quyền chung từ trước cho:',
  ('limited or routine repairs, if satisfied with the repair organization', 'sửa chữa giới hạn hoặc thường xuyên, nếu tin năng lực tổ chức sửa chữa'),
  [('all alterations within a single process unit', 'mọi cải tạo trong một cụm công nghệ'), ('reratings that do not exceed 10 % of MAWP', 'rerating không vượt 10 % MAWP'), ('any repair by a certified welder', 'mọi sửa chữa do thợ hàn có chứng chỉ')],
  '§8.1.2.', '§8.1.2', diff=2)
q('M3.1', 'auth', 'Welding repair of cracks that occurred in service should not be attempted without prior consultation with the piping engineer in order to:',
  'Không nên hàn sửa vết nứt phát sinh khi vận hành khi chưa tham vấn kỹ sư đường ống, nhằm:',
  ('identify and correct the cause of cracking', 'xác định và khắc phục nguyên nhân nứt'), [('select the cheapest welding process', 'chọn quá trình hàn rẻ nhất'), ('obtain jurisdictional approval', 'xin phép cơ quan quản lý'), ('schedule the next leak test of the whole circuit', 'lên lịch thử kín kế tiếp cho toàn mạch ống')],
  '§8.1.3.', '§8.1.3')
q('M3.1', 'temp', 'A fillet-welded patch over localized pitting is permitted as a temporary repair only if an FFS analysis is acceptable and the pipe SMYS is not more than:',
  'Miếng vá hàn góc lên vùng rỗ cục bộ được làm sửa tạm chỉ khi FFS chấp nhận và SMYS của ống không quá:',
  same('40,000 psi'), [same('30,000 psi'), same('52,000 psi'), same('60,000 psi')], '§8.1.4.1.', '§8.1.4.1', diff=2)
q('M3.1', 'temp', 'Installing a new fillet-welded patch on top of an existing fillet-welded patch is:', 'Đặt miếng vá hàn góc mới chồng lên miếng vá hàn góc cũ:',
  ('not permitted', 'không được phép'), [('permitted with piping engineer approval', 'được nếu kỹ sư đường ống duyệt'), ('permitted if the old patch is ground flush', 'được nếu mài phẳng miếng cũ'), ('permitted for Class 3 piping only', 'chỉ được với ống Class 3')],
  '§8.1.4.1.', '§8.1.4.1')
q('M3.1', 'temp', 'Two fillet-welded patches are to be installed adjacent to each other on pipe with inside radius R = 4 in.; minimum required patch thickness t = 0.25 in. The minimum toe-to-toe distance d = 4√(Rt) is:',
  'Hai miếng vá hàn góc đặt cạnh nhau trên ống có bán kính trong R = 4 in; chiều dày yêu cầu của miếng vá t = 0,25 in. Khoảng cách tối thiểu giữa chân hai mối hàn d = 4√(Rt) là:',
  same('4.0 in.'), [same('1.0 in.'), same('2.0 in.'), same('16.0 in.')], '4 × √(4 × 0,25) = 4 × 1 = 4 in.', '§8.1.4.1', book='open', diff=2)
q('M3.1', 'temp', 'A full encirclement welded split sleeve should not be used to repair longitudinal cracks unless:',
  'Không nên dùng ống bọc tách đôi hàn toàn vòng để sửa vết nứt dọc trừ khi:',
  ('the piping engineer determines the cracks will not propagate from under the sleeve', 'kỹ sư đường ống xác định nứt không lan ra từ dưới ống bọc'),
  [('the sleeve is at least twice the pipe wall thickness', 'ống bọc dày ít nhất gấp đôi thành ống'), ('the crack is shorter than the pipe diameter', 'vết nứt ngắn hơn đường kính ống'), ('the system is Class 3 and the crack tips are confirmed by dye penetrant', 'ống Class 3 và đầu vết nứt đã xác định bằng thẩm thấu')],
  '§8.1.4.1.', '§8.1.4.1', diff=2)
q('M3.1', 'temp', 'Any leak in a Class 1 service, before an on-stream welded enclosure is installed, shall first be reviewed by:',
  'Mọi điểm rò ở dịch vụ Class 1, trước khi hàn hộp bao khi đang vận hành, phải được xem xét trước bởi:',
  ('a piping engineer', 'kỹ sư đường ống'), [('the operations shift supervisor', 'trưởng ca vận hành'), ('the repair organization', 'tổ chức sửa chữa'), ('an NDE Level III', 'chuyên gia NDE bậc III')],
  '§8.1.4.1.', '§8.1.4.1')
q('M3.1', 'temp', 'Temporary repairs should be replaced with permanent repairs:', 'Sửa tạm nên được thay bằng sửa vĩnh viễn:',
  ('at the next available maintenance opportunity', 'ở cơ hội bảo dưỡng kế tiếp'), [('within 12 months of installation', 'trong vòng 12 tháng'), ('at the next scheduled thickness inspection', 'ở lần đo chiều dày kế tiếp'), ('only when they begin to leak or show visible corrosion', 'chỉ khi chúng bắt đầu rò hoặc có ăn mòn nhìn thấy')],
  '§8.1.4.1. Để lâu hơn cần kỹ sư đường ống duyệt và ghi hồ sơ.', '§8.1.4.1')
q('M3.1', 'perm', 'Insert (flush) patches in Class 1 and Class 2 piping require which examination of the welds?',
  'Miếng vá chèn trên ống Class 1 và Class 2 yêu cầu kiểm tra mối hàn thế nào?',
  ('100 % RT or UT', 'RT hoặc UT 100 %'), [('10 % spot RT', 'RT điểm 10 %'), ('MT or PT of the root pass only', 'MT hoặc PT lớp lót'), ('visual examination only', 'chỉ kiểm tra bằng mắt')],
  '§8.1.4.2.', '§8.1.4.2', diff=1)
q('M3.1', 'perm', 'Insert patches may be any shape but shall have rounded corners with a minimum radius of:', 'Miếng vá chèn có thể bất kỳ hình dạng nhưng góc bo tròn bán kính tối thiểu:',
  same('1 in. (25 mm)'), [same('2 in. (50 mm)'), same('1/2 in. (13 mm)'), same('3 in. (75 mm)')], '§8.1.4.2.', '§8.1.4.2')
q('M3.1', 'nonweld', 'Injection fittings on valves used to seal valve stem fugitive (LDAR) emissions are:', 'Đầu bơm trên van để làm kín ty van chống phát thải (LDAR) là:',
  ('not considered temporary repairs', 'không coi là sửa tạm'), [('temporary repairs to be removed at turnaround', 'sửa tạm phải tháo khi dừng máy'), ('permanent repairs requiring RT', 'sửa vĩnh viễn cần RT'), ('alterations requiring engineer approval', 'cải tạo cần kỹ sư duyệt')],
  '§8.1.5.', '§8.1.5', diff=2)
q('M3.1', 'nonweld', 'The design of a nonwelded enclosure (e.g. bolted clamp) shall include control of axial thrust loads when:',
  'Thiết kế bao không hàn (ví dụ kẹp bu lông) phải kiểm soát lực đẩy dọc trục khi:',
  ('the enclosed component is or may become insufficient to control pressure thrust', 'chi tiết bị bao không (hoặc có thể không) đủ chịu lực đẩy do áp'),
  [('the clamp is installed on Class 3 piping', 'kẹp lắp trên ống Class 3'), ('the line operates above 200 °F or in cyclic service with vibration', 'ống vận hành trên 200 °F hoặc chịu chu kỳ có rung'), ('a leak sealing compound will be pumped', 'sẽ bơm chất làm kín')],
  '§8.1.5.', '§8.1.5', diff=2)

# ---------- M3.2 ----------
q('M3.2', 'hot', 'Welding on in-service piping components shall be done in accordance with:', 'Hàn trên chi tiết ống đang vận hành phải theo:',
  same('API 2201'), [same('API 2207'), same('API 579-1'), same('API 2009')], '§8.2.1.', '§8.2.1')
q('M3.2', 'hot', 'For hot tapping, the inspector shall use, as a minimum, the:', 'Khi hot tap, inspector dùng tối thiểu:',
  ('"Suggested Hot Tap Checklist" in API 2201', '"Suggested Hot Tap Checklist" của API 2201'), [('hot tap section of ASME B31.3', 'mục hot tap của ASME B31.3'), ('the hot tap WPS and PQR forms in API 577', 'mẫu WPS và PQR hot tap trong API 577'), ('PCC-2 Article 5.1 checklist', 'danh mục của PCC-2 Art. 5.1')],
  '§8.2.1.', '§8.2.1')
q('M3.2', 'pwht', 'For local PWHT in lieu of 360° banding, the PWHT temperature shall be maintained for a distance from the weld of not less than:',
  'Với PWHT cục bộ thay cho vành 360°, nhiệt độ PWHT phải được giữ trong khoảng cách tính từ mối hàn không nhỏ hơn:',
  ('two times the base metal thickness', '2 lần chiều dày kim loại gốc'), [('four times the base metal thickness', '4 lần chiều dày kim loại gốc'), ('the greater of 2 in. or 6t', 'số lớn hơn giữa 2 in và 6t'), ('one pipe diameter', 'một đường kính ống')],
  '§8.2.3.3.', '§8.2.3.3', diff=2)
q('M3.2', 'pwht', 'Local PWHT temperature shall be monitored by a minimum of:', 'Nhiệt độ PWHT cục bộ được theo dõi bằng tối thiểu:',
  same('two thermocouples'), [same('one thermocouple'), same('four thermocouples'), same('three thermocouples')], '§8.2.3.3.', '§8.2.3.3')
q('M3.2', 'pwht', 'During local PWHT repairs, the preheat maintained while welding is at least:', 'Khi sửa có PWHT cục bộ, gia nhiệt duy trì trong lúc hàn ít nhất:',
  same('300 °F (150 °C)'), [same('200 °F (95 °C)'), same('400 °F (200 °C)'), same('500 °F (260 °C)')], '§8.2.3.3.', '§8.2.3.3')
q('M3.2', 'alt', 'The preheating method used in lieu of PWHT (no notch toughness testing) is limited to:', 'Phương pháp gia nhiệt thay PWHT (không thử dai) giới hạn cho:',
  ('P-No. 1 Gr. 1, 2, 3 and P-No. 3 Gr. 1, 2 (excluding Mn-Mo)', 'P-No. 1 nhóm 1, 2, 3 và P-No. 3 nhóm 1, 2 (trừ Mn-Mo)'),
  [('P-Nos. 1, 3 and 4, all groups, with any welding process', 'P-No. 1, 3 và 4, mọi nhóm, mọi quá trình hàn'), ('P-No. 1 Gr. 1 only', 'chỉ P-No. 1 nhóm 1'), ('P-Nos. 1 through 5A', 'P-No. 1 tới 5A')],
  '§8.2.4.2.', '§8.2.4.2', diff=2)
q('M3.2', 'alt', 'In the preheating method used in lieu of PWHT, the minimum preheat and maximum interpass temperatures are:',
  'Trong phương pháp gia nhiệt thay PWHT, nhiệt độ gia nhiệt tối thiểu và giữa lớp tối đa là:',
  same('300 °F and 600 °F'), [same('200 °F and 500 °F'), same('350 °F and 550 °F'), same('250 °F and 600 °F')], '§8.2.4.2.', '§8.2.4.2', diff=2)
q('M3.2', 'alt', 'In the preheating method in lieu of PWHT for a 1.5 in. thick full-penetration weld, the preheat shall be maintained on each side of the groove for at least:',
  'Phương pháp gia nhiệt thay PWHT, mối hàn ngấu hết chiều dày 1,5 in, gia nhiệt phải duy trì mỗi bên rãnh ít nhất:',
  same('6 in.'), [same('4 in.'), same('3 in.'), same('2.25 in.')], 'Lớn hơn giữa 4 in và 4 × 1,5 = 6 in.', '§8.2.4.2', book='open', diff=3)
q('M3.2', 'alt', 'The controlled-deposition welding method in lieu of PWHT is limited to:', 'Phương pháp đắp có kiểm soát thay PWHT giới hạn cho:',
  ('P-Nos. 1, 3 and 4', 'P-No. 1, 3 và 4'), [('P-Nos. 1 and 3 only', 'chỉ P-No. 1 và 3'), ('P-Nos. 1, 3, 4 and 5A', 'P-No. 1, 3, 4 và 5A'), ('P-No. 1 Groups 1 and 2', 'P-No. 1 nhóm 1 và 2')],
  '§8.2.4.3.', '§8.2.4.3', diff=2)
q('M3.2', 'alt', 'For the controlled-deposition method, filler metals shall have a diffusible-hydrogen designator of:', 'Với phương pháp đắp có kiểm soát, que và dây hàn có ký hiệu hydro khuếch tán:',
  same('H8 or lower'), [same('H16 or lower'), same('H4 only'), same('H10 or lower')], '§8.2.4.3.', '§8.2.4.3', diff=2)
q('M3.2', 'alt', 'After SMAW controlled-deposition welding, the weldment is held at 500 ± 50 °F for a minimum of:', 'Sau khi hàn SMAW đắp có kiểm soát, mối hàn được giữ ở 500 ± 50 °F tối thiểu:',
  same('2 hours'), [same('1 hour'), same('4 hours'), same('30 minutes')], '§8.2.4.3. Bỏ được khi dùng que H4.', '§8.2.4.3', diff=2)
q('M3.2', 'alt', 'Which statement about the two alternatives to PWHT in API 570 is correct?', 'Phát biểu nào đúng về hai phương án thay PWHT trong API 570?',
  ('Controlled deposition requires notch toughness testing when impact tests are required; the preheat method does not', 'Đắp có kiểm soát cần thử dai khi code yêu cầu thử va đập; phương pháp gia nhiệt thì không'),
  [('Both methods require notch toughness testing of the weld and HAZ', 'Cả hai phương pháp đều cần thử dai mối hàn và HAZ'),
   ('The preheat method requires notch toughness testing; controlled deposition does not', 'Phương pháp gia nhiệt cần thử dai; đắp có kiểm soát thì không'),
   ('Neither method may be used without full radiography of the repair', 'Không phương pháp nào được dùng nếu không chụp phim toàn bộ')],
  '§8.2.4.2, §8.2.4.3.', '§8.2.4', diff=2)
q('M3.2', 'test', 'After welding repairs, pressure tests are normally required after:', 'Sau hàn sửa chữa, thường phải thử áp sau:',
  ('alterations and major repairs', 'cải tạo và sửa chữa lớn'), [('every weld repair of any size', 'mọi mối hàn sửa bất kể lớn nhỏ'), ('repairs on Class 3 piping only', 'chỉ sửa chữa ống Class 3'), ('temporary repairs only', 'chỉ sửa tạm')],
  '§8.2.8.', '§8.2.8')
q('M3.2', 'test', 'Substituting NDE for a pressure test after an alteration may be done only after consultation with:', 'Thay thử áp bằng NDE sau cải tạo chỉ được làm sau khi tham vấn:',
  ('the inspector and the piping engineer', 'inspector và kỹ sư đường ống'), [('the owner-operator and the jurisdiction', 'chủ sở hữu và cơ quan quản lý'), ('the NDE examiner and welder', 'người làm NDE và thợ hàn'), ('the operations manager only', 'chỉ quản lý vận hành')],
  '§8.2.8.', '§8.2.8')
q('M3.2', 'test', 'For an untested final closure weld, slip-on flanges may be used for design cases up to:', 'Với mối hàn khép kín không thử áp, mặt bích trượt được dùng cho điều kiện thiết kế tới:',
  same('Class 150 and 500 °F'), [same('Class 300 and 500 °F'), same('Class 150 and 650 °F'), same('Class 300 and 750 °F')], '§8.2.8.', '§8.2.8', diff=2)
q('M3.2', 'test', 'For an untested final closure weld, socket-welded fittings are acceptable for sizes:', 'Với mối hàn khép kín không thử áp, phụ kiện hàn lồng được dùng cho cỡ:',
  ('NPS 2 or less, up to 500 °F, with a 1/16 in. gap', 'NPS 2 trở xuống, tới 500 °F, khe 1/16 in'), [('NPS 3 or less, up to 650 °F, with a 1/8 in. gap', 'NPS 3 trở xuống, tới 650 °F, khe 1/8 in'), ('NPS 1 1/2 or less, any temperature', 'NPS 1½ trở xuống, mọi nhiệt độ'), ('NPS 2 or less, up to 750 °F, no gap', 'NPS 2 trở xuống, tới 750 °F, không khe')],
  '§8.2.8.', '§8.2.8', diff=2)
q('M3.2', 'test', 'A final closure butt weld that is not pressure tested shall be examined by:', 'Mối hàn giáp mối khép kín không thử áp phải được kiểm tra bằng:',
  ('100 % RT or angle beam UT, plus MT or PT', 'RT 100 % hoặc UT góc, cộng MT hoặc PT'), [('10 % spot RT plus visual examination of the root', 'RT điểm 10 % cộng kiểm tra bằng mắt lớp lót'), ('MT or PT only', 'chỉ MT hoặc PT'), ('a 4-hour pneumatic test at 25 psig', 'thử khí nén 25 psig trong 4 giờ')],
  '§8.2.8.', '§8.2.8', diff=1)
q('M3.2', 'mat', 'API 570 warns that brittle fracture has occurred in materials exempted from toughness testing to −20 °F, such as:',
  'API 570 cảnh báo đã có nứt giòn ở vật liệu được miễn thử dai tới −20 °F, ví dụ:',
  ('A105, A106 and A234 WPB', 'A105, A106 và A234 WPB'), [('A312 TP304 and A182 F316', 'A312 TP304 và A182 F316'), ('A335 P11 and A335 P22', 'A335 P11 và A335 P22'), ('A333 Gr. 6 and A350 LF2', 'A333 Gr. 6 và A350 LF2')],
  '§8.2.6.', '§8.2.6', diff=2)

# ---------- M3.3 ----------
q('M3.3', 'rerate', 'Rerating calculations shall be performed by:', 'Tính toán rerating do ai thực hiện?',
  ('the piping engineer or the inspector', 'kỹ sư đường ống hoặc inspector'), [('the owner-operator\'s process engineer', 'kỹ sư công nghệ của chủ sở hữu'), ('the original piping fabricator', 'nhà chế tạo ống ban đầu'), ('an independent third party only', 'chỉ bên thứ ba độc lập')],
  '§8.3(a).', '§8.3')
q('M3.3', 'rerate', 'A rerated piping system need NOT be leak tested if:', 'Hệ ống rerating KHÔNG cần thử kín nếu:',
  ('the rerate is a temperature increase that does not affect allowable tensile stress', 'rerating là tăng nhiệt độ không ảnh hưởng ứng suất kéo cho phép'),
  [('the MAWP increase is less than 10 %', 'MAWP tăng dưới 10 %'), ('the piping is Class 3', 'ống thuộc Class 3'), ('the last thickness survey was within 5 years', 'lần đo chiều dày gần nhất trong 5 năm')],
  '§8.3(d).', '§8.3(d)', diff=2)
q('M3.3', 'rerate', 'When rerating to a lower minimum operating temperature, the decrease must be justified by:', 'Khi rerating hạ nhiệt độ vận hành tối thiểu, việc hạ phải được chứng minh bằng:',
  ('impact test results, if required by the applicable code', 'kết quả thử va đập, nếu code yêu cầu'), [('hardness test results of the welds', 'kết quả thử độ cứng mối hàn'), ('a hydrostatic test at 1.5 times the new MAWP', 'thử thuỷ lực ở 1,5 lần MAWP mới'), ('a stress analysis of the supports', 'phân tích ứng suất giá đỡ')],
  '§8.3(i).', '§8.3', diff=1)
q('M3.3', 'rerate', 'Which is NOT a listed rerating requirement in API 570?', 'Điều nào KHÔNG thuộc yêu cầu rerating của API 570?',
  ('Approval by the jurisdiction for every rerate', 'Cơ quan quản lý phê duyệt mọi lần rerating'),
  [('PRDs present, properly set and of adequate capacity', 'Có PRD, đặt đúng và đủ công suất'), ('All components adequate for the new pressure and temperature', 'Mọi chi tiết đủ cho áp suất và nhiệt độ mới'), ('Piping flexibility adequate for temperature changes', 'Độ mềm dẻo đủ cho thay đổi nhiệt độ')],
  '§8.3 (a)–(i).', '§8.3', diff=2)
q('M3.3', 'records', 'Inspection reports shall document all of the following EXCEPT:', 'Báo cáo kiểm tra phải ghi các nội dung sau, NGOẠI TRỪ:',
  ('the cost of the inspection', 'chi phí kiểm tra'), [('the date of the next scheduled inspection', 'ngày kiểm tra kế tiếp'), ('the name or initials of the person who performed it', 'tên hoặc chữ ký tắt người kiểm tra'), ('the results of the inspection', 'kết quả kiểm tra')],
  '§7.9.2(b).', '§7.9.2', diff=1)
q('M3.3', 'records', 'Documented inspection results should be posted into the IDMS within:', 'Kết quả kiểm tra nên được đưa vào IDMS trong vòng:',
  same('90 days'), [same('30 days'), same('60 days'), same('6 months')], '§7.9.7.', '§7.9.7', diff=2)
q('M3.3', 'records', 'The primary purpose of inspection isometrics is to:', 'Mục đích chính của bản vẽ ISO kiểm tra là:',
  ('identify the locations of CMLs and recommended maintenance', 'xác định vị trí CML và chỗ cần bảo dưỡng'), [('provide scaled fabrication dimensions', 'cung cấp kích thước chế tạo đúng tỉ lệ'), ('record stress analysis results', 'ghi kết quả phân tích ứng suất'), ('show the cathodic protection layout', 'thể hiện bố trí bảo vệ catốt')],
  '§7.9.6. ISO không cần đúng tỉ lệ.', '§7.9.6')
q('M3.3', 'records', 'Inspection repair recommendations may be changed or deleted after review by:', 'Khuyến nghị sửa chữa có thể được sửa hoặc xoá sau khi xem xét bởi:',
  ('the inspector or inspection supervisor', 'inspector hoặc trưởng bộ phận kiểm tra'), [('the operations manager acting alone', 'riêng quản lý vận hành'), ('the maintenance planner', 'người lập kế hoạch bảo dưỡng'), ('the repair organization', 'tổ chức sửa chữa')],
  '§7.10.2: ghi lý do, ngày, tên người xem xét.', '§7.10.2')
q('M3.3', 'defer', 'A simplified deferral may extend the current interval or due date by no more than:', 'Hoãn đơn giản được kéo dài chu kỳ hoặc hạn hiện tại không quá:',
  ('10 % or 6 months, whichever is less', '10 % hoặc 6 tháng, lấy số nhỏ hơn'), [('10 % or 6 months, whichever is greater', '10 % hoặc 6 tháng, lấy số lớn hơn'), ('25 % or 12 months, whichever is less', '25 % hoặc 12 tháng, lấy số nhỏ hơn'), ('one half of the remaining life', 'một nửa tuổi thọ còn lại')],
  '§7.13.2.', '§7.13.2', diff=1)
q('M3.3', 'defer', 'A thickness inspection has a 3-year interval and has never been deferred. The maximum simplified deferral is about:',
  'Đo chiều dày có chu kỳ 3 năm, chưa từng hoãn. Hoãn đơn giản tối đa khoảng:',
  same('3.6 months'), [same('6 months'), same('3 months'), same('4.5 months')], '10 % × 36 tháng = 3,6 tháng < 6 tháng.', '§7.13.2', book='open', diff=2)
q('M3.3', 'defer', 'A simplified deferral is NOT permitted when:', 'KHÔNG được hoãn đơn giản khi:',
  ('the due date has already been deferred once', 'hạn đó đã từng được hoãn'), [('the inspector consents to the deferral', 'inspector đồng ý hoãn'), ('records are updated before the due date', 'hồ sơ được cập nhật trước hạn'), ('the operating history supports a one-time deferral', 'lịch sử vận hành ủng hộ hoãn một lần')],
  '§7.13.2.', '§7.13.2', diff=1)
q('M3.3', 'defer', 'Piping operated beyond its inspection due date without a valid deferral is:', 'Ống vận hành quá hạn kiểm tra mà không có hoãn hợp lệ thì:',
  ('not permitted by API 570', 'không được API 570 cho phép'), [('permitted for up to 6 months', 'được phép tới 6 tháng'), ('permitted if the operations manager agrees', 'được nếu quản lý vận hành đồng ý'), ('permitted for Class 3 piping', 'được với ống Class 3')],
  '§7.13.1.', '§7.13.1')
q('M3.3', 'records', 'API 570 refers to which document for investigating piping failures and near-misses?', 'API 570 dẫn chiếu tài liệu nào để điều tra hư hỏng và sự cố suýt xảy ra của ống?',
  same('API 585'), [same('API 580'), same('API 584'), same('API 579-1')], '§7.12.', '§7.12', diff=2)

# ---------- M3.4 ----------
q('M3.4', 'buried', 'Above-grade visual surveillance of each buried piping path should be performed at approximately:', 'Khảo sát bằng mắt mặt đất trên tuyến ống chôn nên làm khoảng:',
  ('6-month intervals', '6 tháng một lần'), [('monthly intervals', 'hằng tháng'), ('annual intervals', 'hằng năm'), ('3-year intervals', '3 năm một lần')],
  '§9.2.1.', '§9.2.1')
q('M3.4', 'buried', 'For poorly coated buried pipe with inconsistent CP potentials, pipe-to-soil potential surveys may be conducted at intervals of:',
  'Ống chôn bọc kém, điện thế CP không đều, khảo sát điện thế ống–đất có thể làm với chu kỳ:',
  same('3 to 5 years'), [same('1 to 2 years'), same('5 to 10 years'), same('6 months')], '§9.2.2.', '§9.2.2', diff=2)
q('M3.4', 'buried', 'Soil corrosivity evaluation should be performed for buried piping without CP in lengths greater than:', 'Nên đánh giá độ ăn mòn của đất với ống chôn không có CP dài hơn:',
  same('100 ft (30 m)'), [same('50 ft (15 m)'), same('300 ft (90 m)'), same('1,000 ft (300 m)')], '§9.2.4.', '§9.2.4', diff=2)
q('M3.4', 'buried', 'Per Table 4, the inspection interval for buried piping without effective CP in soil of 1,500 ohm-cm is:', 'Theo Table 4, chu kỳ kiểm tra ống chôn không CP hiệu quả trong đất 1.500 ohm-cm là:',
  same('5 years'), [same('2.5 years'), same('10 years'), same('15 years')], 'Dưới 2.000 ohm-cm → 5 năm.', 'Table 4', book='open', diff=1)
q('M3.4', 'buried', 'Buried piping WITHOUT effective CP in soil of 5,000 ohm-cm is leak tested as an alternative to inspection. The leak test interval is:',
  'Ống chôn KHÔNG có CP hiệu quả, đất 5.000 ohm-cm, thử kín thay cho kiểm tra. Chu kỳ thử kín là:',
  same('5 years'), [same('10 years'), same('2.5 years'), same('7.5 years')], '2.000–10.000 → 10 năm; không CP → một nửa = 5 năm.', '§9.2.6, Table 4', book='open', diff=2)
q('M3.4', 'buried', 'Buried piping WITH effective CP in soil of 12,000 ohm-cm is leak tested as an alternative. The interval is:',
  'Ống chôn CÓ CP hiệu quả, đất 12.000 ohm-cm, thử kín thay thế. Chu kỳ là:',
  same('15 years'), [same('7.5 years'), same('10 years'), same('5 years')], '> 10.000 → 15 năm, có CP → giữ nguyên.', '§9.2.6, Table 4', book='open', diff=2)
q('M3.4', 'buried', 'The alternative leak test of buried piping is performed with liquid at a pressure of at least:', 'Thử kín thay thế cho ống chôn bằng chất lỏng ở áp suất ít nhất:',
  ('10 % greater than the maximum operating pressure', 'lớn hơn 10 % áp suất vận hành tối đa'), [('1.5 times the design pressure', '1,5 lần áp suất thiết kế'), ('the MAWP', 'bằng MAWP'), ('25 % greater than the normal operating pressure', 'lớn hơn 25 % áp suất vận hành bình thường')],
  '§9.2.6.', '§9.2.6')
q('M3.4', 'buried', 'The buried piping leak test should be held for 8 hours; the pressure is noted and the line repressurized if necessary after:',
  'Thử kín ống chôn giữ 8 giờ; áp suất được ghi và bơm lại nếu cần sau:',
  same('4 hours'), [same('1 hour'), same('2 hours'), same('6 hours')], '§9.2.6.', '§9.2.6', diff=2)
q('M3.4', 'buried', 'During the remainder of the buried piping leak test, the piping should be inspected if the pressure decreases more than:', 'Trong thời gian còn lại của thử kín ống chôn, cần kiểm tra ống nếu áp giảm hơn:',
  same('5 %'), [same('2 %'), same('10 %'), same('1 %')], '§9.2.6.', '§9.2.6', diff=2)
q('M3.4', 'buried', 'Buried piping inspected periodically by excavation shall be inspected in lengths of:', 'Ống chôn kiểm tra định kỳ bằng đào phải kiểm tra từng đoạn dài:',
  same('6 ft to 8 ft (2.0 m to 2.5 m)'), [same('3 ft to 4 ft (1.0 m to 1.2 m)'), same('10 ft to 12 ft (3 m to 3.7 m)'), same('20 ft (6 m) minimum')], '§9.2.5.', '§9.2.5', diff=1)
q('M3.4', 'buried', 'If the average wall thickness of excavated buried piping is at or below the minimum required thickness, it shall be:', 'Nếu chiều dày trung bình của ống chôn đào lên bằng hoặc dưới chiều dày yêu cầu tối thiểu thì phải:',
  ('repaired or replaced', 'sửa hoặc thay'), [('recoated and reburied', 'bọc lại và lấp lại'), ('rerated to a lower MAWP without review', 'giảm MAWP mà không cần xem xét'), ('leak tested at half interval', 'thử kín với nửa chu kỳ')],
  '§9.2.5.', '§9.2.5')
q('M3.4', 'buried', 'For buried piping inside a casing, the inspector should verify all EXCEPT:', 'Với ống chôn nằm trong ống lồng, inspector cần xác nhận các điều sau, NGOẠI TRỪ:',
  ('the casing is electrically bonded to the carrier pipe', 'ống lồng được nối điện với ống chịu áp'),
  [('both casing ends extend beyond the soil surface', 'hai đầu ống lồng nhô trên mặt đất'), ('the carrier pipe is properly coated and wrapped', 'ống chịu áp được bọc và quấn đúng'), ('the casing ends are sealed if not self-draining', 'đầu ống lồng được bịt nếu không tự thoát nước')],
  '§9.2.5: không có tiếp xúc kim loại hay điện phân.', '§9.2.5', diff=2)
q('M3.4', 'buried', 'Bolted clamps used on buried piping:', 'Kẹp bu lông dùng trên ống chôn:',
  ('are considered temporary; location and date shall be logged', 'coi là tạm; phải ghi vị trí và ngày lắp'), [('are permanent if coated', 'là vĩnh viễn nếu được bọc'), ('need no records if the line is under cathodic protection', 'không cần hồ sơ nếu ống có bảo vệ catốt'), ('are preferred over welded repairs', 'được ưu tiên hơn sửa bằng hàn')],
  '§9.3.2.', '§9.3.2')
q('M3.4', 'buried', 'Coating repairs on buried piping may be tested with:', 'Lớp bọc sửa trên ống chôn có thể được thử bằng:',
  ('a high-voltage holiday detector', 'máy dò lỗ hổng điện áp cao'), [('a calibrated ultrasonic thickness gauge', 'máy đo chiều dày siêu âm đã hiệu chuẩn'), ('a magnetic particle yoke', 'gông từ tính'), ('a soil resistivity meter', 'máy đo điện trở suất đất')],
  '§9.3.1.', '§9.3.1')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
