#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M4 (ASME B31.3-2024) -> content/certs/api570/questions/M4.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m4.py
"""
import json, math, os, random

random.seed(5704)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M4.json')
Q = []
R = 'ASME B31.3-2024'


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='I'):
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    Q.append({'id': f'M4-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': False})


def same(x):
    return (x, x)


def f(x, d=3):
    return f'{x:.{d}f}'


def fv(x, d=3):
    return f'{x:.{d}f}'.replace('.', ',')

# ---------- M4.1 Ej / Ec ----------
add('M4.1', 'Ej', 'The basic longitudinal weld joint quality factor E<sub>j</sub> for electric resistance welded (ERW) pipe is:',
    'Hệ số E<sub>j</sub> cơ bản của ống hàn điện trở (ERW) là:', same('0.85'), [same('0.60'), same('0.80'), same('1.00')],
    'Table 302.3.4-1: ERW 0,85.', f'{R} Table 302.3.4-1')
add('M4.1', 'Ej', 'ERW pipe receives 100% radiography of its longitudinal seam beyond the product specification. The E<sub>j</sub> that may be used is:',
    'Ống ERW được chụp phim 100 % đường hàn dọc, ngoài yêu cầu của tiêu chuẩn sản phẩm. E<sub>j</sub> được dùng là:',
    ('0.85, because ERW cannot be increased by additional examination', '0,85, vì ERW không được tăng nhờ kiểm tra bổ sung'),
    [('1.00, because the seam is fully radiographed', '1,00, vì đường hàn đã chụp phim toàn bộ'),
     ('0.90, the spot-radiography value applies to all welded pipe', '0,90, giá trị chụp phim xác suất áp dụng cho mọi ống hàn'),
     ('0.95, the value used for API 5L double-welded pipe', '0,95, giá trị dùng cho ống API 5L hàn hai phía')],
    'Ghi chú 1 Table 302.3.4-1: không được tăng E<sub>j</sub> cho loại 1 (hàn lò) và 2 (ERW).', f'{R} Table 302.3.4-1 Note (1)', diff=2)
add('M4.1', 'Ej', 'The E<sub>j</sub> of furnace butt welded (continuous weld) pipe is:',
    'E<sub>j</sub> của ống hàn giáp mối lò (hàn liên tục) là:', same('0.60'), [same('0.80'), same('0.85'), same('0.70')],
    'Hàn lò: 0,60, không được tăng.', f'{R} Table 302.3.4-1')
add('M4.1', 'Ej', 'Electric fusion welded pipe, single butt weld, examined only as required by the listed specification, has E<sub>j</sub> of:',
    'Ống hàn nóng chảy điện, giáp mối một phía, chỉ kiểm tra theo tiêu chuẩn vật liệu, có E<sub>j</sub> bằng:', same('0.80'), [same('0.85'), same('0.90'), same('0.60')],
    'EFW một phía: 0,80; hai phía: 0,85.', f'{R} Table 302.3.4-1')
add('M4.1', 'Ej', 'Electric fusion welded pipe, double butt weld, additionally spot radiographed per §341.5.1, may use E<sub>j</sub> of:',
    'Ống hàn nóng chảy điện, giáp mối hai phía, chụp phim xác suất bổ sung theo §341.5.1, được dùng E<sub>j</sub>:', same('0.90'), [same('0.85'), same('1.00'), same('0.95')],
    'Spot RT bổ sung nâng EFW (một hay hai phía) lên 0,90.', f'{R} Table 302.3.4-1')
add('M4.1', 'Ej', 'Electric fusion welded pipe, single butt weld, additionally 100% radiographed per §344.5.1, may use E<sub>j</sub> of:',
    'Ống hàn nóng chảy điện, giáp mối một phía, chụp phim 100 % bổ sung, được dùng E<sub>j</sub>:', same('1.00'), [same('0.90'), same('0.95'), same('0.85')],
    '100 % RT bổ sung: 1,00.', f'{R} Table 302.3.4-1')
add('M4.1', 'Ej', 'API 5L electric fusion welded, double butt seam pipe examined as required by the specification has E<sub>j</sub> of:',
    'Ống API 5L hàn nóng chảy điện hai phía, kiểm tra theo tiêu chuẩn, có E<sub>j</sub>:', same('0.95'), [same('0.85'), same('0.90'), same('1.00')],
    'Loại 4: API 5L EFW hai phía 0,95; thêm 100 % RT lên 1,00.', f'{R} Table 302.3.4-1', diff=2)
add('M4.1', 'Ec', 'The basic casting quality factor E<sub>c</sub> for a static steel casting visually examined per MSS SP-55 is:',
    'Hệ số E<sub>c</sub> cơ bản của vật đúc thép tĩnh đã kiểm tra trực quan theo MSS SP-55 là:', same('0.80'), [same('0.85'), same('1.00'), same('0.60')],
    'Đa số vật đúc: 0,80. Gang xám/gang dẻo: 1,00.', f'{R} §302.3.3(b)')
add('M4.1', 'Ec', 'Gray and malleable iron castings conforming to listed specifications are assigned a basic E<sub>c</sub> of:',
    'Vật đúc gang xám và gang dẻo đúng tiêu chuẩn được gán E<sub>c</sub> cơ bản:', same('1.00'), [same('0.80'), same('0.85'), same('0.60')],
    'Gang xám và gang dẻo: 1,00 vì ứng suất cho phép đã rất dè dặt.', f'{R} §302.3.3(b)', diff=2)
add('M4.1', 'Ec', 'A steel casting has all surfaces machined and is 100% radiographed. The increased E<sub>c</sub> is:',
    'Vật đúc thép được gia công toàn bộ bề mặt và chụp phim 100 %. E<sub>c</sub> tăng lên:', same('1.00'), [same('0.90'), same('0.95'), same('0.85')],
    'Table 302.3.3-1: (1) và (3)(a) hoặc (3)(b) → 1,00.', f'{R} Table 302.3.3-1', diff=2)
add('M4.1', 'Ec', 'A steel casting is examined by magnetic particle testing only (supplementary examination). The increased E<sub>c</sub> is:',
    'Vật đúc thép chỉ kiểm tra bổ sung bằng từ tính (MT). E<sub>c</sub> tăng lên:', same('0.85'), [same('0.80'), same('0.90'), same('0.95')],
    '(2)(a) hoặc (2)(b): MT hoặc PT → 0,85.', f'{R} Table 302.3.3-1', diff=2)
add('M4.1', 'Ec', 'A steel casting is examined by both ultrasonic and radiographic examination, with no other supplementary examination. The E<sub>c</sub> is:',
    'Vật đúc thép được kiểm tra cả UT và RT, không có kiểm tra bổ sung khác. E<sub>c</sub> là:',
    ('0.95, because combining (3)(a) and (3)(b) gives no higher factor', '0,95, vì kết hợp (3)(a) và (3)(b) không cho hệ số cao hơn'),
    [('1.00, because two volumetric methods were used', '1,00, vì đã dùng hai phương pháp thể tích'),
     ('0.90, the value for combined examinations', '0,90, giá trị cho kiểm tra kết hợp'),
     ('0.85, because UT is not recognized for castings', '0,85, vì UT không được công nhận cho vật đúc')],
    'Kết hợp (3)(a) với (3)(b) không tăng thêm; vẫn 0,95.', f'{R} §302.3.3(c)', diff=3)

# ---------- M4.2 Thickness / blank ----------
add('M4.2', 'thickness', 'In ASME B31.3 eq. (3a), D is the:', 'Trong eq. (3a) của B31.3, D là:',
    ('outside diameter of the pipe', 'đường kính ngoài của ống'),
    [('inside diameter of the pipe', 'đường kính trong của ống'), ('mean diameter of the pipe', 'đường kính trung bình của ống'), ('nominal pipe size', 'cỡ ống danh nghĩa (NPS)')],
    'Eq. (3a) dùng đường kính ngoài D; eq. (3b) dùng d + 2c.', f'{R} §304.1.1(b)', book='closed')
add('M4.2', 'thickness', 'The coefficient Y for ferritic steel at 900 °F and below (t &lt; D/6) is:',
    'Hệ số Y của thép ferit ở 900 °F trở xuống (t &lt; D/6) là:', same('0.4'), [same('0.5'), same('0.7'), same('0.0')],
    'Table 304.1.1-1: ferit 0,4 tới 900 °F; 0,5 ở 950 °F; 0,7 từ 1.000 °F.', f'{R} Table 304.1.1-1')
add('M4.2', 'thickness', 'The coefficient Y for austenitic stainless steel at 1,100 °F is:',
    'Hệ số Y của thép không gỉ austenit ở 1.100 °F là:', same('0.5'), [same('0.4'), same('0.7'), same('0.6')],
    'Austenit: 0,4 tới 1.050 °F; 0,5 ở 1.100 °F; 0,7 từ 1.150 °F.', f'{R} Table 304.1.1-1', diff=2)
add('M4.2', 'thickness', 'In the equation t<sub>m</sub> = t + c, the term c includes:',
    'Trong t<sub>m</sub> = t + c, c gồm:',
    ('mechanical allowances (thread or groove depth) plus corrosion and erosion allowances', 'dư cơ khí (chiều sâu ren/rãnh) cộng dư ăn mòn và xói mòn'),
    [('the manufacturer\'s minus tolerance plus corrosion allowance', 'dung sai âm chế tạo cộng dư ăn mòn'),
     ('corrosion allowance only, excluding thread and groove depth', 'chỉ dư ăn mòn, không gồm chiều sâu ren và rãnh'),
     ('structural allowance for wind and seismic loads plus corrosion', 'dư kết cấu cho gió, động đất cộng dư ăn mòn')],
    'c = dư cơ khí + ăn mòn + xói mòn. Dung sai âm chế tạo xét riêng khi chọn ống.', f'{R} §304.1.1(b)', book='closed', diff=2)
add('M4.2', 'thickness', 'Equation (3a) for straight pipe under internal pressure is valid when:',
    'Eq. (3a) cho ống thẳng chịu áp trong có hiệu lực khi:', ('t &lt; D/6', 't &lt; D/6'),
    [('t &lt; D/4', 't &lt; D/4'), ('t &lt; D/10', 't &lt; D/10'), ('P/SE &gt; 0.385', 'P/SE &gt; 0,385')],
    'Khi t ≥ D/6 hoặc P/SE &gt; 0,385 phải xem xét đặc biệt.', f'{R} §304.1.2', book='closed')

for P, D, S, E, Y, c, nps in [(600, 8.625, 20000, 1.0, 0.4, 0.0625, 'NPS 8'), (450, 6.625, 20000, 0.85, 0.4, 0.05, 'NPS 6'),
                              (900, 10.75, 17100, 1.0, 0.4, 0.0625, 'NPS 10'), (300, 12.75, 16000, 0.80, 0.4, 0.125, 'NPS 12')]:
    t = P * D / (2 * (S * E + P * Y)); tm = t + c
    wrong1 = tm + c  # cộng c hai lần
    wrong2 = t  # quên c
    wrong3 = P * D / (S * E + P * Y) + c  # quên số 2
    add('M4.2', 'thickness-calc',
        f'{nps} pipe, D = {D} in., design pressure {P} psig, S = {S:,} psi, E = {E}, W = 1.0, Y = {Y}, corrosion allowance {c} in. Using eq. (3a), the minimum required thickness t<sub>m</sub> is closest to:',
        f'Ống {nps}, D = {fv(D,3)} in, áp suất thiết kế {P} psig, S = {S:,} psi, E = {fv(E,2)}, W = 1,0, Y = {fv(Y,1)}, dư ăn mòn {fv(c,4)} in. Theo eq. (3a), t<sub>m</sub> gần nhất với:'.replace(',', '.', 0),
        (f'{f(tm)} in.', f'{fv(tm)} in'),
        [(f'{f(wrong1)} in.', f'{fv(wrong1)} in'), (f'{f(wrong2)} in.', f'{fv(wrong2)} in'), (f'{f(wrong3)} in.', f'{fv(wrong3)} in')],
        f't = PD/[2(SEW + PY)] = {fv(t,4)} in; t<sub>m</sub> = t + c = {fv(tm,4)} in. Phương án nhiễu: cộng c hai lần, quên c, hoặc quên số 2 ở mẫu số.',
        f'{R} §304.1.1 eq. (2), §304.1.2 eq. (3a)', diff=2)

P, D, S, E, Y, c, tol = 500, 6.625, 20000, 1.0, 0.4, 0.0625, 0.125
t = P * D / (2 * (S * E + P * Y)); tm = t + c; tn = tm / (1 - tol)
add('M4.2', 'thickness-calc',
    f'For P = {P} psig, D = {D} in., S = 20,000 psi, E = W = 1.0, Y = 0.4 and c = 0.0625 in., with a 12.5 % mill under-tolerance, the minimum nominal wall thickness to purchase is closest to:',
    f'Với P = {P} psig, D = 6,625 in, S = 20.000 psi, E = W = 1,0, Y = 0,4, c = 0,0625 in và dung sai âm 12,5 %, chiều dày danh nghĩa tối thiểu cần mua gần nhất với:',
    (f'{f(tn)} in.', f'{fv(tn)} in'),
    [(f'{f(tm)} in.', f'{fv(tm)} in'), (f'{f(tm+0.125)} in.', f'{fv(tm+0.125)} in'), (f'{f(t/(1-tol))} in.', f'{fv(t/(1-tol))} in')],
    f't = {fv(t,4)}; t<sub>m</sub> = {fv(tm,4)}; danh nghĩa ≥ t<sub>m</sub>/0,875 = {fv(tn,4)} in. Cộng 0,125 in là hiểu nhầm 12,5 % thành 0,125 in.',
    f'{R} §304.1.1(a)', diff=3)

for P, dg, S, c in [(600, 8.5, 20000, 0.0625), (300, 12.0, 17100, 0.125), (740, 6.25, 20000, 0.0)]:
    tb = dg * math.sqrt(3 * P / (16 * S)) + c
    w1 = dg * math.sqrt(3 * P / (16 * S))  # quên c (nếu c=0 thì dùng sai hệ số)
    if c == 0:
        w1 = dg * math.sqrt(P / (16 * S))
    w2 = dg * math.sqrt(3 * P / (8 * S)) + c
    w3 = dg * 3 * P / (16 * S) + c
    add('M4.2', 'blank-calc',
        f'A permanent blank: design pressure {P} psig, gasket inside diameter d<sub>g</sub> = {dg} in., S = {S:,} psi, E = W = 1.0, c = {c} in. The minimum required blank thickness is closest to:',
        f'Tấm bịt cố định: áp suất thiết kế {P} psig, đường kính trong gioăng d<sub>g</sub> = {fv(dg,2)} in, S = {S:,} psi, E = W = 1,0, c = {fv(c,4)} in. Chiều dày tối thiểu yêu cầu gần nhất với:',
        (f'{f(tb)} in.', f'{fv(tb)} in'),
        [(f'{f(w1)} in.', f'{fv(w1)} in'), (f'{f(w2)} in.', f'{fv(w2)} in'), (f'{f(w3)} in.', f'{fv(w3)} in')],
        f't<sub>m</sub> = d<sub>g</sub>√(3P/16SEW) + c = {fv(tb,4)} in.', f'{R} §304.5.3 eq. (15)', diff=2)
add('M4.2', 'blank', 'For a ring joint flange, d<sub>g</sub> in the permanent blank equation is the:',
    'Với bích ring-joint, d<sub>g</sub> trong công thức tấm bịt là:',
    ('gasket pitch diameter', 'đường kính vòng chia của gioăng'),
    [('gasket inside diameter', 'đường kính trong của gioăng'), ('gasket outside diameter', 'đường kính ngoài của gioăng'), ('flange bolt circle diameter', 'đường kính vòng bulông')],
    'Mặt nhô/mặt phẳng: đường kính trong gioăng. Ring-joint và gioăng bị giữ hoàn toàn: đường kính vòng chia.', f'{R} §304.5.3(b)', book='closed', diff=2)

# ---------- M4.3 Leak test ----------
add('M4.3', 'leak', 'Unless otherwise permitted, the required leak test for a new B31.3 piping system is a:',
    'Trừ khi được phép khác, phép thử kín bắt buộc cho hệ thống ống B31.3 mới là:', ('hydrostatic leak test', 'thử thuỷ lực'),
    [('pneumatic leak test', 'thử khí nén'), ('sensitive leak test', 'thử nhạy'), ('initial service leak test', 'thử khi khởi động')],
    '§345.1: mặc định thử thuỷ lực theo §345.4.', f'{R} §345.1', book='closed')
add('M4.3', 'leak', 'An initial service leak test may be used in lieu of a hydrostatic test, at the owner\'s option, only for:',
    'Thử khi khởi động có thể thay thử thuỷ lực, theo lựa chọn của chủ đầu tư, chỉ cho:', ('Category D fluid service', 'lưu chất Category D'),
    [('Category M fluid service', 'lưu chất Category M'), ('Normal fluid service', 'lưu chất thông thường'), ('High pressure fluid service', 'lưu chất áp cao')],
    '§345.1(a), §345.7: chỉ Category D.', f'{R} §345.7', book='closed')
add('M4.3', 'leak', 'The leak test pressure shall be maintained before examination for leaks for at least:',
    'Áp suất thử phải được giữ trước khi kiểm tra rò ít nhất:', same('10 min'), [same('5 min'), same('30 min'), same('1 h')],
    '§345.2.2(a): ít nhất 10 phút.', f'{R} §345.2.2(a)', book='closed')
add('M4.3', 'leak', 'While examining for leaks during a hydrostatic test, the test pressure may be reduced to not less than:',
    'Khi kiểm tra rò trong lúc thử thuỷ lực, áp suất thử được hạ xuống không thấp hơn:',
    ('the design pressure', 'áp suất thiết kế'),
    [('the operating pressure', 'áp suất vận hành'), ('two-thirds of the test pressure', 'hai phần ba áp suất thử'), ('the set pressure of the relief valve', 'áp suất đặt của van an toàn')],
    '§345.2.2(a).', f'{R} §345.2.2(a)', book='closed', diff=2)
add('M4.3', 'leak', 'Dial pressure gages used in leak testing shall have a range of not less than ___ nor more than ___ times the test pressure:',
    'Đồng hồ kim dùng khi thử kín phải có thang đo không nhỏ hơn ___ và không lớn hơn ___ lần áp suất thử:',
    ('1½ ; 4', '1½ ; 4'), [('1 ; 2', '1 ; 2'), ('2 ; 4', '2 ; 4'), ('1½ ; 3', '1½ ; 3')],
    'Nên khoảng gấp đôi; không dưới 1,5 và không quá 4 lần.', f'{R} §345.2.2(d)(2)', book='closed', diff=2)
add('M4.3', 'leak', 'Leak test gages shall have been calibrated within ___ prior to each test (unless the owner approves otherwise):',
    'Đồng hồ thử phải được hiệu chuẩn trong vòng ___ trước mỗi lần thử (trừ khi chủ đầu tư cho phép khác):',
    same('12 months'), [same('6 months'), same('24 months'), same('3 months')], '§345.2.2(d)(5).', f'{R} §345.2.2(d)(5)', book='closed')
add('M4.3', 'leak', 'Leak tests shall be conducted:', 'Thử kín phải được thực hiện:',
    ('after any heat treatment has been completed', 'sau khi đã hoàn tất mọi xử lý nhiệt'),
    [('before PWHT, so that leaks can be repaired without re-heat treatment', 'trước PWHT để sửa rò không phải xử lý nhiệt lại'),
     ('before the examinations required by para. 341', 'trước các kiểm tra theo §341'),
     ('after the piping has been insulated', 'sau khi ống đã bọc cách nhiệt')],
    '§345.2.2(b): sau xử lý nhiệt; §345.1: sau kiểm tra §341; mối nối để trần.', f'{R} §345.1, §345.2.2(b)', book='closed')
add('M4.3', 'leak', 'If a flammable liquid is used as the hydrostatic test fluid, its flash point shall be at least:',
    'Nếu dùng chất lỏng cháy được làm lưu chất thử thuỷ lực, điểm chớp cháy phải ít nhất:', same('120 °F (49 °C)'),
    [same('100 °F (38 °C)'), same('140 °F (60 °C)'), same('200 °F (93 °C)')], '§345.4.1.', f'{R} §345.4.1', book='closed', diff=2)
add('M4.3', 'leak', 'A preliminary pneumatic test prior to hydrostatic testing, to locate major leaks, may be made using air at no more than:',
    'Thử sơ bộ bằng khí trước khi thử thuỷ lực, để tìm rò lớn, được dùng không khí ở áp suất không quá:',
    same('25 psig (170 kPa)'), [same('15 psig (105 kPa)'), same('50 psig (345 kPa)'), same('10 % of the test pressure')], '§345.2.1(c).', f'{R} §345.2.1(c)', book='closed', diff=2)
for P, S, ST in [(600, 16500, 20000), (400, 20000, 20000), (285, 15800, 20000), (750, 17900, 20000)]:
    PT = 1.5 * P * ST / S
    add('M4.3', 'hydro-calc',
        f'Design pressure {P} psig. Allowable stress at design temperature S = {S:,} psi; at test temperature S<sub>T</sub> = {ST:,} psi. The minimum hydrostatic test pressure is closest to:',
        f'Áp suất thiết kế {P} psig. Ứng suất cho phép ở nhiệt độ thiết kế S = {S:,} psi; ở nhiệt độ thử S<sub>T</sub> = {ST:,} psi. Áp suất thử thuỷ lực tối thiểu gần nhất với:',
        (f'{PT:,.0f} psig', f'{PT:,.0f} psig'.replace(',', '.')),
        [(f'{1.1*P*ST/S:,.0f} psig', f'{1.1*P*ST/S:,.0f} psig'.replace(',', '.')), (f'{1.5*P*S/ST if S != ST else 1.25*P:,.0f} psig', f'{1.5*P*S/ST if S != ST else 1.25*P:,.0f} psig'.replace(',', '.')),
         (f'{1.33*P:,.0f} psig' if S != ST else f'{2*P:,.0f} psig', (f'{1.33*P:,.0f} psig' if S != ST else f'{2*P:,.0f} psig').replace(',', '.'))],
        f'P<sub>T</sub> = 1,5 × P × S<sub>T</sub>/S = 1,5 × {P} × {ST}/{S} = {PT:,.0f} psig.'.replace(',', '.'), f'{R} §345.4.2 eq. (24)', diff=2)
add('M4.3', 'pneu', 'Per B31.3-2024, the pneumatic leak test pressure shall be not less than ___ times the design pressure:',
    'Theo B31.3-2024, áp suất thử khí nén không nhỏ hơn ___ lần áp suất thiết kế:', same('1.1'), [same('1.25'), same('1.5'), same('1.33')],
    '§345.5.4: ≥ 1,1P và ≤ min(1,33P; 90 % giới hạn §345.2.1(a)).', f'{R} §345.5.4', book='closed')
add('M4.3', 'pneu', 'Per B31.3-2024, the pneumatic test pressure shall not exceed the lesser of 90 % of the §345.2.1(a) limit and:',
    'Theo B31.3-2024, áp suất thử khí nén không vượt giá trị nhỏ hơn giữa 90 % giới hạn §345.2.1(a) và:',
    ('1.33 times the design pressure', '1,33 lần áp suất thiết kế'),
    [('1.5 times the design pressure', '1,5 lần áp suất thiết kế'), ('1.1 times the design pressure', '1,1 lần áp suất thiết kế'), ('the hydrostatic test pressure', 'áp suất thử thuỷ lực')],
    'Bản 2024 thêm giới hạn trên 1,33P.', f'{R} §345.5.4', book='closed', diff=2)
add('M4.3', 'pneu', 'During a pneumatic test the pressure relief device shall be set at no higher than ___ of the test pressure (test pressure ≥ 100 psi):',
    'Khi thử khí nén, van an toàn đặt không cao hơn ___ áp suất thử (áp suất thử ≥ 100 psi):', same('110 %'), [same('105 %'), same('120 %'), same('133 %')],
    '§345.5.2: 110 %; dưới 100 psi được tới +10 psi.', f'{R} §345.5.2', book='closed')
add('M4.3', 'pneu', 'In a pneumatic test, the preliminary check of all joints is made when pressure reaches the lesser of:',
    'Khi thử khí nén, kiểm tra sơ bộ mọi mối nối được làm khi áp suất đạt giá trị nhỏ hơn giữa:',
    ('one-half the test pressure or 25 psig', 'một nửa áp suất thử hoặc 25 psig'),
    [('one-third the test pressure or 15 psig', 'một phần ba áp suất thử hoặc 15 psig'), ('the design pressure or 100 psig', 'áp suất thiết kế hoặc 100 psig'), ('25 % of the test pressure or 50 psig', '25 % áp suất thử hoặc 50 psig')],
    '§345.5.5. Sau đó tăng từng nấc tới áp suất thử rồi hạ về áp suất thiết kế để kiểm tra.', f'{R} §345.5.5', book='closed', diff=2)
add('M4.3', 'leak', 'Piping attached to a vessel may be tested with the vessel at the vessel test pressure (when the piping test pressure is higher and isolation is impracticable) provided the owner approves and the vessel test pressure is not less than ___ of the piping test pressure:',
    'Ống nối với bình được thử chung ở áp suất thử của bình (khi áp thử ống cao hơn và không tách được) nếu chủ đầu tư đồng ý và áp thử bình không nhỏ hơn ___ áp thử ống:',
    same('77 %'), [same('67 %'), same('85 %'), same('90 %')], '§345.4.3(b).', f'{R} §345.4.3(b)', book='closed', diff=3)
add('M4.3', 'leak', 'For a sensitive leak test using the Bubble Test – Direct Pressure Technique, the test pressure shall be at least the lesser of:',
    'Với thử nhạy bằng Bubble Test – Direct Pressure, áp suất thử ít nhất bằng giá trị nhỏ hơn giữa:',
    ('15 psig (105 kPa) or 25 % of the design pressure', '15 psig (105 kPa) hoặc 25 % áp suất thiết kế'),
    [('25 psig (170 kPa) or 50 % of the design pressure', '25 psig (170 kPa) hoặc 50 % áp suất thiết kế'),
     ('10 psig (70 kPa) or 10 % of the design pressure', '10 psig (70 kPa) hoặc 10 % áp suất thiết kế'),
     ('the design pressure or 100 psig', 'áp suất thiết kế hoặc 100 psig')],
    '§345.8.2(a).', f'{R} §345.8.2', book='closed', diff=3)
add('M4.3', 'leak', 'Externally pressured piping shall be leak tested at an internal gage pressure of 1.5 times the external differential pressure, but not less than:',
    'Ống chịu áp ngoài được thử bằng áp trong 1,5 lần chênh áp ngoài, nhưng không nhỏ hơn:', same('15 psig (105 kPa)'),
    [same('25 psig (170 kPa)'), same('10 psig (70 kPa)'), same('50 psig (345 kPa)')], '§345.2.4(a).', f'{R} §345.2.4', book='closed', diff=2)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
