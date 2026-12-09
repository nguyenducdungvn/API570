#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M5 (ASME B16.5-2025) -> content/certs/api570/questions/M5.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m4.py
"""
import json, math, os, random

random.seed(5705)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M5.json')
Q = []
R = 'ASME B16.5-2025'


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='I'):
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    Q.append({'id': f'M5-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': False})


def same(x):
    return (x, x)


def f(x, d=3):
    return f'{x:.{d}f}'


def fv(x, d=3):
    return f'{x:.{d}f}'.replace('.', ',')


T = [100, 200, 300, 400, 500, 600, 650, 700, 750, 800]
CL = [150, 300, 400, 600, 900]
G11 = [[285, 740, 985, 1480, 2220], [260, 680, 905, 1360, 2035], [230, 655, 870, 1310, 1965], [200, 635, 845, 1265, 1900],
       [170, 605, 805, 1205, 1810], [140, 570, 755, 1135, 1705], [125, 550, 730, 1100, 1650], [110, 530, 710, 1060, 1590],
       [95, 505, 675, 1015, 1520], [80, 410, 550, 825, 1235]]


def rate(ci, t):
    for i in range(len(T) - 1):
        if t <= T[i + 1]:
            return G11[i][ci] + (G11[i + 1][ci] - G11[i][ci]) * (t - T[i]) / (T[i + 1] - T[i])


def ps(x):
    s = f'{x:,.1f}'.rstrip('0').rstrip('.')
    return s


def psv(x):
    return ps(x).replace(',', 'X').replace('.', ',').replace('X', '.')

# ---------- M5.1 ----------
add('M5.1', 'scope', 'ASME B16.5 covers Class 1500 flanges in sizes:', 'ASME B16.5 áp dụng cho mặt bích Class 1500 cỡ:',
    same('NPS ½ through NPS 24'), [same('NPS ½ through NPS 12'), same('NPS ½ through NPS 36'), same('NPS 2 through NPS 24')],
    '§1.1(a)(1).', f'{R} §1.1', book='closed', diff=1)
add('M5.1', 'scope', 'Class 2500 flanges are covered by ASME B16.5 in sizes:', 'Mặt bích Class 2500 trong ASME B16.5 có cỡ:',
    same('NPS ½ through NPS 12'), [same('NPS ½ through NPS 24'), same('NPS ½ through NPS 8'), same('NPS 2 through NPS 12')],
    '§1.1(a)(1): riêng Class 2500 tới NPS 12.', f'{R} §1.1', book='closed', diff=2)
add('M5.1', 'scope', 'Which is NOT a B16.5 pressure rating class designation?', 'Số nào KHÔNG phải cấp áp suất của B16.5?',
    same('Class 800'), [same('Class 400'), same('Class 900'), same('Class 2500')],
    '§1.9.1: 150, 300, 400, 600, 900, 1500, 2500.', f'{R} §1.9.1', book='closed', diff=1)
add('M5.1', 'scope', 'Per B16.5, plate materials may be used for:', 'Theo B16.5, vật liệu tấm được dùng cho:',
    ('blind flanges and reducing flanges without hubs', 'mặt bích mù và mặt bích giảm không có cổ'),
    [('slip-on and blind flanges of any class', 'mặt bích trượt và mặt bích mù mọi class'),
     ('welding neck flanges up to Class 300', 'mặt bích cổ hàn tới Class 300'),
     ('lap joint flanges and flanged fittings', 'mặt bích lỏng và phụ kiện có mặt bích')],
    '§5.1(a)(1).', f'{R} §5.1(a)', book='closed', diff=2)
add('M5.1', 'scope', 'A flange made by welding two forged pieces together is:', 'Mặt bích làm bằng cách hàn ghép hai mảnh rèn:',
    ('not permitted; flanges shall be one piece', 'không được phép; mặt bích phải một khối'),
    [('permitted if the weld is fully radiographed', 'được phép nếu mối hàn chụp phim 100 %'),
     ('permitted for Class 150 and 300 only', 'chỉ được phép cho Class 150 và 300'),
     ('permitted if postweld heat treated', 'được phép nếu xử lý nhiệt sau hàn')],
    '§5.1(a)(2).', f'{R} §5.1(a)(2)', book='closed', diff=2)
add('M5.1', 'material', 'ASTM A105 forged flanges belong to B16.5 material group:', 'Mặt bích rèn ASTM A105 thuộc nhóm vật liệu B16.5:',
    same('1.1'), [same('1.2'), same('1.4'), same('2.1')], 'Table 1.1-1.', f'{R} Table 1.1-1', book='open', diff=1)
add('M5.1', 'material', 'A351 Gr. CF8M castings and A182 F316 forgings belong to material group:', 'Đúc A351 CF8M và rèn A182 F316 thuộc nhóm vật liệu:',
    same('2.2'), [same('2.1'), same('2.3'), same('1.10')], 'Table 1.1-1.', f'{R} Table 1.1-1', book='open', diff=1)
add('M5.1', 'material', 'A182 Gr. F22 Cl. 3 (2¼Cr–1Mo) forgings belong to material group:', 'Rèn A182 F22 Cl. 3 (2¼Cr–1Mo) thuộc nhóm vật liệu:',
    same('1.10'), [same('1.9'), same('1.13'), same('1.5')], 'Table 1.1-1.', f'{R} Table 1.1-1', book='open', diff=2)
add('M5.1', 'marking', 'Which marking is required on cast flanges but not on forged flanges?', 'Nội dung nào bắt buộc ghi trên mặt bích đúc nhưng không bắt buộc trên mặt bích rèn?',
    same('the melt number or melt identification'), [same('the ASTM specification and grade'), same('the pressure class designation'), same('the manufacturer\'s name or trademark')],
    '§4.2.2(a) và (b).', f'{R} §4.2.2', book='closed', diff=2)
add('M5.1', 'marking', 'Ring joint flanges shall be marked on the periphery with:', 'Mặt bích ring joint phải ghi trên vành ngoài:',
    ('the letter R and the ring groove number', 'chữ R và số rãnh vòng'),
    [('the letters RTJ and the gasket material', 'chữ RTJ và vật liệu gioăng'), ('the gasket hardness and groove depth', 'độ cứng gioăng và chiều sâu rãnh'), ('the letter G and the ring size in inches', 'chữ G và cỡ vòng tính bằng inch')],
    '§4.2.7.', f'{R} §4.2.7', book='closed', diff=1)
add('M5.1', 'marking', 'Regarding temperature marking on B16.5 flanges:', 'Về ghi nhiệt độ trên mặt bích B16.5:',
    ('not required; if marked, shown with its corresponding pressure rating', 'không bắt buộc; nếu ghi thì kèm áp suất định mức tương ứng'),
    [('required; the maximum design temperature must be marked', 'bắt buộc; phải ghi nhiệt độ thiết kế lớn nhất'),
     ('required only for Class 900 and higher flanges', 'chỉ bắt buộc với mặt bích Class 900 trở lên'),
     ('not permitted, to avoid confusion with the class', 'không được ghi để tránh nhầm với class')],
    '§4.2.5.', f'{R} §4.2.5', book='closed', diff=2)
add('M5.1', 'marking', 'General flange marking requirements of B16.5 are based on:', 'Yêu cầu ghi nhãn chung của B16.5 dựa theo:',
    same('MSS SP-25'), [same('MSS SP-44'), same('ASME B16.34'), same('API 6A')], '§4.1.', f'{R} §4.1', book='closed', diff=2)

# ---------- M5.2 ----------
for ci, t in [(1, 650), (0, 400), (3, 700), (2, 500)]:
    v = G11[T.index(t)][ci]
    wr = sorted({G11[T.index(t)][j] for j in range(5) if j != ci} | {G11[T.index(t) - 1][ci]} , key=lambda x: abs(x - v))[:3]
    add('M5.2', 'rating', f'Maximum working pressure of an A105 Class {CL[ci]} flange at {t} °F (Table 2-1.1C):',
        f'Áp suất làm việc tối đa của mặt bích A105 Class {CL[ci]} ở {t} °F (Table 2-1.1C):',
        (f'{ps(v)} psig', f'{psv(v)} psig'), [(f'{ps(w)} psig', f'{psv(w)} psig') for w in wr],
        f'Nhóm 1.1, cột Class {CL[ci]}, hàng {t} °F.', f'{R} Table 2-1.1C', book='open', diff=1)
for ci, t in [(1, 450), (3, 725), (0, 350)]:
    v = rate(ci, t)
    lo = G11[[i for i in range(len(T)) if T[i] < t][-1]][ci]
    hi = G11[[i for i in range(len(T)) if T[i] > t][0]][ci]
    wr = [lo, hi, (lo + hi) / 2 + (hi - lo) / 4]
    add('M5.2', 'interp', f'By linear interpolation in Table 2-1.1C, the rating of an A105 Class {CL[ci]} flange at {t} °F is:',
        f'Nội suy tuyến tính trong Table 2-1.1C, định mức mặt bích A105 Class {CL[ci]} ở {t} °F là:',
        (f'{ps(v)} psig', f'{psv(v)} psig'), [(f'{ps(w)} psig', f'{psv(w)} psig') for w in wr],
        f'Nội suy giữa {lo} và {hi}.', f'{R} §2.1, Table 2-1.1C', book='open', diff=2)
add('M5.2', 'maxT', 'An A105 Class 300 flange operates at 600 psig. The maximum temperature by interpolation of Table 2-1.1C is about:',
    'Mặt bích A105 Class 300 làm việc ở 600 psig. Nhiệt độ tối đa theo nội suy Table 2-1.1C khoảng:',
    same('514 °F'), [same('500 °F'), same('586 °F'), same('550 °F')], '500 + 100 × (605 − 600)/(605 − 570) ≈ 514 °F.', f'{R} Table 2-1.1C', book='open', diff=3)
add('M5.2', 'maxT', 'An A105 Class 150 flange must hold 170 psig. The maximum allowable temperature is:',
    'Mặt bích A105 Class 150 phải chịu 170 psig. Nhiệt độ tối đa cho phép là:',
    same('500 °F'), [same('400 °F'), same('600 °F'), same('650 °F')], 'Class 150: 500 °F → 170 psig.', f'{R} Table 2-1.1C', book='open', diff=2)
add('M5.2', 'class', 'Design: 600 psig at 650 °F, A216 WCB. The most economical (lowest) B16.5 class that meets the design is:',
    'Thiết kế: 600 psig ở 650 °F, vật liệu A216 WCB. Class B16.5 thấp nhất (kinh tế nhất) đáp ứng là:',
    same('Class 400'), [same('Class 300'), same('Class 600'), same('Class 900')], 'Class 300: 550 < 600; Class 400: 730 ≥ 600.', f'{R} Table 2-1.1C', book='open', diff=2)
add('M5.2', 'class', 'Design: 250 psig at 300 °F, A105. The most economical B16.5 class is:',
    'Thiết kế: 250 psig ở 300 °F, A105. Class B16.5 kinh tế nhất là:',
    same('Class 300'), [same('Class 150'), same('Class 400'), same('Class 600')], 'Class 150: 230 < 250 → Class 300 (655).', f'{R} Table 2-1.1C', book='open', diff=2)
add('M5.2', 'rule', 'Interpolation between class designations in B16.5 rating tables is:', 'Nội suy giữa các class trong bảng định mức B16.5:',
    ('not permitted', 'không được phép'), [('permitted, linearly', 'được phép, tuyến tính'), ('permitted only between Class 300 and 600', 'chỉ được giữa Class 300 và 600'), ('permitted if agreed with the user', 'được phép nếu người dùng đồng ý')],
    '§2.1.', f'{R} §2.1', book='closed', diff=1)
add('M5.2', 'rule', 'Two Class 300 flanges, one A105 and one F316, are bolted together at 400 °F (ratings 635 and 515 psig). The joint rating is:',
    'Hai mặt bích Class 300, một A105 và một F316, bắt với nhau ở 400 °F (định mức 635 và 515 psig). Định mức mối nối là:',
    same('515 psig'), [same('635 psig'), same('575 psig'), same('1,150 psig')], '§2.3.2: lấy giá trị thấp hơn.', f'{R} §2.3.2', book='open', diff=2)
add('M5.2', 'rule', 'For an A105 Class 300 flange at 20 °F, the rating is:', 'Mặt bích A105 Class 300 ở 20 °F có định mức:',
    ('no greater than the 100 °F rating (740 psig)', 'không lớn hơn định mức ở 100 °F (740 psig)'),
    [('extrapolated above 740 psig because steel is stronger cold', 'ngoại suy trên 740 psig vì thép lạnh bền hơn'),
     ('reduced to the Class 150 value of 285 psig', 'giảm về mức Class 150 là 285 psig'),
     ('zero, since use below 100 °F is not permitted', 'bằng 0, vì không được dùng dưới 100 °F')],
    '§2.4.', f'{R} §2.4', book='closed', diff=2)
add('M5.2', 'rule', 'B16.5 cautions that flanged joints may develop leakage problems above what temperature for Class 150?',
    'B16.5 lưu ý mối nối mặt bích Class 150 có thể rò khi trên nhiệt độ nào?',
    same('400 °F (200 °C)'), [same('750 °F (400 °C)'), same('650 °F (345 °C)'), same('800 °F (425 °C)')], '§2.5.2: 400 °F cho Class 150, 750 °F cho class khác.', f'{R} §2.5.2', book='closed', diff=2)
add('M5.2', 'rule', 'The rating temperature in B16.5 is the temperature of:', 'Nhiệt độ định mức trong B16.5 là nhiệt độ của:',
    ('the pressure-containing shell of the component', 'vỏ chịu áp của chi tiết'),
    [('the process fluid at the nearest instrument', 'lưu chất tại dụng cụ đo gần nhất'), ('the bolting at the flange periphery', 'bu lông ở vành mặt bích'), ('the ambient air around the joint', 'không khí xung quanh mối nối')],
    '§2.4.', f'{R} §2.4', book='closed', diff=1)
add('M5.2', 'rule', 'Table 2-1.1C notes that prolonged use of Group 1.1 materials above 800 °F is not recommended because of:',
    'Ghi chú Table 2-1.1C: không khuyến nghị dùng lâu vật liệu nhóm 1.1 trên 800 °F vì:',
    same('graphitization of the carbide phase'), [same('sigma phase embrittlement'), same('885 °F embrittlement'), same('hydrogen induced cracking')],
    'Note (1).', f'{R} Table 2-1.1C Note (1)', book='open', diff=2)

# ---------- M5.3 ----------
add('M5.3', 'face', 'A Class 300 raised face flange is regularly furnished with a raised face height of:', 'Mặt bích Class 300 mặt gờ thường có chiều cao mặt gờ:',
    same('0.06 in. (1.5 mm)'), [same('0.25 in. (6.4 mm)'), same('0.12 in. (3 mm)'), same('0.03 in. (0.8 mm)')], '§6.4.1.', f'{R} §6.4.1', book='closed', diff=1)
add('M5.3', 'face', 'A Class 600 raised face flange is regularly furnished with a raised face height of:', 'Mặt bích Class 600 mặt gờ thường có chiều cao mặt gờ:',
    same('0.25 in. (6.4 mm)'), [same('0.06 in. (1.5 mm)'), same('0.12 in. (3 mm)'), same('0.50 in. (12.7 mm)')], '§6.4.1.', f'{R} §6.4.1', book='closed', diff=1)
add('M5.3', 'face', 'The raised face height of a B16.5 flange is:', 'Chiều cao mặt gờ của mặt bích B16.5:',
    ('in addition to the minimum flange thickness tf', 'được cộng thêm ngoài chiều dày tối thiểu tf'),
    [('included within the minimum flange thickness tf', 'nằm trong chiều dày tối thiểu tf'),
     ('deducted from tf for Class 400 and higher', 'được trừ khỏi tf với Class 400 trở lên'),
     ('ignored when the flange is measured', 'bỏ qua khi đo mặt bích')],
    '§6.4.1, §6.4.2.1.', f'{R} §6.4.1', book='closed', diff=2)
add('M5.3', 'dim', 'Minimum flange thickness tf of a Class 150 NPS 4 flange (Table 8C):', 'Chiều dày tối thiểu tf của mặt bích Class 150 NPS 4 (Table 8C):',
    same('0.88 in.'), [same('0.94 in.'), same('1.19 in.'), same('0.69 in.')], 'Table 8C.', f'{R} Table 8C', book='open', diff=1)
add('M5.3', 'dim', 'Minimum flange thickness tf of a Class 300 NPS 6 flange (Table 11C):', 'Chiều dày tối thiểu tf của mặt bích Class 300 NPS 6 (Table 11C):',
    same('1.38 in.'), [same('1.44 in.'), same('0.94 in.'), same('1.56 in.')], 'Table 11C.', f'{R} Table 11C', book='open', diff=1)
add('M5.3', 'dim', 'A Class 150 NPS 4 raised face flange measures 0.92 in. including the raised face. Compared with tf, the flange is:',
    'Mặt bích Class 150 NPS 4 mặt gờ đo được 0,92 in kể cả mặt gờ. So với tf, mặt bích:',
    ('below minimum: 0.86 in. < 0.88 in.', 'dưới tối thiểu: 0,86 in < 0,88 in'),
    [('acceptable: 0.92 in. ≥ 0.88 in.', 'đạt: 0,92 in ≥ 0,88 in'), ('acceptable: 0.92 in. ≥ 0.69 in.', 'đạt: 0,92 in ≥ 0,69 in'), ('below minimum: 0.67 in. < 0.88 in.', 'dưới tối thiểu: 0,67 in < 0,88 in')],
    'Trừ mặt gờ 0,06 in: 0,86 < 0,88.', f'{R} §6.4.1, Table 8C', book='open', diff=3)
add('M5.3', 'dim', 'Number and diameter of bolts for a Class 300 NPS 6 flange (Table 10C):', 'Số lượng và cỡ bu lông của mặt bích Class 300 NPS 6 (Table 10C):',
    same('12 bolts, 3/4 in.'), [same('8 bolts, 3/4 in.'), same('12 bolts, 7/8 in.'), same('8 bolts, 7/8 in.')], 'Table 10C.', f'{R} Table 10C', book='open', diff=2)
add('M5.3', 'dim', 'Bolt circle diameter of a Class 150 NPS 8 flange (Table 7C):', 'Đường kính vòng bu lông mặt bích Class 150 NPS 8 (Table 7C):',
    same('11.75 in.'), [same('13.00 in.'), same('13.50 in.'), same('9.50 in.')], 'Table 7C.', f'{R} Table 7C', book='open', diff=2)
add('M5.3', 'dim', 'Outside diameter of a Class 300 NPS 4 flange:', 'Đường kính ngoài mặt bích Class 300 NPS 4:',
    same('10.00 in.'), [same('9.00 in.'), same('10.75 in.'), same('7.88 in.')], 'Table 10C/11C.', f'{R} Table 11C', book='open', diff=1)
add('M5.3', 'bolt', 'B16.5 flange bolt holes are:', 'Lỗ bu lông mặt bích B16.5:',
    ('in multiples of four, straddling the centerlines', 'là bội số của 4, các cặp lỗ nằm hai bên đường tâm'),
    [('in multiples of two, on the centerlines', 'là bội số của 2, nằm trên đường tâm'),
     ('in multiples of three, equally spaced', 'là bội số của 3, cách đều'),
     ('in multiples of four, on the centerlines', 'là bội số của 4, nằm trên đường tâm')],
    '§6.5.', f'{R} §6.5', book='closed', diff=1)
add('M5.3', 'finish', 'The serrated finish for raised face flanges (other facings) shall have average roughness of:', 'Bề mặt rãnh cho mặt gờ (mặt khác) có độ nhám trung bình:',
    same('125 to 250 μin. Ra'), [same('63 to 125 μin. Ra'), same('250 to 500 μin. Ra'), same('32 to 63 μin. Ra')], '§6.4.5.3.', f'{R} §6.4.5.3', book='closed', diff=2)
add('M5.3', 'finish', 'Ring joint groove side wall finish shall not exceed:', 'Độ nhám thành rãnh ring joint không vượt:',
    same('63 μin. (1.6 μm)'), [same('125 μin. (3.2 μm)'), same('250 μin. (6.3 μm)'), same('32 μin. (0.8 μm)')], '§6.4.5.2.', f'{R} §6.4.5.2', book='closed', diff=2)
add('M5.3', 'finish', 'Flange facing finish shall be judged by:', 'Độ nhám bề mặt làm kín mặt bích được đánh giá bằng:',
    ('visual comparison with Ra standards (ASME B46.1)', 'so sánh bằng mắt với mẫu Ra (ASME B46.1)'),
    [('a stylus profilometer with electronic amplification', 'máy đo đầu dò có khuếch đại điện tử'),
     ('liquid penetrant examination of the serrations', 'kiểm tra thẩm thấu các rãnh'),
     ('measuring groove pitch with a feeler gauge', 'đo bước rãnh bằng thước lá')],
    '§6.4.5.', f'{R} §6.4.5', book='closed', diff=2)
add('M5.3', 'finish', 'Per Table 3C, for an NPS 6 raised face flange, the maximum radial projection of an imperfection deeper than the bottom of the serrations is:',
    'Theo Table 3C, mặt bích mặt gờ NPS 6, hình chiếu bán kính tối đa của khuyết tật sâu hơn đáy rãnh là:',
    same('0.12 in.'), [same('0.25 in.'), same('0.06 in.'), same('0.18 in.')], 'Table 3C, NPS 6: 0,25 / 0,12 / 0,12.', f'{R} Table 3C', book='open', diff=2)
add('M5.3', 'finish', 'Adjacent flange facing imperfections shall be separated by at least:', 'Hai khuyết tật kề nhau trên mặt làm kín phải cách nhau ít nhất:',
    ('four times the maximum radial projection', '4 lần hình chiếu bán kính lớn nhất'),
    [('two times the maximum radial projection', '2 lần hình chiếu bán kính lớn nhất'), ('one bolt hole spacing', 'một khoảng cách lỗ bu lông'), ('0.25 in. regardless of size', '0,25 in bất kể cỡ')],
    '§6.4.6.', f'{R} §6.4.6', book='closed', diff=2)
for ci, cls in [(0, 150), (1, 300), (3, 600)]:
    r100 = G11[0][ci]
    v = math.ceil(1.5 * r100 / 25) * 25
    wr = [1.5 * r100, math.floor(1.5 * r100 / 25) * 25 if math.floor(1.5 * r100 / 25) * 25 != v else v - 25, 1.6 * r100]
    if cls == 600:
        wr = [math.floor(1.5 * r100 / 25) * 25, 1.6 * r100, 1.5 * G11[T.index(650)][ci]]
    add('M5.3', 'test', f'Shell test pressure for an A216 WCB Class {cls} flanged fitting (1.5 × 100 °F rating, rounded up to the next 25 psi):',
        f'Áp suất thử vỏ phụ kiện có mặt bích A216 WCB Class {cls} (1,5 × định mức 100 °F, làm tròn lên bội số 25 psi):',
        (f'{ps(v)} psig', f'{psv(v)} psig'), [(f'{ps(w)} psig', f'{psv(w)} psig') for w in wr],
        f'1,5 × {r100} = {psv(1.5 * r100)} → làm tròn lên {psv(v)} psig.', f'{R} §8.2.2, Table 2-1.1C', book='open', diff=2)
add('M5.3', 'test', 'Minimum shell test duration for an NPS 6 flanged fitting:', 'Thời gian thử vỏ tối thiểu cho phụ kiện có mặt bích NPS 6:',
    same('120 s'), [same('60 s'), same('180 s'), same('300 s')], '§8.2.4: NPS 2½–8 → 120 s.', f'{R} §8.2.4', book='closed', diff=2)
add('M5.3', 'test', 'Minimum shell test duration for an NPS 12 flanged fitting:', 'Thời gian thử vỏ tối thiểu cho phụ kiện có mặt bích NPS 12:',
    same('180 s'), [same('120 s'), same('60 s'), same('600 s')], '§8.2.4: NPS ≥ 10 → 180 s.', f'{R} §8.2.4', book='closed', diff=2)
add('M5.3', 'test', 'The shell test fluid temperature for flanged fittings shall not exceed:', 'Nhiệt độ lưu chất thử vỏ phụ kiện có mặt bích không vượt:',
    same('125 °F (50 °C)'), [same('100 °F (38 °C)'), same('150 °F (65 °C)'), same('70 °F (21 °C)')], '§8.2.3.', f'{R} §8.2.3', book='closed', diff=2)
add('M5.3', 'test', 'The shell test pressure of a flanged fitting is based on the pressure rating at:', 'Áp suất thử vỏ phụ kiện có mặt bích tính theo định mức ở:',
    same('100 °F (38 °C)'), [same('the design temperature'), same('the test temperature'), same('the maximum rated temperature')], '§8.2.2.', f'{R} §8.2.2', book='closed', diff=1)
add('M5.3', 'test', 'Welding neck flange ratings assume the hub at the welding end is at least as thick as pipe with a specified minimum yield strength of:',
    'Định mức mặt bích cổ hàn giả định cổ ở đầu hàn dày ít nhất bằng ống có giới hạn chảy tối thiểu:',
    same('40,000 psi (276 MPa)'), [same('35,000 psi (240 MPa)'), same('30,000 psi (205 MPa)'), same('52,000 psi (360 MPa)')], '§2.7.', f'{R} §2.7', book='closed', diff=3)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
