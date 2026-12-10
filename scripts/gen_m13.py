#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M13 (ôn tổng hợp liên tài liệu) -> content/certs/api570/questions/M13.json
Câu PHATECO tự soạn, mỗi câu ghi tài liệu gốc; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m13.py
"""
import json, os, random

random.seed(57013)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M13.json')
Q = []
A570 = 'API 570 (2024+Add.1)'


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='closed', diff=2, bok='Toàn bộ'):
    pos = len(Q) % 4
    ds, seen = [], {correct[0]}
    for x in distract:
        if x[0] not in seen: ds.append(x); seen.add(x[0])
    ds = ds[:3]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    assert len(set(o[0] for o in opts)) == 4, stem
    Q.append({'id': f'M13-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': False})


def same(x):
    return (x, x)


L = 'M13.1'
# ---- Cặp số dễ lẫn ----
add(L, 'look-alike', 'Unless otherwise specified, ASME V Article 10 limits the leak-test pressure to:', 'Trừ khi có quy định khác, ASME V Article 10 giới hạn áp thử kín ở:',
    ('25 % of the design pressure', '25 % áp thiết kế'), [('35 % of the design pressure', '35 % áp thiết kế'), ('50 % of the design pressure', '50 % áp thiết kế'), ('110 % of the operating pressure', '110 % áp vận hành')],
    'ASME V T-1044: ≤ 25 %. RP 574 và PCC-2 Art. 501 dùng 35 % cho thử kín: đừng lẫn.', 'ASME V-2023 T-1044')
add(L, 'look-alike', 'Per RP 574 (referring to PCC-2 Article 501), a tightness (leak) test is limited to about what percentage of the design pressure?', 'Theo RP 574 (dẫn PCC-2 Article 501), thử kín giới hạn khoảng bao nhiêu % áp thiết kế?',
    ('35 %', '35 %'), [('25 %', '25 %'), ('50 %', '50 %'), ('90 %', '90 %')],
    'RP 574 §13 dẫn PCC-2 Art. 501: ≤ 35 %; ASME V Article 10 mặc định ≤ 25 %.', 'API RP 574-2024 §13; ASME PCC-2–2022 Art. 501')
add(L, 'look-alike', 'Match the minimum hold time: B31.3 hydrostatic test / ASME V direct-pressure bubble test soak / API 570 buried piping leak test:', 'Ghép thời gian giữ áp: thuỷ lực B31.3 / thử bọt áp trực tiếp ASME V / thử kín ống chôn API 570:',
    same('10 min / 15 min / 8 h'), [same('15 min / 10 min / 8 h'), same('10 min / 15 min / 4 h'), same('30 min / 15 min / 24 h')],
    'B31.3 §345.2.2: 10 phút; ASME V I-1071: 15 phút; API 570 §9: 8 giờ (kiểm lại ở 4 giờ).', 'ASME B31.3-2024 §345.2.2(a); ASME V-2023 I-1071; API 570 §9.2.6')
add(L, 'look-alike', 'Direct visual examination distance: ASME V Article 9 versus RP 577:', 'Khoảng cách nhìn trực tiếp: ASME V Article 9 so với RP 577:',
    same('within 24 in. / 6 to 24 in.'), [same('6 to 24 in. / within 24 in.'), same('within 12 in. / 6 to 12 in.'), same('within 24 in. / 12 to 36 in.')],
    'ASME V T-952: trong 24 in., góc ≥ 30°; RP 577 viết 6–24 in.', 'ASME V-2023 T-952; API RP 577-2025 §8.8')
add(L, 'look-alike', 'An unadjusted contact UT reading on hot carbon steel is typically:', 'Số đo UT chưa hiệu chỉnh trên thép cacbon nóng thường:',
    ('about 1 % too thick per 100 °F (55 °C) above the standardization temperature', 'dày hơn thật khoảng 1 % mỗi 100 °F (55 °C) so với nhiệt độ chuẩn hoá'), [('about 1 % too thin per 100 °F above the standardization temperature', 'mỏng hơn thật khoảng 1 % mỗi 100 °F'), ('about 10 % too thick per 100 °F above the standardization temperature', 'dày hơn thật khoảng 10 % mỗi 100 °F'), ('accurate up to 500 °F with any standard search unit', 'chính xác tới 500 °F với mọi đầu dò thường')],
    'SE-797 §9.5 và RP 574 (M10.6) cùng quy tắc: đọc dày hơn ~1 %/100 °F → phải trừ.', 'ASME V-2023 SE-797 §9.5; API RP 574-2024')
add(L, 'look-alike', 'Which pair of surface-temperature ranges is correct (standard technique)?', 'Cặp khoảng nhiệt độ bề mặt nào đúng (kỹ thuật chuẩn)?',
    ('PT 40–125 °F (5–52 °C); bubble test 40–125 °F (5–50 °C)', 'PT 40–125 °F (5–52 °C); thử bọt 40–125 °F (5–50 °C)'), [('PT 50–125 °F; bubble test 40–200 °F', 'PT 50–125 °F; thử bọt 40–200 °F'), ('PT 40–200 °F; bubble test 40–125 °F', 'PT 40–200 °F; thử bọt 40–125 °F'), ('PT 60–100 °F; bubble test 60–100 °F', 'PT 60–100 °F; thử bọt 60–100 °F')],
    'ASME V T-652 (PT) và I-1072 (thử bọt): cùng 40–125 °F.', 'ASME V-2023 T-652; I-1072')
add(L, 'look-alike', 'Magnetic particle yoke lifting power: AC yoke / DC or permanent-magnet yoke:', 'Lực nâng gông MT: gông AC / gông DC hoặc nam châm vĩnh cửu:',
    same('10 lb / 40 lb'), [same('40 lb / 10 lb'), same('10 lb / 50 lb'), same('20 lb / 40 lb')], 'ASME V T-762.', 'ASME V-2023 T-762')
add(L, 'look-alike', 'Radiographic density through the IQI and area of interest (single film viewing):', 'Độ đen qua IQI và vùng cần đọc (xem phim đơn):',
    same('1.8 min X-ray, 2.0 min gamma, 4.0 max'), [same('2.0 min X-ray, 1.8 min gamma, 4.0 max'), same('1.8 min X-ray, 2.0 min gamma, 3.5 max'), same('1.5 min X-ray, 2.0 min gamma, 4.5 max')], 'ASME V T-282.1.', 'ASME V-2023 T-282.1')
add(L, 'look-alike', 'Where are the acceptance criteria for a new B31.3 girth weld examined by RT?', 'Tiêu chí chấp nhận mối hàn vòng B31.3 mới chụp RT nằm ở:',
    ('B31.3 Table 341.3.2-1', 'B31.3 Table 341.3.2-1'), [('ASME V Article 2', 'ASME V Article 2'), ('ASME IX QW-191', 'ASME IX QW-191'), ('API RP 577 Table 7', 'API RP 577 Table 7')],
    'Section V chỉ nêu cách kiểm, không nêu tiêu chí chấp nhận (M8.1).', 'ASME B31.3-2024 Table 341.3.2-1; ASME V-2023 T-150', book='open')

# ---- API 570 neo ----
for cls, th, ext in [('1', 5, 5), ('2', 10, 5), ('3', 10, 10)]:
    others = [(5, 5), (10, 5), (10, 10), (3, 5), (5, 10)]
    ds = [same(f'{a} years / {b} years') for a, b in others if (a, b) != (th, ext)]
    add(L, 'interval', f'API 570 Table 1 maximum intervals for a Class {cls} circuit (thickness / external visual):', f'Table 1 API 570, chu kỳ tối đa cho mạch Class {cls} (đo chiều dày / quan sát ngoài):',
        same(f'{th} years / {ext} years'), ds, f'Table 1: Class 1 5/5, Class 2 10/5, Class 3 10/10.', f'{A570} Table 1')
add(L, 'interval', 'The maximum thickness-measurement interval for an injection point is:', 'Chu kỳ đo chiều dày tối đa của điểm phun:',
    same('3 years'), [same('5 years'), same('1 year'), same('the same as the parent circuit class')], 'Table 1: điểm phun 3 năm.', f'{A570} Table 1')
add(L, 'deferral', 'A simple inspection due-date deferral (no prior deferral) may be granted for the lesser of:', 'Hoãn đơn giản (chưa từng hoãn) được tối đa giá trị nhỏ hơn của:',
    ('10 % of the inspection interval or 6 months', '10 % chu kỳ hoặc 6 tháng'), [('25 % of the interval or 12 months', '25 % chu kỳ hoặc 12 tháng'), ('10 % of the interval or 12 months', '10 % chu kỳ hoặc 12 tháng'), ('half the remaining life or 2 years', 'nửa tuổi thọ còn lại hoặc 2 năm')], 'M3.3.', f'{A570} §7.13.2')
add(L, 'scope', 'Which piping is NOT mandatory under API 570 (optional at the owner/user\'s discretion)?', 'Đường ống nào KHÔNG bắt buộc theo API 570 (tuỳ chủ sở hữu)?',
    ('steam and steam condensate piping', 'ống hơi nước và nước ngưng'), [('nitrogen piping at 200 psig', 'ống nitơ 200 psig'), ('mothballed hydrocarbon piping', 'ống hydrocacbon đang để dành'), ('hydrogen piping inside a process unit', 'ống hydro trong phân xưởng')], 'M1.1.', f'{A570} §1.2.2')
add(L, 'org', 'Who evaluates and accepts NDE results under API 570?', 'Theo API 570, ai đánh giá và chấp nhận kết quả NDE?',
    ('the authorized piping inspector', 'inspector đường ống được uỷ quyền'), [('the NDE examiner who performed the test', 'người kiểm NDE đã thực hiện'), ('the piping engineer only', 'chỉ kỹ sư đường ống'), ('the corrosion specialist', 'chuyên gia ăn mòn')], 'M1.3: examiner không cần chứng chỉ API 570; inspector đánh giá, chấp nhận.', f'{A570} §4.3.3.2')
add(L, 'repair', 'A fillet-welded patch per API 570 is allowed only when:', 'Miếng vá hàn góc theo API 570 chỉ được dùng khi:',
    ('SMYS ≤ 40 ksi and a fitness-for-service assessment supports it', 'SMYS ≤ 40 ksi và có đánh giá FFS'), [('the pipe is Class 1 and fully radiographed', 'ống Class 1 và chụp phim 100 %'), ('the patch overlaps an existing patch', 'miếng vá chồng lên miếng vá cũ'), ('SMYS ≤ 60 ksi with no assessment', 'SMYS ≤ 60 ksi, không cần đánh giá')], 'M3.1.', f'{A570} §8.1.4.1')
add(L, 'buried', 'A buried line with no cathodic protection in soil of 1 500 ohm-cm. The leak-test alternative interval is:', 'Ống chôn không CP, đất 1.500 ohm-cm. Chu kỳ thử kín thay thế:',
    same('2.5 years'), [same('5 years'), same('7.5 years'), same('10 years')], 'Đất < 2.000 ohm-cm → chu kỳ 5 năm; không CP thì thử kín với chu kỳ một nửa: 2,5 năm (M3.4).', f'{A570} §9.2.6, Table 4')
add(L, 'weld', 'A welder qualified on plate in 3G and 4G may weld pipe of 24 in. O.D. and smaller in:', 'Thợ thi trên tấm 3G và 4G được hàn ống ≤ 24 in. ở:',
    ('the flat position only', 'chỉ tư thế bằng'), [('all positions', 'mọi tư thế'), ('vertical and overhead only', 'chỉ đứng và trần'), ('no positions at all', 'không tư thế nào')], 'QW-461.9 (M6.4).', 'ASME IX-2025 Table QW-461.9')
add(L, 'weld', 'For a WPS, which change is NONESSENTIAL but becomes ESSENTIAL for a welder (WPQ)?', 'Thay đổi nào KHÔNG cốt yếu với WPS nhưng CỐT YẾU với thợ hàn (WPQ)?',
    ('welding position', 'tư thế hàn'), [('P-Number of base metal', 'số P kim loại cơ bản'), ('thickness range qualified', 'phạm vi chiều dày'), ('PWHT condition', 'điều kiện PWHT')], 'M6.2.', 'ASME IX-2025 QW-405, QW-353')
add(L, 'dm', 'Chloride stress corrosion cracking is a concern mainly for:', 'Nứt ăn mòn ứng suất clorua chủ yếu đáng lo với:',
    ('300 series austenitic stainless steels', 'inox austenit dòng 300'), [('carbon steel', 'thép cacbon'), ('low-alloy Cr-Mo steel', 'thép hợp kim thấp Cr-Mo'), ('duplex at any temperature, more than 300 series', 'duplex ở mọi nhiệt độ, hơn cả dòng 300')], 'M9.2.', 'API RP 571-2020 3.17')
add(L, 'dm', 'Carbon steel CUI is of most concern at metal temperatures of about:', 'CUI thép cacbon đáng lo nhất ở nhiệt độ kim loại khoảng:',
    same('10 °F to 350 °F'), [same('140 °F to 350 °F'), same('350 °F to 750 °F'), same('−50 °F to 10 °F')], '140–350 °F là của inox 300 (M9.1).', 'API RP 571-2020 3.22')
add(L, 'prd', 'PRV seat tightness testing per API 527 is normally done at:', 'Thử độ kín đế van an toàn theo API 527 thường ở:',
    same('90 % of the set pressure'), [same('75 % of the set pressure'), same('100 % of the set pressure'), same('110 % of the set pressure')], 'M11.3.', 'API RP 576-2024 6.4.4.14')
add(L, 'pmi', 'Which statement about PMI is correct?', 'Phát biểu nào về PMI đúng?',
    ('XRF cannot measure carbon, so it cannot distinguish carbon grades', 'XRF không đo được cacbon nên không phân biệt được mác theo cacbon'), [('a mill test report can replace PMI for alloy piping', 'MTR thay được PMI cho ống hợp kim'), ('carbon steel is treated as an alloy material in RP 578', 'RP 578 coi thép cacbon là vật liệu hợp kim'), ('color coding replaces the manufacturer\'s marking', 'mã màu thay ký hiệu nhà sản xuất')], 'M11.4, M11.5.', 'API RP 578-2023 §6.5.1')
add(L, 'pcc2', 'A PCC-2 Type A full-encirclement sleeve:', 'Ống bọc toàn chu vi Type A theo PCC-2:',
    ('is not pressure-containing and is not for leaking defects', 'không chứa áp và không dùng cho khuyết tật đang rò'), [('must be fillet-welded to the carrier pipe at both ends', 'phải hàn góc hai đầu vào ống mang'), ('can be thinner than one-third of the carrier pipe wall', 'có thể mỏng hơn 1/3 thành ống mang'), ('is preferred for growing circumferential cracks', 'ưu tiên cho nứt chu vi đang phát triển')], 'M12.2.', 'ASME PCC-2–2022 Art. 206-1, 206-3')

# ---- Tính toán liên chương ----
L = 'M13.2'
for t_prev, t_now, yrs, treq, cls in [(0.380, 0.344, 6, 0.250, '2'), (0.320, 0.290, 5, 0.240, '1'), (0.500, 0.452, 8, 0.300, '3'), (0.280, 0.262, 4, 0.230, '2')]:
    cr = (t_prev - t_now) / yrs
    rl = (t_now - treq) / cr
    table = {'1': 5, '2': 10, '3': 10}[cls]
    iv = min(rl, 2) if rl < 4 else min(rl / 2, table)
    def f(x): return f'{x:.1f} years'
    wrong = [f(min(rl, table)), f(rl / 2 if rl >= 4 else rl), f(table), f(max(rl / 2, table)), f(rl), f(rl / 4), f(table / 2), f(iv + 1)]
    ds = [same(w) for w in dict.fromkeys(wrong) if w != f(iv)]
    add(L, 'interval', f'Class {cls} circuit: {t_prev:.3f} in. measured {yrs} years ago, {t_now:.3f} in. now; t<sub>required</sub> = {treq:.3f} in. Maximum next thickness inspection interval:',
        f'Mạch Class {cls}: {t_prev:.3f} in. đo cách đây {yrs} năm, nay {t_now:.3f} in.; t yêu cầu = {treq:.3f} in. Chu kỳ đo chiều dày tối đa tiếp theo:',
        same(f(iv)), ds,
        f'CR = ({t_prev:.3f} − {t_now:.3f})/{yrs} = {cr:.4f} in./năm; RL = ({t_now:.3f} − {treq:.3f})/{cr:.4f} = {rl:.1f} năm; ' + (f'RL < 4 → dùng RL, tối đa 2 năm → {iv:.1f} năm.' if rl < 4 else f'min(½RL = {rl / 2:.1f}; Table 1 = {table}) = {iv:.1f} năm.'),
        f'{A570} §7.1.2, §6.3.4, Table 1', book='open', diff=3)
for P, ST, S in [(300, 20000, 20000), (450, 20000, 16500), (250, 23300, 18900), (600, 20000, 20000)]:
    PT = 1.5 * P * ST / S
    def g(x): return f'{x:,.0f} psig'
    ds = [same(g(1.5 * P)), same(g(1.1 * P)), same(g(1.5 * P * S / ST)), same(g(1.33 * P)), same(g(1.25 * P)), same(g(2 * P))]
    add(L, 'hydro', f'B31.3 hydrostatic test, design pressure {P} psig, S<sub>T</sub> = {ST:,} psi at test temperature, S = {S:,} psi at design temperature. Minimum test pressure:',
        f'Thử thuỷ lực B31.3, áp thiết kế {P} psig, S<sub>T</sub> = {ST:,} psi ở nhiệt độ thử, S = {S:,} psi ở nhiệt độ thiết kế. Áp thử tối thiểu:',
        same(g(PT)), ds, f'P<sub>T</sub> = 1,5 × P × S<sub>T</sub>/S = 1,5 × {P} × {ST}/{S} = {PT:,.0f} psig.', 'ASME B31.3-2024 §345.4.2 eq. (24)', book='open', diff=2)
for cls, r100 in [(150, 285), (300, 740), (600, 1480)]:
    raw = 1.5 * r100
    ans = -(-raw // 25) * 25
    ds = [same(f'{raw:,.0f} psig'), same(f'{(raw // 25) * 25:,.0f} psig'), same(f'{ans + 25:,.0f} psig'), same(f'{1.6 * r100:,.0f} psig')]
    add(L, 'flange', f'B16.5-2020 system hydrostatic test for a Class {cls} Group 1.1 flanged joint (rating {r100} psig at 100 °F):', f'Thử hệ thống B16.5-2020 cho mối bích Class {cls} nhóm 1.1 (định mức {r100} psig ở 100 °F):',
        same(f'{ans:,.0f} psig'), ds, f'1,5 × {r100} = {raw:,.1f} → làm tròn lên bội số 25 psi = {ans:,.0f} psig (M5.3).', 'ASME B16.5-2020 §2.6', book='open', diff=2)
for rd, tc, tm in [(0.360, 70, 570), (0.625, 70, 270)]:
    c = 0.01 * (tm - tc) / 100
    ans = rd * (1 - c)
    add(L, 'ut', f'A UT reading of {rd:.3f} in. is taken on carbon steel at {tm} °F with the instrument standardized at {tc} °F. Corrected thickness:', f'Đo UT được {rd:.3f} in. trên thép cacbon {tm} °F, máy chuẩn hoá ở {tc} °F. Chiều dày hiệu chỉnh:',
        same(f'{ans:.3f} in.'), [same(f'{rd * (1 + c):.3f} in.'), same(f'{rd:.3f} in.'), same(f'{rd * (1 - 2 * c):.3f} in.')],
        f'Dày hơn ~{100 * c:.0f} % → {rd:.3f} × (1 − {c:.2f}) = {ans:.3f} in.', 'ASME V-2023 SE-797 §9.5', book='open', diff=3)
for p, g_ in [(150, 300), (120, 600), (200, 250)]:
    k = g_ / p
    ok = 1.5 <= k <= 4
    add(L, 'gauge', f'Pressure test at {p} psig with a dial gage ranging 0–{g_} psig. Per ASME V Article 10 the gage range is:', f'Thử áp {p} psig với đồng hồ 0–{g_} psig. Theo ASME V Article 10, dải đồng hồ:',
        (('acceptable', 'đạt') if ok else ('not acceptable', 'không đạt')), [(('not acceptable', 'không đạt') if ok else ('acceptable', 'đạt')), ('acceptable only for pneumatic tests', 'chỉ đạt cho thử khí nén'), ('acceptable only if a recording gage is added', 'chỉ đạt nếu thêm đồng hồ tự ghi')],
        f'{g_}/{p} = {k:.2f} lần; cho phép 1,5–4 lần (nên khoảng 2 lần).', 'ASME V-2023 T-1031', book='open', diff=2)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
