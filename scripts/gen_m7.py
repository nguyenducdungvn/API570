#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M7 (API RP 577 3rd Ed. 2020) -> content/certs/api570/questions/M7.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m6.py
"""
import json, os, random

random.seed(5707)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M7.json')
Q = []
R = "API RP 577-2020"


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='II'):
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    Q.append({'id': f'M7-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': False})


def same(x):
    return (x, x)


def q(lesson, topic, stem, stem_vi, c, d, ex, ref, book='open', diff=1):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R} {ref}', book=book, diff=diff)


def yn(ok):
    return ('Acceptable', 'Chấp nhận') if ok else ('Not acceptable', 'Không chấp nhận')

# ---------- M7.1 ----------
q('M7.1', 'proc', 'Which welding process is described by RP 577 as the most widely used arc welding process?', 'Quá trình nào được RP 577 mô tả là quá trình hàn hồ quang dùng rộng rãi nhất?',
  same('SMAW'), [same('GTAW'), same('GMAW'), same('SAW')], '§4.2.', '§4.2', book='closed')
q('M7.1', 'proc', 'An advantage of SMAW compared with other processes is that it is:', 'Ưu điểm của SMAW so với quá trình khác là:',
  ('less sensitive to wind and draft', 'ít nhạy với gió lùa'), [('free of slag', 'không có xỉ'), ('the highest deposition rate process', 'tốc độ đắp cao nhất'), ('always performed with a CV power supply', 'luôn dùng nguồn CV')], '§4.2.', '§4.2', book='closed')
q('M7.1', 'proc', 'GTAW uses:', 'GTAW dùng:',
  ('a nonconsumable tungsten electrode', 'điện cực vonfram không nóng chảy'), [('a continuously fed consumable wire', 'dây nóng chảy cấp liên tục'), ('a covered consumable electrode', 'que bọc nóng chảy'), ('a granular flux blanket', 'lớp thuốc hạt')], '§4.3.', '§4.3', book='closed')
q('M7.1', 'proc', 'A limitation of GTAW is:', 'Hạn chế của GTAW là:',
  ('low tolerance for contaminants on filler or base metals', 'kém chịu bẩn trên que và vật liệu'), [('poor control of root penetration', 'khó kiểm soát ngấu chân'), ('heavy slag removal between passes', 'phải gõ xỉ nhiều giữa lớp'), ('it cannot be used on thin sections because of excessive heat input', 'không dùng được cho chi tiết mỏng vì nhiệt đầu vào quá lớn')], '§4.3.', '§4.3', book='closed')
q('M7.1', 'proc', 'Direct current GTAW is typically performed with:', 'GTAW một chiều thường dùng:',
  same('DCEN'), [same('DCEP'), same('AC only'), same('a CV power supply')], '§4.3.', '§4.3', book='closed', diff=2)
q('M7.1', 'proc', 'GMAW employs which type of power supply?', 'GMAW dùng loại nguồn nào?',
  ('Constant voltage (CV)', 'Áp không đổi (CV)'), [('Constant current (CC)', 'Dòng không đổi (CC)'), ('AC only', 'Chỉ xoay chiều'), ('Capacitor discharge', 'Phóng tụ')], '§4.4.', '§4.4', book='closed')
q('M7.1', 'gmaws', 'GMAW short-circuiting transfer is prone to:', 'GMAW chuyển dịch ngắn mạch dễ bị:',
  ('lack of sidewall and interpass fusion on thick sections', 'không ngấu cạnh và giữa lớp ở chi tiết dày'), [('excessive penetration and burn-through when welding thin sheet metal', 'ngấu quá và cháy thủng khi hàn tấm mỏng'), ('tungsten inclusions', 'ngậm vonfram'), ('slag inclusions between passes', 'ngậm xỉ giữa lớp')], '§4.4.', '§4.4', book='closed')
q('M7.1', 'gmaws', 'Because lack of fusion from GMAW-S is hard to detect with RT, the method generally employed is:', 'Vì không ngấu do GMAW-S khó thấy bằng RT, phương pháp thường dùng là:',
  same('UT'), [same('PT'), same('MT'), same('VT')], '§4.4.', '§4.4', book='closed')
q('M7.1', 'gmaws', 'Typical shielding gas for GMAW short-circuiting transfer is:', 'Khí bảo vệ điển hình cho GMAW ngắn mạch là:',
  same('75 % Ar / 25 % CO2'), [same('100 % He'), same('98 % Ar / 2 % O2'), same('100 % N2')], '§4.4.', '§4.4', diff=2)
q('M7.1', 'gmaws', 'Which GMAW transfer mode is considered the least desirable because of spatter, poor surface and cold lap?', 'Dạng chuyển dịch GMAW nào bị coi là kém nhất do bắn tóe, bề mặt xấu, dính nguội?',
  same('Globular'), [same('Spray'), same('Pulsed'), same('Short-circuiting')], '§4.4.', '§4.4', diff=2)
q('M7.1', 'gmaws', 'Spray transfer may be difficult on materials thinner than:', 'Chuyển dịch phun khó dùng cho vật liệu mỏng hơn:',
  same('0.250 in. (6 mm)'), [same('0.500 in. (13 mm)'), same('0.125 in. (3 mm)'), same('1.0 in. (25 mm)')], '§4.4.', '§4.4', diff=2)
q('M7.1', 'proc', 'Which statement about FCAW is correct?', 'Phát biểu nào đúng về FCAW?',
  ('Self-shielded FCAW is typically not recommended for pressure-containing welds', 'FCAW tự bảo vệ thường không khuyên dùng cho mối hàn chịu áp'),
  [('FCAW produces no slag', 'FCAW không tạo xỉ'), ('FCAW is less tolerant of air currents and drafts than GMAW in all field conditions', 'FCAW kém chịu gió lùa hơn GMAW trong mọi điều kiện hiện trường'), ('FCAW never requires backing for root passes', 'FCAW không bao giờ cần lót chân')], '§4.5.', '§4.5', diff=2)
q('M7.1', 'proc', 'A limitation of SAW is that:', 'Hạn chế của SAW là:',
  ('the weld is not visible during welding', 'không nhìn thấy mối hàn khi hàn'), [('deposition rates are low', 'tốc độ đắp thấp'), ('it is best suited to overhead field welds', 'hợp nhất hàn trần ngoài hiện trường'), ('it requires a tungsten electrode', 'cần điện cực vonfram')], '§4.6.', '§4.6', book='closed')
q('M7.1', 'proc', 'Stud arc welding is predominantly used in refineries for:', 'Hàn đinh trong nhà máy lọc dầu chủ yếu để:',
  ('insulation and refractory support pins', 'đinh giữ bảo ôn và gạch chịu lửa'), [('nozzle-to-shell joints', 'mối nối cổ ống với thân'), ('tube-to-tubesheet joints in shell-and-tube heat exchangers', 'mối nối ống với mặt sàng trong thiết bị trao đổi nhiệt'), ('pipe girth welds', 'mối hàn vòng ống')], '§4.7.', '§4.7', book='closed')
q('M7.1', 'proc', 'The nontransferred plasma arc (plasma spray) process is used for:', 'Plasma hồ quang không chuyển (plasma spray) dùng để:',
  ('surface coatings only', 'chỉ phủ bề mặt'), [('strength welds in thick plate', 'mối hàn chịu lực tấm dày'), ('root passes in pipe', 'lớp chân ống'), ('hot tapping', 'khoan nóng')], '§4.8.', '§4.8', diff=2)
q('M7.1', 'proc', 'A limitation of electrogas welding is:', 'Hạn chế của hàn điện khí là:',
  ('low toughness', 'độ dai thấp'), [('multiple passes are always required', 'luôn cần nhiều lượt'), ('very low deposition rate', 'tốc độ đắp rất thấp'), ('it can only be used in the overhead position', 'chỉ dùng tư thế trần')], '§4.9.', '§4.9', diff=2)
q('M7.1', 'elec', 'In E7018, the "70" designates:', 'Trong E7018, "70" chỉ:',
  ('70 ksi minimum tensile strength of the weld metal', 'bền kéo tối thiểu kim loại hàn 70 ksi'), [('70 % iron powder', '70 % bột sắt'), ('maximum welding current of 70 A per mm of electrode diameter', 'dòng hàn tối đa 70 A cho mỗi mm đường kính que'), ('maximum preheat of 70 °F', 'gia nhiệt tối đa 70 °F')], 'Annex A.', 'Annex A', book='closed')
q('M7.1', 'elec', 'In E7018, the digit "1" (third digit) indicates the electrode is usable in:', 'Trong E7018, chữ số "1" cho biết que dùng được ở:',
  same('all positions'), [same('flat and horizontal only'), same('flat only'), same('vertical-down only')], 'Annex A.', 'Annex A', book='closed', diff=2)
q('M7.1', 'elec', 'Low-hydrogen SMAW electrodes are identified by a final digit of:', 'Que SMAW hydro thấp có chữ số cuối:',
  same('5, 6 or 8'), [same('0 or 1'), same('2 or 3'), same('4 or 7')], '§5.7.', '§5.7', book='closed')

# ---------- M7.2 ----------
q('M7.2', 'mat', 'F-Numbers group filler metals primarily on the basis of:', 'F-No. gộp kim loại điền đầy chủ yếu theo:',
  ('usability characteristics affecting welder ability', 'đặc tính sử dụng ảnh hưởng tay nghề thợ'), [('chemical composition of the deposited weld metal and its strength', 'thành phần hoá học và độ bền của kim loại đắp'), ('tensile strength', 'bền kéo'), ('cost', 'giá thành')], '§5.3.', '§5.3', book='closed')
q('M7.2', 'mat', 'A-Numbers group steel filler metals on the basis of:', 'A-No. gộp que thép theo:',
  ('chemical composition of the deposited weld metal', 'thành phần hoá kim loại đắp'), [('usability', 'tính sử dụng'), ('coating type', 'loại vỏ bọc'), ('the P-Number of the base metal on which the filler is used', 'số P-No. của vật liệu cơ bản mà que được dùng để hàn')], '§5.5.', '§5.5', book='closed')
q('M7.2', 'mat', 'Which group of P-Numbers covers nickel and nickel-base alloys for welding?', 'Dải P-No. nào cho niken và hợp kim niken khi hàn?',
  same('P-No. 41 through 47'), [same('P-No. 21 through 25'), same('P-No. 31 through 35'), same('P-No. 51 through 53')], 'Table 1.', 'Table 1', diff=2)
q('M7.2', 'mat', 'Low-hydrogen electrodes should be stored after opening:', 'Que hydro thấp sau khi mở hộp nên cất:',
  ('in heated holding ovens, separate from cellulosic electrodes', 'trong lò sấy giữ, tách riêng que xenlulô'), [('in the open shop so that they equalize with the ambient temperature and humidity', 'để ngoài xưởng cho cân bằng với nhiệt độ và độ ẩm môi trường'), ('together with E6010 electrodes', 'chung với que E6010'), ('in a refrigerator', 'trong tủ lạnh')], '§5.7.', '§5.7', book='closed')
q('M7.2', 'mat', 'Which is NOT listed by RP 577 as a filler metal selection consideration?', 'Yếu tố nào KHÔNG được RP 577 nêu khi chọn kim loại điền đầy?',
  ('Electrode packaging color', 'Màu bao bì que'), [('Dilution of alloying elements from base metal', 'Pha loãng nguyên tố từ vật liệu'), ('Susceptibility to hot cracking', 'Nhạy nứt nóng'), ('Hardenability of filler metal', 'Khả năng tôi của que')], '§5.6.', '§5.6', diff=2)
q('M7.2', 'wps', 'According to RP 577, the PQR:', 'Theo RP 577, PQR:',
  ('should be available to the inspector but need not be available to the welder', 'phải sẵn cho inspector nhưng không cần đưa thợ'),
  [('must be posted at the welder\'s station', 'phải dán tại chỗ thợ'), ('may support only one WPS', 'chỉ hỗ trợ một WPS'), ('must be certified by the testing laboratory', 'phải do phòng thí nghiệm xác nhận')], '§6.3.', '§6.3', diff=2)
q('M7.2', 'wps', 'The third step of the RP 577 WPS/PQR review is to confirm that:', 'Bước thứ ba khi soát WPS/PQR theo RP 577 là xác nhận:',
  ('the PQR essential variable values support the ranges on the WPS', 'giá trị biến cốt yếu PQR hỗ trợ phạm vi trên WPS'), [('the welder assigned to the job holds a current, unexpired WPQ for that process', 'thợ được giao việc có WPQ còn hiệu lực cho quá trình đó'), ('the WPS uses Form QW-482', 'WPS dùng Form QW-482'), ('the PQR was radiographed', 'PQR đã chụp phim')], '§6.4.', '§6.4', diff=2)
q('M7.2', 'wps', 'If nonessential variables are recorded on a PQR, they:', 'Nếu biến không cốt yếu được ghi trên PQR thì chúng:',
  ('must also be addressed in, and be within the ranges of, the WPS', 'cũng phải có trên WPS và nằm trong phạm vi WPS'), [('may be ignored', 'có thể bỏ qua'), ('automatically become essential variables for every WPS that the PQR supports', 'tự động trở thành biến thiết yếu cho mọi WPS mà PQR hỗ trợ'), ('invalidate the PQR', 'làm PQR mất hiệu lực')], '§6.3.', '§6.3', diff=3)
q('M7.2', 'wpq', 'A welder qualified per one WPS is also qualified to weld per other WPSs:', 'Thợ đạt theo một WPS cũng được hàn theo WPS khác:',
  ('using the same process within the welder essential variable limits', 'cùng quá trình, trong giới hạn biến cốt yếu của thợ'), [('of any process', 'của mọi quá trình'), ('only if every one of those WPS is supported by the same PQR and base metal', 'chỉ khi mọi WPS đó cùng dựa trên một PQR và cùng vật liệu cơ bản'), ('only after a written exam', 'chỉ sau khi thi viết')], '§7.2.', '§7.2', diff=2)
q('M7.2', 'wpq', 'The "two-for-one" rule refers to:', 'Quy tắc "hai đổi một" nói về:',
  ('immediate retesting of a welder who failed a qualification test', 'thi lại ngay của thợ trượt sát hạch'), [('qualifying two WPS with a single PQR when both use the same process', 'đánh giá hai WPS bằng một PQR khi cùng quá trình hàn'), ('two inspectors for each RT', 'hai inspector cho mỗi phim'), ('two preheat checks per weld', 'hai lần đo gia nhiệt mỗi mối')], '§7.6.', '§7.6', diff=2)
q('M7.2', 'wpq', 'A welder who qualified without backing is qualified to weld:', 'Thợ thi không tấm lót được hàn:',
  ('with or without backing', 'có hoặc không có lót'), [('without backing only', 'chỉ không lót'), ('with backing only', 'chỉ có lót'), ('only with consumable inserts', 'chỉ với vòng chèn')], '§7.7.', '§7.7', diff=2)
q('M7.2', 'wpq', 'Consumable inserts are an essential variable for welders only for:', 'Vòng chèn là biến cốt yếu của thợ chỉ với:',
  same('GTAW and PAW'), [same('SMAW'), same('SAW and GMAW'), same('All processes')], '§7.7.', '§7.7', diff=3)
q('M7.2', 'wpq', 'A welder\'s qualification approval signature:', 'Chữ ký chấp thuận chứng chỉ thợ:',
  ('cannot be delegated to another organization', 'không được giao cho tổ chức khác'), [('may be delegated to the independent testing laboratory', 'có thể uỷ quyền cho phòng thí nghiệm độc lập'), ('is given by the welder', 'do thợ tự ký'), ('is not required', 'không bắt buộc')], '§7.6.', '§7.6', diff=2)

# ---------- M7.3 ----------
q('M7.3', 'nde', 'Which NDE method is best for detecting incomplete fusion?', 'Phương pháp NDE nào tốt nhất phát hiện không ngấu?',
  same('UT'), [same('RT'), same('PT'), same('VT')], 'Table 5.', 'Table 5')
q('M7.3', 'nde', 'Per Table 5, RT is an applicable method for:', 'Theo Table 5, RT áp dụng tốt cho:',
  same('porosity and slag inclusions'), [same('laminations'), same('overlap'), same('incomplete fusion')], 'Table 5.', 'Table 5', diff=2)
q('M7.3', 'nde', 'Laminations in plate are best detected by:', 'Tách lớp trong tấm phát hiện tốt nhất bằng:',
  ('straight-beam UT', 'UT đầu dò thẳng'), [('RT', 'RT'), ('MT on the plate surface', 'MT trên mặt tấm'), ('VT of the plate surface', 'VT bề mặt tấm')], 'Table 5; §8.9.', 'Table 5', diff=2)
q('M7.3', 'vt', 'For direct visual examination, the eye should be within:', 'Khi VT trực tiếp, mắt phải cách bề mặt:',
  ('6 in. to 24 in. at an angle not less than 30°', '6 đến 24 in., góc không nhỏ hơn 30°'), [('24 in. to 48 in. at any angle', '24 đến 48 in., góc bất kỳ'), ('2 in. to 6 in. at 90° only', '2 đến 6 in., chỉ 90°'), ('12 in. to 36 in. at an angle not less than 45°', '12 in. đến 36 in., góc không nhỏ hơn 45°')], '§8.3.', '§8.3', book='closed')
q('M7.3', 'vt', 'Minimum illumination at the examination surface for VT (ASME V Art. 9) is:', 'Chiếu sáng tối thiểu tại bề mặt VT (ASME V Art. 9):',
  same('100 fc (1000 lux)'), [same('50 fc (500 lux)'), same('15 fc (150 lux)'), same('200 fc (2000 lux)')], '§8.3.', '§8.3', book='closed')
q('M7.3', 'vt', 'VT personnel must document a J-1 Jaeger vision test:', 'Nhân viên VT phải có kết quả thử thị lực Jaeger J-1:',
  same('annually'), [same('every 3 years'), same('every 6 months'), same('once at certification')], '§8.3.', '§8.3', book='closed')
q('M7.3', 'vt', 'Which tool measures internal misalignment after fit-up?', 'Dụng cụ nào đo lệch mép trong sau khi lắp ghép?',
  ('Hi-lo welding gauge', 'Dưỡng hi-lo'), [('Skew-T fillet gauge', 'Dưỡng góc Skew-T'), ('Pie gauge', 'Dưỡng bánh'), ('Feeler gauge', 'Thước lá')], '§8.3.', '§8.3', diff=2)
q('M7.3', 'mt', 'MT is limited to:', 'MT chỉ dùng cho:',
  ('ferromagnetic materials', 'vật liệu sắt từ'), [('austenitic stainless steels', 'inox austenit'), ('nonmetallic materials', 'vật liệu phi kim'), ('aluminum alloys', 'hợp kim nhôm')], '§8.4.', '§8.4', book='closed')
q('M7.3', 'mt', 'A pie gauge in MT is used to:', 'Dưỡng bánh trong MT dùng để:',
  ('indicate the direction of the magnetic flux', 'chỉ hướng từ thông'), [('measure the particle concentration of the wet bath suspension', 'đo nồng độ hạt từ trong dung dịch huyền phù'), ('demagnetize the part', 'khử từ chi tiết'), ('calibrate the blacklight', 'hiệu chuẩn đèn UV')], '§8.4.', '§8.4', diff=2)
q('M7.3', 'mt', 'ASME V Article 7 requires MT examinations to be performed:', 'ASME V Art. 7 yêu cầu MT thực hiện:',
  ('twice, with the lines of flux approximately perpendicular', 'hai lần, đường sức từ gần vuông góc nhau'), [('once along the weld axis', 'một lần dọc trục mối hàn'), ('only with fluorescent particles', 'chỉ bằng bột huỳnh quang'), ('only after PWHT, with the yoke placed along the weld axis', 'chỉ sau PWHT, đặt gông dọc trục mối hàn')], '§8.4.', '§8.4', diff=2)
q('M7.3', 'pt', 'Standard liquid penetrant systems are limited to a maximum surface temperature of:', 'Hệ thẩm thấu tiêu chuẩn giới hạn nhiệt độ bề mặt tối đa:',
  same('125 °F (52 °C)'), [same('200 °F (93 °C)'), same('100 °F (38 °C)'), same('350 °F (177 °C)')], '§8.6.', '§8.6', book='closed')
q('M7.3', 'pt', 'Which is NOT one of the three penetrant systems?', 'Đâu KHÔNG phải một trong ba hệ thẩm thấu?',
  same('Magnetically removable'), [same('Solvent removable'), same('Water washable'), same('Post emulsifiable')], '§8.6.', '§8.6', diff=1)
q('M7.3', 'pt', 'The principle by which penetrant enters a discontinuity is:', 'Nguyên lý chất thấm đi vào khuyết tật:',
  same('capillary action'), [same('magnetic attraction'), same('gravity only'), same('electrostatic charge')], '§8.6.', '§8.6')
q('M7.3', 'acfm', 'ACFM can be used at elevated temperatures up to about:', 'ACFM dùng được ở nhiệt độ tới khoảng:',
  same('900 °F (480 °C)'), [same('125 °F (52 °C)'), same('350 °F (177 °C)'), same('1500 °F (815 °C)')], '§8.5.', '§8.5', diff=2)
q('M7.3', 'rt', 'RT film interpretation shall be performed by personnel certified at a minimum to:', 'Giải đoán phim RT phải do người có tối thiểu:',
  same('ASNT Level II'), [same('ASNT Level I'), same('ASNT Level III'), same('API 570 certification')], '§8.8.', '§8.8', book='closed')
q('M7.3', 'rt', 'IQIs are used in radiography to:', 'IQI trong chụp phim dùng để:',
  ('establish the quality level (sensitivity) of the technique', 'xác lập mức chất lượng (độ nhạy) của kỹ thuật'), [('measure the actual size and depth of imperfections in the weld', 'đo kích thước và chiều sâu thực của khuyết tật trong mối hàn'), ('determine film density', 'đo độ đen phim'), ('detect backscatter', 'phát hiện tán xạ ngược')], '§8.8.', '§8.8')
q('M7.3', 'rt', 'When selecting an IQI, the thickness of a backing ring is:', 'Khi chọn IQI, chiều dày vòng lót:',
  same('not considered'), [same('added to the wall thickness'), same('doubled'), same('used instead of the reinforcement')], '§8.8.', '§8.8', diff=2)
for t, n, hole in [(0.2, 12, '0.025'), (0.312, 15, '0.030'), (0.45, 17, '0.035'), (0.6, 20, '0.040'), (0.9, 25, '0.050')]:
    c = same(f'No. {n}, essential hole {hole} in.')
    pool = [(12, '0.025'), (15, '0.030'), (17, '0.035'), (20, '0.040'), (25, '0.050'), (30, '0.060')]
    d = [same(f'No. {a}, essential hole {b} in.') for a, b in pool if a != n][:3] if n != 12 else [same(f'No. {a}, essential hole {b} in.') for a, b in pool[1:4]]
    q('M7.3', 'iqi', f'Per RP 577 Table 7 (ASTM E94), a weld thickness of {t} in. (including reinforcement) requires hole-type IQI:',
      f'Theo Table 7 (ASTM E94), mối hàn dày {str(t).replace(".", ",")} in. (gồm phần nhô) cần IQI lỗ:', c, d, 'Table 7.', 'Table 7', diff=2)
q('M7.3', 'rt', 'Iridium 192 is normally used for steel in the thickness range:', 'Ir-192 thường dùng cho thép dày:',
  same('0.25 in. to 3 in.'), [same('1.5 in. to 7 in.'), same('0.06 in. to 0.5 in.'), same('3 in. to 9 in.')], '§8.8.', '§8.8', book='closed')
q('M7.3', 'rt', 'Cobalt 60 is used for steel thickness of:', 'Co-60 dùng cho thép dày:',
  same('1.5 in. to 7 in.'), [same('0.25 in. to 3 in.'), same('0.1 in. to 1 in.'), same('7 in. to 12 in.')], '§8.8.', '§8.8', book='closed')
q('M7.3', 'rt', 'Film density through the IQI for gamma-ray radiography should be within:', 'Độ đen phim qua IQI với tia gamma nên trong khoảng:',
  same('2.0 to 4.0 H&D'), [same('1.8 to 4.0 H&D'), same('1.0 to 3.0 H&D'), same('2.5 to 5.0 H&D')], '§8.8.', '§8.8', diff=2)
q('M7.3', 'rt', 'A light image of the lead letter "B" on a radiograph indicates:', 'Hình chữ "B" sáng trên phim cho biết:',
  ('excessive backscatter; the radiograph is unacceptable', 'tán xạ ngược quá mức; phim không chấp nhận'), [('acceptable backscatter protection, so the film can be interpreted normally', 'chống tán xạ ngược đạt, phim được giải đoán bình thường'), ('the wrong IQI was used', 'dùng sai IQI'), ('the film was underdeveloped', 'phim tráng thiếu')], '§8.8.', '§8.8', diff=2)
q('M7.3', 'rt', 'For double-wall exposure, single-wall viewing of a circumferential weld, the minimum number of exposures is:', 'Chụp hai thành – xem một thành mối hàn vòng cần tối thiểu bao nhiêu lần chụp?',
  ('three, at 120° to each other', 'ba lần, cách nhau 120°'), [('two, at 180°', 'hai lần, cách 180°'), ('four, at 90°', 'bốn lần, cách 90°'), ('one', 'một lần')], '§8.8.', '§8.8', diff=2)
q('M7.3', 'rt', 'Double-wall exposure, double-wall viewing is permitted for components of:', 'Chụp hai thành – xem hai thành được dùng cho:',
  ('NPS 3 and smaller (OD 3.5 in. or less)', 'NPS 3 trở xuống (OD ≤ 3,5 in.)'), [('NPS 6 and smaller', 'NPS 6 trở xuống'), ('any diameter', 'mọi đường kính'), ('NPS 12 and larger', 'NPS 12 trở lên')], '§8.8.', '§8.8', diff=2)
q('M7.3', 'rt', 'On a radiograph, a darker density band with straight parallel edges in the center of the weld is typical of:', 'Trên phim, dải tối mép thẳng song song ở giữa mối hàn là đặc trưng của:',
  same('incomplete penetration'), [same('excessive penetration'), same('tungsten inclusion'), same('transverse crack')], 'Figure 35.', 'Figure 35', diff=2)
q('M7.3', 'rt', 'Tungsten inclusions appear on a radiograph as:', 'Ngậm vonfram trên phim trông như:',
  ('irregular lighter (lower density) spots', 'đốm sáng (độ đen thấp) không đều'), [('darker elongated lines', 'đường tối kéo dài'), ('a dark band at the weld center', 'dải tối giữa mối hàn'), ('feathery dark lines across the weld', 'đường tối mảnh ngang mối hàn')], 'Figure 45.', 'Figure 45', diff=2)
q('M7.3', 'rt', 'Elongated slag ("wagon tracks") differs from lack of sidewall fusion on film because slag lines are:', 'Xỉ dài ("đường ray") khác không ngấu cạnh trên phim vì đường xỉ:',
  ('irregular in width and slightly winding', 'rộng không đều và hơi uốn lượn'), [('perfectly straight', 'thẳng tuyệt đối'), ('lighter than the weld', 'sáng hơn mối hàn'), ('always transverse to the weld', 'luôn ngang mối hàn')], 'Figures 38–39.', 'Figures 38–39', diff=3)
q('M7.3', 'ut', 'UT calibration system checks are required before and after an examination and also:', 'Kiểm tra hệ thống UT bắt buộc trước, sau khi kiểm tra và cả:',
  ('with any change of search unit, cable or examiner, and at set intervals such as 4 h', 'khi đổi đầu dò, cáp, người kiểm tra và theo chu kỳ như 4 h'), [('only when a defect is found', 'chỉ khi thấy khuyết tật'), ('once per week', 'mỗi tuần một lần'), ('only at the start of each shift', 'chỉ đầu ca')], '§8.9.', '§8.9', diff=2)
q('M7.3', 'ut', 'The calibration block temperature should be within what range of the part examined?', 'Nhiệt độ mẫu chuẩn phải chênh với vật kiểm tra không quá:',
  same('25 °F (14 °C)'), [same('50 °F (28 °C)'), same('10 °F (5 °C)'), same('100 °F (55 °C)')], '§8.9.', '§8.9', diff=2)
q('M7.3', 'ut', 'If a UT system check fails, the examiner should:', 'Nếu kiểm tra hệ thống UT không đạt, người kiểm tra phải:',
  ('re-examine all areas tested since the last successful calibration', 'kiểm tra lại mọi vùng từ lần hiệu chuẩn đạt gần nhất'), [('re-examine only the last weld', 'chỉ kiểm tra lại mối cuối'), ('increase the gain by 6 dB', 'tăng gain 6 dB'), ('report the results as conditional until a new calibration block is obtained', 'ghi kết quả là có điều kiện cho đến khi có mẫu chuẩn mới')], '§8.9.', '§8.9', diff=2)
q('M7.3', 'ut', 'Angle beam scanning should be performed at a gain of at least:', 'Quét đầu dò góc nên ở gain tối thiểu:',
  ('two times (+6 dB) the reference level', 'gấp đôi (+6 dB) mức chuẩn'), [('the reference level', 'bằng mức chuẩn'), ('+14 dB above reference', '+14 dB trên mức chuẩn'), ('half the reference level', 'một nửa mức chuẩn')], '§8.9.', '§8.9', diff=2)
q('M7.3', 'ut', 'Each pass of the UT search unit should overlap the previous pass by at least:', 'Mỗi lượt quét UT phải chồng lượt trước ít nhất:',
  ('10 % of the transducer element dimension', '10 % kích thước biến tử'), [('50 % of the transducer width', '50 % bề rộng đầu dò'), ('1 in.', '1 in.'), ('25 % of the weld width', '25 % bề rộng mối hàn')], '§8.9.', '§8.9', diff=2)
q('M7.3', 'ut', 'Which UT technique uses diffracted signals between a transmitter and receiver on opposite sides of the weld?', 'Kỹ thuật UT nào dùng tín hiệu nhiễu xạ giữa đầu phát và đầu thu hai bên mối hàn?',
  same('TOFD'), [same('A-scan pulse echo'), same('Straight beam'), same('6 dB drop')], '§8.9.', '§8.9', diff=2)
q('M7.3', 'hard', 'Per RP 577 (referencing RP 582), a hardness test of a repair weld HAZ typically consists of:', 'Theo RP 577 (dẫn RP 582), một lần thử độ cứng HAZ mối sửa thường gồm:',
  ('five impressions in an area of about 1 in²', 'năm vết đo trong khoảng 1 in²'), [('one impression at the weld centerline', 'một vết đo giữa mối hàn'), ('three impressions in the base metal only', 'ba vết đo chỉ ở vật liệu'), ('ten impressions spaced evenly along 6 in. of the weld and HAZ', 'mười vết đo cách đều dọc 6 in. mối hàn và HAZ')], '§8.10.', '§8.10', diff=3)
q('M7.3', 'lt', 'Leak testing (LT):', 'Thử kín (LT):',
  ('is not a substitute for hydrostatic or pneumatic testing', 'không thay thế thử thuỷ lực hay khí nén'), [('replaces hydrostatic testing for piping when the owner-user approves it', 'thay thế thử thuỷ lực cho đường ống khi chủ sở hữu chấp thuận'), ('is only done with helium', 'chỉ làm bằng heli'), ('is required after every weld pass', 'bắt buộc sau mỗi lớp hàn')], '§8.11.', '§8.11', diff=1)

# ---------- M7.4 ----------
q('M7.4', 'insp', 'Welding inspection activities are separated into which three stages?', 'Công tác kiểm tra hàn chia thành ba giai đoạn nào?',
  ('Prior to, during and upon completion of welding', 'Trước, trong và sau khi hàn'), [('Design, fabrication and operation', 'Thiết kế, chế tạo, vận hành'), ('VT, NDE and pressure test', 'VT, NDE và thử áp'), ('Procedure qualification, welder qualification and NDE', 'Đánh giá quy trình, đánh giá thợ và NDE')], '§9.1.', '§9.1', book='closed')
q('M7.4', 'insp', 'Which item is checked during welding rather than before welding?', 'Mục nào kiểm tra trong khi hàn chứ không phải trước khi hàn?',
  ('Interpass temperature', 'Nhiệt độ giữa lớp'), [('Material test certifications', 'Chứng chỉ vật liệu'), ('NDE examiner certifications', 'Chứng chỉ nhân viên NDE'), ('Bevel angle and root opening', 'Góc vát và khe hở chân')], '§9.3.', '§9.3', diff=2)
q('M7.4', 'insp', 'RP 577 identifies the primary element in determining heat input as:', 'RP 577 nêu yếu tố chính quyết định năng lượng đường là:',
  same('travel speed'), [same('electrode diameter'), same('preheat temperature'), same('joint design')], '§9.3.', '§9.3', diff=2)
q('M7.4', 'insp', 'Storage ovens for welding consumables should have:', 'Lò sấy que hàn nên có:',
  ('a visible temperature indication and automatic heat control', 'chỉ thị nhiệt độ nhìn thấy và điều khiển nhiệt tự động'), [('a humidity of at least 50 %', 'độ ẩm ít nhất 50 %'), ('a lock controlled by the inspector and a written daily humidity log', 'khoá do kiểm tra viên giữ và sổ ghi độ ẩm hằng ngày'), ('a CO2 atmosphere', 'môi trường CO2')], '§9.2.', '§9.2', diff=2)
q('M7.4', 'insp', 'Regarding NDE timing, RP 577 states NDE should be performed:', 'Về thời điểm NDE, RP 577 nêu NDE nên làm:',
  ('after final PWHT', 'sau PWHT cuối cùng'), [('before any PWHT only', 'chỉ trước PWHT'), ('before the root pass', 'trước lớp chân'), ('only at the pressure test', 'chỉ khi thử áp')], '§9.4.', '§9.4', diff=2)
q('M7.4', 'pwht', 'Which is checked AFTER PWHT is completed?', 'Mục nào kiểm tra SAU khi PWHT xong?',
  ('Heating and cooling rates per the procedure', 'Tốc độ nung và nguội theo quy trình'), [('Thermocouples fastened properly', 'Can nhiệt gắn chắc'), ('Temporary attachments removed', 'Gỡ chi tiết tạm'), ('Machined surfaces protected', 'Bảo vệ mặt gia công')], '§9.4.', '§9.4', diff=2)
q('M7.4', 'pt', 'During a pressure test, welds should be:', 'Khi thử áp, mối hàn phải:',
  ('accessible and not covered with paint or insulation', 'tiếp cận được, không bị sơn hay bảo ôn che'), [('painted to prevent corrosion', 'sơn để chống gỉ'), ('insulated to stabilize the metal temperature during the hold period', 'bọc bảo ôn để ổn định nhiệt độ kim loại trong thời gian giữ áp'), ('covered with tape for identification', 'dán băng để nhận diện')], '§9.4.', '§9.4', book='closed')
q('M7.4', 'rep', 'After a rejectable defect is removed, removal is typically verified by:', 'Sau khi loại khuyết tật phải loại, việc loại hết thường xác nhận bằng:',
  same('PT or MT'), [same('RT'), same('hardness testing'), same('a pressure test')], '§9.5.', '§9.5', diff=1)
q('M7.4', 'ndeq', 'In an owner-user NDE qualification test, candidates should detect, characterize and locate at least:', 'Trong thi NDE do chủ sở hữu tổ chức, thí sinh phải phát hiện, mô tả, định vị ít nhất:',
  ('80 % of the known flaws', '80 % khuyết tật đã biết'), [('100 % of the known flaws', '100 % khuyết tật'), ('50 % of the known flaws', '50 % khuyết tật'), ('90 % of the known flaws', '90 % khuyết tật')], '§9.6.', '§9.6', diff=2)
q('M7.4', 'ndeq', 'An owner-user NDE approval is typically valid for:', 'Chấp thuận NDE do chủ sở hữu cấp thường có hiệu lực:',
  same('3 years'), [same('1 year'), same('5 years'), same('6 months')], '§9.6.', '§9.6', diff=2)
q('M7.4', 'ndeq', 'An owner-user NDE approval:', 'Chấp thuận NDE của chủ sở hữu:',
  ('is restricted to that owner-user and is not an API certification', 'chỉ có giá trị với chủ sở hữu đó, không phải chứng chỉ API'), [('is transferable to any refinery', 'dùng được ở mọi nhà máy'), ('replaces ASNT Level II certification for all examiners of that company', 'thay chứng chỉ ASNT bậc II cho mọi kỹ thuật viên của công ty'), ('is issued by API', 'do API cấp')], '§9.6.', '§9.6', diff=2)
q('M7.4', 'term', 'Which statement is correct?', 'Phát biểu nào đúng?',
  ('A defect is always rejectable', 'Defect luôn bị loại'), [('A discontinuity is always a defect', 'Discontinuity luôn là defect'), ('A flaw is always rejectable', 'Flaw luôn bị loại'), ('An indication is always a crack', 'Indication luôn là vết nứt')], 'Tables 8–10.', 'Tables 8–10', diff=2)
q('M7.4', 'term', 'The response or evidence from the application of an NDE method is called:', 'Phản hồi thu được khi áp dụng phương pháp NDE gọi là:',
  same('an indication'), [same('a defect'), same('a flaw'), same('an imperfection')], 'Table 9.', 'Table 9', diff=1)

# ---------- M7.5 ----------
q('M7.5', 'met', 'The HAZ is the portion of the base metal that:', 'HAZ là phần kim loại cơ bản:',
  ('has not melted but whose properties or microstructure were altered by welding heat', 'không chảy nhưng bị nhiệt hàn làm đổi tính chất hoặc cấu trúc'), [('was melted and mixed with filler', 'đã chảy và trộn với que'), ('lies more than 2 in. from the weld', 'cách mối hàn hơn 2 in.'), ('is removed by back-gouging', 'bị khoét mặt sau loại bỏ')], '§10.2.', '§10.2', book='closed')
q('M7.5', 'met', 'Finer grain size, which improves strength and toughness, is promoted by:', 'Hạt nhỏ (bền và dai hơn) đạt được nhờ:',
  ('faster cooling or lower heat input', 'nguội nhanh hơn hoặc năng lượng đường thấp hơn'), [('higher heat input', 'năng lượng đường cao hơn'), ('slower cooling in the furnace', 'nguội chậm trong lò'), ('higher interpass temperature', 'nhiệt độ giữa lớp cao hơn')], '§10.2.', '§10.2', diff=2)
q('M7.5', 'met', 'Which is a physical (not mechanical) property?', 'Đâu là tính chất vật lý (không phải cơ học)?',
  same('Thermal conductivity'), [same('Yield strength'), same('Toughness'), same('Hardness')], '§10.3.', '§10.3', book='closed')
q('M7.5', 'met', 'Design is generally based on which property, as the elastic/plastic limit?', 'Thiết kế thường dựa trên tính chất nào, coi là giới hạn đàn hồi/dẻo?',
  same('Yield strength'), [same('Ultimate tensile strength'), same('Elongation'), same('Hardness')], '§10.4.', '§10.4', diff=2)
q('M7.5', 'met', 'High hardness in an alloy steel weld or HAZ could indicate:', 'Độ cứng cao ở mối hàn hoặc HAZ thép hợp kim có thể cho thấy:',
  same('untempered martensite'), [same('overtempering'), same('excessive ferrite'), same('full annealing')], '§10.4.', '§10.4', diff=2)
q('M7.5', 'met', 'In Rockwell testing, the minor load is always:', 'Trong thử Rockwell, tải phụ luôn là:',
  same('10 kg'), [same('60 kg'), same('100 kg'), same('150 kg')], '§10.4.', '§10.4', diff=2)
q('M7.5', 'pre', 'The primary purpose of preheating carbon and low-alloy steels is to:', 'Mục đích chính của gia nhiệt thép cacbon và hợp kim thấp là:',
  ('reduce the tendency for hydrogen-induced delayed cracking', 'giảm xu hướng nứt chậm do hydro'), [('increase deposition rate', 'tăng tốc độ đắp'), ('increase weld metal hardness so that the joint resists wear in service', 'tăng độ cứng kim loại hàn để mối nối chịu mài mòn khi vận hành'), ('replace PWHT', 'thay PWHT')], '§10.5.', '§10.5', book='closed')
q('M7.5', 'pre', 'Preheat should extend on either side of the weld at least:', 'Vùng gia nhiệt mỗi bên mối hàn ít nhất:',
  ('2 in. (50 mm), and good practice is three times the weld width', '2 in. (50 mm), thực hành tốt là 3 lần bề rộng mối hàn'), [('½ in. (13 mm)', '½ in. (13 mm)'), ('6 in. (150 mm) in all cases', '6 in. (150 mm) mọi trường hợp'), ('one weld width only', 'chỉ bằng một bề rộng mối hàn')], '§10.5.', '§10.5', diff=2)
q('M7.5', 'pre', 'When two metals with different preheat requirements are welded together:', 'Khi hàn hai kim loại có yêu cầu gia nhiệt khác nhau:',
  ('the higher preheat requirement typically governs', 'yêu cầu gia nhiệt cao hơn thường quyết định'), [('the average of the two preheat temperatures is used', 'dùng trung bình của hai nhiệt độ gia nhiệt'), ('the lower preheat governs', 'lấy mức thấp hơn'), ('no preheat is required', 'không cần gia nhiệt')], '§10.5.', '§10.5', diff=2)
q('M7.5', 'ht', 'Normalizing differs from full annealing in that the steel is:', 'Thường hoá khác ủ hoàn toàn ở chỗ thép được:',
  ('cooled in still air rather than in the furnace', 'nguội ngoài không khí tĩnh thay vì trong lò'), [('heated only below the lower transformation temperature', 'chỉ nung dưới nhiệt độ chuyển biến dưới'), ('quenched in water', 'tôi trong nước'), ('held for 24 h', 'giữ 24 h')], '§10.6.', '§10.6', diff=2)
q('M7.5', 'ht', 'Hardenability is strongly affected by:', 'Khả năng tôi chịu ảnh hưởng mạnh bởi:',
  ('alloying elements such as Cr, Mo and V', 'nguyên tố hợp kim như Cr, Mo, V'), [('only the carbon content', 'chỉ hàm lượng cacbon'), ('the electrode diameter and the travel speed used for welding', 'đường kính que và tốc độ hàn'), ('the shielding gas', 'khí bảo vệ')], '§10.6.', '§10.6', diff=3)
q('M7.5', 'ht', 'The primary reason for PWHT is to:', 'Lý do chính của PWHT là:',
  ('relieve residual stresses', 'khử ứng suất dư'), [('increase tensile strength', 'tăng bền kéo'), ('remove porosity', 'loại rỗ khí'), ('improve weld appearance', 'làm đẹp mối hàn')], '§10.6.', '§10.6', book='closed')
for mat, lim, val in [('carbon steel', 200, 215), ('2¼Cr–1Mo', 241, 230), ('1¼Cr–½Mo', 225, 236), ('carbon steel', 200, 195)]:
    ok = val <= lim
    q('M7.5', 'hb', f'A {mat} weld in refinery service measures {val} HB. Per RP 577 Table 11 this is:', f'Mối hàn {mat} trong lọc dầu đo {val} HB. Theo Table 11 kết quả:',
      yn(ok), [yn(not ok), ('Acceptable only if PWHT was performed', 'Chỉ chấp nhận nếu đã PWHT'), ('Not evaluated by hardness', 'Không đánh giá bằng độ cứng')],
      f'Table 11: {mat} ≤ {lim} HB.', 'Table 11', diff=2)
for comp in [(0.20, 0.80, 0, 0, 0, 0, 0), (0.25, 1.20, 0.2, 0.05, 0.02, 0.2, 0.2), (0.18, 0.60, 0, 0, 0, 0, 0), (0.30, 1.40, 0.3, 0.1, 0.05, 0.3, 0.3)]:
    C, Mn, Cr, Mo, V, Ni, Cu = comp
    ce = C + Mn / 6 + (Cr + Mo + V) / 5 + (Ni + Cu) / 15
    c = same(f'{ce:.2f}')
    alts = []
    for v in (C + Mn / 4, C + Mn / 6, ce + 0.05, ce - 0.05, ce + 0.10):
        t = f'{v:.2f}'
        if t != f'{ce:.2f}' and t not in alts:
            alts.append(t)
    d = [same(t) for t in alts[:3]]
    q('M7.5', 'ce', f'Calculate CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15 for C {C}, Mn {Mn}, Cr {Cr}, Mo {Mo}, V {V}, Ni {Ni}, Cu {Cu}:',
      f'Tính CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15 với C {C}, Mn {Mn}, Cr {Cr}, Mo {Mo}, V {V}, Ni {Ni}, Cu {Cu}:', c, d,
      f'CE = {ce:.3f}.', '§10.8', diff=2)
for ce, ans in [(0.30, ('No preheat typically required', 'Thường không cần gia nhiệt')), (0.45, ('Preheat usually required', 'Thường cần gia nhiệt')), (0.60, ('Both preheat and PWHT required', 'Cần cả gia nhiệt và PWHT'))]:
    allo = [('No preheat typically required', 'Thường không cần gia nhiệt'), ('Preheat usually required', 'Thường cần gia nhiệt'), ('Both preheat and PWHT required', 'Cần cả gia nhiệt và PWHT'), ('PWHT only, without any preheat before welding', 'Chỉ PWHT, không gia nhiệt trước khi hàn')]
    q('M7.5', 'ce', f'A carbon steel has CE = {ce}. Per RP 577 guidance:', f'Thép cacbon có CE = {str(ce).replace(".", ",")}. Theo RP 577:',
      ans, [a for a in allo if a != ans], '§10.8: < 0,35; 0,35–0,55; > 0,55.', '§10.8', diff=2)
q('M7.5', 'ss', 'Austenitic stainless steel welds require a minimum amount of delta ferrite to:', 'Mối hàn inox austenit cần một lượng ferit delta tối thiểu để:',
  ('resist hot (solidification) cracking', 'chống nứt nóng (nứt đông đặc)'), [('increase magnetic permeability so the weld can be examined by MT', 'tăng độ từ thẩm để kiểm tra mối hàn bằng MT'), ('improve sigma phase formation', 'tăng tạo pha sigma'), ('reduce distortion', 'giảm cong vênh')], '§10.9.', '§10.9', diff=2)
q('M7.5', 'ss', 'Compared with carbon steel, austenitic stainless steel has thermal conductivity about ___ and thermal expansion about ___:', 'So với thép cacbon, inox austenit có độ dẫn nhiệt khoảng ___ và giãn nở khoảng ___:',
  ('one-third; 30 % greater', 'một phần ba; lớn hơn 30 %'), [('three times; 30 % less', 'gấp ba; nhỏ hơn 30 %'), ('the same; the same', 'như nhau; như nhau'), ('one-half; 50 % less', 'một nửa; nhỏ hơn 50 %')], '§10.9.', '§10.9', diff=3)
q('M7.5', 'ss', 'Chromium carbide precipitation (sensitization) in austenitic stainless HAZ occurs in the range:', 'Tiết cacbit crôm (nhạy hoá) ở HAZ inox austenit xảy ra trong khoảng:',
  same('800 °F to 1650 °F (430 °C to 900 °C)'), [same('300 °F to 600 °F (150 °C to 315 °C)'), same('1800 °F to 2100 °F (980 °C to 1150 °C)'), same('125 °F to 400 °F (52 °C to 205 °C)')], '§10.9.', '§10.9', diff=2)
q('M7.5', 'ss', 'Sensitization can be prevented by using:', 'Có thể phòng nhạy hoá bằng cách dùng:',
  ('Type 304L/316L or stabilized Types 321/347', 'loại 304L/316L hoặc loại ổn định 321/347'), [('Type 304H', 'loại 304H'), ('higher carbon filler', 'que nhiều cacbon hơn'), ('slower cooling after welding through the 800–1650 °F range', 'nguội chậm sau hàn qua dải 800–1650 °F')], '§10.9.', '§10.9', diff=2)
q('M7.5', 'ni', 'To help prevent hot cracking in nickel alloy welds:', 'Để giúp tránh nứt nóng ở mối hàn hợp kim niken:',
  ('minimize restraint and let the weld cool quickly; preheat is generally not used', 'giảm ràng buộc, cho nguội nhanh; thường không gia nhiệt'), [('use a high preheat', 'gia nhiệt cao'), ('use a narrow bevel with thick land', 'vát hẹp, mặt chân dày'), ('increase heat input', 'tăng năng lượng đường')], '§10.9.', '§10.9', diff=3)

# ---------- M7.6 ----------
q('M7.6', 'hot', 'The two primary concerns when welding on in-service piping are:', 'Hai mối lo chính khi hàn trên ống đang vận hành:',
  ('burn-through and cracking', 'thủng và nứt'), [('porosity and slag', 'rỗ và xỉ'), ('distortion of the run pipe and undercut', 'biến dạng ống chính và cháy cạnh'), ('spatter and arc strikes', 'bắn tóe và vết mồi hồ quang')], '§11.2.', '§11.2', book='closed')
q('M7.6', 'hot', 'Extra-low-hydrogen consumables (H4) should be used for hot tapping carbon steel with CE greater than:', 'Que hydro cực thấp (H4) nên dùng khi hot tap thép cacbon có CE lớn hơn:',
  same('0.42 %'), [same('0.35 %'), same('0.55 %'), same('0.30 %')], '§11.2.', '§11.2', diff=2)
q('M7.6', 'hot', 'Minimum flow rate during in-service welding for liquid and gas is:', 'Lưu lượng tối thiểu khi hàn trên thiết bị đang vận hành (lỏng và khí):',
  same('1.3 ft/s (0.4 m/s)'), [same('4.0 ft/s (1.2 m/s)'), same('0.5 ft/s (0.15 m/s)'), same('10 ft/s (3 m/s)')], '§11.2.', '§11.2', diff=2)
q('M7.6', 'hot', 'For liquids, the upper limit of flow rate generally recommended during in-service welding is:', 'Với chất lỏng, giới hạn trên của lưu lượng thường khuyên khi hàn:',
  same('4.0 ft/s (1.2 m/s)'), [same('1.3 ft/s (0.4 m/s)'), same('8 ft/s (2.4 m/s)'), same('no upper limit')], '§11.2.', '§11.2', diff=2)
q('M7.6', 'hot', 'Attachment welds on a storage tank containing liquid should be at least how far below the liquid level?', 'Mối hàn gắn lên bồn chứa chất lỏng nên ở dưới mặt chất lỏng ít nhất:',
  same('36 in. (900 mm)'), [same('12 in. (300 mm)'), same('6 in. (150 mm)'), same('72 in. (1.8 m)')], '§11.2.', '§11.2', diff=2)
q('M7.6', 'hot', 'Many users require mock-up weld coupons for in-service welding when wall thickness is less than:', 'Nhiều đơn vị yêu cầu mẫu mô phỏng khi chiều dày thành nhỏ hơn:',
  same('¼ in. (6 mm)'), [same('½ in. (13 mm)'), same('⅛ in. (3 mm)'), same('1 in. (25 mm)')], '§11.2.', '§11.2', diff=2)
q('M7.6', 'hot', 'Per Table 13, the hazard of hot tapping a chlorine line is that:', 'Theo Table 13, nguy cơ hot tap đường clo là:',
  ('carbon steel burns in the presence of chlorine and high heat', 'thép cacbon cháy trong clo ở nhiệt độ cao'), [('high temperature hydrogen attack of the carbon steel run pipe at the weld', 'ăn mòn hydro nhiệt độ cao ở ống chính thép cacbon tại mối hàn'), ('pyrophoric scale', 'cặn tự cháy'), ('exothermic decomposition', 'phân huỷ toả nhiệt')], 'Table 13.', 'Table 13', diff=2)
q('M7.6', 'hot', 'Buttering the run pipe before attaching a hot-tap nozzle is particularly recommended to prevent:', 'Đắp đệm ống chính trước khi hàn cổ hot tap đặc biệt để phòng:',
  same('lamellar tearing'), [same('porosity'), same('undercut'), same('arc blow')], '§11.2.', '§11.2', diff=2)
q('M7.6', 'hot', 'For hot tap inspection, RP 577 states the required MT is generally provided by:', 'Khi kiểm tra hot tap, RP 577 nêu MT thường đủ khi dùng:',
  ('dry, color-contrast particles', 'bột khô màu tương phản'), [('wet fluorescent particles only', 'chỉ bột huỳnh quang ướt'), ('MT is not permitted', 'không được dùng MT'), ('yoke with AC only and no particles', 'gông AC không dùng bột')], '§11.2.', '§11.2', diff=3)
q('M7.6', 'caustic', 'Before welding in caustic service, the weld area should be cleaned for at least 6 in. with:', 'Trước khi hàn trong môi trường xút, vùng hàn làm sạch ít nhất 6 in. bằng:',
  ('a 5 % acetic acid solution, then water wash', 'dung dịch axit axetic 5 %, rồi rửa nước'), [('a 10 % caustic solution followed by a hot water rinse', 'dung dịch xút 10 % rồi tráng nước nóng'), ('steam only', 'chỉ hơi nước'), ('acetone', 'axeton')], '§11.4.', '§11.4', diff=2)
q('M7.6', 'cdw', 'Controlled deposition welding (CDW) in lieu of PWHT is limited to:', 'Hàn đắp có kiểm soát (CDW) thay PWHT giới hạn cho:',
  same('P-No. 1, 3 and 4'), [same('P-No. 1 only'), same('P-No. 1 through 5B'), same('P-No. 8 and 4X')], '§11.5.', '§11.5', diff=2)
q('M7.6', 'cdw', 'For CDW, electrodes and fillers must have a diffusible-hydrogen designator of:', 'Với CDW, que/dây phải có ký hiệu hydro khuếch tán:',
  same('H8 or lower'), [same('H16 or lower'), same('H4 only'), same('no designator required')], '§11.5.', '§11.5', diff=2)
q('M7.6', 'cdw', 'For CDW by SMAW, after welding the weldment is held at:', 'Với CDW bằng SMAW, sau khi hàn mối hàn được giữ ở:',
  ('500 °F ± 50 °F for a minimum of 2 h', '500 ± 50 °F tối thiểu 2 h'), [('1100 °F for 1 h', '1100 °F trong 1 h'), ('200 °F for 30 min', '200 °F trong 30 phút'), ('ambient temperature for 48 h before any NDE is performed', 'nhiệt độ môi trường 48 h trước khi làm NDE')], '§11.5.', '§11.5', diff=3)
q('M7.6', 'cdw', 'For CDW, preheat must be maintained on each side of the joint for:', 'Với CDW, gia nhiệt phải duy trì mỗi bên mối hàn trên:',
  ('the greater of 4 in. or four times the material thickness', 'giá trị lớn hơn của 4 in. và 4 lần chiều dày'), [('2 in.', '2 in.'), ('three times the weld width', '3 lần bề rộng mối hàn'), ('the lesser of 4 in. or four times the deposited weld thickness', 'giá trị nhỏ hơn của 4 in. và 4 lần chiều dày kim loại đắp')], '§11.5.', '§11.5', diff=3)
q('M7.6', 'gmaws', 'Which ASME IX restriction on GMAW-S is mentioned in RP 577?', 'RP 577 nêu hạn chế nào của ASME IX với GMAW-S?',
  ('Welders must qualify by mechanical testing, not radiography', 'Thợ phải thi bằng thử cơ tính, không bằng RT'), [('It may not be used for root passes on any pressure-retaining joint', 'Không được dùng cho lớp chân ở mọi mối nối chịu áp'), ('It requires PWHT', 'Bắt buộc PWHT'), ('It is limited to P-No. 8', 'Chỉ cho P-8')], '§11.3.', '§11.3', diff=2)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
