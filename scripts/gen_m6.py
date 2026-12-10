#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M6 (ASME BPVC Section IX-2023, đã đối chiếu 2025) -> content/certs/api570/questions/M6.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m6.py
"""
import json, os, random

random.seed(5706)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M6.json')
Q = []
R = 'ASME IX-2023'


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='II'):
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    Q.append({'id': f'M6-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': False})


def same(x):
    return (x, x)


def q(lesson, topic, stem, stem_vi, c, d, ex, ref, book='open', diff=1):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R} {ref}', book=book, diff=diff)


def inch(x):
    s = f'{x:.3f}'.rstrip('0').rstrip('.')
    return s + ' in.'


def vin(x):
    return inch(x).replace('.', ',', 1) if '.' in inch(x)[:-4] else inch(x)

# ---------- M6.1 ----------
q('M6.1', 'docs', 'Which document records the actual variables used to weld a test coupon and the results of the tests?',
  'Tài liệu nào ghi các biến thực tế khi hàn mẫu thử và kết quả thử?',
  ('PQR', 'PQR'), [('WPS', 'WPS'), ('WPQ', 'WPQ'), ('Welding map', 'Sơ đồ mối hàn')],
  'QW-200.2(a): PQR là biên bản các biến đã dùng khi hàn mẫu và kết quả thử.', 'QW-200.2(a)', book='closed')
q('M6.1', 'docs', 'A WPS must reference:', 'WPS phải dẫn chiếu:',
  ('the supporting PQR(s)', 'PQR hỗ trợ'), [('the WPQ of every welder using it', 'WPQ của mọi thợ dùng nó'), ('the radiographic reports of production welds', 'báo cáo RT của mối hàn sản phẩm'), ('the inspector\'s approval stamp', 'dấu duyệt của inspector')],
  'QW-200.1(b): WPS phải dẫn chiếu PQR hỗ trợ.', 'QW-200.1(b)', book='closed')
q('M6.1', 'docs', 'A change to a nonessential variable of a WPS:', 'Thay đổi một biến không cốt yếu của WPS:',
  ('may be made by revising the WPS without requalification', 'được làm bằng sửa WPS, không cần đánh giá lại'),
  [('requires a new PQR', 'cần PQR mới'), ('requires approval of the jurisdiction and the Authorized Inspector', 'cần cơ quan quản lý và thanh tra uỷ quyền duyệt'), ('requires the welders to be requalified', 'cần sát hạch lại thợ')],
  'QW-200.1(c).', 'QW-200.1(c)', book='closed')
q('M6.1', 'docs', 'A change in an essential variable of a WPS requires:', 'Thay đổi biến cốt yếu của WPS đòi hỏi:',
  ('requalification by a new or additional PQR', 'đánh giá lại bằng PQR mới hoặc bổ sung'),
  [('only a revision number on the WPS', 'chỉ tăng số sửa đổi WPS'), ('a note on the existing PQR', 'ghi chú lên PQR hiện có'), ('100 % RT of the next production weld', 'RT 100 % mối hàn sản phẩm kế tiếp')],
  'QW-200.1(c).', 'QW-200.1(c)', book='closed')
q('M6.1', 'docs', 'Which change to a PQR is permitted?', 'Thay đổi nào trên PQR được phép?',
  ('Correcting an incorrect F-Number assigned to the filler metal', 'Sửa F-No. ghi nhầm cho kim loại điền đầy'),
  [('Adding a wider preheat range than was used', 'Thêm dải gia nhiệt rộng hơn đã dùng'), ('Replacing a failed tension result with a retest from another coupon', 'Thay kết quả kéo hỏng bằng mẫu từ coupon khác'), ('Changing the base metal thickness to cover thicker work', 'Sửa chiều dày vật liệu để phủ việc dày hơn')],
  'QW-200.2(c): chỉ được sửa lỗi biên tập (vd. P-No., F-No., A-No. sai) hoặc phụ lục.', 'QW-200.2(c)', diff=2)
q('M6.1', 'docs', 'Who certifies that a PQR is accurate?', 'Ai xác nhận PQR là chính xác?',
  ('The organization; this function may not be subcontracted', 'Chính tổ chức; không được thuê ngoài việc này'),
  [('The testing laboratory that tested the specimens', 'Phòng thí nghiệm thử mẫu'), ('The Authorized Inspector of the jurisdiction', 'Thanh tra được uỷ quyền của nhà nước'), ('The welder who welded the coupon', 'Thợ đã hàn mẫu')],
  'QW-200.2(b).', 'QW-200.2(b)', diff=2)
q('M6.1', 'docs', 'Nonessential variables on a PQR:', 'Biến không cốt yếu trên PQR:',
  ('may be recorded at the organization\'s option', 'được ghi tuỳ đơn vị'),
  [('must always be recorded', 'luôn phải ghi'), ('must never appear', 'không bao giờ được xuất hiện'), ('must be recorded as the full production range', 'phải ghi bằng toàn dải sản xuất')],
  'QW-200.2(b).', 'QW-200.2(b)', diff=2)
q('M6.1', 'var', 'Supplementary essential variables apply when:', 'Biến cốt yếu bổ sung áp dụng khi:',
  ('notch toughness testing is required by the referencing code', 'Code tham chiếu yêu cầu thử độ dai va đập'),
  [('the welder works on pipe over NPS 24', 'thợ hàn ống trên NPS 24'), ('the base metal is P-No. 8', 'vật liệu là P-No. 8'), ('more than one welding process is used', 'dùng nhiều hơn một quá trình hàn')],
  'QW-401; BOK: không có trong WPS/PQR đề thi.', 'QW-401', book='closed')
q('M6.1', 'scope', 'For the API 570 exam, the upper transformation temperature of P-No. 1, 3, 4 and 5 materials is taken as:',
  'Trong đề API 570, nhiệt độ chuyển biến trên của P-No. 1, 3, 4, 5 được lấy là:',
  same('1600 °F (871 °C)'), [same('1330 °F (720 °C)'), same('1100 °F (593 °C)'), same('1800 °F (982 °C)')],
  'BOK 2027: dưới 1330 °F, trên 1600 °F.', 'API 570 BOK 2027', book='closed')
q('M6.1', 'scope', 'For the API 570 exam, the lower transformation temperature is taken as:', 'Trong đề API 570, nhiệt độ chuyển biến dưới được lấy là:',
  same('1330 °F (720 °C)'), [same('1600 °F (871 °C)'), same('1200 °F (649 °C)'), same('1100 °F (593 °C)')],
  'BOK 2027.', 'API 570 BOK 2027', book='closed')
q('M6.1', 'scope', 'Which base metals may appear in the API 570 WPS/PQR review questions?', 'Vật liệu cơ bản nào có thể xuất hiện trong đề soát WPS/PQR API 570?',
  ('P-No. 1, 3, 4, 5 and 8', 'P-No. 1, 3, 4, 5 và 8'), [('P-No. 1 through P-No. 15F', 'P-No. 1 đến P-No. 15F'), ('P-No. 1, 8, 21 and 41', 'P-No. 1, 8, 21 và 41'), ('P-No. 1 and 8 only', 'chỉ P-No. 1 và 8')],
  'BOK 2027.', 'API 570 BOK 2027', book='closed')
q('M6.1', 'pno', 'SA-335 P11 (1¼Cr–½Mo) pipe is assigned:', 'Ống SA-335 P11 (1¼Cr–½Mo) thuộc:',
  same('P-No. 4, Group 1'), [same('P-No. 3, Group 1'), same('P-No. 5A, Group 1'), same('P-No. 5B, Group 1')],
  'Table QW/QB-422.', 'Table QW/QB-422')
q('M6.1', 'pno', 'SA-335 P22 (2¼Cr–1Mo) pipe is assigned:', 'Ống SA-335 P22 (2¼Cr–1Mo) thuộc:',
  same('P-No. 5A'), [same('P-No. 4'), same('P-No. 5B'), same('P-No. 15E')], 'Table QW/QB-422.', 'Table QW/QB-422')
q('M6.1', 'pno', 'SA-106 Grade B is P-No. 1 with a minimum specified tensile strength of:', 'SA-106 Gr B là P-No. 1, bền kéo tối thiểu quy định:',
  same('60 ksi'), [same('70 ksi'), same('55 ksi'), same('48 ksi')], 'Table QW/QB-422: SA-106 B, 60 ksi, P-1 Gr 1.', 'Table QW/QB-422')
q('M6.1', 'fno', 'An E7018 electrode is assigned:', 'Que E7018 thuộc:',
  same('F-No. 4'), [same('F-No. 3'), same('F-No. 1'), same('F-No. 6')], 'Table QW-432: EXX18 → F-4.', 'Table QW-432', book='closed')
q('M6.1', 'fno', 'An E6010 electrode is assigned:', 'Que E6010 thuộc:',
  same('F-No. 3'), [same('F-No. 4'), same('F-No. 2'), same('F-No. 1')], 'Table QW-432: EXX10, EXX11 → F-3.', 'Table QW-432', book='closed')
q('M6.1', 'fno', 'A bare ER70S-6 wire used for GTAW or GMAW is assigned:', 'Dây trần ER70S-6 dùng cho GTAW hay GMAW thuộc:',
  same('F-No. 6'), [same('F-No. 4'), same('F-No. 5'), same('F-No. 1')], 'Table QW-432: F-6 = dây và que trần.', 'Table QW-432', diff=2)
q('M6.1', 'ano', 'Regarding A-Numbers, a procedure qualified with A-No. 1:', 'Về A-No., quy trình đánh giá với A-No. 1:',
  ('also qualifies A-No. 2', 'cũng đạt cho A-No. 2'), [('qualifies all A-Numbers', 'đạt cho mọi A-No.'), ('qualifies only A-No. 1', 'chỉ đạt A-No. 1'), ('qualifies A-No. 8 when the base metal is P-No. 8', 'đạt A-No. 8 khi vật liệu là P-8')],
  'QW-404.5.', 'QW-404.5', diff=2)

# ---------- M6.2 ----------
q('M6.2', 'var', 'For SMAW procedure qualification, which is an essential variable?', 'Với quy trình SMAW, biến nào là cốt yếu?',
  ('A change in F-Number', 'Đổi F-No.'), [('A change in electrode diameter', 'Đổi đường kính que'), ('The addition of a welding position', 'Thêm tư thế hàn'), ('A change from stringer to weave bead', 'Đổi hàn thẳng sang dao động')],
  'Table QW-253: 404.4 cốt yếu; 404.6, 405.1, 410.1 không cốt yếu.', 'Table QW-253')
q('M6.2', 'var', 'For an SMAW WPS, the deletion of backing is:', 'Với WPS SMAW, bỏ tấm lót là:',
  ('a nonessential variable', 'biến không cốt yếu'), [('an essential variable', 'biến cốt yếu'), ('a supplementary essential variable', 'biến cốt yếu bổ sung'), ('not permitted under any condition', 'không bao giờ được phép')],
  'Table QW-253: QW-402.4 không cốt yếu với quy trình.', 'Table QW-253', diff=2)
q('M6.2', 'var', 'For a welder qualified with SMAW, the deletion of backing is:', 'Với thợ hàn SMAW, bỏ tấm lót là:',
  ('an essential variable', 'biến cốt yếu'), [('a nonessential variable', 'biến không cốt yếu'), ('a supplementary essential variable', 'biến cốt yếu bổ sung'), ('only a concern for P-No. 8 metals', 'chỉ đáng lo với P-8')],
  'Table QW-353: QW-402.4.', 'Table QW-353', diff=2)
q('M6.2', 'var', 'A change in shielding gas from 100 % argon to 75 % Ar / 25 % CO2 on a GMAW WPS is:', 'Đổi khí bảo vệ GMAW từ 100 % Ar sang 75 % Ar / 25 % CO2 là:',
  ('an essential variable (QW-408.2)', 'biến cốt yếu (QW-408.2)'), [('a nonessential variable (QW-408.3)', 'biến không cốt yếu (QW-408.3)'), ('a supplementary essential variable only', 'chỉ là biến cốt yếu bổ sung'), ('acceptable if flow rate is unchanged', 'chấp nhận nếu lưu lượng giữ nguyên')],
  'Table QW-255: QW-408.2 cốt yếu.', 'Table QW-255', diff=2)
q('M6.2', 'var', 'For GTAW procedures, the addition or deletion of filler metal is:', 'Với quy trình GTAW, thêm hoặc bớt kim loại điền đầy là:',
  ('an essential variable', 'biến cốt yếu'), [('a nonessential variable', 'biến không cốt yếu'), ('not addressed by Section IX', 'không được Section IX đề cập'), ('a supplementary essential variable', 'biến cốt yếu bổ sung')],
  'Table QW-256: QW-404.14.', 'Table QW-256', diff=2)
q('M6.2', 'var', 'Which variable is essential for SMAW, SAW and GMAW procedures but is not listed for GTAW?', 'Biến nào cốt yếu với SMAW, SAW, GMAW nhưng không có trong bảng GTAW?',
  ('QW-403.9, any pass greater than ½ in.', 'QW-403.9, lớp hàn dày hơn ½ in.'), [('QW-404.4, F-Number', 'QW-404.4, F-No.'), ('QW-407.1, PWHT', 'QW-407.1, PWHT'), ('QW-406.1, preheat decrease', 'QW-406.1, giảm gia nhiệt')],
  'Tables QW-253 đến QW-256.', 'Tables QW-253–QW-256', diff=3)
q('M6.2', 'var', 'Heat input (QW-409.1) for SMAW is classified as:', 'Năng lượng đường (QW-409.1) với SMAW được xếp là:',
  ('supplementary essential', 'cốt yếu bổ sung'), [('essential', 'cốt yếu'), ('nonessential', 'không cốt yếu'), ('essential only for P-No. 8', 'cốt yếu chỉ với P-8')],
  'Table QW-253.', 'Table QW-253', diff=2)
for pq, wps, ok in [(200, 100, True), (200, 90, False), (250, 125, False), (150, 60, False), (300, 200, True)]:
    c = ('Acceptable', 'Chấp nhận') if ok else ('Not acceptable; requalification required', 'Không chấp nhận; phải đánh giá lại')
    d = [('Not acceptable; requalification required', 'Không chấp nhận; phải đánh giá lại') if ok else ('Acceptable', 'Chấp nhận'),
         ('Acceptable only if PWHT is added', 'Chỉ chấp nhận nếu thêm PWHT'), ('Acceptable only for P-No. 1 Group 1 base metals of any thickness', 'Chỉ chấp nhận cho vật liệu P-1 Gr 1 mọi chiều dày')]
    q('M6.2', 'preheat', f'The PQR shows a preheat of {pq} °F. The WPS specifies a minimum preheat of {wps} °F. This is:',
      f'PQR ghi gia nhiệt {pq} °F. WPS ghi gia nhiệt tối thiểu {wps} °F. Điều này:', c, d,
      f'QW-406.1: giảm tối đa 100 °F → tối thiểu {pq - 100} °F.', 'QW-406.1', diff=2)
q('M6.2', 'pwht', 'A PQR was PWHT at 1150 °F. Which WPS PWHT condition is supported?', 'PQR được PWHT ở 1150 °F. WPS ghi PWHT nào thì được hỗ trợ?',
  ('PWHT at 1100 °F to 1200 °F', 'PWHT 1100 đến 1200 °F'), [('No PWHT', 'Không PWHT'), ('Normalizing at 1650 °F followed by tempering at 1150 °F', 'Thường hoá 1650 °F rồi ram 1150 °F'), ('PWHT at 1450 °F', 'PWHT 1450 °F')],
  'QW-407.1: cùng ô "dưới nhiệt độ chuyển biến dưới" (dưới 1330 °F).', 'QW-407.1', diff=2)
q('M6.2', 'pwht', 'A PQR was welded with no PWHT. The WPS requires PWHT at 1125 °F. This WPS is:', 'PQR không PWHT. WPS yêu cầu PWHT 1125 °F. WPS này:',
  ('not supported; a PQR with PWHT below 1330 °F is required', 'không được hỗ trợ; cần PQR có PWHT dưới 1330 °F'),
  [('supported because PWHT only improves properties', 'được hỗ trợ vì PWHT chỉ cải thiện cơ tính'), ('supported if hardness is checked', 'được hỗ trợ nếu đo độ cứng'), ('supported for thickness under ¾ in.', 'được hỗ trợ với chiều dày dưới ¾ in.')],
  'QW-407.1: mỗi điều kiện PWHT cần PQR riêng.', 'QW-407.1', diff=2)
q('M6.2', 'pwht', 'PWHT at 1450 °F on P-No. 4 material falls in which QW-407.1 condition for the exam?', 'PWHT 1450 °F trên P-4 thuộc điều kiện nào của QW-407.1 trong đề?',
  ('Between the lower and upper transformation temperatures', 'Giữa nhiệt độ chuyển biến dưới và trên'),
  [('Below the lower transformation temperature', 'Dưới nhiệt độ chuyển biến dưới'), ('Above the upper transformation temperature', 'Trên nhiệt độ chuyển biến trên'), ('Above the upper transformation temperature, followed by tempering below the lower', 'Trên nhiệt độ chuyển biến trên rồi ram dưới nhiệt độ chuyển biến dưới')],
  '1330 < 1450 < 1600 °F.', 'QW-407.1', diff=2)
q('M6.2', 'pwht', 'How many separate PQRs are needed to cover "no PWHT" and "PWHT at 1150 °F" for P-No. 1?', 'Cần bao nhiêu PQR riêng để phủ "không PWHT" và "PWHT 1150 °F" cho P-1?',
  same('Two'), [same('One'), same('Three'), same('None; PWHT is nonessential')], 'QW-407.1.', 'QW-407.1', diff=2)
q('M6.2', 'pno', 'A PQR made with SA-106 B qualifies the WPS for:', 'PQR hàn bằng SA-106 B đạt cho WPS dùng:',
  ('any P-No. 1 base metal welded to P-No. 1', 'mọi vật liệu P-1 hàn với P-1'), [('only SA-106 B to SA-106 B of the same heat and schedule', 'chỉ SA-106 B với SA-106 B cùng mẻ, cùng schedule'), ('any P-No. 1 through P-No. 5 metal', 'mọi vật liệu P-1 đến P-5'), ('P-No. 1 welded to P-No. 8', 'P-1 hàn với P-8')],
  'QW-403.11, QW-424.1.', 'QW-424.1', diff=2)
q('M6.2', 'var', 'A change from E7018 (F-4) to E6010 (F-3) on an SMAW WPS:', 'Đổi từ E7018 (F-4) sang E6010 (F-3) trên WPS SMAW:',
  ('requires requalification of the procedure', 'phải đánh giá lại quy trình'), [('is permitted because F-3 is a lower F-Number', 'được vì F-3 là nhóm thấp hơn'), ('is a nonessential change', 'là thay đổi không cốt yếu'), ('is permitted if the A-Number is unchanged', 'được nếu A-No. không đổi')],
  'QW-404.4 (cốt yếu). Quy tắc "F cao phủ F thấp" chỉ dành cho thợ (QW-433).', 'QW-404.4', diff=2)

# ---------- M6.3 ----------
def r451(T, t):
    if T < 1/16: return T, 2*T, 2*t
    if T <= 0.375: return 1/16, 2*T, 2*t
    if T < 0.75: return 3/16, 2*T, 2*t
    if T < 1.5: return 3/16, 2*T, (2*t if t < 0.75 else 2*T)
    if T <= 6: return 3/16, 8, (2*t if t < 0.75 else 8)
    return 3/16, 1.33*T, (2*t if t < 0.75 else 1.33*T)

def fr(x):
    for v, n in [(1/16, '1/16'), (3/16, '3/16'), (0.375, '3/8')]:
        if abs(x - v) < 1e-9:
            return n
    return inch(x)[:-4]


def rng(a, b):
    return f'{fr(a)} to {inch(b)}'

for T in [0.25, 0.5, 1.0, 2.0, 0.375]:
    mn, mx, tx = r451(T, T)
    c = same(rng(mn, mx))
    alts = [(mn, 2*T + 0.25 if T < 1.5 else 2*T), (1/16 if mn != 1/16 else 3/16, mx), (mn, 1.5*T if mx != 1.5*T else 2.5*T), (T, mx)]
    d = []
    for a, b in alts:
        s = rng(a, b)
        if s != c[0] and same(s) not in d:
            d.append(same(s))
    q('M6.3', 'range', f'A PQR groove-weld coupon is {inch(T)} thick. The base metal thickness range qualified (QW-451.1) is:',
      f'Mẫu PQR mối hàn rãnh dày {inch(T)}. Phạm vi chiều dày vật liệu cơ bản đạt (QW-451.1) là:', c, d[:3],
      f'Table QW-451.1: T = {T} in. → {rng(mn, mx)}.', 'Table QW-451.1', diff=2)
for T, t in [(0.5, 0.25), (1.0, 0.5), (1.0, 1.0), (2.0, 0.6), (2.0, 2.0)]:
    mn, mx, tx = r451(T, t)
    c = same(inch(tx))
    pool = [2*t, 2*T, 8, 1.1*T, t, 1.33*T, 4*t]
    d = []
    for v in pool:
        if abs(v - tx) > 1e-6 and same(inch(v)) not in d:
            d.append(same(inch(v)))
    q('M6.3', 'range', f'PQR coupon T = {inch(T)}, deposited weld metal t = {inch(t)} (SMAW, all passes under ½ in.). Maximum deposited weld metal thickness qualified:',
      f'Mẫu PQR T = {inch(T)}, kim loại đắp t = {inch(t)} (SMAW, mọi lớp dưới ½ in.). Chiều dày kim loại mối hàn tối đa đạt:', c, d[:3],
      f'Table QW-451.1: {"t < 3/4 → 2t" if t < 0.75 or T < 0.75 else "t ≥ 3/4 → theo T max"} = {inch(tx)}.', 'Table QW-451.1', diff=3)
q('M6.3', 'range', 'An SMAW PQR coupon is 1 in. thick and one pass was 0.6 in. thick. Maximum base metal thickness qualified:',
  'Mẫu PQR SMAW dày 1 in., có một lớp dày 0,6 in. Chiều dày vật liệu tối đa đạt:',
  same('1.1 in.'), [same('2 in.'), same('1.33 in.'), same('8 in.')], 'QW-403.9: lớp > ½ in. → 1,1T.', 'QW-403.9', diff=3)
q('M6.3', 'range', 'For a PQR coupon over 3/8 in. thick, the minimum base metal thickness qualified is:', 'Với mẫu PQR dày hơn 3/8 in., chiều dày vật liệu tối thiểu đạt là:',
  same('3/16 in. (5 mm)'), [same('1/16 in. (1.5 mm)'), same('1/2 T'), same('the coupon thickness T')], 'Table QW-451.1.', 'Table QW-451.1', diff=2)
q('M6.3', 'tests', 'A PQR coupon 1 in. thick requires which tests?', 'Mẫu PQR dày 1 in. cần thử gì?',
  ('2 tension and 4 side bends', '2 kéo và 4 uốn cạnh'), [('2 tension, 2 face and 2 root bends only', 'chỉ 2 kéo, 2 uốn mặt, 2 uốn chân'), ('1 tension and 2 side bends', '1 kéo và 2 uốn cạnh'), ('2 tension, 4 side bends and RT', '2 kéo, 4 uốn cạnh và RT')],
  'Table QW-451.1: T ≥ 3/4 in. → 4 uốn cạnh.', 'Table QW-451.1', diff=2)
q('M6.3', 'tests', 'Four side bends may replace the face and root bends on a PQR when the coupon thickness is at least:',
  'Được thay uốn mặt và chân trên PQR bằng 4 uốn cạnh khi mẫu dày ít nhất:',
  same('3/8 in. (10 mm)'), [same('3/4 in. (19 mm)'), same('1/2 in. (13 mm)'), same('1 in. (25 mm)')], 'Table QW-451.1 ghi chú 5.', 'Table QW-451.1 Note (5)', diff=2)
q('M6.3', 'tests', 'Full-thickness tension specimens must be used for PQR coupons up to and including:', 'Mẫu kéo toàn chiều dày bắt buộc với mẫu PQR dày tới:',
  same('1 in. (25 mm)'), [same('3/4 in. (19 mm)'), same('1½ in. (38 mm)'), same('2 in. (50 mm)')], 'QW-151.1(a), QW-151.2(a).', 'QW-151.1', diff=2)
for smts, ks, loc, ok in [(60, 61.5, 'weld', True), (60, 58.2, 'weld', False), (60, 57.4, 'base metal outside the weld', True), (70, 66.0, 'base metal outside the weld', False), (70, 67.0, 'base metal outside the weld', True)]:
    locv = 'mối hàn' if loc == 'weld' else 'vật liệu cơ bản ngoài mối hàn'
    c = ('Acceptable', 'Đạt') if ok else ('Not acceptable', 'Không đạt')
    d = [('Not acceptable', 'Không đạt') if ok else ('Acceptable', 'Đạt'),
         ('Acceptable only if the bend tests pass', 'Chỉ đạt nếu thử uốn đạt'), ('Retest two more specimens before deciding', 'Thử thêm hai mẫu rồi mới quyết')]
    q('M6.3', 'tension', f'Base metal SMTS is {smts} ksi. A PQR tension specimen fails at {ks} ksi, breaking in the {loc}. The result is:',
      f'SMTS vật liệu là {smts} ksi. Mẫu kéo PQR đứt ở {str(ks).replace(".", ",")} ksi, đứt ở {locv}. Kết quả:', c, d,
      f'QW-153.1: ≥ SMTS; nếu đứt ở vật liệu cơ bản thì ≥ 0,95 × {smts} = {0.95 * smts:.1f} ksi.', 'QW-153.1', diff=2)
for w, th, load in [(0.75, 0.5, 24000), (0.75, 0.375, 18500), (1.0, 0.25, 15600)]:
    a = w * th
    s = load / a
    c = same(f'{s:,.0f} psi')
    d = [same(f'{load / w:,.0f} psi'), same(f'{load / (w + th):,.0f} psi'), same(f'{load * a:,.0f} psi')]
    q('M6.3', 'tension', f'A reduced-section tension specimen measures {w} in. × {th} in. and breaks at {load:,} lbf. The tensile strength is:',
      f'Mẫu kéo tiết diện giảm {w} × {th} in. đứt ở {load:,} lbf. Bền kéo là:', c, d,
      f'Bền kéo = tải / diện tích = {load} / {a:.4f} = {s:,.0f} psi.', 'QW-152', diff=2)
q('M6.3', 'bend', 'A transverse face bend shows a 3/32 in. open discontinuity in the weld on the convex surface. The specimen:', 'Mẫu uốn mặt có khuyết tật hở 3/32 in. trong mối hàn ở mặt lồi. Mẫu:',
  same('is acceptable'), [same('is rejected'), same('is acceptable only for P-No. 1'), same('must be retested by RT')], 'QW-163: tối đa 1/8 in.', 'QW-163', diff=2)
q('M6.3', 'bend', 'A side bend shows a 5/32 in. open discontinuity in the HAZ on the convex surface. The specimen:', 'Mẫu uốn cạnh có khuyết tật hở 5/32 in. ở HAZ trên mặt lồi. Mẫu:',
  same('is rejected'), [same('is acceptable'), same('is acceptable because HAZ is not evaluated'), same('is acceptable if under 3/16 in.')], 'QW-163: 5/32 > 1/8 in.', 'QW-163', diff=2)
q('M6.3', 'bend', 'An opening on the corner of a bend specimen is disregarded unless:', 'Vết hở ở góc mẫu uốn không xét, trừ khi:',
  ('it results from lack of fusion, slag or another internal discontinuity', 'do không ngấu, ngậm xỉ hay khuyết tật bên trong'),
  [('it exceeds 1/16 in.', 'dài hơn 1/16 in.'), ('the coupon was welded in 6G', 'mẫu hàn ở tư thế 6G'), ('the base metal is P-No. 8', 'vật liệu là P-8')], 'QW-163.', 'QW-163', diff=2)
q('M6.3', 'tests', 'A PQR shows acceptable radiography but no bend tests. The PQR is:', 'PQR có RT đạt nhưng không có thử uốn. PQR này:',
  ('incomplete; bend tests are required for procedure qualification', 'thiếu; quy trình phải thử uốn'),
  [('acceptable because RT may replace bends', 'đạt vì RT thay được uốn'), ('acceptable for SMAW only', 'đạt chỉ với SMAW'), ('acceptable if tension tests pass', 'đạt nếu thử kéo đạt')],
  'QW-202.2(a); RT chỉ là phương án cho thợ (QW-304).', 'QW-202.2(a)', diff=2)

# ---------- M6.4 ----------
for t, lay, res in [(0.25, 3, '0.5 in.'), (0.6, 4, 'Unlimited (maximum to be welded)'), (0.6, 2, '1.2 in.'), (0.5, 3, 'Unlimited (maximum to be welded)'), (0.375, 3, '0.75 in.')]:
    resv = res.replace('Unlimited (maximum to be welded)', 'Không giới hạn').replace('.', ',', 1) if res[0].isdigit() else 'Không giới hạn'
    c = (res, resv)
    pool = ['0.5 in.', '1.2 in.', '0.75 in.', 'Unlimited (maximum to be welded)', f'{inch(1.1 * t)}', f'{inch(t)}']
    d = []
    for p in pool:
        if p != res and p not in [x[0] for x in d]:
            d.append((p, 'Không giới hạn' if p.startswith('Unl') else p.replace('.', ',', 1)))
    q('M6.4', 'wthk', f'A welder deposits {inch(t)} of weld metal in {lay} layers in a groove coupon. Thickness of weld metal qualified:',
      f'Thợ đắp {inch(t)} kim loại hàn bằng {lay} lớp trong mẫu rãnh. Chiều dày kim loại hàn được hàn:', c, d[:3],
      'QW-452.1(b): 2t; không giới hạn khi t ≥ ½ in. và ≥ 3 lớp.', 'Table QW-452.1(b)', diff=2)
for od, res in [(0.84, '0.84 in. O.D. and over'), (2.375, '1 in. O.D. and over'), (6.625, '2⅞ in. O.D. and over'), (1.9, '1 in. O.D. and over')]:
    c = same(res)
    pool = ['0.84 in. O.D. and over', '1 in. O.D. and over', '2⅞ in. O.D. and over', f'{od} in. O.D. and over', 'All diameters']
    d = []
    for p in pool:
        if p != res and same(p) not in d:
            d.append(same(p))
    q('M6.4', 'dia', f'A welder qualifies on a groove weld in pipe of {od} in. O.D. The diameter range qualified is:',
      f'Thợ thi mối hàn rãnh trên ống OD {od} in. Phạm vi đường kính được hàn:', c, d[:3], 'Table QW-452.3.', 'Table QW-452.3', diff=2)
q('M6.4', 'pos', 'A welder passes a 6G pipe groove test. Positions qualified for groove welds in pipe:', 'Thợ đạt bài thi ống 6G. Tư thế hàn rãnh trên ống được công nhận:',
  same('All positions'), [same('Flat and horizontal'), same('Flat, vertical and overhead'), same('Vertical and overhead only')], 'Table QW-461.9.', 'Table QW-461.9', diff=1)
q('M6.4', 'pos', 'A welder passes a 5G pipe groove test. Positions qualified for pipe groove welds:', 'Thợ đạt bài thi ống 5G. Tư thế hàn rãnh ống được công nhận:',
  same('F, V, O'), [same('All positions'), same('Flat and horizontal only'), same('Vertical and overhead only')], 'Table QW-461.9.', 'Table QW-461.9', diff=2)
q('M6.4', 'pos', 'A welder qualified on plate in 3G and 4G may weld groove welds in NPS 6 pipe in:', 'Thợ thi tấm 3G và 4G được hàn rãnh trên ống NPS 6 ở tư thế:',
  ('the flat position only', 'chỉ tư thế bằng'), [('all positions', 'mọi tư thế'), ('flat, vertical and overhead', 'bằng, đứng và trần'), ('vertical and overhead only', 'chỉ đứng và trần')],
  'Table QW-461.9: tấm 3G + 4G → ống ≤ 24 in.: F (ống ≥ 2⅞ in.).', 'Table QW-461.9', diff=3)
q('M6.4', 'pos', 'Which single test qualifies a welder for all positions of groove welds in pipe?', 'Bài thi đơn nào cho thợ được hàn rãnh ống ở mọi tư thế?',
  same('6G'), [same('5G'), same('2G'), same('Plate 3G + 4G')], 'Table QW-461.9.', 'Table QW-461.9', diff=1)
q('M6.4', 'bends', 'A welder tested in pipe in the 6G position by mechanical testing requires how many bend specimens?', 'Thợ thi ống 6G bằng thử cơ tính cần bao nhiêu mẫu uốn?',
  same('4'), [same('2'), same('6'), same('3')], 'QW-452.1(a) ghi chú 1, QW-302.3.', 'Table QW-452.1(a)', diff=2)
q('M6.4', 'bends', 'For a welder test coupon with 0.25 in. of weld metal welded in 1G plate, the required bend tests are:', 'Mẫu thi thợ có 0,25 in. kim loại hàn, tấm 1G, cần thử uốn:',
  ('1 face and 1 root bend', '1 uốn mặt và 1 uốn chân'), [('2 side bends', '2 uốn cạnh'), ('2 face and 2 root bends', '2 uốn mặt và 2 uốn chân'), ('4 side bends', '4 uốn cạnh')],
  'Table QW-452.1(a): t < 3/8 in.', 'Table QW-452.1(a)', diff=2)
q('M6.4', 'bends', 'For a welder test coupon with 3/4 in. or more of weld metal, the required bends are:', 'Mẫu thi thợ có kim loại hàn từ 3/4 in. trở lên cần:',
  ('2 side bends', '2 uốn cạnh'), [('1 face and 1 root bend', '1 uốn mặt và 1 uốn chân'), ('2 face bends', '2 uốn mặt'), ('4 root bends', '4 uốn chân')], 'Table QW-452.1(a).', 'Table QW-452.1(a)', diff=2)
q('M6.4', 'rt', 'Welder qualification by radiography is NOT permitted for:', 'Sát hạch thợ bằng chụp phim KHÔNG được dùng cho:',
  ('GMAW short-circuiting transfer', 'GMAW chuyển dịch ngắn mạch'), [('SMAW', 'SMAW'), ('GTAW', 'GTAW'), ('SAW', 'SAW')], 'QW-304.', 'QW-304', diff=2)
q('M6.4', 'rt', 'When a welder is qualified by volumetric NDE on a plate coupon, the minimum length examined is:', 'Khi sát hạch thợ bằng kiểm tra thể tích trên tấm, chiều dài tối thiểu kiểm tra:',
  same('6 in. (150 mm)'), [same('12 in. (300 mm)'), same('3 in. (75 mm)'), same('the full coupon length plus 2 in.')], 'QW-302.2.', 'QW-302.2', diff=2)
q('M6.4', 'rt', 'On a welder qualification radiograph (t = 0.5 in.), the maximum acceptable elongated slag indication length is:', 'Trên phim sát hạch thợ (t = 0,5 in.), chỉ thị xỉ dài tối đa chấp nhận:',
  same('1/6 in. (t/3)'), [same('1/8 in.'), same('3/4 in.'), same('1/4 in. (t/2)')], 'QW-191.1.2.2(a)(2): t/3 khi 3/8 < t ≤ 2¼ in.', 'QW-191.1.2.2', diff=3)
q('M6.4', 'rt', 'On a welder qualification radiograph, an indication of incomplete penetration is:', 'Trên phim sát hạch thợ, chỉ thị không thấu là:',
  ('rejectable regardless of length', 'loại bất kể chiều dài'), [('acceptable up to 1/8 in.', 'chấp nhận tới 1/8 in.'), ('acceptable up to t/3', 'chấp nhận tới t/3'), ('acceptable if no cracks are present', 'chấp nhận nếu không có nứt')],
  'QW-191.1.2.2(a)(1).', 'QW-191.1.2.2', diff=2)
q('M6.4', 'exp', 'A welder\'s qualification for a process expires when the welder has not used that process for more than:', 'Chứng chỉ thợ cho một quá trình hết hạn khi không dùng quá trình đó quá:',
  same('6 months'), [same('3 months'), same('12 months'), same('2 years')], 'QW-322.1.', 'QW-322.1', book='closed')
q('M6.4', 'exp', 'A welder whose SMAW qualification expired may renew it by:', 'Thợ hết hạn SMAW được gia hạn bằng cách:',
  ('welding one test coupon of any material, thickness, diameter or position and passing the tests', 'hàn một mẫu bất kỳ vật liệu, chiều dày, đường kính, tư thế và đạt'),
  [('repeating every original test coupon', 'làm lại tất cả mẫu ban đầu'), ('showing 6 months of production records with another process', 'trình 6 tháng hồ sơ sản xuất bằng quá trình khác'), ('passing a written test only', 'chỉ thi viết')],
  'QW-322.3(a).', 'QW-322.3', diff=2)
q('M6.4', 'exp', 'When a specific reason exists to question a welder\'s ability, the organization shall:', 'Khi có lý do cụ thể nghi ngờ tay nghề thợ, tổ chức phải:',
  ('revoke the qualifications that support the welding being questioned', 'thu hồi các chứng chỉ liên quan tới mối hàn bị nghi ngờ'),
  [('revoke all of the welder\'s qualifications for all processes', 'thu hồi mọi chứng chỉ mọi quá trình'), ('wait until the 6-month expiration', 'chờ hết hạn 6 tháng'), ('request the jurisdiction to suspend the welder', 'đề nghị nhà nước đình chỉ thợ')],
  'QW-322.2.', 'QW-322.2', diff=2)
q('M6.4', 'retest', 'For an immediate retest after failing a mechanical test, the welder shall weld:', 'Thi lại ngay sau khi trượt thử cơ tính, thợ phải hàn:',
  ('two consecutive coupons for each failed position, all of which must pass', 'hai mẫu liên tiếp mỗi tư thế trượt, tất cả phải đạt'),
  [('one coupon in the same position', 'một mẫu cùng tư thế'), ('three coupons, two of which must pass', 'ba mẫu, hai mẫu phải đạt'), ('one coupon in the 6G position', 'một mẫu tư thế 6G')], 'QW-321.2.', 'QW-321.2', diff=2)
q('M6.4', 'fno', 'A welder qualified with F-No. 4 electrodes with backing is qualified for:', 'Thợ thi bằng que F-4 có lót được hàn:',
  ('F-No. 1 through F-No. 4 with backing', 'F-1 đến F-4 có lót'), [('F-No. 1 through F-No. 4 with and without backing', 'F-1 đến F-4 có và không lót'), ('F-No. 4 only', 'chỉ F-4'), ('F-No. 4 and F-No. 5 with backing', 'F-4 và F-5 có lót')], 'Table QW-433.', 'Table QW-433', diff=2)
q('M6.4', 'fno', 'A welder qualified with F-No. 4 without backing is NOT qualified for:', 'Thợ thi F-4 không lót KHÔNG được hàn:',
  ('F-No. 3 without backing', 'F-3 không lót'), [('F-No. 3 with backing', 'F-3 có lót'), ('F-No. 1 with backing', 'F-1 có lót'), ('F-No. 4 without backing', 'F-4 không lót')], 'Table QW-433.', 'Table QW-433', diff=3)
q('M6.4', 'pno', 'A welder qualified on P-No. 1 pipe using an F-No. 5 electrode may weld P-No. 8 base metal because:', 'Thợ thi trên ống P-1 bằng que F-5 được hàn vật liệu P-8 vì:',
  ('QW-423.1 groups P-No. 1 through P-No. 15F together for welders', 'QW-423.1 gộp P-1 đến P-15F cho thợ'),
  [('P-No. is a nonessential variable for welders', 'P-No. là biến không cốt yếu với thợ'), ('F-No. 5 is the highest F-Number', 'F-5 là F-No. cao nhất'), ('P-No. 8 is easier to weld than P-No. 1', 'P-8 dễ hàn hơn P-1')], 'QW-423.1.', 'QW-423.1', diff=3)
q('M6.4', 'var', 'Which is an essential variable for a GMAW welder but not for an SMAW welder?', 'Biến nào cốt yếu với thợ GMAW nhưng không với thợ SMAW?',
  ('A change in mode of metal transfer', 'Đổi dạng chuyển dịch kim loại'), [('Deletion of backing', 'Bỏ tấm lót'), ('Change in vertical progression', 'Đổi hướng hàn đứng'), ('Addition of positions', 'Thêm tư thế')], 'Tables QW-353, QW-355: QW-409.2.', 'Table QW-355', diff=3)
q('M6.4', 'var', 'A welder qualified with vertical-up progression on 5G pipe wants to weld vertical-down. This:', 'Thợ thi ống 5G hàn đứng lên muốn hàn đứng xuống. Việc này:',
  ('requires requalification', 'phải thi lại'), [('is permitted without a new test', 'được, không cần thi'), ('is permitted for cover passes and root pass alike', 'được cho cả lớp phủ lẫn lớp chân'), ('only requires a WPS revision', 'chỉ cần sửa WPS')], 'QW-405.3 trong Table QW-353.', 'QW-405.3', diff=2)
q('M6.4', 'prep', 'During welder qualification to a WPS requiring 200 °F preheat and PWHT:', 'Khi thi thợ theo WPS yêu cầu gia nhiệt 200 °F và PWHT:',
  ('preheat and PWHT may be omitted', 'được bỏ gia nhiệt và PWHT'), [('both must be applied', 'phải làm cả hai'), ('PWHT must be applied but preheat may be omitted', 'phải PWHT nhưng được bỏ gia nhiệt'), ('preheat must be increased by 100 °F', 'gia nhiệt phải tăng 100 °F')], 'QW-301.2.', 'QW-301.2', diff=2)

# ---------- M6.5 ----------
q('M6.5', 'review', 'WPS lists T range 3/16 to 1.5 in.; supporting PQR coupon is 0.5 in. thick. The correct finding is:', 'WPS ghi T 3/16 đến 1,5 in.; mẫu PQR dày 0,5 in. Phát hiện đúng:',
  ('Maximum T must be 1.0 in.', 'T tối đa phải là 1,0 in.'), [('The range is correct', 'Phạm vi đúng'), ('Minimum T must be 1/16 in.', 'T tối thiểu phải là 1/16 in.'), ('Maximum T must be 0.55 in.', 'T tối đa phải là 0,55 in.')], 'Table QW-451.1.', 'Table QW-451.1', diff=2)
q('M6.5', 'review', 'Which WPS entry is NOT a finding when compared with an SMAW PQR welded in 6G with backing?', 'Mục WPS nào KHÔNG phải lỗi khi so với PQR SMAW hàn 6G có lót?',
  ('All positions, without backing', 'Mọi tư thế, không lót'), [('F-No. 3 electrodes', 'Que F-3'), ('No PWHT when the PQR had PWHT', 'Không PWHT khi PQR có PWHT'), ('Minimum preheat 100 °F lower than the PQR minus 100 °F', 'Gia nhiệt thấp hơn PQR quá 100 °F')], 'Table QW-253: tư thế và tấm lót không cốt yếu.', 'Table QW-253', diff=3)
q('M6.5', 'review', 'A PQR is signed only by the outside laboratory that tested the specimens. This is:', 'PQR chỉ có chữ ký của phòng thí nghiệm thuê ngoài. Điều này:',
  ('a finding; the organization must certify the PQR', 'là lỗi; tổ chức phải xác nhận PQR'), [('acceptable; laboratories may certify PQRs', 'chấp nhận; phòng thí nghiệm được xác nhận'), ('acceptable if the laboratory is accredited', 'chấp nhận nếu phòng thí nghiệm được công nhận'), ('acceptable when the inspector countersigns', 'chấp nhận khi inspector ký thêm')], 'QW-200.2(b).', 'QW-200.2(b)', diff=2)
q('M6.5', 'review', 'A welder qualified with t = 0.218 in. is assigned a production butt weld in 0.719 in. wall pipe. The welder is:', 'Thợ có t = 0,218 in. được giao hàn ống dày 0,719 in. Thợ:',
  ('not qualified; maximum is 0.436 in.', 'không đủ; tối đa 0,436 in.'), [('qualified; thickness is unlimited for pipe', 'đủ; ống không giới hạn chiều dày'), ('qualified if the WPS covers 0.719 in.', 'đủ nếu WPS phủ 0,719 in.'), ('qualified up to 0.719 in. by the 1.1T rule', 'đủ tới 0,719 in. theo quy tắc 1,1T')], 'Table QW-452.1(b).', 'Table QW-452.1(b)', diff=2)
q('M6.5', 'review', 'In a WPS/PQR review, the first check is that:', 'Khi soát WPS/PQR, việc đầu tiên là kiểm tra:',
  ('the WPS references a supporting PQR for the same process', 'WPS dẫn chiếu PQR hỗ trợ cùng quá trình'), [('the welder\'s card is current', 'thẻ thợ còn hạn'), ('the WPS uses Form QW-482', 'WPS dùng Form QW-482'), ('the production weld has been radiographed', 'mối hàn sản phẩm đã chụp phim')], 'QW-200.1(b).', 'QW-200.1', diff=1)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
