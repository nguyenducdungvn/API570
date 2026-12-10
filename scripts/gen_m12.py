#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M12 (ASME PCC-2–2022, các Article thuộc BOK API 570) -> content/certs/api570/questions/M12.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m12.py
"""
import json, os, random

random.seed(5712)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M12.json')
Q = []
R = "ASME PCC-2–2022"


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='V', verify=False):
    pos = len(Q) % 4
    ds, seen = [], {correct[0]}
    for x in distract:
        if x[0] not in seen: ds.append(x); seen.add(x[0])
    ds = ds[:3]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    assert len(set(o[0] for o in opts)) == 4, stem
    Q.append({'id': f'M12-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': verify})


def same(x):
    return (x, x)


def q(lesson, topic, stem, stem_vi, c, d, ex, ref, book='open', diff=1, v=False):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R} {ref}', book=book, diff=diff, verify=v)





# ---------- M12.1 Art. 101 + 201 ----------
L = 'M12.1'
q(L, 'scope', 'ASME PCC-2 provides methods for repair of equipment and piping:', 'ASME PCC-2 nêu phương pháp sửa thiết bị và đường ống:',
  ('after it has been placed in service', 'sau khi đã đưa vào vận hành'), [('during original shop fabrication by the manufacturer', 'trong lúc nhà chế tạo gia công ban đầu ở xưởng'), ('only before the first hydrotest', 'chỉ trước lần thử thủy lực đầu tiên'), ('only for nuclear components', 'chỉ cho chi tiết hạt nhân')],
  '101-1: sửa chữa sau khi đã đưa vào vận hành.', 'Art. 101-1', book='closed')
q(L, 'scope', 'Which subject is NOT addressed by PCC-2?', 'Nội dung nào PCC-2 KHÔNG đề cập?',
  ('methods of inspection and flaw evaluation', 'phương pháp kiểm tra và đánh giá khuyết tật'), [('design of repair methods for pressure equipment', 'thiết kế phương pháp sửa chữa thiết bị áp lực'), ('fabrication of repairs', 'chế tạo khi sửa chữa'), ('examination and testing of repairs', 'kiểm tra và thử sau sửa chữa')],
  '101-1: PCC-2 không nêu cách kiểm tra, đánh giá khuyết tật; việc đó thuộc bộ luật sau xây dựng khác.', 'Art. 101-1', book='closed')
q(L, 'scope', 'PCC-2 Part 4 covers:', 'Part 4 của PCC-2 bao gồm:',
  ('nonmetallic and bonded repairs', 'sửa phi kim và dán keo'), [('welded repairs', 'sửa bằng hàn'), ('mechanical repairs', 'sửa cơ khí'), ('examination and testing', 'kiểm tra và thử nghiệm')],
  '101-2: Part 2 hàn, Part 3 cơ khí, Part 4 phi kim, Part 5 kiểm tra và thử.', 'Art. 101-2', book='closed')
q(L, 'scope', 'Which Part of PCC-2 applies to all Articles?', 'Phần nào của PCC-2 áp dụng cho mọi Article?',
  same('Part 1'), [same('Part 2'), same('Part 3'), same('Part 5')], '101-3.6: các Article độc lập nhưng Part 1 áp dụng cho tất cả.', 'Art. 101-2, 101-3.6', book='closed')
q(L, 'term', 'In PCC-2, "should" indicates:', 'Trong PCC-2, "should" nghĩa là:',
  ('a recommended good practice, not mandatory', 'thực hành tốt được khuyên, không bắt buộc'), [('an essential action that cannot be omitted', 'hành động thiết yếu không được bỏ'), ('a jurisdictional legal requirement', 'yêu cầu pháp lý của cơ quan quản lý'), ('an action prohibited in all cases', 'hành động bị cấm trong mọi trường hợp')],
  '101-3.2: shall bắt buộc; should khuyến nghị; may cho phép.', 'Art. 101-3.2', book='closed')
q(L, 'term', 'Weld buildup, as defined in PCC-2, deposits weld metal that is:', 'Weld buildup theo PCC-2 là đắp kim loại hàn:',
  ('of the same composition as the base metal', 'cùng thành phần với kim loại gốc'), [('of a corrosion-resistant alloy unlike the base', 'hợp kim chống ăn mòn khác kim loại gốc'), ('always austenitic stainless steel', 'luôn là thép không gỉ austenit'), ('nonmetallic epoxy filler', 'chất độn epoxy phi kim')],
  '101-3.2.2: buildup cùng thành phần để phục hồi chiều dày; overlay khác thành phần.', 'Art. 101-3.2.2', book='closed')
q(L, 'term', 'A tightness test is performed to:', 'Thử kín (tightness test) để:',
  ('confirm leak tightness before process fluid is introduced', 'xác nhận kín trước khi đưa môi chất vào'), [('verify the structural integrity of a new or altered design', 'xác nhận toàn vẹn kết cấu thiết kế mới hoặc cải tạo'), ('provide mechanical stress relief to welds', 'khử ứng suất cơ học cho mối hàn'), ('detect leaks using the process fluid at start-up', 'tìm rò bằng chính môi chất khi khởi động')],
  '101-3.2.2: tightness test trước khi đưa môi chất; in-service leak test dùng môi chất khi khởi động.', 'Art. 101-3.2.2', book='closed')
q(L, 'life', 'Regarding repair life, PCC-2:', 'Về tuổi thọ sửa chữa, PCC-2:',
  ('does not classify repairs as permanent or temporary', 'không phân loại sửa chữa là lâu dài hay tạm thời'), [('classifies all welded repairs as permanent', 'coi mọi sửa chữa hàn là lâu dài'), ('limits mechanical clamps to one year', 'giới hạn kẹp cơ khí một năm'), ('requires a 5-year inspection of each repair', 'yêu cầu kiểm mỗi sửa chữa 5 năm một lần')],
  '101-3.7: không phân loại; nêu yếu tố kỹ thuật trong từng Article.', 'Art. 101-3.7', book='closed')
q(L, 'admin', 'Which is given by PCC-2 as an example of a post-construction code?', 'Ví dụ nào là bộ luật sau xây dựng theo PCC-2?',
  same('API 570'), [same('ASME B31.3'), same('ASME Section VIII'), same('ASME B16.5')], '101-3.3: NB-23, API 510, API 570, API 653.', 'Art. 101-3.3', book='closed')
for tpl, rad in [(0.75, '3 in.'), (1.25, '6 in.'), (0.5, '3 in.'), (2.0, '6 in.')]:
    q(L, 'insert', f'A rectangular insert plate {tpl} in. thick has corners rounded to a minimum radius of:', f'Tấm chèn chữ nhật dày {tpl} in. phải bo góc bán kính tối thiểu:',
      same(rad), [same(x) for x in ['1 in.', '2 in.', '3 in.', '6 in.', '12 in.'] if x != rad], '201-3: 1/2–1 in. → 3 in.; > 1 in. → 6 in.', 'Art. 201-3', diff=2)
for t in [0.5, 1.0, 1.5]:
    v = min(12 * t, 15)
    q(L, 'insert', f'For a carbon steel insert not PWHT\'d, base thickness t = {t} in., the minimum insert dimension is:', f'Tấm chèn thép cacbon không PWHT, t = {t} in., kích thước tối thiểu là:',
      same(f'{v:g} in.'), [same(f'{x:g} in.') for x in [12 * t + 3, 6 * t, 18, 24] if abs(x - v) > 0.01], f'201-3: nhỏ hơn của 12t ({12*t:g}) và 15 in.', 'Art. 201-3', diff=2)
for tw, sp in [(0.375, 6), (0.75, 10), (1.5, 12), (2.0, 16)]:
    q(L, 'insert', f'Non-PWHT insert weld, thicker weld tw = {tw} in., normal NDE. Minimum spacing to other welds:', f'Mối hàn tấm chèn không PWHT, tw = {tw} in., NDE thường. Khoảng cách tối thiểu tới mối hàn khác:',
      same(f'{sp:g} in.'), [same(f'{x:g} in.') for x in [2 * tw, 4, 6, 8, 10, 12, 20] if abs(x - sp) > 0.01], '201-3: tw ≤ 1/2 in. → 6 in.; lớn hơn → max(10 in., 8tw).', 'Art. 201-3', diff=2)
q(L, 'insert', 'Spacing between insert welds and other welds that have been stress relieved may be reduced to:', 'Khoảng cách giữa mối hàn tấm chèn và mối hàn khác khi đã khử ứng suất có thể giảm còn:',
  same('2tw'), [same('8tw'), same('4tw'), same('6 in.')], '201-3: đã khử ứng suất → 2tw.', 'Art. 201-3', diff=2)
q(L, 'insert', 'Cold forming of a carbon steel insert requires heat treatment when extreme fiber elongation exceeds:', 'Tạo hình nguội tấm chèn thép cacbon phải nhiệt luyện khi độ giãn dài thớ ngoài vượt:',
  same('5 %'), [same('3 %'), same('10 %'), same('15 %')], '201-4: > 5 %.', 'Art. 201-4')
q(L, 'insert', 'When insert welds must intersect existing welds, the preferred angle is at least:', 'Khi mối hàn tấm chèn buộc phải giao mối hàn cũ, góc giao tối thiểu là:',
  same('30°'), [same('15°'), same('45°'), same('60°')], '201-3: ≥ 30° hoặc kiểu doghouse 90°.', 'Art. 201-3')
q(L, 'insert', 'For a one-sided insert weld, the root pass should be made by:', 'Mối hàn tấm chèn hàn một phía, lớp chân nên hàn bằng:',
  ('GTAW', 'GTAW'), [('short-circuit GMAW', 'GMAW ngắn mạch'), ('oxyfuel welding', 'hàn khí'), ('submerged arc welding', 'hàn hồ quang chìm')], '201-4: GTAW lớp chân, không dùng GMAW ngắn mạch.', 'Art. 201-4')

# ---------- M12.2 Art. 206 + 212 ----------
L = 'M12.2'
q(L, 'sleeve', 'A Type A sleeve:', 'Ống bọc Type A:',
  ('has unwelded ends and does not contain pressure', 'không hàn đầu và không chứa áp'), [('has fillet-welded ends and contains full line pressure', 'hàn góc đầu và chứa toàn bộ áp đường ống'), ('is used for leaking defects only', 'chỉ dùng cho khuyết tật đang rò'), ('must be made of stainless steel', 'phải bằng thép không gỉ')],
  '206-1: Type A chỉ gia cường, không hàn đầu.', 'Art. 206-1', book='closed')
q(L, 'sleeve', 'Which defect may be repaired with a Type B sleeve but NOT a Type A sleeve?', 'Khuyết tật nào sửa được bằng Type B nhưng KHÔNG bằng Type A?',
  ('a leaking defect', 'khuyết tật đang rò'), [('a shallow dent', 'vết móp nông'), ('external corrosion not leaking', 'ăn mòn ngoài chưa rò'), ('a gouge after grinding', 'vết khoét sau khi mài')], '206-1: Type B chứa áp, sửa được rò.', 'Art. 206-1')
for tp in [0.25, 0.375, 0.5]:
    v = 2 / 3 * tp
    q(L, 'sleeve', f'Carrier pipe nominal wall {tp} in. Minimum Type A sleeve thickness:', f'Ống mang dày danh định {tp} in. Chiều dày tối thiểu ống bọc Type A:',
      same(f'{v:.3f} in.'), [same(f'{x:.3f} in.') for x in [tp, tp / 2, 1.4 * tp]], '206-3: ≥ 2/3 chiều dày ống mang.', 'Art. 206-3', diff=2)
q(L, 'sleeve', 'Longitudinal seam joint efficiency for a Type B sleeve without 100 % UT:', 'Hệ số mối hàn dọc ống bọc Type B khi không 100 % UT:',
  same('0.8'), [same('0.6'), same('0.85'), same('1.0')], '206-3: 0,8; 1,0 nếu 100 % UT.', 'Art. 206-3')
for L_ in [1, 3, 6]:
    v = max(4, L_ + 4)
    q(L, 'sleeve', f'A defect is {L_} in. long axially. Minimum sleeve length:', f'Khuyết tật dài {L_} in. theo trục. Chiều dài ống bọc tối thiểu:',
      same(f'{v:g} in.'), [same(f'{x:g} in.') for x in [L_ + 2, L_ + 1, v + 4, 2 * L_ + 6] if x != v], '206-3: ≥ 4 in. và vượt mỗi phía ≥ 2 in.', 'Art. 206-3', diff=2)
q(L, 'sleeve', 'Maximum radial gap between sleeve and carrier pipe:', 'Khe hở hướng kính tối đa giữa ống bọc và ống mang:',
  same('3/32 in.'), [same('1/16 in.'), same('3/16 in.'), same('1/4 in.')], '206-4.', 'Art. 206-4')
q(L, 'sleeve', 'During in-service sleeve welding the line pressure is typically reduced to:', 'Khi hàn ống bọc đang vận hành, áp thường giảm còn:',
  ('50 % to 80 % of operating pressure', '50 % tới 80 % áp vận hành'), [('10 % to 30 % of operating pressure', '10 % tới 30 % áp vận hành'), ('zero, with the line drained', 'bằng không, xả cạn đường ống'), ('110 % of operating pressure', '110 % áp vận hành')], '206-4 (theo API RP 2201).', 'Art. 206-4')
q(L, 'sleeve', 'For in-service sleeve welds with high hydrogen cracking risk, final NDE should be delayed at least:', 'Mối hàn ống bọc khi vận hành, nguy cơ nứt hydro cao, NDE cuối nên chờ ít nhất:',
  same('48 h'), [same('4 h'), same('12 h'), same('24 h')], '206-5: 24 h thường; 48 h khi hàn đang vận hành nguy cơ hydro cao.', 'Art. 206-5', diff=2)
q(L, 'patch', 'Fillet welded patches per Art. 212 are limited to design temperatures not exceeding:', 'Miếng vá hàn góc theo Art. 212 giới hạn nhiệt độ thiết kế tối đa:',
  same('650 °F'), [same('450 °F'), same('800 °F'), same('1 000 °F')], '212-2.', 'Art. 212-2')
q(L, 'patch', 'A patch plate must overlap sound base metal by at least:', 'Miếng vá phải chồng lên kim loại lành ít nhất:',
  same('1 in.'), [same('1/2 in.'), same('2 in.'), same('3 in.')], '212-3.', 'Art. 212-3')
q(L, 'patch', 'Joint efficiency used for the patch fillet weld allowable load FA is:', 'Hệ số mối hàn dùng cho tải cho phép mối hàn góc miếng vá FA là:',
  same('0.55'), [same('0.45'), same('0.70'), same('0.85')], '212-3: FA = wmin·E·Sa, E = 0,55.', 'Art. 212-3')
for P, Do, t in [(300, 16, 0.375), (500, 12.75, 0.5), (150, 24, 0.25)]:
    Dm = Do - t; v = P * Dm / 2
    q(L, 'patch', f'P = {P} psi, Do = {Do} in., shell t = {t} in. Circumferential load on the patch weld Fcp = P·Dm/2 is about:', f'P = {P} psi, Do = {Do} in., vỏ t = {t} in. Tải chu vi trên mối hàn Fcp = P·Dm/2 khoảng:',
      same(f'{v:,.0f} lb/in.'), [same(f'{x:,.0f} lb/in.') for x in [v / 2, P * Do, 1.5 * v]], f'Dm = Do − t = {Dm:g}; Fcp = {v:,.0f}.', 'Art. 212-3', diff=3)
for Do, t in [(16, 0.375), (24, 0.5), (10.75, 0.365)]:
    Rm = (Do - t) / 2; v = 2 * (Rm * t) ** 0.5
    q(L, 'patch', f'Do = {Do} in., t = {t} in. Minimum patch setback Lmin = 2√(Rm·t) is about:', f'Do = {Do} in., t = {t} in. Khoảng lùi tối thiểu Lmin = 2√(Rm·t) khoảng:',
      same(f'{v:.2f} in.'), [same(f'{x:.2f} in.') for x in [v / 2, (Rm * t) ** 0.5 * 4, 2 * (Do / 2 * t * 4) ** 0.5]], f'Rm = {Rm:.3f}; Lmin = {v:.2f} in.', 'Art. 212-3', diff=3)
q(L, 'patch', 'Patch fit-up gap exceeding which value requires the weld size to be increased by the gap?', 'Khe lắp miếng vá từ giá trị nào phải tăng kích thước mối hàn bằng khe?',
  same('1/16 in.'), [same('1/32 in.'), same('1/8 in.'), same('3/16 in.')], '212-4: khe tối đa 3/16 in.; ≥ 1/16 in. thì tính lại.', 'Art. 212-4', diff=2)

# ---------- M12.3 Art. 209 + 211 + 304 ----------
L = 'M12.3'
q(L, 'pwht', 'Which is NOT a purpose of PWHT of ferritic welds listed in Art. 209?', 'Điều nào KHÔNG phải mục đích PWHT mối hàn ferit theo Art. 209?',
  ('increasing the weld metal tensile strength', 'tăng bền kéo kim loại hàn'), [('reducing residual stress', 'giảm ứng suất dư'), ('tempering to reduce hardness', 'ram để giảm độ cứng'), ('diffusing hydrogen', 'khuếch tán hydro')], '209-1.2.', 'Art. 209-1.2', book='closed')
q(L, 'pwht', 'PWHT temperatures are selected to be:', 'Nhiệt độ PWHT được chọn:',
  ('below the lower critical transformation temperature', 'dưới nhiệt độ chuyển biến tới hạn dưới'), [('above the upper critical transformation temperature', 'trên nhiệt độ chuyển biến tới hạn trên'), ('equal to the solution annealing temperature', 'bằng nhiệt độ ủ hoà tan'), ('at the melting range of the weld metal', 'ở khoảng nóng chảy kim loại hàn')], '209-1.2(b).', 'Art. 209-1.2')
q(L, 'pwht', 'A common alternative welding technique to PWHT is:', 'Kỹ thuật hàn thay PWHT phổ biến là:',
  ('temper bead welding', 'hàn lớp ủ'), [('stringer beads with no preheat', 'đường hàn thẳng không gia nhiệt'), ('short-circuit GMAW', 'GMAW ngắn mạch'), ('peening of the root pass', 'búa gõ lớp chân')], '209-4.2.1.', 'Art. 209-4.2')
q(L, 'pwht', 'Without code rules, controlled deposition welding rules may be taken from ASME Section IX:', 'Khi không có bộ luật, quy tắc hàn lắng đọng có kiểm soát lấy từ Section IX:',
  same('QW-290'), [same('QW-451'), same('QW-200'), same('QW-322')], '209-4.2.3: API 510 §7.2.3, QW-290, NB-23 Part 3.', 'Art. 209-4.2.3', diff=2)
q(L, 'pwht', 'B31.3 PWHT requirements are listed in Table 209-4.1-1 under:', 'Yêu cầu PWHT của B31.3 trong Table 209-4.1-1 nằm ở:',
  ('§331.2.2 and Table 331.1.1', '§331.2.2 và Table 331.1.1'), [('§345 and Table 345.1', '§345 và Table 345.1'), ('§328.5 and Table 328.1', '§328.5 và Table 328.1'), ('§341.3 and Table 341.3.2', '§341.3 và Table 341.3.2')], 'Table 209-4.1-1.', 'Art. 209 Table 209-4.1-1', diff=2)
q(L, 'pwht', 'Alternatives to PWHT for amine or caustic SCC service must be:', 'Cách thay PWHT trong môi trường SCC amin, xút phải:',
  ('evaluated and found acceptable before use', 'được đánh giá và chấp nhận trước khi dùng'), [('avoided only above 400 °F', 'chỉ tránh trên 400 °F'), ('accepted without further evaluation if preheat is raised', 'được chấp nhận không cần đánh giá nếu tăng gia nhiệt'), ('verified by hydrotest only', 'chỉ xác nhận bằng thử thủy lực')], '209-2.5.', 'Art. 209-2.5')
q(L, 'overlay', 'Minimum total depth of weld overlay or back cladding, unless otherwise specified:', 'Tổng chiều dày tối thiểu lớp đắp hoặc back clad, trừ khi quy định khác:',
  same('1/8 in. (3 mm)'), [same('1/16 in. (1.5 mm)'), same('3/16 in. (5 mm)'), same('1/4 in. (6 mm)')], '211-3.3.', 'Art. 211-3.3')
q(L, 'overlay', 'The number of production overlay layers shall be:', 'Số lớp đắp sản xuất phải:',
  ('not less than the number qualified', 'không ít hơn số lớp đã chứng nhận'), [('exactly one layer in all cases', 'đúng một lớp trong mọi trường hợp'), ('no more than the number qualified', 'không nhiều hơn số lớp chứng nhận'), ('at least three layers', 'ít nhất ba lớp')], '211-3.2.', 'Art. 211-3.2')
q(L, 'overlay', 'Before back cladding a butt joint, cladding is stripped back from the plate edge at least:', 'Trước khi back clad mối giáp mép, bóc lớp phủ lùi khỏi mép tấm ít nhất:',
  same('1/4 in. (6 mm)'), [same('1/16 in. (1.5 mm)'), same('1/8 in. (3 mm)'), same('1/2 in. (13 mm)')], '211-4.4.2.', 'Art. 211-4.4.2', diff=2)
q(L, 'overlay', 'Typical filler sequence for stainless overlay on carbon steel:', 'Trình tự que đắp thép không gỉ lên thép cacbon điển hình:',
  ('Type 309 followed by Type 308', 'Type 309 rồi Type 308'), [('Type 308 followed by Type 309', 'Type 308 rồi Type 309'), ('Type 410 followed by Type 304', 'Type 410 rồi Type 304'), ('E7018 followed by Type 316', 'E7018 rồi Type 316')], '211-3.6.', 'Art. 211-3.6')
for typ, fn in [('316L', '4 to 10'), ('347', '3 to 10'), ('304', '4 to 10')]:
    q(L, 'overlay', f'Suggested ferrite number range for Type {typ} overlay at the effective depth:', f'Dải số ferrite khuyến nghị cho lớp đắp Type {typ} ở độ sâu hiệu dụng:',
      same(f'FN {fn}'), [same(f'FN {x}') for x in ['4 to 10', '3 to 10', '0 to 3', '8 to 20', '10 to 15'] if x != fn], '211-6.3.', 'Art. 211-6.3', diff=2)
q(L, 'overlay', 'In a ferricyanide test of Ni-Cu overlay, free iron is indicated by:', 'Thử ferricyanide lớp đắp Ni-Cu, có sắt tự do khi:',
  ('a definite blue color within 2 min', 'xuất hiện màu xanh rõ trong 2 phút'), [('a light pink tint after 10 min', 'màu hồng nhạt sau 10 phút'), ('a white precipitate within 5 min', 'kết tủa trắng trong 5 phút'), ('any color after 30 min', 'bất kỳ màu nào sau 30 phút')], '211-6.5.', 'Art. 211-6.5', diff=2)
q(L, 'overlay', 'After removing damaged stainless overlay from carbon steel, complete removal is verified by:', 'Sau khi bỏ lớp đắp inox hỏng trên thép cacbon, xác nhận đã sạch bằng:',
  ('copper sulfate solution testing', 'thử dung dịch đồng sunfat'), [('ferricyanide testing', 'thử ferricyanide'), ('ferrite gauge readings', 'đo bằng máy ferrite'), ('hardness testing', 'thử độ cứng')], '211-5.2 (ASTM A380).', 'Art. 211-5.2')
q(L, 'overlay', 'For Cr-Mo base metal, final PWHT may be done after the first overlay layer reaches:', 'Với kim loại gốc Cr-Mo, có thể PWHT cuối sau khi lớp đắp đầu đạt:',
  same('3/16 in. (5 mm)'), [same('1/16 in. (1.5 mm)'), same('1/8 in. (3 mm)'), same('3/8 in. (10 mm)')], '211-4.7.3.', 'Art. 211-4.7.3', diff=3)
for n20, n8 in [(1, 3), (2, 0), (0, 4)]:
    tot = 20 * n20 + 8 * n8; v = -(-tot // 24)
    q(L, 'overlay', f'Back-clad seams by one procedure: {n20} × 20 in. manway and {n8} × 8 in. nozzles. Recommended chemistry samples:', f'Back clad cùng quy trình: {n20} manway 20 in. và {n8} vòi 8 in. Số mẫu hoá học khuyến nghị:',
      same(str(v)), [same(str(x)) for x in [v + 1, v + 2, max(v - 1, 0), v + 3] if x != v], f'211-6.1.3: 1 mẫu cho mỗi 24 inch-đường kính; tổng {tot} → {v}.', 'Art. 211-6.1.3', diff=3)
q(L, 'excav', 'If a flaw is removed and remaining thickness exceeds the minimum (with future CA), the cavity may be:', 'Nếu đã bỏ khuyết tật và chiều dày còn lại lớn hơn tối thiểu (trừ dư ăn mòn), hốc có thể:',
  ('blended to a 3:1 slope and left as-is', 'vát êm 3:1 và để nguyên'), [('filled with epoxy and returned to service', 'điền epoxy và đưa vào vận hành'), ('left with sharp edges for monitoring', 'để mép sắc để theo dõi'), ('covered with a Type A sleeve only', 'chỉ bọc bằng ống Type A')], '304-3.1.', 'Art. 304-3.1')
q(L, 'excav', 'After thermal gouging, before final inspection and welding, remove mechanically an extra:', 'Sau xẻ rãnh nhiệt, trước kiểm tra cuối và hàn, phải mài thêm:',
  same('1/16 in. (1.5 mm)'), [same('1/32 in. (0.8 mm)'), same('1/8 in. (3 mm)'), same('1/4 in. (6 mm)')], '304-3.3.', 'Art. 304-3.3')
q(L, 'excav', 'Abusive grinding with an overloaded wheel can produce:', 'Mài quá tải đá có thể tạo ra:',
  ('untempered martensite or shallow cracks', 'martensite chưa ram hoặc vết nứt nông'), [('a softened ferrite surface layer', 'lớp ferrite mềm trên bề mặt'), ('improved fatigue strength', 'tăng bền mỏi'), ('compressive residual stresses only', 'chỉ ứng suất dư nén')], '304-2.2.1.', 'Art. 304-2.2.1')
q(L, 'excav', 'Flapping is suitable for:', 'Đĩa nhám lá (flapping) phù hợp để:',
  ('smoothing or polishing superficial blemishes', 'làm nhẵn, đánh bóng vết bề mặt rất nông'), [('removing deep cracks quickly', 'bỏ nhanh vết nứt sâu'), ('preparing deep weld grooves', 'tạo rãnh hàn sâu'), ('removing embedded slag', 'bỏ xỉ ẩn bên trong')], '304-2.5.1.', 'Art. 304-2.5')
q(L, 'excav', 'Lapping is generally suitable only for defects shallower than about:', 'Mài rà (lapping) thường chỉ hợp cho khuyết tật nông hơn khoảng:',
  same('0.002 in. (0.05 mm)'), [same('0.020 in. (0.5 mm)'), same('1/16 in. (1.5 mm)'), same('1/8 in. (3 mm)')], 'Phụ lục 304-I-4.', 'Art. 304 App. 304-I', diff=3)
q(L, 'excav', 'Weld repairs that fully penetrated the wall should generally receive:', 'Sửa hàn xuyên thủng thành nói chung phải:',
  ('a leak test or volumetric examination, or both', 'thử rò hoặc kiểm thể tích, hoặc cả hai'), [('visual examination only', 'chỉ kiểm tra bằng mắt'), ('a hardness survey only', 'chỉ đo độ cứng'), ('no testing if PWHT was done', 'không cần thử nếu đã PWHT')], '304-6.1.', 'Art. 304-6')
q(L, 'excav', 'Before excavating a crack, the crack tips may be:', 'Trước khi đào vết nứt, đầu vết nứt có thể:',
  ('drilled to round them and stop propagation', 'khoan tròn để chặn lan'), [('peened closed so the crack cannot open further', 'búa gõ khép lại để vết nứt không mở thêm'), ('heated to red heat', 'nung đỏ'), ('filled with sealant', 'bơm chất bịt')], '304-4.1.1.', 'Art. 304-4.1.1')

# ---------- M12.4 Art. 210 ----------
L = 'M12.4'
q(L, 'isw', 'The two primary concerns of in-service welding are:', 'Hai mối lo chính khi hàn đang vận hành:',
  ('burn-through and hydrogen cracking', 'cháy thủng và nứt hydro'), [('porosity and slag inclusions', 'rỗ khí và lẫn xỉ'), ('distortion and undercut', 'cong vênh và cháy chân'), ('reheat cracking and sigma phase', 'nứt khi khử ứng suất và pha sigma')], '210-1.', 'Art. 210-1', book='closed')
q(L, 'isw', 'Hydrogen cracking requires all of the following EXCEPT:', 'Nứt hydro cần đủ các điều kiện sau, TRỪ:',
  ('high preheat temperature', 'nhiệt độ gia nhiệt cao'), [('tensile stress', 'ứng suất kéo'), ('hydrogen in the weld', 'hydro trong mối hàn'), ('a susceptible microstructure', 'tổ chức tế vi dễ nứt')], '210-1.', 'Art. 210-1')
q(L, 'isw', 'Article 210 applies to in-service welding onto:', 'Art. 210 áp dụng cho hàn đang vận hành lên:',
  ('carbon steel only', 'chỉ thép cacbon'), [('carbon and Cr-Mo steels', 'thép cacbon và Cr-Mo'), ('austenitic stainless steel', 'thép không gỉ austenit'), ('all ferrous and nonferrous metals', 'mọi kim loại đen và màu')], '210-2.3.', 'Art. 210-2.3', book='closed')
q(L, 'isw', 'Increasing the flow rate during in-service welding mainly increases the risk of:', 'Tăng lưu lượng khi hàn đang vận hành chủ yếu tăng nguy cơ:',
  ('hydrogen cracking', 'nứt hydro'), [('burn-through', 'cháy thủng'), ('lack of fusion at the root', 'không ngấu chân'), ('overheating the contents', 'quá nhiệt môi chất')], '210-2.6: tăng lưu lượng → nguội nhanh → nứt hydro; giảm lưu lượng → cháy thủng.', 'Art. 210-2.6', diff=2)
q(L, 'isw', 'Reducing the flow rate during in-service welding mainly increases the risk of:', 'Giảm lưu lượng khi hàn đang vận hành chủ yếu tăng nguy cơ:',
  ('burn-through', 'cháy thủng'), [('hydrogen cracking', 'nứt hydro'), ('reheat cracking', 'nứt khi khử ứng suất'), ('sensitization', 'nhạy hoá')], '210-2.6.', 'Art. 210-2.6', diff=2)
q(L, 'isw', 'Smaller electrodes (e.g. 2.4 mm) are suggested when wall thickness is less than:', 'Dùng que nhỏ (ví dụ 2,4 mm) khi thành mỏng hơn:',
  same('0.250 in. (6.4 mm)'), [same('0.125 in. (3.2 mm)'), same('0.375 in. (9.5 mm)'), same('0.500 in. (12.7 mm)')], '210-1.', 'Art. 210-1', diff=2)
q(L, 'isw', 'Low-hydrogen SMAW electrodes cited for in-service welding:', 'Que SMAW hydro thấp nêu cho hàn đang vận hành:',
  ('EXX18 or EXX15', 'EXX18 hoặc EXX15'), [('EXX10 or EXX11', 'EXX10 hoặc EXX11'), ('EXX13 or EXX14', 'EXX13 hoặc EXX14'), ('EXX24 or EXX27', 'EXX24 hoặc EXX27')], '210-1.', 'Art. 210-1')
q(L, 'isw', 'Which is NOT one of the three in-service weld types qualified separately?', 'Loại nào KHÔNG thuộc ba loại mối hàn đang vận hành chứng nhận riêng?',
  ('seal weld', 'mối hàn kín'), [('fillet weld', 'mối hàn góc'), ('attachment weld', 'mối hàn gắn nhánh'), ('weld metal buildup', 'đắp kim loại')], '210-4.1.1.1.', 'Art. 210-4.1.1.1')
q(L, 'isw', 'For in-service procedure qualification, wall thickness:', 'Khi chứng nhận quy trình hàn đang vận hành, chiều dày thành:',
  ('is not essential but relates to cooling potential', 'không thiết yếu nhưng liên quan khả năng làm nguội'), [('is essential within ±10 %', 'thiết yếu trong ±10 %'), ('is the only essential variable', 'là biến số thiết yếu duy nhất'), ('must equal the field thickness', 'phải bằng chiều dày ngoài hiện trường')], '210-4.1.1.2 Note.', 'Art. 210-4.1.1.2', diff=2)
q(L, 'isw', 'A decrease in heat input below the qualified range requires:', 'Giảm nhiệt đầu vào dưới dải chứng nhận thì:',
  ('requalification for hydrogen cracking', 'chứng nhận lại về nứt hydro'), [('evaluation of burn-through only', 'chỉ đánh giá cháy thủng'), ('no action if preheat is used', 'không cần gì nếu có gia nhiệt'), ('a hydrotest of the repair', 'thử thủy lực chỗ sửa')], '210-4.1.1.6(b).', 'Art. 210-4.1.1.6', diff=2)
q(L, 'isw', 'An increase in heat input above the qualified range shall be evaluated for:', 'Tăng nhiệt đầu vào vượt dải chứng nhận phải đánh giá:',
  ('burn-through risk', 'nguy cơ cháy thủng'), [('hydrogen cracking risk', 'nguy cơ nứt hydro'), ('reduced toughness only', 'chỉ giảm độ dai'), ('weld metal chemistry', 'hoá học kim loại hàn')], '210-4.1.1.6(a).', 'Art. 210-4.1.1.6', diff=2)
for comp in [(0.20, 1.00, 0.10, 0.05, 0.02, 0.10, 0.15), (0.25, 1.20, 0.05, 0.02, 0.01, 0.05, 0.10), (0.15, 0.90, 0.20, 0.10, 0.00, 0.20, 0.20)]:
    C, Mn, Cr, Mo, V, Ni, Cu = comp
    ce = C + Mn / 6 + (Cr + Mo + V) / 5 + (Ni + Cu) / 15
    q(L, 'ce', f'C {C}, Mn {Mn}, Cr {Cr}, Mo {Mo}, V {V}, Ni {Ni}, Cu {Cu} (%). CE per Art. 210 is about:', f'C {C}, Mn {Mn}, Cr {Cr}, Mo {Mo}, V {V}, Ni {Ni}, Cu {Cu} (%). CE theo Art. 210 khoảng:',
      same(f'{ce:.2f}'), [same(f'{x:.2f}') for x in [C + Mn / 6, ce + 0.08, C + Mn / 4 + (Cr + Mo + V) / 5]], f'CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15 = {ce:.3f}.', 'Art. 210-4.1.1.3', diff=3)
q(L, 'ce', 'A procedure qualified on lower-CE material may be used on higher-CE material when:', 'Quy trình chứng nhận trên CE thấp dùng cho CE cao hơn khi:',
  ('field cooling potential is lower than qualified', 'khả năng làm nguội thực tế thấp hơn lúc chứng nhận'), [('the wall thickness is the same', 'chiều dày thành bằng nhau'), ('the welder is the same', 'cùng thợ hàn'), ('the pipe is depressurized', 'ống đã xả áp')], '210-4.1.1.3.', 'Art. 210-4.1.1.3', diff=3)
q(L, 'test', 'Minimum Vickers hardness indents in the coarse-grained HAZ for in-service procedure qualification:', 'Số vết Vickers tối thiểu ở HAZ hạt thô khi chứng nhận quy trình đang vận hành:',
  ('5 indents, 10 kg load', '5 vết, tải 10 kg'), [('3 indents, 10 kg load', '3 vết, tải 10 kg'), ('5 indents, 1 kg load', '5 vết, tải 1 kg'), ('10 indents, 30 kg load', '10 vết, tải 30 kg')], '210-4.2.1.2.', 'Art. 210-4.2.1.2', diff=2)
q(L, 'test', 'Macro-section undercut must not exceed the lesser of 0.031 in. and:', 'Cháy chân trên mẫu macro không vượt nhỏ hơn của 0,031 in. và:',
  ('10 % of wall thickness', '10 % chiều dày thành'), [('5 % of wall thickness', '5 % chiều dày thành'), ('25 % of wall thickness', '25 % chiều dày thành'), ('1/16 in.', '1/16 in.')], '210-4.2.1.1.', 'Art. 210-4.2.1.1', diff=2)
q(L, 'test', 'In the nick-break test, total pore area shall not exceed what share of the fracture surface?', 'Trong thử nick-break, tổng diện tích rỗ không vượt bao nhiêu phần mặt gãy?',
  same('2 %'), [same('1 %'), same('5 %'), same('10 %')], '210-4.2.1.3.', 'Art. 210-4.2.1.3', diff=2)
q(L, 'test', 'Qualification coupons are commonly cooled internally with:', 'Mẫu chứng nhận thường được làm nguội bên trong bằng:',
  ('flowing water', 'nước chảy'), [('still air', 'không khí tĩnh'), ('nitrogen gas', 'khí nitơ'), ('oil bath', 'bể dầu')], 'Phụ lục 210-1: nước làm nguội nhanh nhất, có thể quá khắt khe.', 'Art. 210 App. 210-1', diff=2)
q(L, 'test', 'When hydrogen cracking is a concern, in-service welds should be examined:', 'Khi lo nứt hydro, mối hàn đang vận hành nên kiểm sau:',
  ('24 h to 72 h after welding', '24 h tới 72 h sau khi hàn'), [('immediately after welding', 'ngay sau khi hàn'), ('within 4 h of welding', 'trong vòng 4 h sau hàn'), ('after one week of service', 'sau một tuần vận hành')], '210-5.2.', 'Art. 210-5.2', diff=2)

# ---------- M12.5 Art. 305 + 306 ----------
L = 'M12.5'
q(L, 'flange', 'After refinishing, a raised face is acceptable if its finished height is at least:', 'Sau gia công lại, mặt nâng chấp nhận được nếu chiều cao còn ít nhất:',
  same('0.031 in. (0.8 mm)'), [same('0.010 in. (0.25 mm)'), same('0.062 in. (1.6 mm)'), same('0.125 in. (3.2 mm)')], '305-3.1.', 'Art. 305-3.1')
q(L, 'flange', 'B16.5 maximum roughness for ring-joint flange facings:', 'Độ nhám tối đa mặt bích rãnh vòng theo B16.5:',
  same('63 µin. (1.6 µm)'), [same('32 µin. (0.8 µm)'), same('125 µin. (3.2 µm)'), same('250 µin. (6.4 µm)')], '305-3.3.2(b).', 'Art. 305-3.3.2', diff=2)
q(L, 'flange', 'B16.5 serrated finish for "other" facings has average roughness of:', 'Mặt rãnh "loại khác" theo B16.5 có độ nhám trung bình:',
  same('125 to 250 µin.'), [same('32 to 63 µin.'), same('63 to 125 µin.'), same('250 to 500 µin.')], '305-3.3.2(c).', 'Art. 305-3.3.2', diff=2)
q(L, 'flange', 'Serrated flange facing per B16.5 has a groove density of:', 'Mặt bích rãnh theo B16.5 có mật độ rãnh:',
  same('45 to 55 grooves/in.'), [same('20 to 30 grooves/in.'), same('30 to 40 grooves/in.'), same('60 to 80 grooves/in.')], '305-3.3.2(c).', 'Art. 305-3.3.2', diff=2)
q(L, 'flange', 'Flange face flatness tolerance guidance is given in:', 'Hướng dẫn dung sai độ phẳng mặt bích nằm ở:',
  ('ASME PCC-1, Nonmandatory Appendix D', 'ASME PCC-1, Phụ lục không bắt buộc D'), [('ASME B16.5, Table 7', 'ASME B16.5, Table 7'), ('API 570, Section 9', 'API 570, Section 9'), ('ASME B31.3, Appendix F', 'ASME B31.3, Phụ lục F')], '305-3.3.1.', 'Art. 305-3.3.1')
q(L, 'flange', 'When a flange repair needs weld buildup and code PWHT, the PWHT is done:', 'Khi sửa bích cần đắp hàn và bộ luật đòi PWHT, PWHT làm:',
  ('before final machining of the face', 'trước khi gia công tinh mặt bích'), [('after final machining of the face', 'sau khi gia công tinh mặt bích'), ('after the flange joint is bolted up', 'sau khi đã siết bu lông mối bích'), ('only if hydrotest fails', 'chỉ khi thử thủy lực không đạt')], '305-4.3.', 'Art. 305-4.3')
q(L, 'flange', 'Converting RTJ to raised face using a dissimilar filler is acceptable without analysis if weld depth is at most:', 'Chuyển RTJ sang mặt nâng bằng vật liệu điền khác loại, không cần phân tích nếu mối hàn sâu tối đa:',
  ('10 % of flange thickness', '10 % chiều dày bích'), [('25 % of flange thickness', '25 % chiều dày bích'), ('50 % of flange thickness', '50 % chiều dày bích'), ('the full groove depth', 'toàn bộ chiều sâu rãnh')], '305-4.5.2.', 'Art. 305-4.5.2', diff=2)
q(L, 'flange', 'After converting a ring joint flange to raised face, the "R" ring number marking shall be:', 'Sau khi chuyển bích RTJ sang mặt nâng, ký hiệu "R" và số rãnh phải:',
  ('removed or defaced', 'xoá hoặc đóng đè'), [('retained for traceability', 'giữ lại để truy xuất'), ('restamped on the hub', 'đóng lại lên cổ bích'), ('painted over in red', 'sơn đè màu đỏ')], '305-4.5.3.', 'Art. 305-4.5.3', book='closed')
q(L, 'flange', 'MT/PT of a repaired flange face is performed per Section VIII Div. 1 Mandatory Appendices:', 'MT/PT mặt bích đã sửa theo Section VIII Div. 1 Phụ lục bắt buộc:',
  same('6 and 8'), [same('2 and 4'), same('4 and 12'), same('7 and 9')], '305-5.2.', 'Art. 305-5.2', diff=3)
q(L, 'clamp', 'A leak clamp may be used over a crack when:', 'Kẹp chặn rò được dùng trên vết nứt khi:',
  ('the crack drivers are eliminated so it will not grow', 'đã loại bỏ nguyên nhân nên nứt không lan'), [('the crack is shorter than 2 in.', 'vết nứt ngắn hơn 2 in.'), ('the line is below 200 °F', 'đường ống dưới 200 °F'), ('sealant is injected directly into the crack opening', 'bơm chất bịt thẳng vào miệng vết nứt')], '306-2.2(a).', 'Art. 306-2.2')
q(L, 'clamp', 'A circumferential crack under a clamp is acceptable if the clamp is:', 'Vết nứt chu vi dưới kẹp chấp nhận được nếu kẹp là:',
  ('structural, designed for full separation', 'kẹp kết cấu, thiết kế cho đứt rời hoàn toàn'), [('nonstructural with extra bolts', 'kẹp không kết cấu thêm bu lông'), ('filled with epoxy only', 'chỉ điền epoxy'), ('longer than 12 in.', 'dài hơn 12 in.')], '306-2.2(c).', 'Art. 306-2.2', diff=2)
q(L, 'clamp', 'Before a mechanical clamp is installed, PCC-2 requires:', 'Trước khi lắp kẹp cơ khí, PCC-2 yêu cầu:',
  ('a risk review', 'đánh giá rủi ro'), [('a full hydrotest of the line', 'thử thủy lực toàn tuyến'), ('PWHT of the damaged area', 'PWHT vùng hỏng'), ('jurisdiction approval in all cases', 'cơ quan quản lý duyệt mọi trường hợp')], '306-2.4.', 'Art. 306-2.4')
q(L, 'clamp', 'For a structural clamp restraining longitudinal forces in toxic service, separation should be prevented by:', 'Kẹp kết cấu giữ lực dọc với môi chất độc, chống tách rời bằng:',
  ('a locking mechanism or strong-back', 'cơ cấu khoá hoặc thanh giằng'), [('friction between clamp and pipe', 'ma sát giữa kẹp và ống'), ('extra sealant injection pressure', 'tăng áp bơm chất bịt'), ('thicker gaskets', 'gioăng dày hơn')], '306-3.9(a).', 'Art. 306-3.9', diff=2)
q(L, 'clamp', 'Which is a new failure mode a clamp may introduce?', 'Cơ chế hỏng mới nào kẹp có thể gây ra?',
  ('dew-point corrosion from a cooler component', 'ăn mòn điểm sương do chi tiết nguội hơn'), [('creep of the clamp gasket only', 'chỉ rão gioăng kẹp'), ('hydrogen blistering of bolts', 'phồng hydro bu lông'), ('graphitization of the clamp', 'graphit hoá kẹp')], '306-3.3.', 'Art. 306-3.3', diff=2)
q(L, 'clamp', 'Large or high-pressure leaks are typically clamped by:', 'Rò lớn hoặc áp cao thường lắp kẹp bằng cách:',
  ('installing loosely to the side then sliding over', 'lắp lỏng bên cạnh rồi trượt vào chỗ rò'), [('placing it directly over the leak before bolting', 'đặt thẳng lên chỗ rò trước khi bắt bu lông'), ('welding the clamp before bolting', 'hàn kẹp trước khi bắt bu lông'), ('depressurizing to zero always', 'luôn xả áp về không')], '306-4.2.', 'Art. 306-4.2')
q(L, 'clamp', 'Vents on clamps installed under water are needed to:', 'Kẹp lắp dưới nước cần lỗ thông hơi để:',
  ('avoid over-pressurizing trapped water', 'tránh nén quá áp nước bị kẹt'), [('allow cathodic protection current', 'cho dòng bảo vệ catốt'), ('cool the clamp bolts', 'làm mát bu lông kẹp'), ('inject inhibitor', 'bơm chất ức chế')], '306-3.10(a).', 'Art. 306-3.10')
q(L, 'clamp', 'After clamp installation, PCC-2 examination requires at least:', 'Sau khi lắp kẹp, kiểm tra theo PCC-2 tối thiểu:',
  ('visual examination for conformance with design', 'kiểm bằng mắt phù hợp thiết kế'), [('100 % radiography of the clamp', 'chụp 100 % kẹp'), ('ultrasonic thickness of bolts', 'đo UT chiều dày bu lông'), ('acoustic emission monitoring', 'giám sát phát xạ âm')], '306-5.2.', 'Art. 306-5.2')

# ---------- M12.6 Art. 501 + 502 ----------
L = 'M12.6'
q(L, 'test', 'Article 501 shall NOT be used for:', 'Art. 501 KHÔNG được dùng cho:',
  ('vacuum testing', 'thử chân không'), [('hydrostatic testing', 'thử thủy lực'), ('pneumatic testing', 'thử khí'), ('tightness testing', 'thử kín')], '501-2(c).', 'Art. 501-2', book='closed')
q(L, 'test', 'Hydrotest metal temperature for pressure vessels should be at least:', 'Nhiệt độ kim loại khi thử thủy lực bình nên ít nhất:',
  ('MDMT + 30 °F (17 °C)', 'MDMT + 30 °F (17 °C)'), [('MDMT + 10 °F (6 °C)', 'MDMT + 10 °F (6 °C)'), ('MDMT + 60 °F (33 °C)', 'MDMT + 60 °F (33 °C)'), ('ambient, regardless of MDMT', 'nhiệt độ môi trường, bất kể MDMT')], '501-6.1(b).', 'Art. 501-6.1', diff=2)
q(L, 'test', 'Piping hydrotests should be performed when ambient temperature is above:', 'Thử thủy lực đường ống khi nhiệt độ môi trường trên:',
  same('35 °F (2 °C)'), [same('0 °F (−18 °C)'), same('50 °F (10 °C)'), same('60 °F (16 °C)')], '501-6.1(c).', 'Art. 501-6.1', diff=2)
q(L, 'test', 'Hydrostatic testing should be used unless:', 'Ưu tiên thử thủy lực trừ khi:',
  ('supports cannot carry the liquid weight', 'gối đỡ không chịu được trọng lượng nước'), [('the system contains flanged joints', 'hệ có mối bích'), ('the design pressure exceeds 500 psi', 'áp thiết kế vượt 500 psi'), ('the piping is carbon steel', 'đường ống là thép cacbon')], '501-3.4.1.', 'Art. 501-3.4.1')
for P, Sat, Sdt in [(400, 20000, 16600), (250, 20000, 20000), (600, 23300, 18100)]:
    v = 1.5 * P * Sat / Sdt
    q(L, 'calc', f'No original code available. Piping design P = {P} psig, Sat = {Sat:,} psi, Sdt = {Sdt:,} psi. Minimum hydrotest pressure:', f'Không có bộ luật gốc. Ống P = {P} psig, Sat = {Sat:,} psi, Sdt = {Sdt:,} psi. Áp thử thủy lực tối thiểu:',
      same(f'{v:,.0f} psig'), [same(f'{x:,.0f} psig') for x in [1.5 * P, 1.3 * P * Sat / Sdt, 1.1 * P] if abs(x - v) > 1] + [same(f'{1.25 * P * Sat / Sdt:,.0f} psig')], f'501-6.1(p): Pt = 1,5 × P × Sat/Sdt = {v:,.0f}.', 'Art. 501-6.1(p)', diff=3)
for M, Sat, Sdt in [(300, 20000, 17100), (150, 20000, 20000)]:
    v = 1.3 * M * Sat / Sdt
    q(L, 'calc', f'Vessel MAWP = {M} psig, Sat = {Sat:,}, Sdt = {Sdt:,} psi, no original code. Hydrotest pressure by eq. (1):', f'Bình MAWP = {M} psig, Sat = {Sat:,}, Sdt = {Sdt:,} psi, không có bộ luật gốc. Áp thử thủy lực theo eq. (1):',
      same(f'{v:,.0f} psig'), [same(f'{x:,.0f} psig') for x in [1.5 * M * Sat / Sdt, 1.1 * M * Sat / Sdt, 1.3 * M + 50] if abs(x - v) > 1], f'501-6.1(n)(1): 1,3 × MAWP × Sat/Sdt = {v:,.0f} (lấy nhỏ hơn với 90 % SMYS).', 'Art. 501-6.1(n)', diff=3)
for Pt in [450, 600, 1200]:
    v = min(Pt + 50, 1.1 * Pt)
    q(L, 'calc', f'Hydrotest pressure {Pt} psig. Maximum set pressure of the test relief device:', f'Áp thử thủy lực {Pt} psig. Áp đặt tối đa của van an toàn khi thử:',
      same(f'{v:,.0f} psig'), [same(f'{x:,.0f} psig') for x in [max(Pt + 50, 1.1 * Pt), Pt + 10, 1.25 * Pt] if abs(x - v) > 1] + [same(f'{Pt + 100:,.0f} psig')], '501-6.1(h): nhỏ hơn của Pt + 50 psi và 110 % Pt.', 'Art. 501-6.1(h)', diff=3)
for Pt in [100, 300]:
    v = max(Pt + 10, 1.1 * Pt)
    q(L, 'calc', f'Pneumatic test pressure {Pt} psig. Maximum relief valve set pressure per 501-6.2(i):', f'Áp thử khí {Pt} psig. Áp đặt tối đa van an toàn theo 501-6.2(i):',
      same(f'{v:,.0f} psig'), [same(f'{x:,.0f} psig') for x in [min(Pt + 10, 1.1 * Pt), Pt + 50, 1.25 * Pt] if abs(x - v) > 1] + [same(f'{Pt + 5:,.0f} psig')], '501-6.2(i): lớn hơn của Pt + 10 psi và 110 % Pt.', 'Art. 501-6.2(i)', diff=3)
q(L, 'test', 'Test water for austenitic stainless systems should have chloride content below:', 'Nước thử cho hệ thép không gỉ austenit có clorua dưới:',
  same('50 ppm'), [same('5 ppm'), same('100 ppm'), same('250 ppm')], '501-6.1(t)(7); súc rửa < 5 ppm.', 'Art. 501-6.1(t)', diff=2)
q(L, 'test', 'After a minimum 10 min hold, hydrotest pressure is reduced before inspection to:', 'Sau khi giữ tối thiểu 10 phút, giảm áp thử trước khi kiểm về:',
  ('the lower of 70 % of test pressure and design pressure', 'thấp hơn của 70 % áp thử và áp thiết kế'), [('50 % of test pressure', '50 % áp thử'), ('the higher of 90 % of test pressure and the vessel MAWP', 'cao hơn của 90 % áp thử và MAWP của bình'), ('atmospheric pressure', 'áp khí quyển')], '501-6.1(t)(8): giảm 30 % hoặc về áp thiết kế, lấy thấp hơn.', 'Art. 501-6.1(t)', diff=2)
q(L, 'test', 'Test water held more than how many days should be treated with inhibitor and biocide?', 'Nước thử giữ hơn bao nhiêu ngày cần ức chế ăn mòn và diệt khuẩn?',
  same('10 days'), [same('3 days'), same('30 days'), same('90 days')], '501-6.1(t)(9)(-a).', 'Art. 501-6.1(t)', diff=2)
q(L, 'test', 'Piping may be tested with a vessel at the vessel test pressure if that is at least what share of the piping test pressure?', 'Ống được thử cùng bình ở áp thử bình nếu áp đó ít nhất bằng bao nhiêu phần áp thử ống?',
  same('77 %'), [same('67 %'), same('87 %'), same('90 %')], '501-6.1(r).', 'Art. 501-6.1(r)', diff=2)
q(L, 'pneu', 'Preferred pneumatic test medium:', 'Môi chất thử khí ưu tiên:',
  ('nitrogen', 'nitơ'), [('plant instrument air of any quality', 'khí điều khiển nhà máy bất kỳ chất lượng'), ('natural gas', 'khí thiên nhiên'), ('steam', 'hơi nước')], '501-6.2(b).', 'Art. 501-6.2', book='closed')
q(L, 'pneu', 'Maximum stored energy of a pneumatically tested system without further measures:', 'Năng lượng tích trữ tối đa của hệ thử khí khi không có biện pháp thêm:',
  same('200,000,000 ft-lb'), [same('6,000,000 ft-lb'), same('20,000,000 ft-lb'), same('2,000,000,000 ft-lb')], '501-6.2(e): 271 000 000 J.', 'Art. 501-6.2(e)', diff=2)
q(L, 'pneu', 'For piping stored energy, the volume for any single failure may be based on a pipe length of:', 'Năng lượng tích trữ đường ống, thể tích cho một lần vỡ tính theo chiều dài ống:',
  same('8 pipe diameters'), [same('2 pipe diameters'), same('20 pipe diameters'), same('100 ft')], '501-6.2(e).', 'Art. 501-6.2(e)', diff=2)
q(L, 'pneu', 'Cast iron components shall not be pneumatically tested unless, among others:', 'Chi tiết gang không được thử khí trừ khi, cùng các điều kiện khác:',
  ('test pressure ≤ MAWP and AE is used', 'áp thử ≤ MAWP và có AE'), [('test pressure ≥ 1.5 × MAWP', 'áp thử ≥ 1,5 × MAWP'), ('the test uses steam', 'thử bằng hơi nước'), ('the part is painted first', 'chi tiết được sơn trước')], '501-6.2(d).', 'Art. 501-6.2(d)', diff=2)
for P in [200, 450]:
    q(L, 'calc', f'Piping design pressure {P} psig, no original code. Pneumatic test pressure:', f'Ống áp thiết kế {P} psig, không có bộ luật gốc. Áp thử khí:',
      same(f'{1.1 * P:,.0f} psig'), [same(f'{x:,.0f} psig') for x in [1.5 * P, 1.25 * P, 1.3 * P]], '501-6.2(l): Pt = 1,1 × P.', 'Art. 501-6.2(l)', diff=2)
for Pg, V in [(100, 500), (150, 2000), (50, 100)]:
    Pat = Pg + 14.7; E = 360 * Pat * V * (1 - (14.7 / Pat) ** 0.286); T = E / 1488617
    q(L, 'calc', f'Pneumatic test at {Pg} psig, volume {V} ft³, air (k = 1.4). Stored energy E is about:', f'Thử khí {Pg} psig, thể tích {V} ft³, không khí (k = 1,4). Năng lượng tích trữ E khoảng:',
      same(f'{E / 1e6:.1f} million ft-lb'), [same(f'{x / 1e6:.1f} million ft-lb') for x in [E / 144, E * 2.5, Pg * 144 * V]], f'E = 360 × Pat × V × [1 − (14,7/Pat)^0,286], Pat = {Pat:.1f} psia → {E:,.0f} ft-lb; TNT = {T:.1f} lb.', 'Art. 501 App. 501-II', diff=3)
for TNT in [10, 50, 200]:
    Rr = 50 * (2 * TNT) ** (1 / 3)
    q(L, 'calc', f'Stored energy above 6,000,000 ft-lb, TNT equivalent {TNT} lb, Rscaled = 50 ft/lb^1/3. Minimum blast distance:', f'Năng lượng trên 6 000 000 ft-lb, đương lượng TNT {TNT} lb, Rscaled = 50 ft/lb^1/3. Khoảng cách sóng nổ tối thiểu:',
      same(f'{Rr:.0f} ft'), [same(f'{x:.0f} ft') for x in [50 * TNT ** (1 / 3), 100, 15 * (2 * TNT) ** (1 / 3)]], f'501-III-1: R = Rscaled × (2·TNT)^(1/3) = {Rr:.0f} ft.', 'Art. 501 App. 501-III', diff=3)
q(L, 'pneu', 'If stored energy is not more than 6,000,000 ft-lb, the minimum personnel distance is:', 'Năng lượng không quá 6 000 000 ft-lb, khoảng cách tối thiểu với người là:',
  same('100 ft (30 m)'), [same('50 ft (15 m)'), same('200 ft (60 m)'), same('300 ft (90 m)')], '501-III-1(a).', 'Art. 501 App. 501-III', diff=2)
q(L, 'pneu', 'First step of a pneumatic test: raise pressure to the lesser of 25 psi and:', 'Bước 1 thử khí: tăng áp tới nhỏ hơn của 25 psi và:',
  ('25 % of test pressure, hold 10 min', '25 % áp thử, giữ 10 phút'), [('50 % of test pressure, hold 3 min', '50 % áp thử, giữ 3 phút'), ('10 % of test pressure, hold 1 min', '10 % áp thử, giữ 1 phút'), ('design pressure, hold 30 min', 'áp thiết kế, giữ 30 phút')], '501-6.2.1 Step 1.', 'Art. 501-6.2.1', diff=2)
q(L, 'tight', 'Tightness test pressure for vessels and piping should not exceed:', 'Áp thử kín cho bình và ống không vượt:',
  ('35 % of design pressure', '35 % áp thiết kế'), [('50 % of design pressure', '50 % áp thiết kế'), ('75 % of design pressure', '75 % áp thiết kế'), ('110 % of design pressure', '110 % áp thiết kế')], '501-6.3(c).', 'Art. 501-6.3', diff=2)
q(L, 'tight', 'Preferred method for a tightness test per Art. 501:', 'Phương pháp thử kín ưu tiên theo Art. 501:',
  ('a B31.3 sensitive leak test', 'thử rò độ nhạy cao theo B31.3'), [('a hydrostatic test at 1.5 P', 'thử thủy lực 1,5 P'), ('acoustic emission only', 'chỉ phát xạ âm'), ('helium mass spectrometer only', 'chỉ khối phổ heli')], '501-6.3(b).', 'Art. 501-6.3', diff=2)
q(L, 'nde', 'Per Art. 502, which repair is typically exempt from pressure testing?', 'Theo Art. 502, sửa chữa nào thường được miễn thử áp?',
  ('a seal weld', 'mối hàn kín'), [('a new nozzle in a vessel', 'vòi mới trên bình'), ('a replaced pipe spool', 'đoạn ống thay mới'), ('a full-penetration insert plate', 'tấm chèn hàn ngấu hoàn toàn')], '502-2.4(b).', 'Art. 502-2.4', diff=2)
q(L, 'nde', 'Welding on flange seating surfaces is typically exempt from pressure testing when replacing by weld less than:', 'Hàn lên mặt tựa bích thường miễn thử áp khi phần thay bằng hàn dưới:',
  ('50 % of axial thickness', '50 % chiều dày dọc trục'), [('10 % of axial thickness', '10 % chiều dày dọc trục'), ('25 % of axial thickness', '25 % chiều dày dọc trục'), ('75 % of axial thickness', '75 % chiều dày dọc trục')], '502-2.4(e).', 'Art. 502-2.4', diff=2)
q(L, 'nde', 'Tube-to-tubesheet welds are typically exempt when the number of tubes replaced is less than:', 'Hàn ống–mặt sàng thường miễn thử khi số ống thay dưới:',
  ('10 % of the total tubes', '10 % tổng số ống'), [('5 % of the total tubes', '5 % tổng số ống'), ('25 % of the total tubes', '25 % tổng số ống'), ('50 % of the total tubes', '50 % tổng số ống')], '502-2.4(f).', 'Art. 502-2.4', diff=2)
q(L, 'nde', 'Repeated hydrotests of in-service equipment above working pressure may cause:', 'Thử thủy lực lặp lại trên áp làm việc cho thiết bị đang vận hành có thể gây:',
  ('brittle fracture of embrittled material', 'gãy giòn vật liệu đã giòn hoá'), [('improved fracture toughness of the base metal', 'tăng độ dai phá huỷ của kim loại gốc'), ('complete stress relief', 'khử hoàn toàn ứng suất'), ('removal of all crack-like flaws', 'loại bỏ mọi khuyết tật dạng nứt')], '502-1.7.', 'Art. 502-1.7')
q(L, 'nde', 'Which is a volumetric NDE method listed as an alternative in Art. 502?', 'Phương pháp NDE thể tích nào được nêu làm thay thế trong Art. 502?',
  ('TOFD ultrasonics', 'siêu âm TOFD'), [('magnetic flux leakage', 'rò từ thông'), ('eddy current', 'dòng xoáy'), ('liquid penetrant', 'thẩm thấu chất lỏng')], '502-1.6.1.', 'Art. 502-1.6')
q(L, 'nde', 'The type and amount of NDE in lieu of pressure testing is decided by:', 'Loại và lượng NDE thay thử áp do ai quyết định:',
  ('the owner-user, based on risk', 'chủ sở hữu, dựa trên rủi ro'), [('the NDE technician on site', 'kỹ thuật viên NDE tại hiện trường'), ('the welding inspector alone, based on code', 'chỉ thanh tra hàn, dựa trên bộ luật'), ('the original manufacturer', 'nhà chế tạo ban đầu')], '502-5.', 'Art. 502-5')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
