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

# ---------- M4.4 Impact testing ----------
add('M4.4', 'impact', 'A carbon steel has a letter (A, B, C or D) in the Min. Temp. column of Table A-1. The minimum temperature without impact testing is found from:',
    'Thép cacbon có chữ (A, B, C, D) ở cột Min. Temp. của Table A-1. Nhiệt độ tối thiểu không cần thử va đập tra từ:',
    ('Figure 323.2.2-1 (Table 323.2.2-2) using nominal thickness', 'Figure 323.2.2-1 (Table 323.2.2-2) theo chiều dày danh nghĩa'),
    [('Table 323.3.5-1 using the specified tensile strength', 'Table 323.3.5-1 theo độ bền kéo quy định'),
     ('Table 330.1.1-1 using the P-Number of the material', 'Table 330.1.1-1 theo số P-No. của vật liệu'),
     ('Table C-1C using the design minimum temperature', 'Table C-1C theo nhiệt độ thiết kế thấp nhất')],
    '§323.2.2(e): chữ trong cột Min. Temp. → đường cong Figure 323.2.2-1, dạng bảng là Table 323.2.2-2.', f'{R} §323.2.2(e)', book='open', diff=1)
for T, curve, val in [('0.750', 'B', '15 °F'), ('1.000', 'C', '−3 °F'), ('0.375', 'A', '18 °F'), ('2.000', 'D', '−4 °F')]:
    alts = {'15 °F': ['−20 °F', '33 °F', '−15 °F'], '−3 °F': ['33 °F', '−15 °F', '−30 °F'], '18 °F': ['−20 °F', '32 °F', '−55 °F'], '−4 °F': ['26 °F', '−30 °F', '11 °F']}[val]
    add('M4.4', 'impact', f'Using Table 323.2.2-2, the lowest exemption temperature for a curve {curve} material with nominal thickness {T} in. is:',
        f'Theo Table 323.2.2-2, nhiệt độ miễn thử thấp nhất của vật liệu đường cong {curve}, chiều dày danh nghĩa {T.replace(".", ",")} in là:',
        same(val), [same(a) for a in alts], f'Tra hàng {T.replace(".", ",")} in, cột {curve}.', f'{R} Table 323.2.2-2', book='open', diff=2)
add('M4.4', 'impact', 'Curve B pipe, 0.75 in. nominal wall, design minimum temperature 0 °F, stress ratio above 0.3 and no reduction taken. Impact testing of the base metal is:',
    'Ống đường cong B, dày danh nghĩa 0,75 in, nhiệt độ thiết kế thấp nhất 0 °F, tỉ số ứng suất trên 0,3, không áp dụng giảm. Thử va đập vật liệu gốc:',
    ('required, because 0 °F is colder than the 15 °F exemption temperature', 'bắt buộc, vì 0 °F lạnh hơn nhiệt độ miễn thử 15 °F'),
    [('not required, because 0 °F is warmer than the −20 °F exemption temperature', 'không cần, vì 0 °F ấm hơn nhiệt độ miễn thử −20 °F'),
     ('not required, because curve B materials are always exempt above −20 °F', 'không cần, vì vật liệu đường cong B luôn miễn thử trên −20 °F'),
     ('required only for the welds, because the base metal is exempt to −55 °F', 'chỉ bắt buộc cho mối hàn, vì vật liệu gốc được miễn tới −55 °F')],
    'Table 323.2.2-2: B, 0,75 in → 15 °F. 0 °F lạnh hơn → phải thử.', f'{R} §323.2.2(e), Table 323.2.2-2', book='open', diff=2)
add('M4.4', 'impact', 'For steels, impact testing is not required (including welds) when the stress ratio is 0.3 or less, para. 323.2.2(c) applies, and the design minimum temperature is warmer than or equal to:',
    'Với thép, không cần thử va đập (kể cả mối hàn) khi tỉ số ứng suất ≤ 0,3, thoả §323.2.2(c), và nhiệt độ thiết kế thấp nhất ấm hơn hoặc bằng:',
    same('−155 °F (−104 °C)'), [same('−55 °F (−48 °C)'), same('−20 °F (−29 °C)'), same('−320 °F (−196 °C)')],
    '§323.2.2(g).', f'{R} §323.2.2(g)', book='closed', diff=2)
add('M4.4', 'impact', 'Using the stress-ratio reduction of Figure 323.2.2-2, the minimum temperature of a carbon steel not qualified by impact testing may be reduced to no colder than:',
    'Dùng mức giảm theo tỉ số ứng suất ở Figure 323.2.2-2, nhiệt độ tối thiểu của thép cacbon chưa thử va đập được hạ nhưng không lạnh hơn:',
    same('−55 °F (−48 °C)'), [same('−20 °F (−29 °C)'), same('−155 °F (−104 °C)'), same('0 °F (−18 °C)')],
    '§323.2.2(h).', f'{R} §323.2.2(h)', book='closed', diff=2)
add('M4.4', 'impact', 'For steel materials, welds require impact testing if either base metal requires it, or if the design minimum temperature is colder than:',
    'Với thép, mối hàn phải thử va đập nếu một trong hai vật liệu gốc phải thử, hoặc nhiệt độ thiết kế thấp nhất lạnh hơn:',
    same('−20 °F (−29 °C)'), [same('0 °F (−18 °C)'), same('−55 °F (−48 °C)'), same('32 °F (0 °C)')],
    '§323.2.2(f).', f'{R} §323.2.2(f)', book='closed', diff=1)
add('M4.4', 'impact', 'Impact tests are not required when the maximum obtainable Charpy specimen has a width along the notch of less than:',
    'Không cần thử va đập khi mẫu Charpy lớn nhất lấy được có bề rộng dọc rãnh nhỏ hơn:',
    same('2.5 mm (0.098 in.)'), [same('5 mm (0.197 in.)'), same('3.3 mm (0.131 in.)'), same('10 mm (0.394 in.)')],
    'Table 323.2.2-1, Notes (4), (5).', f'{R} Table 323.2.2-1 Notes', book='closed', diff=1)
add('M4.4', 'impact', 'For carbon steel with SMTS ≤ 65 ksi (fully deoxidized), the minimum average Charpy energy for three standard specimens is:',
    'Thép cacbon SMTS ≤ 65 ksi (khử ô xy hoàn toàn), năng lượng Charpy trung bình tối thiểu của 3 mẫu chuẩn là:',
    same('13 ft-lbf (18 J)'), [same('10 ft-lbf (14 J)'), same('15 ft-lbf (20 J)'), same('20 ft-lbf (27 J)')],
    'Table 323.3.5-1 (nhãn cột cần đối chiếu PDF).', f'{R} Table 323.3.5-1', book='open', diff=2)
add('M4.4', 'impact', 'For steels with SMTS of 95 ksi or more, the Charpy acceptance criterion is a minimum lateral expansion of:',
    'Thép có SMTS từ 95 ksi trở lên, tiêu chí Charpy là độ giãn ngang tối thiểu:',
    same('0.015 in. (0.38 mm)'), [same('0.010 in. (0.25 mm)'), same('0.025 in. (0.64 mm)'), same('0.030 in. (0.76 mm)')],
    'Table 323.3.5-1.', f'{R} Table 323.3.5-1', book='closed', diff=2)
add('M4.4', 'impact', 'For impact testing exemption by curve, thicker material of the same curve has a lowest exemption temperature that is:',
    'Với miễn thử theo đường cong, vật liệu dày hơn cùng đường cong có nhiệt độ miễn thử thấp nhất:',
    ('higher (warmer), so impact testing is more likely required', 'cao hơn (ấm hơn), nên dễ phải thử va đập hơn'),
    [('lower (colder), so impact testing is less likely required', 'thấp hơn (lạnh hơn), nên ít phải thử va đập hơn'),
     ('unchanged, since the curve depends only on the material grade', 'không đổi, vì đường cong chỉ phụ thuộc mác vật liệu'),
     ('lower for curves A and B and higher for curves C and D', 'thấp hơn với đường A, B và cao hơn với đường C, D')],
    'Table 323.2.2-2: giá trị tăng dần theo chiều dày ở mọi đường cong.', f'{R} Table 323.2.2-2', book='closed', diff=1)

# ---------- M4.5 Preheat / PWHT ----------
add('M4.5', 'preheat', 'Minimum preheat for P-No. 1 carbon steel, greater nominal thickness 1.25 in., carbon content 0.32 %:',
    'Gia nhiệt tối thiểu cho thép cacbon P-No. 1, chiều dày danh nghĩa lớn hơn 1,25 in, hàm lượng C 0,32 %:',
    same('200 °F (95 °C)'), [same('50 °F (10 °C)'), same('250 °F (120 °C)'), same('300 °F (150 °C)')],
    'Table 330.1.1-1: P-No. 1, > 1 in và C > 0,30 % → 200 °F.', f'{R} Table 330.1.1-1', book='open', diff=2)
add('M4.5', 'preheat', 'Minimum preheat for P-No. 1 carbon steel, greater nominal thickness 0.875 in., carbon content 0.32 %:',
    'Gia nhiệt tối thiểu cho thép cacbon P-No. 1, chiều dày danh nghĩa lớn hơn 0,875 in, C 0,32 %:',
    same('50 °F (10 °C)'), [same('200 °F (95 °C)'), same('100 °F (38 °C)'), same('250 °F (120 °C)')],
    'Không quá 1 in → 50 °F, bất kể cacbon.', f'{R} Table 330.1.1-1', book='open', diff=2)
add('M4.5', 'preheat', 'Minimum preheat for a P-No. 5A material with SMTS of 60 ksi:',
    'Gia nhiệt tối thiểu cho vật liệu P-No. 5A có SMTS 60 ksi:',
    same('300 °F (150 °C)'), [same('400 °F (200 °C)'), same('250 °F (120 °C)'), same('200 °F (95 °C)')],
    'P-No. 5A/5B: SMTS ≤ 60 ksi → 300 °F; > 60 ksi → 400 °F.', f'{R} Table 330.1.1-1', book='open', diff=2)
add('M4.5', 'preheat', 'A P-No. 1 pipe (0.5 in., C 0.20 %) is welded to a P-No. 4 fitting. The minimum preheat is:',
    'Ống P-No. 1 (0,5 in, C 0,20 %) hàn với phụ kiện P-No. 4. Gia nhiệt tối thiểu là:',
    same('250 °F (120 °C)'), [same('50 °F (10 °C)'), same('150 °F (65 °C)'), same('200 °F (95 °C)')],
    'Khác P-No. → dùng mức cao hơn: P-No. 4 là 250 °F.', f'{R} §330.1', book='open', diff=2)
add('M4.5', 'preheat', 'The preheat zone shall extend beyond each edge of the weld at least:',
    'Vùng gia nhiệt phải kéo dài ra mỗi bên mép mối hàn ít nhất:',
    ('3 in. or 1.5 times the greater nominal thickness, whichever is greater', '3 in hoặc 1,5 lần chiều dày danh nghĩa lớn hơn, lấy số lớn hơn'),
    [('1 in. or 2 times the greater nominal thickness, whichever is greater', '1 in hoặc 2 lần chiều dày danh nghĩa lớn hơn, lấy số lớn hơn'),
     ('3 in. or 1.5 times the greater nominal thickness, whichever is less', '3 in hoặc 1,5 lần chiều dày danh nghĩa lớn hơn, lấy số nhỏ hơn'),
     ('6 in. or 3 times the thinner nominal thickness, whichever is greater', '6 in hoặc 3 lần chiều dày danh nghĩa nhỏ hơn, lấy số lớn hơn')],
    '§330.1.3.', f'{R} §330.1.3', book='closed', diff=2)
add('M4.5', 'pwht', 'The PWHT holding temperature range for P-No. 1 materials is:',
    'Khoảng nhiệt độ giữ PWHT cho vật liệu P-No. 1 là:',
    same('1,100–1,200 °F (595–650 °C)'), [same('1,200–1,300 °F (650–705 °C)'), same('1,250–1,400 °F (675–760 °C)'), same('1,000–1,100 °F (540–595 °C)')],
    'Table 331.1.1-1.', f'{R} Table 331.1.1-1', book='closed', diff=1)
add('M4.5', 'pwht', 'The PWHT holding temperature range for P-No. 5B materials is:',
    'Khoảng nhiệt độ giữ PWHT cho vật liệu P-No. 5B là:',
    same('1,250–1,400 °F (675–760 °C)'), [same('1,100–1,200 °F (595–650 °C)'), same('1,400–1,475 °F (760–800 °C)'), same('1,200–1,300 °F (650–705 °C)')],
    'Table 331.1.1-1.', f'{R} Table 331.1.1-1', book='open', diff=2)
add('M4.5', 'pwht', 'For P-No. 8 austenitic stainless steel, Table 331.1.1-1 requires PWHT:',
    'Với thép không gỉ austenit P-No. 8, Table 331.1.1-1 yêu cầu PWHT:',
    ('none (PWHT is not required)', 'không yêu cầu'),
    [('1,100–1,200 °F for all thicknesses', '1.100–1.200 °F cho mọi chiều dày'), ('1,900 °F solution anneal over 3/4 in.', 'ủ hoà tan 1.900 °F khi dày trên 3/4 in'), ('1,400–1,475 °F over 1/2 in. thick', '1.400–1.475 °F khi dày trên 1/2 in')],
    'Table 331.1.1-1: P-No. 8 không yêu cầu.', f'{R} Table 331.1.1-1', book='closed', diff=1)
add('M4.5', 'pwht', 'The minimum PWHT holding time for a P-No. 1 weld with control thickness 3 in. is:',
    'Thời gian giữ PWHT tối thiểu cho mối hàn P-No. 1 có chiều dày kiểm soát 3 in là:',
    same('2 h 15 min'), [same('3 h'), same('2 h'), same('3 h 15 min')],
    'Trên 2 in: 2 h + 15 min cho mỗi inch vượt 2 in → 2 h 15 min.', f'{R} Table 331.1.1-1', book='open', diff=3)
add('M4.5', 'pwht', 'The minimum PWHT holding time for a P-No. 1 weld with control thickness 0.75 in. is:',
    'Thời gian giữ PWHT tối thiểu cho mối hàn P-No. 1 có chiều dày kiểm soát 0,75 in là:',
    same('45 min'), [same('1 h'), same('15 min'), same('2 h')],
    '1 h/in, tối thiểu 15 min → 0,75 h = 45 min.', f'{R} Table 331.1.1-1', book='open', diff=2)
add('M4.5', 'pwht', 'For PWHT, the control thickness is:',
    'Với PWHT, chiều dày kiểm soát là:',
    ('the lesser of the weld thickness and the material thickness', 'số nhỏ hơn giữa chiều dày mối hàn và chiều dày vật liệu'),
    [('the greater of the weld thickness and the material thickness', 'số lớn hơn giữa chiều dày mối hàn và chiều dày vật liệu'),
     ('the nominal thickness of the thicker component at the joint', 'chiều dày danh nghĩa của chi tiết dày hơn tại mối nối'),
     ('the minimum required thickness tm of the thinner component', 'chiều dày tối thiểu yêu cầu tm của chi tiết mỏng hơn')],
    '§331.1.3. Chiều dày chi tiết dày hơn là cách tra gia nhiệt, không phải PWHT.', f'{R} §331.1.3', book='closed', diff=2)
add('M4.5', 'pwht', 'A P-No. 1 Gr. 1 weld cannot reach 1,100 °F. Using Table 331.1.2-1 at 1,000 °F (100 °F below minimum), the minimum holding time for 1 in. is:',
    'Mối hàn P-No. 1 Gr. 1 không đạt được 1.100 °F. Theo Table 331.1.2-1 ở 1.000 °F (hạ 100 °F), thời gian giữ tối thiểu cho 1 in là:',
    same('4 h'), [same('2 h'), same('10 h'), same('1 h')],
    'Hạ 50 °F → 2 h; 100 °F → 4 h; 150 °F → 10 h; 200 °F → 20 h.', f'{R} Table 331.1.2-1', book='open', diff=2)
add('M4.5', 'pwht', 'Alternate PWHT temperatures more than 100 °F below the minimum (Table 331.1.2-1) are permitted only for:',
    'Nhiệt độ PWHT thay thế thấp hơn mức tối thiểu quá 100 °F (Table 331.1.2-1) chỉ cho phép với:',
    same('P-No. 1, Group Nos. 1 and 2'), [same('P-Nos. 1 and 3, all groups'), same('P-No. 3 and P-No. 4'), same('P-Nos. 4, 5A and 5B')],
    'Ghi chú của Table 331.1.2-1.', f'{R} Table 331.1.2-1', book='closed', diff=3)
add('M4.5', 'pwht', 'Which material has no PWHT exemption in Table 331.1.3-1?',
    'Vật liệu nào không có miễn trừ PWHT trong Table 331.1.3-1?',
    same('P-No. 5B'), [same('P-No. 1'), same('P-No. 3'), same('P-No. 4')],
    'P-No. 5B: không có miễn trừ.', f'{R} Table 331.1.3-1', book='open', diff=2)
add('M4.5', 'pwht', 'A P-No. 1 weld, 1.25 in. nominal thickness, made with multilayer passes, is exempt from PWHT if it was preheated to at least:',
    'Mối hàn P-No. 1 dày danh nghĩa 1,25 in, hàn nhiều lớp, được miễn PWHT nếu đã gia nhiệt tối thiểu:',
    same('200 °F (95 °C)'), [same('50 °F (10 °C)'), same('300 °F (150 °C)'), same('250 °F (120 °C)')],
    'Table 331.1.3-1, P-No. 1.', f'{R} Table 331.1.3-1', book='open', diff=2)
add('M4.5', 'pwht', 'Above 600 °F, the PWHT heating rate for a 2 in. thick component shall not exceed:',
    'Trên 600 °F, tốc độ nung PWHT cho chi tiết dày 2 in không vượt:',
    same('600 °F/h'), [same('300 °F/h'), same('400 °F/h'), same('1,200 °F/h')],
    '600 ÷ (2/2) = 600 °F/h, và không bao giờ quá 600 °F/h.', f'{R} §331.1.4', book='closed', diff=3)

# ---------- M4.6 Thermal expansion ----------
def exp_q(L, t1, t2, grp, e1, e2):
    dl = (e2 - e1) * L / 100
    wrong = [e2 * L / 100 if e1 != 0 else e2 * L / 100 * 1.36, dl / 12, (e2 + e1) * L / 100 if e1 != 0 else dl * 2]
    ws = []
    for w in wrong:
        if abs(w - dl) > 0.05 and all(abs(w - x) > 0.05 for x in ws):
            ws.append(w)
    while len(ws) < 3:
        ws.append(dl * (1.5 + 0.5 * len(ws)))
    gname = {'1': ('carbon steel', 'thép cacbon'), '3': ('austenitic stainless steel', 'thép không gỉ austenit')}[grp]
    add('M4.6', 'expansion', f'A {L} ft {gname[0]} line goes from {t1} °F to {t2} °F. Using Table C-1C, the length change is about:',
        f'Đường ống {gname[1]} dài {L} ft chuyển từ {t1} °F lên {t2} °F. Theo Table C-1C, độ thay đổi chiều dài khoảng:',
        (f'{dl:.2f} in.', f'{fv(dl, 2)} in'), [(f'{w:.2f} in.', f'{fv(w, 2)} in') for w in ws[:3]],
        f'ΔL = ({e2} − {e1}) × {L}/100 = {fv(dl, 2)} in.', f'{R} Table C-1C', book='open', diff=2)
exp_q(250, 70, 400, '1', 0, 2.8)
exp_q(100, 200, 500, '1', 1.0, 3.7)
exp_q(150, 70, 300, '3', 0, 2.5)
exp_q(80, 300, 600, '1', 1.9, 4.7)
add('M4.6', 'expansion', 'Table C-1C values of total linear thermal expansion are referenced to a base temperature of:',
    'Giá trị tổng giãn nở tuyến tính trong Table C-1C lấy mốc nhiệt độ:',
    same('70 °F (21 °C)'), [same('32 °F (0 °C)'), same('100 °F (38 °C)'), same('the installation temperature')],
    'Table C-1C: giữa 70 °F và nhiệt độ chỉ định.', f'{R} Table C-1C', book='closed', diff=1)
add('M4.6', 'expansion', 'Compared with carbon steel over the same temperature change, austenitic stainless steel piping expands:',
    'So với thép cacbon cùng mức thay đổi nhiệt độ, ống thép không gỉ austenit giãn nở:',
    ('more, roughly 1.3 to 1.4 times as much', 'nhiều hơn, khoảng 1,3 đến 1,4 lần'),
    [('less, roughly 0.7 times as much', 'ít hơn, khoảng 0,7 lần'), ('about the same amount', 'gần như bằng nhau'), ('more, roughly 2 to 3 times as much', 'nhiều hơn, khoảng 2 đến 3 lần')],
    'Ở 400 °F: 3,8 so với 2,8 in/100 ft ≈ 1,36 lần.', f'{R} Table C-1C', book='open', diff=2)
add('M4.6', 'expansion', 'Using Table C-1C (carbon steel: 1.9 in./100 ft at 300 °F, 2.8 in./100 ft at 400 °F), the value at 350 °F by linear interpolation is:',
    'Theo Table C-1C (thép cacbon: 1,9 in/100 ft ở 300 °F, 2,8 ở 400 °F), nội suy tuyến tính ở 350 °F được:',
    same('2.35 in./100 ft'), [same('2.80 in./100 ft'), same('2.15 in./100 ft'), same('1.90 in./100 ft')],
    '1,9 + 0,9 × 50/100 = 2,35.', f'{R} Table C-1C', book='open', diff=2)
add('M4.6', 'expansion', 'Per §319.1, a piping system shall have sufficient flexibility to prevent thermal expansion from causing all of the following EXCEPT:',
    'Theo §319.1, hệ thống ống phải đủ mềm dẻo để giãn nở nhiệt không gây ra các điều sau, NGOẠI TRỪ:',
    ('internal corrosion under deposits at low points', 'ăn mòn bên trong dưới cặn ở điểm thấp'),
    [('failure of piping or supports from overstress', 'hư hỏng ống hoặc giá đỡ do quá ứng suất'),
     ('leakage at joints such as flanges', 'rò rỉ ở mối nối như mặt bích'),
     ('detrimental stresses in connected equipment', 'ứng suất có hại lên thiết bị nối với ống')],
    'Ăn mòn dưới cặn không phải hệ quả của thiếu độ mềm dẻo.', f'{R} §319.1', book='closed', diff=1)

# ---------- M4.7 Examination ----------
add('M4.7', 'exam', 'For Normal Fluid Service, random RT or UT is required on at least what portion of circumferential butt and miter groove welds?',
    'Với lưu chất thường, RT hoặc UT ngẫu nhiên áp dụng cho ít nhất bao nhiêu mối hàn giáp mối vòng và mối vát?',
    same('5 % within each designated lot'), [same('10 % within each designated lot'), same('5 % of the total project welds'), same('20 % within each designated lot')],
    '§341.4.1(b)(1).', f'{R} §341.4.1(b)', book='closed', diff=1)
add('M4.7', 'exam', 'For Normal Fluid Service, the visual examination of completed welds shall cover:',
    'Với lưu chất thường, kiểm tra bằng mắt các mối hàn đã hoàn thành phải bao gồm:',
    same('100 % of completed welds'), [same('5 % of completed welds'), same('10 % of completed welds'), same('20 % of completed welds')],
    '§341.4.1(a)(3), trừ chi tiết làm theo tiêu chuẩn liệt kê.', f'{R} §341.4.1(a)', book='closed', diff=1)
add('M4.7', 'exam', 'Piping in Category D Fluid Service requires, unless the engineering design specifies otherwise:',
    'Ống lưu chất Category D, trừ khi thiết kế quy định khác, yêu cầu:',
    ('visual examination only', 'chỉ kiểm tra bằng mắt'),
    [('5 % random radiography', 'chụp phim ngẫu nhiên 5 %'), ('100 % radiography of girth welds', 'chụp phim 100 % mối hàn vòng'), ('magnetic particle on all welds', 'kiểm từ tính mọi mối hàn')],
    '§341.4.2.', f'{R} §341.4.2', book='closed', diff=1)
add('M4.7', 'exam', 'For piping under severe cyclic conditions, circumferential butt welds shall be examined by:',
    'Ống làm việc ở điều kiện chu kỳ khắc nghiệt, mối hàn giáp mối vòng phải kiểm tra bằng:',
    ('100 % radiography (or 100 % UT if specified)', 'chụp phim 100 % (hoặc UT 100 % nếu được quy định)'),
    [('5 % random radiography per lot', 'chụp phim ngẫu nhiên 5 % mỗi lô'), ('20 % random radiography per lot', 'chụp phim ngẫu nhiên 20 % mỗi lô'), ('visual examination only', 'chỉ kiểm tra bằng mắt')],
    '§341.4.3(b).', f'{R} §341.4.3', book='closed', diff=1)
add('M4.7', 'exam', 'A random radiograph in a designated lot reveals a defect. The next step under progressive sampling is to examine:',
    'Một phim chụp ngẫu nhiên trong lô phát hiện khuyết tật. Bước tiếp theo theo lấy mẫu luỹ tiến là kiểm tra:',
    ('two additional joints by the same welder in the same lot', 'thêm 2 mối cùng thợ hàn trong cùng lô'),
    [('one additional joint by the same welder in the same lot', 'thêm 1 mối cùng thợ hàn trong cùng lô'),
     ('two additional joints by any welder in the same lot', 'thêm 2 mối của bất kỳ thợ nào trong cùng lô'),
     ('all remaining joints in the lot by the same welder', 'toàn bộ mối còn lại của cùng thợ trong lô')],
    '§341.3.4(a).', f'{R} §341.3.4', book='closed', diff=1)
add('M4.7', 'exam', 'In progressive sampling, the second set of additional joints also reveals a defect. The remaining unexamined joints in the lot shall be:',
    'Khi lấy mẫu luỹ tiến, đợt mối bổ sung thứ hai vẫn có khuyết tật. Các mối còn lại chưa kiểm trong lô phải:',
    ('fully examined (repairing defects) or replaced', 'kiểm tra toàn bộ (sửa mối hỏng) hoặc thay mới'),
    [('accepted after repair of the defective joints', 'được chấp nhận sau khi sửa các mối hỏng'),
     ('sampled again at two joints per defect', 'lấy mẫu tiếp 2 mối cho mỗi mối hỏng'),
     ('leak tested at 1.5 times design pressure', 'thử kín ở 1,5 lần áp suất thiết kế')],
    '§341.3.4(e).', f'{R} §341.3.4(e)', book='closed', diff=2)
add('M4.7', 'exam', 'Acceptance criterion C (Normal Fluid Service girth weld) limits cumulative incomplete fusion and incomplete penetration to:',
    'Tiêu chí C (mối hàn vòng, lưu chất thường) giới hạn tổng chiều dài không ngấu và thiếu ngấu:',
    ('1.5 in. in any 6 in. or 25 % of weld length, whichever is less', '1,5 in trong 6 in bất kỳ hoặc 25 % chiều dài, lấy số nhỏ hơn'),
    [('1.5 in. in any 6 in. or 25 % of weld length, whichever is greater', '1,5 in trong 6 in bất kỳ hoặc 25 % chiều dài, lấy số lớn hơn'),
     ('1 in. in any 12 in. or 8 % of weld length, whichever is less', '1 in trong 12 in bất kỳ hoặc 8 % chiều dài, lấy số nhỏ hơn'),
     ('zero; no incomplete fusion or penetration is permitted at all', 'bằng 0; không cho phép không ngấu hay thiếu ngấu')],
    'Criterion Value Notes, ký hiệu C.', f'{R} Table 341.3.2-1', book='open', diff=2)
add('M4.7', 'exam', 'Maximum weld reinforcement height (criterion L) for a butt weld with Tw = 3/8 in.:',
    'Chiều cao gia cường tối đa (tiêu chí L) cho mối hàn giáp mối có Tw = 3/8 in:',
    same('1/8 in. (3 mm)'), [same('1/16 in. (1.5 mm)'), same('5/32 in. (4 mm)'), same('3/16 in. (5 mm)')],
    'Tw > 1/4 tới 1/2 in → 1/8 in.', f'{R} Table 341.3.2-1', book='open', diff=2)
add('M4.7', 'exam', 'Maximum weld reinforcement height (criterion L) for a butt weld with Tw = 1.25 in.:',
    'Chiều cao gia cường tối đa (tiêu chí L) cho mối hàn giáp mối có Tw = 1,25 in:',
    same('3/16 in. (5 mm)'), [same('5/32 in. (4 mm)'), same('1/8 in. (3 mm)'), same('1/4 in. (6 mm)')],
    'Tw > 1 in → 3/16 in.', f'{R} Table 341.3.2-1', book='open', diff=2)
add('M4.7', 'exam', 'In Table 341.3.2-1, a rounded indication is one whose maximum length is no more than:',
    'Trong Table 341.3.2-1, chỉ thị tròn là chỉ thị có chiều dài lớn nhất không quá:',
    same('3 times its width'), [same('2 times its width'), same('4 times its width'), same('1/4 in. regardless of width')],
    'Criterion Value Notes, Note (2).', f'{R} Table 341.3.2-1 Note (2)', book='closed', diff=2)
add('M4.7', 'exam', 'For P-No. 4 and 5A materials, required examinations of welds are performed:',
    'Với vật liệu P-No. 4 và 5A, các kiểm tra mối hàn bắt buộc được thực hiện:',
    ('after completion of heat treatment', 'sau khi hoàn tất xử lý nhiệt'),
    [('before heat treatment, to allow repairs', 'trước xử lý nhiệt để còn kịp sửa'), ('after the leak test is completed', 'sau khi thử kín xong'),
     ('both before and after heat treatment', 'cả trước và sau xử lý nhiệt')],
    '§341.3.1(a): P-No. 3, 4, 5A, 5B, 5C, 15E.', f'{R} §341.3.1(a)', book='closed', diff=2)
add('M4.7', 'exam', 'When a girth weld examined by RT intersects a longitudinal weld, the longitudinal weld shall also be examined for at least:',
    'Khi mối hàn vòng được chụp phim giao với mối hàn dọc, mối dọc cũng phải kiểm ít nhất:',
    same('1.5 in. (38 mm) adjacent to the girth weld'), [same('6 in. (150 mm) adjacent to the girth weld'), same('3 in. (75 mm) adjacent to the girth weld'), same('its full length')],
    '§341.4.1(b)(1).', f'{R} §341.4.1(b)', book='closed', diff=3)
add('M4.7', 'exam', 'If a pneumatic leak test is to be performed, the visual examination of threaded, bolted and mechanical joints shall cover:',
    'Nếu sẽ thử kín bằng khí nén, kiểm tra bằng mắt các mối ren, bu lông và cơ khí phải bao gồm:',
    same('all such joints'), [same('5 % selected at random'), same('one joint of each type'), same('10 % selected at random')],
    '§341.4.1(a)(4).', f'{R} §341.4.1(a)(4)', book='closed', diff=2)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
