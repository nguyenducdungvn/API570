#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M10 (API RP 574 5th Ed. 2024 + Addendum 1 (2025)) -> content/certs/api570/questions/M10.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m10.py
"""
import json, os, random

random.seed(5710)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M10.json')
Q = []
R = "API RP 574-2024"


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='V', verify=False):
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    assert len(set(o[0] for o in opts)) == 4, stem
    Q.append({'id': f'M10-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': verify})


def same(x):
    return (x, x)


def q(lesson, topic, stem, stem_vi, c, d, ex, ref, book='open', diff=1, v=False):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R} {ref}', book=book, diff=diff, verify=v)


# ---------- M10.1 định nghĩa, ăn mòn bên ngoài ----------

# ---------- M10.1 thành phần, chế tạo, lý do ----------
q('M10.1', 'scope', 'Which items are NOT covered by RP 574?', 'RP 574 KHÔNG bao gồm hạng mục nào?',
  ('instrumentation, furnace tubulars and control valves', 'thiết bị đo, ống lò và van điều khiển'), [('valves, fittings and small-bore piping', 'van, phụ kiện và ống nhánh nhỏ'), ('tubing, flanges and expansion joints', 'tubing, bích và khe co giãn'), ('buried process piping, pipe supports and their foundations', 'ống công nghệ chôn, giá đỡ ống và móng của chúng')], '§1.', '§1', book='closed')
q('M10.1', 'pipe', 'For NPS 14 and larger, the NPS number denotes:', 'Với NPS 14 trở lên, số NPS chỉ:',
  ('the actual outside diameter', 'đường kính ngoài thực'), [('the approximate inside diameter', 'đường kính trong gần đúng'), ('the nominal wall thickness', 'chiều dày thành danh định'), ('the inside diameter of XS pipe', 'đường kính trong ống XS')], '4.1.1.', '4.1.1', book='closed')
q('M10.1', 'pipe', 'Pipe schedules are used for NPS up to:', 'Schedule ống dùng cho NPS tới:',
  same('36 in.'), [same('24 in.'), same('48 in.'), same('12 in.')], '4.1.1: STD, XS, XXS tới NPS 48.', '4.1.1', diff=2)
q('M10.1', 'pipe', 'The actual thickness of seamless pipe can be less than nominal by a manufacturing tolerance of up to:', 'Ống đúc liền có thể mỏng hơn danh định do dung sai chế tạo tới:',
  same('12.5 %'), [same('10 %'), same('0.01 in.'), same('1/16 in.')], '4.1.1.', '4.1.1', book='closed')
q('M10.1', 'pipe', 'The under-tolerance for welded pipe per RP 574 is:', 'Dung sai âm của ống hàn theo RP 574:',
  same('0.01 in. (0.25 mm)'), [same('12.5 % of the nominal wall thickness'), same('1/16 in. (1.6 mm)'), same('0.03 in. (0.8 mm)')], '4.1.1.', '4.1.1', diff=2)
q('M10.1', 'pipe', 'Cast iron piping is generally not recommended for pressurized hydrocarbon service because it is:', 'Ống gang không khuyên dùng cho hydrocacbon có áp vì:',
  ('brittle', 'giòn'), [('too heavy', 'quá nặng'), ('too expensive', 'quá đắt'), ('magnetic', 'có từ tính')], '4.1.1.', '4.1.1')
q('M10.1', 'sbp', 'SBP vent and drain valves are normally connected to nipples with a length of:', 'Van xả, thông SBP thường nối vào nipple dài:',
  same('6 in. (152 mm) or less'), [same('12 in. (305 mm) or less'), same('3 in. (76 mm) or less'), same('at least 8 in. (203 mm)')], '4.1.2.', '4.1.2', diff=2)
q('M10.1', 'sbp', 'Secondary piping (e.g., sample taps) is normally:', 'Ống phụ (vd lấy mẫu) thường:',
  ('isolated from the main process by closed valves', 'cách ly khỏi ống chính bằng van đóng'), [('open to the process but isolable by a single block valve', 'thông với quá trình nhưng cô lập được bằng một van chặn'), ('welded directly to rotating equipment', 'hàn thẳng vào máy quay'), ('larger than NPS 2 in all cases', 'lớn hơn NPS 2 mọi trường hợp')], '4.1.2.', '4.1.2', diff=2)
q('M10.1', 'sbp', 'Which is listed as an SBP failure cause?', 'Điều nào là nguyên nhân hỏng SBP?',
  ('upgrading to stainless steel in a wet chloride environment', 'nâng lên inox trong môi trường clorua ướt'), [('using forged tees on branch connections', 'dùng tê rèn cho nhánh'), ('including all alloy small-bore piping in the PMI program', 'đưa mọi ống nhánh nhỏ hợp kim vào chương trình PMI'), ('bracing SBP in two planes with gussets', 'gân tăng cứng SBP ở hai mặt phẳng')], '4.1.2.', '4.1.2', diff=2)
q('M10.1', 'tube', 'ASTM B88 tubing, often used for steam tracing, has a size designation that is:', 'Tubing ASTM B88 (hay dùng sấy hơi) có cỡ ghi:',
  ('1/8 in. less than the actual OD', 'nhỏ hơn OD thực 1/8 in.'), [('equal to the actual OD', 'bằng OD thực'), ('1/8 in. more than the actual OD', 'lớn hơn OD thực 1/8 in.'), ('equal to the actual ID', 'bằng ID thực')], '4.2.', '4.2', diff=2)
q('M10.1', 'valve', 'A gate valve is normally used:', 'Van cổng thường dùng:',
  ('fully open or fully closed as a block valve', 'mở hết hoặc đóng hết, làm van chặn'), [('for fine throttling of flow', 'điều tiết dòng tinh'), ('to prevent backflow automatically', 'tự động chống chảy ngược'), ('for coarse control of flow at low pressure and low velocity', 'điều chỉnh thô lưu lượng ở áp và tốc độ thấp')], '4.3.2.', '4.3.2', book='closed')
q('M10.1', 'valve', 'Reduced port gate valves should NOT be used:', 'Van cổng reduced port KHÔNG nên dùng:',
  ('as block valves for pressure-relief devices', 'làm van chặn cho thiết bị xả áp'), [('in cooling water service', 'trong nước làm mát'), ('on lines smaller than NPS 2', 'trên ống nhỏ hơn NPS 2'), ('in steam condensate and boiler feedwater service', 'trong dịch vụ nước ngưng và nước cấp nồi hơi')], '4.3.2: cũng không dùng cho bùn, ống chạy pig.', '4.3.2', book='closed')
q('M10.1', 'valve', 'A globe valve with a very steep tapered seat for fine throttling is called a:', 'Van cầu có đế côn rất dốc để điều tiết tinh gọi là:',
  same('needle valve'), [same('plug valve'), same('slide valve'), same('diaphragm valve')], '4.3.3.', '4.3.3')
q('M10.1', 'valve', 'Diaphragm valves have application in corrosive services below approximately:', 'Van màng dùng cho chất ăn mòn dưới khoảng:',
  same('250 °F (121 °C)'), [same('140 °F (60 °C)'), same('500 °F (260 °C)'), same('400 °F (204 °C)')], '4.3.6.', '4.3.6', diff=2)
q('M10.1', 'valve', 'Slide valves, used for fluidized catalyst flow in FCC units:', 'Van trượt dùng cho dòng xúc tác FCC:',
  ('do not make a gas-tight shutoff', 'không đóng kín khí'), [('are bubble-tight quarter-turn valves', 'là van 1/4 vòng kín bọt khí'), ('are packless with a flexible diaphragm', 'không túp, có màng mềm'), ('prevent backflow automatically', 'tự động chống chảy ngược')], '4.3.9.', '4.3.9', diff=2)
q('M10.1', 'valve', 'Per Table 1, API 608 covers:', 'Theo Table 1, API 608 dành cho:',
  same('metal ball valves'), [same('steel gate valves'), same('butterfly valves'), same('metal plug valves')], 'Table 1: 600 cổng, 599 nút, 609 bướm.', 'Table 1', diff=2)
q('M10.1', 'valve', 'Per Table 1, the fire test for quarter-turn valves and valves with nonmetallic seats is:', 'Theo Table 1, thử cháy van 1/4 vòng và van đế phi kim là:',
  same('API 607'), [same('API 598'), same('API 602'), same('API 594')], 'Table 1.', 'Table 1', diff=2)
q('M10.1', 'flange', 'ASME B16.47 covers steel flanges in the size range:', 'ASME B16.47 cho bích thép cỡ:',
  same('NPS 26 through NPS 60'), [same('NPS 1/2 through NPS 24'), same('NPS 14 through NPS 48'), same('NPS 24 through NPS 72')], '4.5.1.', '4.5.1')
q('M10.1', 'ej', 'Regarding expansion joints, RP 574 notes that they:', 'Về khe co giãn, RP 574 lưu ý:',
  ('may limit the system rating below that of the piping', 'có thể hạ định mức hệ ống thấp hơn ống'), [('are always rated higher than the attached piping', 'luôn có định mức cao hơn ống'), ('have no axial or angular movement limits', 'không có giới hạn dịch chuyển dọc, góc'), ('are of the fabric type for all high-temperature process services', 'là loại vải cho mọi dịch vụ công nghệ nhiệt độ cao')], '4.6.', '4.6', diff=2)
q('M10.1', 'sup', 'Minimum dummy leg design includes a drain hole of at least:', 'Thiết kế chân giả tối thiểu có lỗ thoát ít nhất:',
  ('1/4 in. (6 mm) at a low point, with the free end capped', '1/4 in. (6 mm) ở điểm thấp, đầu tự do bịt kín'), [('1/8 in. (3 mm) at the top, with the free end open', '1/8 in. (3 mm) ở đỉnh, đầu tự do để hở'), ('1/2 in. (13 mm) at mid-length of the pad, with no end cap fitted', '1/2 in. (13 mm) ở giữa tấm, không có nắp bịt đầu'), ('1 in. (25 mm) at the weld, with a bolted cover plate', '1 in. (25 mm) ở mối hàn, nắp bắt bu lông')], '4.7.3 e).', '4.7.3', book='closed')
q('M10.1', 'sup', 'Doubler plates at bearing surfaces should be fully welded to avoid crevice corrosion except:', 'Tấm đệm ở mặt tựa nên hàn kín để tránh ăn mòn kẽ, trừ khi:',
  ('in hydrogen-charging environments, where a weep hole is needed', 'môi trường nạp hydro, cần lỗ thoát'), [('in cooling water service, where stitch welds suffice', 'nước làm mát, hàn đính là đủ'), ('on stainless steel pipe, where an adhesive bond is always required', 'trên ống inox, nơi luôn phải dán keo'), ('above 750 °F, where they must be bolted', 'trên 750 °F, phải bắt bu lông')], '4.7.3 c).', '4.7.3', diff=2)
q('M10.1', 'join', 'Threaded joints are generally limited to auxiliary piping in noncritical service of nominal size:', 'Mối ren thường giới hạn cho ống phụ trợ không quan trọng cỡ:',
  same('NPS 2 or smaller'), [same('NPS 4 or smaller'), same('NPS 1 or smaller'), same('NPS 24 or smaller')], '5.2.1.2: ren tiêu chuẩn tới NPS 24 (B1.20.1).', '5.2.1.2', book='closed')
q('M10.1', 'join', 'Where branch connections are prone to fatigue, better reliability is typically offered by:', 'Nơi nhánh dễ mỏi, tin cậy hơn thường là:',
  ('a forged tee, which moves the weld away from the peak stress', 'tê rèn, đưa mối hàn ra khỏi chỗ ứng suất cao'), [('a pipe-to-pipe stub-in with a fillet weld cap', 'nhánh cắm trực tiếp có mũ hàn góc'), ('a threaded coupling that is seal welded on one side only', 'khớp nối ren chỉ hàn kín một phía'), ('a smaller branch with no reinforcement pad', 'nhánh nhỏ hơn không có tấm gia cường')], '5.2.1.3.4.', '5.2.1.3.4', diff=2)
q('M10.1', 'join', 'Cast iron pipe joints are rarely used in process piping because of:', 'Mối nối ống gang hiếm dùng cho ống công nghệ vì:',
  ('low toughness and a tendency toward brittle fracture', 'dai thấp, dễ gãy giòn'), [('high cost and a lack of standard sizes and fittings', 'giá cao, thiếu kích cỡ và phụ kiện tiêu chuẩn'), ('poor resistance to water corrosion', 'chịu ăn mòn nước kém'), ('the need for PWHT at every joint', 'phải PWHT mọi mối nối')], '5.2.1.5.', '5.2.1.5')
q('M10.1', 'mat', 'Piping larger than which nominal size is usually made by rolling plate and welding the seam?', 'Ống lớn hơn cỡ nào thường làm bằng cuộn tấm và hàn?',
  same('NPS 16'), [same('NPS 8'), same('NPS 24'), same('NPS 36')], '5.3.1.', '5.3.1', diff=2)
q('M10.1', 'mat', 'Regarding nonmetallic piping, which is correct?', 'Về ống phi kim, điều nào đúng?',
  ('it is not covered by API 570; UV and support needs are its main drawbacks', 'không thuộc API 570; nhược điểm chính là UV và giá đỡ'), [('it is covered by API 570 Section 7 like metallic piping', 'thuộc API 570 Section 7 như ống kim loại'), ('its main drawbacks are corrosion and poor flow characteristics', 'nhược điểm chính là ăn mòn và dòng kém'), ('its assemblers need no qualification because NDE is easy', 'thợ nối không cần đánh giá vì NDE dễ')], '5.3.3.', '5.3.3', diff=2)
q('M10.1', 'why', 'The most important result of inspection per RP 574 Section 6 is to:', 'Kết quả quan trọng nhất của kiểm tra theo Section 6:',
  ('prevent loss of containment', 'chống mất chứa'), [('reduce insulation costs', 'giảm chi phí bảo ôn'), ('extend turnaround intervals only', 'chỉ để kéo dài chu kỳ dừng máy'), ('satisfy insurance audits', 'đáp ứng audit bảo hiểm')], '6.1.', '6.1')
q('M10.1', 'why', 'In the United States, the regulation that mandates inspection of piping handling significant quantities of hazardous chemicals is:', 'Ở Mỹ, quy định bắt buộc kiểm tra ống chứa lượng lớn hoá chất nguy hiểm:',
  same('OSHA 29 CFR 1910.119'), [same('OSHA 29 CFR 1926.62'), same('EPA 40 CFR 68'), same('DOT 49 CFR 195')], '6.3.', '6.3', diff=2)

# ---------- M10.2 lập kế hoạch, mạch, CML ----------
q('M10.2', 'plan', 'The minimum contents of a piping inspection plan are defined by:', 'Nội dung tối thiểu của kế hoạch kiểm tra ống do đâu quy định?',
  same('API 570'), [same('API 574'), same('API 580'), same('ASME B31.3')], '7.1.', '7.1', book='closed')
q('M10.2', 'plan', 'If an inspection finds damage occurring in an area of piping, RP 574 recommends also inspecting:', 'Nếu thấy hư hỏng ở một đoạn ống, RP 574 khuyên kiểm thêm:',
  ('the piping upstream and downstream and associated equipment', 'ống thượng lưu, hạ lưu và thiết bị liên quan'), [('only the piping downstream of the damaged area', 'chỉ ống hạ lưu chỗ hỏng'), ('all piping in the unit at the next turnaround', 'mọi ống trong đơn vị ở đợt dừng tới'), ('only other circuits of the same material', 'chỉ các mạch khác cùng vật liệu')], '7.2.2.', '7.2.2')
q('M10.2', 'plan', 'Credible damage mechanisms for the inspection plan are identified by a corrosion specialist and/or the:', 'Cơ chế đáng tin cậy cho kế hoạch do chuyên gia ăn mòn và/hoặc tài liệu nào xác định?',
  ('unit Corrosion Control Document (API 970)', 'tài liệu kiểm soát ăn mòn của đơn vị (API 970)'), [('piping material specification (API 5L)', 'tiêu chuẩn vật liệu ống (API 5L)'), ('process hazard analysis records (OSHA 29 CFR 1910)', 'hồ sơ phân tích mối nguy quá trình (OSHA 29 CFR 1910)'), ('relief valve register (API 576)', 'sổ van an toàn (API 576)')], '7.2.3.', '7.2.3', diff=2)
q('M10.2', 'plan', 'Piping in a new process where it is uncertain whether the process will work as designed should:', 'Ống trong quá trình mới chưa chắc vận hành như thiết kế thì:',
  ('not be designated noncorrosive until proven by operation and inspection', 'chưa coi là không ăn mòn cho tới khi vận hành và kiểm tra chứng minh'), [('be designated noncorrosive until the first leak occurs', 'được coi là không ăn mòn cho tới khi rò lần đầu'), ('be inspected only after the first 10 years of operation', 'chỉ kiểm sau 10 năm vận hành đầu tiên'), ('be assigned Class 4 automatically until a measured corrosion rate is available', 'tự động xếp Class 4 cho tới khi có tốc độ ăn mòn đo được')], '7.2.3 item 3.', '7.2.3', diff=2)
q('M10.2', 'plan', 'Which is an example of a system with no credible internal damage mechanism?', 'Ví dụ hệ không có cơ chế hư hỏng bên trong đáng tin cậy:',
  ('ethylene plant piping operating under cryogenic conditions', 'ống nhà máy ethylene vận hành lạnh sâu'), [('crude unit overhead piping upstream of the reflux drum', 'ống đỉnh tháp chưng cất thô trước bình hồi lưu'), ('sour water stripper feed piping', 'ống cấp liệu tháp tách nước chua'), ('hydroprocessing reactor effluent piping', 'ống dòng ra lò phản ứng xử lý bằng hydro')], '7.2.3.', '7.2.3', book='closed')
q('M10.2', 'cml', 'The number of CMLs selected depends on:', 'Số CML được chọn phụ thuộc vào:',
  ('POD of the technique, degree of localization and predictability', 'POD kỹ thuật, mức độ cục bộ và độ dự đoán được'), [('the number of available inspectors and the total scaffolding cost', 'số người kiểm sẵn có và tổng chi phí giàn giáo'), ('pipe diameter and paint color code only', 'chỉ đường kính ống và mã màu sơn'), ('the age of the unit and the number of welds only', 'chỉ tuổi đơn vị và số mối hàn')], '7.2.4.', '7.2.4', diff=2)
q('M10.2', 'cml', 'Piping susceptible to uniform damage can be inspected:', 'Ống bị hư hỏng đều có thể kiểm:',
  ('at any convenient location', 'ở bất kỳ vị trí thuận tiện nào'), [('only at elbows and tees', 'chỉ ở co và tê'), ('only at grade-level supports', 'chỉ ở giá đỡ mặt đất'), ('only with 100 % scanning', 'chỉ bằng quét 100 %')], '7.2.4.', '7.2.4')
q('M10.2', 'class', 'Per API 570 as described in RP 574, Class 4 piping is for services that are:', 'Theo API 570 (RP 574 mô tả), Class 4 dành cho dịch vụ:',
  ('essentially nonflammable and nontoxic', 'về cơ bản không cháy, không độc'), [('the highest consequence of failure', 'hậu quả hỏng cao nhất'), ('flammable but located off-site, away from the process unit', 'dễ cháy nhưng ở ngoài khu vực, xa đơn vị công nghệ'), ('toxic but at low pressure', 'độc nhưng áp thấp')], '7.2.6.', '7.2.6', book='closed')
q('M10.2', 'class', 'The governing factor in the inspection plan for many piping circuits is:', 'Yếu tố quyết định trong kế hoạch của nhiều mạch ống:',
  same('the piping service classification'), [same('the pipe schedule'), same('the insulation thickness'), same('the line number sequence')], '7.2.5.', '7.2.5', diff=2)
q('M10.2', 'mon', 'Per RP 574, the single most frequent damage mechanism leading to pipe replacement is:', 'Theo RP 574, cơ chế đơn lẻ gây thay ống nhiều nhất:',
  same('corrosion'), [same('fatigue'), same('creep'), same('brittle fracture')], '7.3.1.', '7.3.1', book='closed')
q('M10.2', 'mon', 'Within an examination point, ultrasonic thickness readings:', 'Trong một điểm đo, số đo UT:',
  ('may be averaged', 'có thể lấy trung bình'), [('must never be averaged', 'không bao giờ được lấy trung bình'), ('must all be discarded but the first', 'chỉ giữ số đầu, bỏ hết số sau'), ('may only be taken once per lifetime', 'chỉ đo một lần trong đời')], '7.3.1.', '7.3.1', diff=2)
q('M10.2', 'circ', 'Circuit breaks should be placed when there is a change in:', 'Nên ngắt mạch khi thay đổi:',
  ('the piping material of construction', 'vật liệu chế tạo ống'), [('the line number and drawing revision only', 'chỉ số tuyến và phiên bản bản vẽ'), ('the paint color', 'màu sơn'), ('the inspector assigned', 'người kiểm tra được giao')], '7.3.3.', '7.3.3', book='closed')
q('M10.2', 'circ', 'Grouping like environments and damage mechanisms into a circuit:', 'Gom môi trường và cơ chế giống nhau vào một mạch:',
  ('reduces the spread of calculated CML corrosion rates', 'giảm độ tản mát tốc độ ăn mòn tính tại các CML'), [('increases the number of CMLs needed in all cases', 'luôn làm tăng số CML cần đặt'), ('removes the need for statistical validation of data', 'bỏ được việc xác nhận dữ liệu thống kê'), ('allows any material change within the same circuit', 'cho phép đổi vật liệu tuỳ ý trong mạch')], '7.3.3.', '7.3.3', diff=2)
q('M10.2', 'circ', 'For risk-based programs, a pump discharge may be put in a separate circuit from the suction because:', 'Với chương trình RBI, đầu đẩy bơm có thể tách khỏi đầu hút vì:',
  ('the risk is greater on the higher-pressure segment', 'rủi ro ở đoạn áp cao lớn hơn'), [('the corrosion mechanism is always different', 'cơ chế ăn mòn luôn khác'), ('discharge piping is always a different material', 'ống đẩy luôn khác vật liệu'), ('suction piping needs no CMLs', 'ống hút không cần CML')], '7.3.3.', '7.3.3', diff=2)
q('M10.2', 'circ', 'Short deadlegs that may be included within a circuit are those with a length less than:', 'Deadleg ngắn có thể gộp vào mạch có chiều dài nhỏ hơn:',
  ('the greater of 2D or 8 in.', 'lớn hơn của 2D hoặc 8 in.'), [('the lesser of 3D or 12 in.', 'nhỏ hơn của 3D hoặc 12 in.'), ('the greater of 5D or 24 in.', 'lớn hơn của 5D hoặc 24 in.'), ('the lesser of D or 4 in.', 'nhỏ hơn của D hoặc 4 in.')], '7.3.3.', '7.3.3', diff=3)
q('M10.2', 'circ', 'When the actual corrosion rate of a circuit differs from what is expected, the first step is to:', 'Khi tốc độ ăn mòn thực của mạch khác dự kiến, bước đầu tiên là:',
  ('validate the reading', 'xác nhận lại số đo'), [('shorten the interval by half', 'rút chu kỳ còn một nửa'), ('replace the circuit', 'thay cả mạch'), ('change the IOW limits', 'đổi giới hạn IOW')], '7.3.3.', '7.3.3')
q('M10.2', 'stat', 'Regarding statistical analysis of circuit CML data, RP 574 states that:', 'Về phân tích thống kê dữ liệu CML của mạch, RP 574 nói:',
  ('results may mislead unless the circuit is well defined', 'kết quả có thể gây hiểu nhầm nếu mạch không định nghĩa tốt'), [('one specific methodology is required for all owners', 'mọi chủ sở hữu phải dùng một phương pháp cụ thể'), ('data validation is unnecessary when the sample size is large', 'không cần xác nhận dữ liệu khi cỡ mẫu lớn'), ('the method used need not be documented', 'không cần ghi lại phương pháp đã dùng')], '7.3.4.', '7.3.4', diff=2)
q('M10.2', 'cml', 'CMLs at which location normally provide the easiest accessibility?', 'CML ở đâu thường dễ tiếp cận nhất?',
  same('at grade level'), [same('on pipe racks'), same('inside tank dikes'), same('at tower tops')], '7.3.6.', '7.3.6')
q('M10.2', 'upd', 'Which is a listed reason to review and update an inspection plan?', 'Điều nào là lý do cập nhật kế hoạch kiểm tra?',
  ('periodically to evaluate the effects of process creep', 'định kỳ để xét ảnh hưởng của trôi dần quá trình'), [('whenever a new inspector joins the site inspection team', 'mỗi khi có người kiểm mới vào nhóm kiểm tra nhà máy'), ('only when a leak occurs in the circuit', 'chỉ khi mạch bị rò'), ('only at intervals of 10 years', 'chỉ mỗi 10 năm')], '7.6.', '7.6', diff=2)
q('M10.2', 'iow', 'IOWs established for key process parameters typically have:', 'IOW cho thông số quá trình chủ chốt thường có:',
  ('upper and lower limits reported to inspection when exceeded', 'giới hạn trên, dưới; vượt thì báo bộ phận kiểm tra'), [('only an upper limit, set by operations alone without inspection input', 'chỉ giới hạn trên do vận hành tự đặt, không có ý kiến bộ phận kiểm tra'), ('no limits but continuous trend recording', 'không giới hạn, chỉ ghi xu hướng'), ('limits that apply only during start-up', 'giới hạn chỉ áp dụng lúc khởi động')], '7.7; API 584.', '7.7')
q('M10.2', 'new', 'The extent of PMI for new fabrication, repairs or alterations should be determined by:', 'Mức PMI cho chế tạo mới, sửa chữa, cải tạo nên dựa vào:',
  ('the risk associated with substitution of wrong materials', 'rủi ro do lắp nhầm vật liệu'), [('the number of welders employed on the construction project', 'số thợ hàn làm việc trên dự án xây lắp'), ('the pipe diameter only', 'chỉ đường kính ống'), ('the paint system specified', 'hệ sơn quy định')], '7.8.2.', '7.8.2', diff=2)
q('M10.2', 'new', 'Exceptions to specifications that have been accepted for new piping should be:', 'Ngoại lệ so với tiêu chuẩn đã được chấp nhận cho ống mới phải:',
  ('properly recorded and identified for future reference', 'được ghi lại, nhận dạng để tham chiếu sau'), [('removed at the first turnaround', 'loại bỏ ở đợt dừng đầu'), ('reported to the jurisdiction within 24 h of installation', 'báo cơ quan quản lý trong 24 giờ sau lắp đặt'), ('ignored once the pressure test passes', 'bỏ qua khi thử áp đạt')], '7.8.3.', '7.8.3')
q('M10.2', 'new', 'For newly commissioned piping, field inspection data and reports should be entered into the IDMS within:', 'Với ống mới đưa vào vận hành, dữ liệu, báo cáo hiện trường phải nhập IDMS trong:',
  ('90 days of commissioning', '90 ngày kể từ khi vận hành'), [('30 days of commissioning', '30 ngày kể từ khi vận hành'), ('1 year of commissioning', '1 năm kể từ khi vận hành'), ('the first turnaround', 'đợt dừng máy đầu tiên')], '7.9.2.4.', '7.9.2.4', book='closed')
q('M10.2', 'new', 'Taking baseline thickness readings at identified CMLs on new piping, rather than random readings:', 'Đo dày nền tại CML đã định trên ống mới thay vì đo ngẫu nhiên:',
  ('gives more accurate corrosion rates at the first inspection', 'cho tốc độ ăn mòn chính xác hơn ở lần kiểm đầu'), [('eliminates the need for any first inspection after start-up', 'không cần bất kỳ lần kiểm đầu tiên nào sau khởi động'), ('is required only for buried piping', 'chỉ bắt buộc cho ống chôn'), ('doubles the allowable corrosion rate', 'gấp đôi tốc độ ăn mòn cho phép')], '7.9.1.', '7.9.1')

# ---------- M10.3 hư hỏng theo vị trí ----------
q('M10.3', 'inj', 'Corrosion damage associated with injection points may produce corrosion rates:', 'Ăn mòn ở điểm phun có thể cho tốc độ:',
  ('one order of magnitude higher than the main stream', 'cao hơn dòng chính một bậc (gấp mười)'), [('about the same as the main process stream', 'gần bằng dòng chính'), ('lower than the main stream due to dilution', 'thấp hơn dòng chính do pha loãng'), ('at most twice the main stream rate in every case', 'tối đa gấp đôi dòng chính trong mọi trường hợp')], '7.4.1.1.', '7.4.1.1', diff=2)
q('M10.3', 'inj', 'Because injection point damage is most commonly localized, inspection should:', 'Vì hư hỏng ở điểm phun thường cục bộ, việc kiểm nên:',
  ('scan areas of the piping rather than spot readings', 'quét vùng ống thay vì đo điểm'), [('rely on a single CML located at the injection quill', 'dựa vào một CML duy nhất ở vòi phun'), ('use hammer testing around the nozzle', 'thử búa quanh vòi phun'), ('be limited to the injection pump', 'chỉ kiểm bơm phun')], '7.4.1.1.', '7.4.1.1')
q('M10.3', 'inj', 'During periodic audits of injection systems, quills subject to fatigue should be:', 'Khi audit định kỳ hệ phun, ống phun dễ mỏi nên:',
  same('liquid penetrant inspected'), [same('hydrotested at 1.5 times'), same('replaced every turnaround'), same('hammer tested on-stream')], '7.4.1.1 h).', '7.4.1.1', diff=2)
q('M10.3', 'inj', 'The NACE (AMPP) standard referenced for injection points is:', 'Tiêu chuẩn NACE (AMPP) cho điểm phun:',
  same('SP0114'), [same('SP0169'), same('SP0198'), same('SP0472')], '7.4.1.1.', '7.4.1.1', diff=3)
for mm, ms, mt, lim in [('gas', 'liquid', 'ferritic', 275), ('gas', 'liquid', 'austenitic', 125), ('liquid', 'liquid', 'austenitic', 300), ('gas', 'gas', 'ferritic', 450)]:
    vmap = {'gas': 'khí', 'liquid': 'lỏng', 'ferritic': 'ferit', 'austenitic': 'austenit'}
    opts = [275, 125, 300, 450, 200]
    ds = [o for o in opts if o != lim][:3]
    q('M10.3', 'mix', f'Per Table 2, for a {mt} main pipe carrying {mm} with a {ms} secondary stream, a thermal sleeve may be needed when the stream temperature difference exceeds:',
      f'Theo Table 2, ống chính {vmap[mt]} chở {vmap[mm]}, dòng phụ {vmap[ms]}: có thể cần ống bọc nhiệt khi chênh nhiệt vượt:',
      same(f'{lim} °F'), [same(f'{x} °F') for x in ds], f'Table 2: {lim} °F.', 'Table 2', diff=2)
q('M10.3', 'mix', 'Table 2 mix point screening criteria do NOT address:', 'Tiêu chí sàng lọc Table 2 KHÔNG xét:',
  ('corrosion at mix points with lower temperature differentials', 'ăn mòn ở điểm trộn có chênh nhiệt thấp hơn'), [('ferritic and austenitic materials', 'vật liệu ferit và austenit'), ('gas and liquid flow media', 'môi chất khí và lỏng'), ('thermal fatigue caused by the large temperature difference', 'mỏi nhiệt do chênh lệch nhiệt độ lớn')], '7.4.1.3.', '7.4.1.3', diff=2)
q('M10.3', 'mix', 'When two miscible streams are combined, complete mixing may not develop until:', 'Khi hai dòng hoà tan được trộn, trộn hoàn toàn có thể chỉ đạt sau:',
  ('100 pipe diameters or more downstream', '100 lần đường kính ống trở lên ở hạ lưu'), [('5 pipe diameters downstream', '5 lần đường kính ở hạ lưu'), ('the first elbow downstream', 'co đầu tiên ở hạ lưu'), ('10 ft (3 m) downstream of the mix point in all cases', '10 ft (3 m) sau điểm trộn trong mọi trường hợp')], '7.4.1.4.', '7.4.1.4', diff=2)
q('M10.3', 'mix', 'In two-phase streams, which flow regimes impede wetting of the pipe wall by an injected fluid?', 'Trong dòng hai pha, chế độ dòng nào cản làm ướt thành ống?',
  same('stratified and wavy flow'), [same('annular and bubble flow'), same('froth and annular flow'), same('bubble and froth flow')], '7.4.1.5.', '7.4.1.5', diff=3)
q('M10.3', 'dl', 'When monitoring deadlegs, the inspector should measure wall thickness at:', 'Khi theo dõi deadleg, người kiểm đo chiều dày ở:',
  ('both the stagnant end and the connection to the active line', 'cả đầu đọng và chỗ nối với ống đang chảy'), [('only the stagnant far end of the deadleg, never the tie-in', 'chỉ đầu tù xa của deadleg, không bao giờ chỗ nối'), ('only the active line upstream', 'chỉ ống đang chảy ở thượng lưu'), ('only the valve body', 'chỉ thân van')], '7.4.2.', '7.4.2', book='closed')
q('M10.3', 'dl', 'In hot piping systems, deadleg corrosion can occur at the high point because of:', 'Trong ống nóng, deadleg có thể ăn mòn ở điểm cao do:',
  same('convective currents'), [same('galvanic coupling'), same('cathodic protection'), same('UV degradation')], '7.4.2.', '7.4.2', diff=2)
q('M10.3', 'sai', 'At soil-to-air interfaces, corrosion typically extends from:', 'Ở mặt phân cách đất–khí, ăn mòn thường kéo dài từ:',
  ('12 in. below to 6 in. above the soil surface', '12 in. dưới tới 6 in. trên mặt đất'), [('6 in. below to 12 in. above the soil surface', '6 in. dưới tới 12 in. trên mặt đất'), ('24 in. below to 24 in. above the soil surface', '24 in. dưới tới 24 in. trên mặt đất'), ('3 in. below to 3 in. above the soil surface', '3 in. dưới tới 3 in. trên mặt đất')], '7.4.3.', '7.4.3', book='closed')
q('M10.3', 'sai', 'If buried piping has satisfactory cathodic protection, excavation at the SAI is required only if:', 'Nếu ống chôn có CP đạt, chỉ phải đào ở SAI khi:',
  ('there is evidence of coating or wrapping damage', 'có dấu hiệu hư lớp phủ hoặc băng quấn'), [('the pipe is older than 5 years', 'ống trên 5 năm tuổi'), ('the soil resistivity exceeds 10 000 Ω·cm along the route', 'điện trở suất đất vượt 10 000 Ω·cm dọc tuyến'), ('the line carries a Class 1 fluid', 'ống chở chất Class 1')], '7.4.3.', '7.4.3', diff=2)
q('M10.3', 'sai', 'For buried piping uncoated at grade, RP 574 suggests considering excavation to a depth of:', 'Với ống chôn không phủ ở mặt đất, RP 574 gợi ý cân nhắc đào sâu:',
  same('6 in. to 12 in. (150 mm to 300 mm)'), [same('24 in. to 36 in. (600 mm to 900 mm)'), same('1 in. to 3 in. (25 mm to 75 mm)'), same('at least 48 in. (1.2 m)')], '7.4.3.', '7.4.3', diff=2)
q('M10.3', 'svc', 'Per RP 574, non-silicon-killed carbon steel pipe in hot oil service corrodes at higher rates than silicon-killed pipe. An example of silicon-killed pipe is:', 'Theo RP 574, ống không khử Si ăn mòn nhanh hơn ống khử Si trong dầu nóng. Ví dụ ống khử Si là:',
  same('ASTM A106'), [same('ASTM A53'), same('API 5L'), same('ASTM A134')], '7.4.4 j) NOTE; API 939-C.', '7.4.4', diff=2)
q('M10.3', 'svc', 'Mixed grades of carbon steel are a concern in hot corrosive oil service at 500 °F or higher with sulfur content greater than:', 'Thép cacbon lẫn mác đáng lo ở dầu nóng ≥ 500 °F khi lưu huỳnh lớn hơn:',
  same('0.5 % by weight'), [same('0.1 % by weight'), same('2 % by weight'), same('5 % by weight')], '7.4.4 j).', '7.4.4', diff=3)
q('M10.3', 'svc', 'A temporary piping spool left in place at start-up should be:', 'Đoạn ống tạm chưa tháo khi khởi động phải:',
  ('effectively isolated or adequate for the process conditions', 'được cách ly chắc hoặc đủ thiết kế cho điều kiện quá trình'), [('accepted for one full run without any engineering review', 'chấp nhận cho một chu kỳ chạy mà không đánh giá kỹ thuật'), ('hydrotested weekly while in service', 'thử thuỷ lực hằng tuần khi vận hành'), ('painted to identify it as temporary', 'sơn để nhận biết là ống tạm')], '7.4.4.', '7.4.4', diff=2)
q('M10.3', 'cpc', 'Contact point corrosion at pipe supports is a form of:', 'Ăn mòn điểm tiếp xúc ở giá đỡ là dạng:',
  same('crevice corrosion'), [same('galvanic corrosion'), same('erosion-corrosion'), same('microbiological attack')], '7.4.5.', '7.4.5', book='closed')
q('M10.3', 'cpc', 'Horizontal dummy legs should have drain holes:', 'Chân giả nằm ngang nên có lỗ thoát:',
  ('at both ends, and slope slightly away from the pipe', 'ở hai đầu, dốc nhẹ ra xa ống'), [('only at the end welded to the pipe', 'chỉ ở đầu hàn vào ống'), ('at mid-length, sloped toward the pipe', 'giữa chiều dài, dốc về phía ống'), ('none at all, provided the end cap is fully seal welded', 'không cần, miễn là nắp đầu được hàn kín hoàn toàn')], '7.4.6.1.', '7.4.6.1', diff=2)
q('M10.3', 'cpc', 'Carbon steel supports welded to stainless steel piping may suffer:', 'Giá thép cacbon hàn vào ống inox có thể bị:',
  ('galvanic corrosion of the carbon steel support', 'ăn mòn galvanic ở giá thép cacbon'), [('galvanic corrosion of the stainless steel pipe wall', 'ăn mòn galvanic thành ống inox'), ('sulfidation of the stainless pipe', 'lưu hoá ở ống inox'), ('creep of the carbon steel support', 'rão ở giá thép cacbon')], '7.4.6.3 b).', '7.4.6.3', diff=2)
q('M10.3', 'cpc', 'The cooling effect of a support on elevated temperature pipe can cause:', 'Hiệu ứng làm mát của giá đỡ trên ống nóng có thể gây:',
  ('internal condensation and accelerated internal corrosion', 'ngưng tụ bên trong và ăn mòn trong nhanh hơn'), [('creep cracking at the support', 'nứt rão tại giá đỡ'), ('sulfidation of the support steel', 'lưu hoá thép giá đỡ'), ('graphitization of the carbon steel pipe wall near the support', 'graphit hoá thành ống thép cacbon gần giá đỡ')], '7.4.6.2.', '7.4.6.2', diff=2)
q('M10.3', 'tube', 'For stainless steel tubing in aggressive chloride environments, RP 574 suggests considering:', 'Với tubing inox trong môi trường clorua mạnh, RP 574 gợi ý xét:',
  ('Alloy 825, Alloy C-276 or Alloy 20Cb3', 'Alloy 825, C-276 hoặc 20Cb3'), [('Type 304L or 316L with thicker walls', 'inox 304L hoặc 316L thành dày hơn'), ('carbon steel tubing with PVC jacketing', 'tubing thép cacbon có vỏ PVC'), ('copper tubing to ASTM B88', 'tubing đồng theo ASTM B88')], '7.4.7.', '7.4.7', diff=2)
q('M10.3', 'bur', 'Close-interval pipe-to-soil potential surveys take measurements directly over the pipe usually at intervals of:', 'Khảo sát điện thế cự ly gần đo ngay trên ống thường cách nhau:',
  same('2.5, 5, 10 or 20 ft'), [same('50, 100 or 200 ft'), same('1 ft only'), same('every 500 ft')], '7.4.8.2.2.', '7.4.8.2.2', diff=2)
q('M10.3', 'bur', 'Regarding soil resistivity, which is correct?', 'Về điện trở suất đất, điều nào đúng?',
  ('lower resistivity soils are relatively more corrosive', 'đất điện trở suất thấp ăn mòn hơn'), [('higher resistivity soils are relatively more corrosive', 'đất điện trở suất cao ăn mòn hơn'), ('resistivity does not relate to corrosivity', 'điện trở suất không liên quan ăn mòn'), ('only pH, not resistivity, matters', 'chỉ pH quan trọng')], '7.4.8.4.', '7.4.8.4', book='closed')
for d_, R_ in [(5, 10), (10, 4), (20, 2.5)]:
    rho = 191.5 * d_ * R_
    ds = [191.5 * d_ * R_ * 2, 191.5 * R_ / d_, rho / 2.54]
    q('M10.3', 'bur', f'A Wenner four-pin survey uses a pin spacing of {d_} ft and measures R = {R_} Ω. The soil resistivity is about:',
      f'Khảo sát Wenner bốn cọc, khoảng cách cọc {d_} ft, R = {R_} Ω. Điện trở suất đất khoảng:',
      same(f'{rho:,.0f} Ω·cm'), [same(f'{x:,.0f} Ω·cm') for x in ds], f'ρ = 191,5 × d × R = 191,5 × {d_} × {R_} = {rho:,.0f} Ω·cm.', '7.4.8.4', diff=2)
q('M10.3', 'bur', 'In the Wenner four-pin method, the depth the pins are inserted should be less than:', 'Trong phương pháp Wenner, độ sâu cắm cọc phải nhỏ hơn:',
  same('4 % of the pin spacing'), [same('10 % of the pin spacing'), same('25 % of the pin spacing'), same('1 % of the pin spacing')], '7.4.8.4 c).', '7.4.8.4', diff=2)
q('M10.3', 'bur', 'When using a soil bar for resistivity measurement, the user should:', 'Khi đo bằng soil bar, người đo nên:',
  ('avoid adding water to the hole', 'tránh thêm nước vào lỗ'), [('add water to improve contact', 'thêm nước để tiếp xúc tốt'), ('insert it at an angle of 45°', 'cắm nghiêng 45°'), ('use four bars in a straight line', 'dùng bốn thanh thẳng hàng')], '7.4.8.4.', '7.4.8.4', diff=2)
q('M10.3', 'bur', 'Which leak testing method for buried lines cannot detect a leak under static (no-flow) conditions?', 'Phương pháp thử rò ống chôn nào không phát hiện rò khi không có dòng?',
  same('volume-in/volume-out'), [same('pressure decay'), same('chemical tracer'), same('single-point volumetric')], '7.4.8.6.6 b).', '7.4.8.6.6', diff=2)
q('M10.3', 'bur', 'Inspection of the soil-to-air interface of buried piping:', 'Kiểm SAI của ống chôn:',
  ('is generally not considered an inspection of the buried piping', 'thường không được coi là kiểm ống chôn'), [('fully satisfies the inspection requirements for buried piping', 'đáp ứng đầy đủ yêu cầu kiểm ống chôn'), ('replaces cathodic protection surveys', 'thay khảo sát bảo vệ catốt'), ('is required only for DOT-regulated pipe', 'chỉ bắt buộc cho ống thuộc DOT')], '7.4.8.1.', '7.4.8.1', diff=2)

# ---------- M10.4 cơ chế cụ thể ----------
q('M10.4', 'cui', 'Per RP 574, insulated carbon and low-alloy steel piping is susceptible to CUI when operating between:', 'Theo RP 574, ống thép cacbon, hợp kim thấp có bảo ôn bị CUI khi vận hành trong dải:',
  same('10 °F and 350 °F (−12 °C and 175 °C)'), [same('140 °F and 350 °F (60 °C and 175 °C)'), same('32 °F and 212 °F (0 °C and 100 °C)'), same('350 °F and 500 °F (175 °C and 260 °C)')], '7.5.1.2.', '7.5.1.2', book='closed')
q('M10.4', 'cui', 'Carbon steel piping operating above 350 °F is generally not susceptible to CUI except:', 'Ống thép cacbon trên 350 °F thường không bị CUI, trừ khi:',
  ('in intermittent service or at protruding deadlegs and attachments', 'vận hành gián đoạn hoặc ở deadleg, phụ kiện nhô ra'), [('only when the insulation is calcium silicate rather than mineral wool', 'chỉ khi bảo ôn là canxi silicat chứ không phải bông khoáng'), ('when the line is larger than NPS 12', 'khi ống lớn hơn NPS 12'), ('when the jacketing is aluminum', 'khi vỏ bọc bằng nhôm')], '7.5.1.2.', '7.5.1.2', diff=2)
q('M10.4', 'cui', 'Austenitic stainless steel piping that normally operates above 500 °F can still suffer ECSCC:', 'Ống inox austenit thường vận hành trên 500 °F vẫn có thể bị ECSCC:',
  ('during start-up after the insulation is soaked during downtime', 'khi khởi động sau khi bảo ôn bị ngấm nước lúc dừng'), [('only if the pipe is uninsulated', 'chỉ khi ống không bảo ôn'), ('only in dry inland climates', 'chỉ ở khí hậu nội địa khô'), ('never, because it operates above the susceptible temperature range', 'không bao giờ, vì vận hành trên dải nhiệt độ dễ CUI')], '7.5.1.3.', '7.5.1.3', diff=2)
q('M10.4', 'cui', 'ECSCC of duplex stainless steels typically does not occur until about:', 'ECSCC ở duplex thường không xảy ra cho tới khoảng:',
  same('285 °F (140 °C)'), [same('140 °F (60 °C)'), same('200 °F (93 °C)'), same('500 °F (260 °C)')], '7.5.1.3 NOTE.', '7.5.1.3', diff=3)
q('M10.4', 'cui', 'Bulges in insulation jacketing can indicate:', 'Chỗ phồng trên vỏ bảo ôn có thể cho thấy:',
  ('corrosion product buildup', 'sản phẩm ăn mòn tích tụ'), [('excessive pipe vibration', 'ống rung quá mức'), ('thermal expansion of the pipe', 'giãn nở nhiệt của ống'), ('a correctly sealed jacket', 'vỏ được làm kín đúng')], '7.5.1.4 h) NOTE.', '7.5.1.4')
q('M10.4', 'cui', 'Which is a location more susceptible to CUI?', 'Vị trí nào dễ bị CUI hơn?',
  ('jacketing seams on top of horizontal piping', 'mối nối vỏ ở đỉnh ống nằm ngang'), [('jacketing seams on the bottom of horizontal piping', 'mối nối vỏ ở đáy ống nằm ngang'), ('uninsulated piping in a dry building', 'ống không bảo ôn trong nhà khô'), ('stainless steel above 500 °F in steady service', 'inox trên 500 °F vận hành ổn định')], '7.5.1.4 c).', '7.5.1.4', diff=2)
q('M10.4', 'ero', 'Which is NOT listed as a place to inspect for erosion-corrosion?', 'Vị trí nào KHÔNG được nêu để kiểm xói mòn–ăn mòn?',
  ('upstream of a pump suction strainer in stagnant flow', 'trước lưới lọc hút bơm khi dòng đọng'), [('downstream of control valves where flashing occurs', 'sau van điều khiển nơi xảy ra hoá hơi'), ('downstream of orifices', 'sau lỗ tiết lưu'), ('outside radii of elbows', 'lưng ngoài co')], '7.5.2.', '7.5.2', diff=2)
q('M10.4', 'ero', 'Areas suspected of localized erosion-corrosion should be inspected using methods that yield data over a wide area, such as:', 'Chỗ nghi xói mòn–ăn mòn cục bộ nên kiểm bằng phương pháp cho dữ liệu vùng rộng như:',
  same('UT scanning and profile RT'), [same('spot UT and hammer testing'), same('PT and MT'), same('hardness and PMI')], '7.5.2.', '7.5.2')
q('M10.4', 'ec', 'Hydrogen blistering and HIC have been a problem in piping mainly for:', 'Phồng rộp hydro và HIC là vấn đề ở ống chủ yếu với:',
  ('longitudinally welded pipe fabricated from plate', 'ống hàn dọc làm từ tấm'), [('seamless carbon steel pipe to ASTM A106 Grade B', 'ống thép cacbon liền ASTM A106 Grade B'), ('austenitic stainless tubing', 'tubing inox austenit'), ('cast iron water lines', 'ống nước bằng gang')], '7.5.3 NOTE.', '7.5.3', diff=3)
q('M10.4', 'ec', 'If environmental cracking is found in a pressure vessel and the connected piping is equally susceptible, the inspector should:', 'Nếu thấy nứt môi trường trong bình và ống nối nhạy tương tự, người kiểm nên:',
  ('designate piping spools upstream and downstream for inspection', 'chỉ định kiểm các đoạn ống thượng, hạ lưu'), [('wait for a leak before inspecting piping', 'đợi rò mới kiểm ống'), ('only hydrotest the connected piping', 'chỉ thử thuỷ lực ống nối'), ('derate the vessel and leave the connected piping out of scope', 'hạ định mức bình và bỏ ống nối ra ngoài phạm vi')], '7.5.3.', '7.5.3')
q('M10.4', 'lin', 'If linings are in good condition and there is no reason to suspect deterioration behind them:', 'Nếu lớp lót còn tốt, không có lý do nghi hư hỏng phía sau:',
  ('it is usually not necessary to remove them for inspection', 'thường không cần bóc ra để kiểm'), [('they must be removed at every inspection', 'phải bóc ở mọi lần kiểm'), ('they must be removed every 5 years for a full visual inspection', 'phải bóc mỗi 5 năm để kiểm bằng mắt toàn bộ'), ('the pipe must be hydrotested instead', 'phải thử thuỷ lực thay thế')], '7.5.4.', '7.5.4', book='closed')
q('M10.4', 'lin', 'Which technique can examine refractory linings for volumetric flaws and separation from the shell?', 'Kỹ thuật nào kiểm khuyết tật thể tích và tách lớp của chịu lửa?',
  ('microwave examination (MW)', 'kiểm tra vi sóng (MW)'), [('magnetic particle (MT)', 'từ tính (MT)'), ('liquid penetrant (PT)', 'thẩm thấu (PT)'), ('hardness testing', 'đo độ cứng')], '7.5.4.', '7.5.4', diff=2)
q('M10.4', 'fat', 'Trunnions extending beyond pipe insulation can cause thermal fatigue because they act as:', 'Chân đỡ nhô ra ngoài bảo ôn gây mỏi nhiệt vì đóng vai trò:',
  same('cooling fins'), [same('galvanic anodes'), same('vibration dampers'), same('drain points')], '7.5.5 a).', '7.5.5', diff=2)
q('M10.4', 'fat', 'Suggested UT locations on elbows when inspecting for fatigue cracking are:', 'Vị trí UT gợi ý trên co khi tìm nứt mỏi:',
  same('3 and 9 o\'clock'), [same('12 and 6 o\'clock'), same('the extrados only'), same('the intrados only')], '7.5.5.', '7.5.5', diff=2)
q('M10.4', 'fat', 'Why is proper design and installation important for preventing fatigue failures?', 'Vì sao thiết kế, lắp đặt đúng quan trọng để chống hỏng do mỏi?',
  ('most cycles go to crack initiation, few to propagation', 'phần lớn chu kỳ dùng để khởi tạo, ít chu kỳ để lan'), [('fatigue cracks are always easy to find with PT', 'vết nứt mỏi luôn dễ tìm bằng PT'), ('fatigue only occurs during hydrotests', 'mỏi chỉ xảy ra khi thử thuỷ lực'), ('fatigue cracks always grow slowly over several decades', 'vết nứt mỏi luôn lan chậm qua nhiều thập kỷ')], '7.5.5.', '7.5.5', diff=2)
q('M10.4', 'creep', 'RP 574 cites creep cracking experienced in the industry in 1-1/4Cr-1/2Mo steels above:', 'RP 574 nêu nứt rão đã gặp ở thép 1-1/4Cr-1/2Mo trên:',
  same('900 °F (482 °C)'), [same('750 °F (400 °C)'), same('650 °F (343 °C)'), same('1100 °F (593 °C)')], '7.5.6.', '7.5.6', diff=2)
q('M10.4', 'creep', 'When AE is used to detect creep cracking on piping out of operation:', 'Khi dùng AE tìm nứt rão trên ống đang dừng:',
  ('a pressure stimulus is required to activate the damage', 'cần kích thích bằng áp để hư hỏng hoạt động'), [('no stimulus is needed at all', 'không cần kích thích'), ('the pipe must be heated above 900 °F', 'phải nung ống trên 900 °F'), ('only longitudinal cracks in the base metal can be found', 'chỉ tìm được nứt dọc trong kim loại cơ bản')], '7.5.6.', '7.5.6', diff=2)
q('M10.4', 'bf', 'Most brittle fractures have occurred:', 'Đa số gãy giòn đã xảy ra:',
  ('on the first application of a particular stress level', 'ở lần đầu chịu một mức ứng suất'), [('after decades of steady operation at constant load', 'sau hàng chục năm vận hành ổn định với tải không đổi'), ('only in thin-wall piping', 'chỉ ở ống thành mỏng'), ('only above 650 °F', 'chỉ trên 650 °F')], '7.5.7.', '7.5.7', book='closed')
q('M10.4', 'bf', 'Low-alloy steels needing special attention for brittle fracture because of temper embrittlement include:', 'Thép hợp kim thấp cần chú ý gãy giòn do giòn ram, đặc biệt là:',
  same('2-1/4Cr-1Mo'), [same('C-1/2Mo'), same('1-1/4Cr-1/2Mo'), same('9Cr-1Mo')], '7.5.7.', '7.5.7', diff=2)
q('M10.4', 'bf', 'A through-wall crack from brittle fracture causing a leak can be detected with:', 'Vết nứt xuyên thành do gãy giòn gây rò có thể phát hiện bằng:',
  same('helium leak detection'), [same('profile radiography'), same('hardness testing'), same('field replication')], '7.5.7.', '7.5.7', diff=2)
q('M10.4', 'frz', 'After unexpectedly severe freezing weather, exposed piping should be checked visually:', 'Sau đợt lạnh bất thường, ống lộ thiên nên được kiểm bằng mắt:',
  ('before the system thaws', 'trước khi hệ tan băng'), [('only after a full thaw', 'chỉ sau khi tan hết'), ('at the next turnaround', 'ở đợt dừng máy tới'), ('only if a leak is reported', 'chỉ khi có báo rò')], '7.5.8.', '7.5.8', book='closed')
q('M10.4', 'frz', 'Tailpipes on relief valves that discharge to atmosphere should always have:', 'Ống xả van an toàn ra khí quyển phải luôn có:',
  ('adequate drainage or heat tracing', 'thoát nước tốt hoặc sấy nhiệt'), [('a rupture disk at the outlet', 'đĩa nổ ở đầu ra'), ('a closed block valve', 'van chặn đóng'), ('an upward-facing rain cap with a weep hole', 'nắp che mưa hướng lên có lỗ thoát')], '7.5.8.', '7.5.8')
q('M10.4', 'frp', 'Chalking on FRP piping is an early sign of:', 'Phấn hoá trên ống FRP là dấu hiệu sớm của:',
  same('UV attack'), [same('creep'), same('erosion'), same('HCl permeation')], '7.5.9.', '7.5.9', book='closed')
q('M10.4', 'frp', 'Per Table 3, "star craze" on FRP piping is caused by:', 'Theo Table 3, nứt hình sao trên FRP do:',
  ('sharp impact to the external surface', 'va đập mạnh mặt ngoài'), [('permeation of service fluid', 'chất lỏng thấm vào lớp'), ('excessive bolt torque at the flanged joints', 'xiết bu lông quá mức ở các mối bích'), ('incomplete resin fill', 'nhựa điền không đầy')], 'Table 3.', 'Table 3', diff=2)
q('M10.4', 'frp', 'Per Table 3, blisters in FRP laminate are common in which service?', 'Theo Table 3, phồng rộp lớp FRP hay gặp trong dịch vụ nào?',
  same('hydrochloric acid'), [same('caustic soda'), same('fresh water'), same('nitrogen gas')], 'Table 3.', 'Table 3', diff=2)

# ---------- M10.5 tần suất, an toàn, kiểm ngoài/trong/bộ phận ----------
q('M10.5', 'freq', 'For uniform corrosion, a common way to set the next inspection interval is:', 'Với ăn mòn đều, cách đặt chu kỳ kiểm tiếp theo phổ biến là:',
  ('half of the calculated remaining life', 'một nửa tuổi thọ còn lại tính được'), [('the full remaining life', 'toàn bộ tuổi thọ còn lại'), ('a fixed 10 years regardless of rate', 'cố định 10 năm bất kể tốc độ'), ('one-quarter of the original design life', 'một phần tư tuổi thọ thiết kế ban đầu')], '§8: chu kỳ theo nửa tuổi thọ còn lại (giới hạn tối đa theo API 570).', '§8', book='closed')
q('M10.5', 'freq', 'Which standard covers the methodology (not just the program) for quantitative RBI?', 'Tiêu chuẩn nào nêu phương pháp (không chỉ chương trình) RBI định lượng?',
  same('API RP 581'), [same('API RP 580'), same('API RP 578'), same('API RP 583')], '§8: API 580 là chương trình RBI, API 581 là phương pháp.', '§8')
q('M10.5', 'freq', 'Thermal imaging performed on-stream can help find:', 'Ảnh nhiệt khi đang vận hành giúp tìm:',
  ('blocked flow, wet insulation and refractory damage', 'tắc dòng, bảo ôn ướt và hỏng chịu lửa'), [('internal pitting depth to ±0.01 in.', 'chiều sâu rỗ bên trong ±0,01 in.'), ('weld hardness above 200 HB', 'độ cứng mối hàn trên 200 HB'), ('the exact alloy grade of each fitting and flange', 'mác hợp kim chính xác của từng phụ kiện và bích')], '§8: ảnh nhiệt khi chạy cho tắc dòng, bảo ôn ướt, chịu lửa, sấy hơi.', '§8', diff=2)
q('M10.5', 'freq', 'During a shutdown external inspection, which condition is worth recording for later CUI follow-up?', 'Khi kiểm ngoài lúc dừng máy, điều gì nên ghi lại để theo dõi CUI?',
  ('areas of wet insulation', 'vùng bảo ôn bị ướt'), [('ambient wind speed', 'tốc độ gió'), ('color of the jacketing paint', 'màu sơn vỏ bọc'), ('the number of bolts per flange', 'số bu lông mỗi bích')], '§8: ghi lại chỗ bảo ôn ướt.', '§8')
q('M10.5', 'safe', 'Why is hammer testing of piping under pressure hazardous?', 'Vì sao gõ búa ống đang có áp là nguy hiểm?',
  ('a thin or brittle wall may rupture and release contents', 'thành mỏng hoặc giòn có thể vỡ, xì môi chất'), [('the hammer may magnetize the pipe', 'búa có thể nhiễm từ ống'), ('it invalidates the hydrotest record', 'làm mất hiệu lực hồ sơ thử áp'), ('it removes the mill scale needed as couplant for UT readings', 'làm bong vảy cán cần cho tiếp âm khi đo UT')], '§9: thử búa ống có áp có thể gây mất chứa.', '§9', book='closed')
q('M10.5', 'safe', 'Before scraping deposits off a pipe that is in service, the inspector should:', 'Trước khi cạo cặn trên ống đang chạy, người kiểm nên:',
  ('check the wall by UT or RT and have a response plan', 'đo thành bằng UT/RT và có kế hoạch ứng cứu'), [('apply a soap solution to the area', 'bôi dung dịch xà phòng'), ('raise the operating pressure briefly to dislodge the deposit', 'tăng áp vận hành chốc lát để đánh bật cặn'), ('remove all nearby supports', 'tháo các giá đỡ gần đó')], '§9: cặn có thể đang bịt lỗ thủng; đo trước, có kế hoạch ứng cứu.', '§9', diff=2)
q('M10.5', 'safe', 'Where cracking is suspected, which cleaning method should be avoided before PT or MT?', 'Khi nghi nứt, cách làm sạch nào nên tránh trước PT/MT?',
  ('power wire brushing or grinding that can smear the surface', 'bàn chải quay hoặc mài làm nhoè bề mặt'), [('solvent wiping', 'lau dung môi'), ('hand brushing with a brush of a compatible material', 'chải tay bằng bàn chải vật liệu tương thích'), ('low-pressure water washing', 'rửa nước áp thấp')], '§9: bàn chải quay có thể bịt miệng nứt; cần tẩm thực nếu đã mài.', '§9', diff=2)
q('M10.5', 'safe', 'Which API publication covers safe entry and work in confined spaces with inert atmospheres?', 'Ấn phẩm API nào về vào không gian kín có khí trơ?',
  same('API 2217A'), [same('API 2201'), same('API 2001'), same('API 751')], '§9: API 2217A.', '§9', book='closed')
q('M10.5', 'safe', 'When investigating a leak, RP 574 advises the inspector to:', 'Khi điều tra một điểm rò, RP 574 khuyên người kiểm:',
  ('hold a safety meeting and set a hot zone before approaching', 'họp an toàn, lập vùng nguy hiểm trước khi tiếp cận'), [('state the cause immediately to save time for the operations team', 'kết luận nguyên nhân ngay để tiết kiệm thời gian cho vận hành'), ('tighten all nearby bolts first', 'xiết hết bu lông gần đó trước'), ('wait until the next turnaround', 'chờ tới đợt dừng máy')], '§9: họp an toàn, hot zone, khử nhiễm, không vội đoán nguyên nhân.', '§9', diff=2)
q('M10.5', 'ext', 'Tightening flange bolts on a leaking flange while in service is risky mainly because:', 'Xiết bu lông bích đang rò khi vận hành rủi ro chủ yếu vì:',
  ('corroded bolts may fail and the leak may suddenly grow', 'bu lông ăn mòn có thể đứt, rò lớn đột ngột'), [('it always voids the gasket warranty', 'luôn mất bảo hành gioăng'), ('bolts expand and lock permanently', 'bu lông giãn và kẹt vĩnh viễn'), ('the flange pressure rating automatically drops by one class', 'định mức áp của bích tự động giảm một cấp')], '10.1: xiết bích có áp có rủi ro; thay bu lông bị ăn mòn do rò.', '10.1', diff=2)
q('M10.5', 'ext', 'Spring hanger load readings should be recorded:', 'Số đọc giá treo lò xo nên ghi khi:',
  ('in both hot (operating) and cold positions', 'cả trạng thái nóng (vận hành) và nguội'), [('only at installation', 'chỉ lúc lắp đặt'), ('only when the pipe is cold', 'chỉ khi ống nguội'), ('only after a hydrotest', 'chỉ sau thử thuỷ lực')], '10.1: so vị trí nóng và nguội với thiết kế.', '10.1')
q('M10.5', 'ext', 'Guided wave testing (GWT) is typically used as:', 'Kiểm sóng dẫn (GWT) thường dùng làm:',
  ('a screening tool covering roughly 30 m each side of the collar', 'công cụ sàng lọc, ~30 m mỗi phía vòng đầu dò'), [('a precise wall-thickness measurement method at each CML', 'phương pháp đo chiều dày chính xác tại mỗi CML'), ('a crack-sizing method for welds', 'phương pháp định cỡ nứt mối hàn'), ('a replacement for all CML readings', 'thay thế mọi điểm đo CML')], '10.1: GWT sàng lọc, cần xác nhận bằng phương pháp khác.', '10.1', diff=2)
q('M10.5', 'ext', 'EMAT for pipe-support contact points can be used:', 'EMAT tại điểm tiếp xúc giá đỡ có thể dùng:',
  ('on-stream, for about NPS 4 to NPS 24', 'khi đang chạy, khoảng NPS 4 tới NPS 24'), [('only offline, for NPS 1/2 to NPS 2 small-bore lines', 'chỉ khi dừng, cho ống nhánh nhỏ NPS 1/2 tới NPS 2'), ('only after lifting the pipe', 'chỉ sau khi nâng ống'), ('only on stainless steel', 'chỉ trên inox')], '10.1: EMAT dùng sóng Lamb chu vi, đang chạy.', '10.1', diff=2)
q('M10.5', 'ext', 'With the Creeping Head technique, wall loss is reported in bands of:', 'Kỹ thuật Creeping Head báo hao hụt thành theo các dải:',
  same('< 10 %, 10–40 %, > 40 %'), [same('< 5 %, 5–20 %, > 20 %'), same('< 25 %, 25–50 %, > 50 %'), same('< 15 %, 15–30 %, > 30 %')], '10.1: Creeping Head ≤ 1 m, dải < 10 / 10–40 / > 40 %.', '10.1', diff=3)
q('M10.5', 'ext', 'A hot spot on refractory-lined piping found by glowing or paint discoloration should be:', 'Điểm nóng trên ống lót chịu lửa (đỏ, đổi màu sơn) nên được:',
  ('measured for OD temperature and monitored against creep limits', 'đo nhiệt độ mặt ngoài và theo dõi với giới hạn rão'), [('ignored if no leak exists', 'bỏ qua nếu không rò'), ('quenched with water immediately', 'tưới nước làm nguội ngay'), ('painted over with high-temperature paint and left in service', 'sơn phủ sơn chịu nhiệt rồi để chạy tiếp')], '10.1/10.3: đo OD (≥ 800 °F cần chú ý), phồng không vượt mức rão.', '10.1', diff=2)
q('M10.5', 'int', 'Cracks in austenitic stainless steel piping examined by PT should use penetrant materials that are:', 'PT trên ống inox austenit phải dùng vật liệu thẩm thấu:',
  ('low in chlorides (halogens)', 'ít clorua (halogen)'), [('high in sulfur', 'nhiều lưu huỳnh'), ('water-based only', 'chỉ gốc nước'), ('fluorescent only', 'chỉ huỳnh quang')], '10.2: PT ít clorua để tránh SCC.', '10.2', book='closed')
q('M10.5', 'int', 'Gasket seating faces of flanges can be checked for flatness/warping using:', 'Mặt tựa gioăng của bích kiểm độ phẳng bằng:',
  same('a straightedge'), [same('a borescope'), same('a hardness tester'), same('an Ohm meter')], '10.2: dùng thước thẳng.', '10.2')
q('M10.5', 'int', 'Inspection and testing of valves is addressed by:', 'Kiểm tra và thử van được nêu trong:',
  same('API 598 and API 621'), [same('API 2217A and API 2001'), same('API 579-1 and API 580'), same('API 571 and API 584')], '10.2: API 598 (thử), API 621 (sửa chữa van).', '10.2')
q('M10.5', 'int', 'On a gate valve, wall thickness affected by flow turbulence is best measured:', 'Trên van cổng, chiều dày bị dòng xoáy ảnh hưởng nên đo:',
  ('between the seats', 'giữa hai đế van'), [('at the handwheel', 'tại tay quay'), ('on the bonnet bolts', 'trên bu lông nắp'), ('on the gland follower', 'trên ống ép túp')], '10.2: van cổng đo giữa hai đế.', '10.2', diff=2)
q('M10.5', 'comp', 'Running a nut along the full stud length during flange inspection checks for:', 'Vặn đai ốc dọc thân bu lông khi kiểm bích nhằm phát hiện:',
  ('stud stretch (yielding)', 'bu lông bị giãn (chảy)'), [('incorrect thread pitch from the factory', 'sai bước ren nhà máy'), ('galvanic corrosion of the gasket', 'ăn mòn điện hoá gioăng'), ('hydrogen blistering', 'phồng hydro')], '10.3: vặn đai ốc kiểm giãn bu lông.', '10.3', diff=2)
q('M10.5', 'comp', 'Gasket type and material identification follows the color code in:', 'Nhận dạng gioăng theo mã màu trong:',
  same('ASME B16.20'), [same('ASME B16.5'), same('ASME B16.34'), same('ASME B31.3')], '10.3: B16.20 mã màu gioăng xoắn.', '10.3', book='closed')
q('M10.5', 'comp', 'A threaded connection found leaking while under pressure should:', 'Mối ren đang rò khi có áp thì:',
  ('not be tightened while under pressure', 'không được xiết khi còn áp'), [('be tightened immediately', 'xiết ngay'), ('be seal-welded while in service without a procedure', 'hàn kín khi đang chạy mà không có quy trình'), ('be wrapped with tape and left', 'quấn băng rồi để đó')], '10.3: không xiết ren khi có áp.', '10.3', book='closed')
q('M10.5', 'comp', 'Small-bore piping vibration is usually of concern in the frequency range of about:', 'Rung ống nhánh nhỏ thường đáng lo trong dải tần khoảng:',
  same('60–1000 rpm'), [same('1–10 rpm'), same('5000–20 000 rpm'), same('above 50 000 rpm')], '10.3: SBP 60–1000 rpm; biện pháp: backweld, gân hai mặt, đỡ van.', '10.3', diff=3)
q('M10.5', 'comp', 'Gussets used to stiffen a small-bore connection should be placed:', 'Gân tăng cứng nhánh nhỏ nên đặt:',
  ('in two planes', 'theo hai mặt phẳng'), [('in one plane only', 'chỉ một mặt phẳng'), ('only on the pipe bottom', 'chỉ đáy ống'), ('only on the valve handwheel', 'chỉ trên tay quay van')], '10.3: gân hai mặt.', '10.3', diff=2)
q('M10.5', 'comp', 'Hoses are periodically pressure tested to about:', 'Ống mềm được thử áp định kỳ khoảng:',
  same('1.5 × MAWP'), [same('1.1 × MAWP'), same('3 × MAWP'), same('the burst pressure')], '10.3: ống mềm thử 1,5 × MAWP, kiểm kink, thông mạch.', '10.3', diff=2)
q('M10.5', 'comp', 'Clamps used for temporary leak sealing are discussed in:', 'Kẹp bịt rò tạm thời nêu trong:',
  same('ASME PCC-2 Article 306'), [same('ASME PCC-2 Article 501'), same('ASME PCC-1 Appendix A'), same('API 579-1 Part 9')], '10.3: PCC-2 Art. 306 (kẹp cơ khí).', '10.3', diff=2)
q('M10.5', 'comp', 'Graphitization of carbon steel welds should be considered at long-term temperatures of about:', 'Graphit hoá mối hàn thép cacbon cần xét khi vận hành lâu ở khoảng:',
  same('800 °F (427 °C) and above'), [same('400 °F (204 °C) and above'), same('below 32 °F (0 °C)'), same('1500 °F (816 °C) and above')], '10.3: ≥ 800 °F.', '10.3', diff=2)
q('M10.5', 'cui', 'Per RP 574 Table 4, the suggested extent of CUI follow-up NDE at damaged insulation for a Class 1 system is about:', 'Theo Table 4, mức NDE theo dõi CUI ở chỗ bảo ôn hỏng cho Class 1 khoảng:',
  same('75 %'), [same('50 %'), same('33 %'), same('25 %')], 'Table 4: Class 1 75/50, Class 2 50/33, Class 3 25/10 %.', 'Table 4', diff=3)
q('M10.5', 'cui', 'Per RP 574 Table 4, for Class 3 the suggested NDE at suspect areas within the susceptible temperature range is about:', 'Theo Table 4, Class 3 NDE tại vùng nghi ngờ trong dải nhiệt độ dễ CUI khoảng:',
  same('10 %'), [same('25 %'), same('33 %'), same('50 %')], 'Table 4: Class 3 25 % (bảo ôn hỏng) / 10 %.', 'Table 4', diff=3)

# ---------- M10.6 đo dày, tmin, phương pháp khác ----------
q('M10.6', 'ut', 'When measuring through paint with a UT gauge, which mode removes the coating thickness from the reading?', 'Đo UT qua lớp sơn, chế độ nào loại bỏ chiều dày sơn?',
  ('echo-to-echo mode', 'chế độ echo–echo'), [('interface-pulse (IP) mode', 'chế độ xung giao diện (IP)'), ('through-transmission mode', 'chế độ truyền qua'), ('pulse-echo with delay line off', 'xung–vọng tắt đường trễ')], '10.4: echo–echo bỏ lớp sơn; IP tốt cho ăn mòn mặt trong.', '10.4', diff=2)
q('M10.6', 'ut', 'A limitation of echo-to-echo mode on corroded surfaces is that:', 'Hạn chế của echo–echo trên bề mặt ăn mòn:',
  ('it may show 0.000 or no reading when only one back-wall echo returns', 'có thể hiện 0.000 khi chỉ có một tiếng vọng đáy'), [('it always reads twice the true thickness on any surface', 'luôn đọc gấp đôi chiều dày thật trên mọi bề mặt'), ('it cannot be used above 0.100 in.', 'không dùng được trên 0,100 in.'), ('it requires a water-cooled probe', 'cần đầu dò làm mát nước')], '10.4.', '10.4', diff=2)
q('M10.6', 'ut', 'Doubling in UT thickness measurement means the gauge displays a value that is:', 'Doubling khi đo UT nghĩa là máy hiển thị giá trị:',
  ('about twice the actual thickness', 'khoảng gấp đôi chiều dày thật'), [('about half the actual thickness', 'khoảng một nửa chiều dày thật'), ('the coating thickness only', 'chỉ chiều dày lớp sơn'), ('zero', 'bằng không')], '§3.1.19: dựa vào tiếng vọng đáy thứ hai.', '§3.1.19', book='closed')
q('M10.6', 'ut', 'Doubling is most likely when measuring wall thickness of about:', 'Doubling dễ xảy ra nhất khi đo thành khoảng:',
  ('below 0.100 in. (2.5 mm)', 'dưới 0,100 in. (2,5 mm)'), [('above 1.0 in. (25 mm)', 'trên 1,0 in. (25 mm)'), ('exactly 0.500 in. (12.7 mm)', 'đúng 0,500 in.'), ('only on cast iron', 'chỉ trên gang')], '10.4.', '10.4', diff=2)
q('M10.6', 'ut', 'Per RP 574, the minimum thickness a probe can reliably measure is taken as:', 'Theo RP 574, chiều dày nhỏ nhất đầu dò đo tin cậy được lấy bằng:',
  ('1.5 × the thickness at which doubling starts', '1,5 × chiều dày bắt đầu doubling'), [('2 × the probe diameter', '2 × đường kính đầu dò'), ('the probe frequency in MHz divided by 10, in inches', 'tần số đầu dò (MHz) chia 10, tính bằng inch'), ('0.5 × the doubling thickness', '0,5 × chiều dày doubling')], '10.4.', '10.4', diff=3)
q('M10.6', 'ut', 'A lamination in the pipe wall will typically cause a UT gauge reading that is:', 'Tách lớp trong thành ống thường cho số đo UT:',
  ('thinner than the actual wall', 'mỏng hơn thành thật'), [('thicker than the actual wall', 'dày hơn thành thật'), ('equal to the nominal thickness', 'bằng chiều dày danh định'), ('always zero', 'luôn bằng không')], '10.4: dùng A-scan phân biệt tách lớp và ăn mòn.', '10.4', diff=2)
q('M10.6', 'ut', 'When scanning for thinning with a dual-element probe, the scan speed should not exceed about:', 'Khi quét tìm mỏng bằng đầu dò hai biến tử, tốc độ quét không quá khoảng:',
  ('6 in./s with at least 10 % overlap', '6 in./s với chồng lấn ≥ 10 %'), [('24 in./s with no overlap', '24 in./s không chồng'), ('1 in./min with 50 % overlap', '1 in./phút chồng 50 %'), ('12 in./s with 5 % overlap', '12 in./s chồng 5 %')], '10.4.', '10.4', diff=3)
q('M10.6', 'ut', 'As metal temperature rises above ambient, the as-measured UT thickness:', 'Khi nhiệt độ kim loại tăng trên môi trường, chiều dày UT đo được:',
  ('increases by about 1 % per 100 °F', 'tăng khoảng 1 % mỗi 100 °F'), [('decreases by about 1 % per 100 °F', 'giảm khoảng 1 % mỗi 100 °F'), ('is unaffected', 'không đổi'), ('increases by about 10 % per 100 °F', 'tăng khoảng 10 % mỗi 100 °F')], '10.4: vận tốc giảm nên số đo tăng 1 %/100 °F.', '10.4')
for rd, T in [(0.520, 470), (0.618, 370), (0.315, 570)]:
    x = 0.01 * (T - 70) / 100
    c = rd / (1 + x)
    q('M10.6', 'ut', f'A UT gauge calibrated at 70 °F reads {rd:.3f} in. on a pipe at {T} °F. Using the RP 574 rule of thumb, the corrected thickness is about:',
      f'Máy UT hiệu chuẩn ở 70 °F đọc {rd:.3f} in. trên ống {T} °F. Theo quy tắc RP 574, chiều dày hiệu chỉnh khoảng:',
      same(f'{c:.3f} in.'), [same(f'{rd * (1 + x):.3f} in.'), same(f'{rd:.3f} in.'), same(f'{rd / (1 + x / 2):.3f} in.')],
      f'10.4: số đo tăng {x * 100:.0f} % ⇒ t = {rd:.3f}/{1 + x:.2f} = {c:.3f} in.', '10.4', diff=3)
q('M10.6', 'ut', 'A dual-element probe used at high temperature should be allowed to cool between readings until:', 'Đầu dò hai biến tử dùng ở nhiệt độ cao nên để nguội giữa các lần đo tới khi:',
  ('it can be comfortably held in the bare hand', 'cầm tay trần thoải mái được'), [('it reaches 0 °F', 'về 0 °F'), ('the couplant boils off', 'chất tiếp âm bay hơi hết'), ('the gauge shows 0.000', 'máy hiện 0.000')], '10.4.', '10.4')
q('M10.6', 'rt', 'Radiography for profile thickness can penetrate up to about how many times the wall thickness of the pipe?', 'Chụp RT profile xuyên được khoảng bao nhiêu lần chiều dày thành?',
  same('about 4 times'), [same('about 1 time'), same('about 10 times'), same('about 20 times')], '10.4: RT xuyên ~4 lần chiều dày.', '10.4', diff=3)
q('M10.6', 'tmin', 'The Barlow formula used in RP 574 is t = PD/2SE, where D is the pipe:', 'Công thức Barlow trong RP 574 t = PD/2SE, D là:',
  same('outside diameter'), [same('inside diameter'), same('mean diameter'), same('nominal pipe size number')], '10.5: Barlow dùng OD.', '10.5', book='closed')
q('M10.6', 'tmin', 'Special design consideration is required by B31.3 when the pressure design thickness t is at least:', 'B31.3 yêu cầu xem xét đặc biệt khi t thiết kế áp ≥:',
  ('D/6, or when P/SE exceeds 0.385', 'D/6, hoặc khi P/SE vượt 0,385'), [('D/12, or P/SE above 0.5', 'D/12, hoặc P/SE trên 0,5'), ('D/3, or P/SE above 0.1', 'D/3, hoặc P/SE trên 0,1'), ('D/20, or P/SE above 0.25', 'D/20, hoặc P/SE trên 0,25')], '10.5.', '10.5', diff=2)
q('M10.6', 'tmin', 'The required thickness (tmin) of a pipe for retirement purposes is:', 'Chiều dày tối thiểu yêu cầu (tmin) để loại bỏ là:',
  ('the greater of pressure design and structural minimum thickness', 'lớn hơn giữa chiều dày chịu áp và kết cấu tối thiểu'), [('the smaller of the pressure design and the structural minimum thickness', 'nhỏ hơn giữa chiều dày chịu áp và chiều dày kết cấu tối thiểu'), ('nominal thickness minus mill tolerance only', 'danh định trừ dung sai nhà máy'), ('always 50 % of nominal', 'luôn 50 % danh định')], '10.5.', '10.5', book='closed')
q('M10.6', 'tmin', 'An alert thickness, when used, is:', 'Chiều dày cảnh báo (alert), nếu dùng, là:',
  ('greater than tmin and triggers an engineering review', 'lớn hơn tmin, kích hoạt đánh giá kỹ thuật'), [('less than tmin and allows continued service', 'nhỏ hơn tmin, cho chạy tiếp'), ('equal to nominal minus CA', 'bằng danh định trừ CA'), ('the thickness at which pipe must be replaced immediately', 'chiều dày phải thay ngay')], '10.5.', '10.5', diff=2)
for P, D, S, E in [(600, 14.0, 20000, 1.0), (450, 8.625, 20000, 0.85), (1000, 6.625, 16700, 1.0)]:
    t = P * D / (2 * S * E)
    q('M10.6', 'tmin', f'Using the Barlow formula, find t for P = {P} psig, OD = {D} in., S = {S} psi, E = {E}.',
      f'Dùng Barlow, tính t với P = {P} psig, OD = {D} in., S = {S} psi, E = {E}.',
      same(f'{t:.3f} in.'), [same(f'{2 * t:.3f} in.'), same(f'{t / 2:.3f} in.'), same(f'{t * E * E if E != 1 else t * 1.15:.3f} in.')],
      f'10.5: t = PD/2SE = {P}×{D}/(2×{S}×{E}) = {t:.3f} in.', '10.5', diff=2)
q('M10.6', 'tmin', 'For NPS 14 Class 300 carbon steel at 600 psig, the pressure design t is 0.208 in. and the Annex D structural minimum is 0.155 in. The tmin is:', 'NPS 14 Class 300 thép cacbon 600 psig: t áp 0,208 in., kết cấu Annex D 0,155 in. Vậy tmin:',
  same('0.208 in.'), [same('0.155 in.'), same('0.363 in.'), same('0.182 in.')], 'Annex D: tmin = lớn hơn của hai giá trị.', 'Annex D', diff=2)
q('M10.6', 'tmin', 'For NPS 2 Class 150 carbon steel at 100 psig, the pressure t is 0.006 in. and the Annex D structural minimum is 0.050 in. The tmin is:', 'NPS 2 Class 150, 100 psig: t áp 0,006 in., kết cấu 0,050 in. Vậy tmin:',
  same('0.050 in.'), [same('0.006 in.'), same('0.056 in.'), same('0.028 in.')], 'Annex D: kết cấu chi phối với ống nhỏ.', 'Annex D', diff=2)
q('M10.6', 'tmin', 'The Annex D structural minimum thickness tables do NOT apply to:', 'Bảng chiều dày kết cấu tối thiểu Annex D KHÔNG áp dụng cho:',
  ('piping on spring supports or above NPS 24', 'ống trên giá lò xo hoặc trên NPS 24'), [('carbon steel at 400 °F', 'thép cacbon ở 400 °F'), ('austenitic steel at 400 °F', 'thép austenit ở 400 °F'), ('NPS 2 Class 150 piping', 'ống NPS 2 Class 150')], 'Annex D: NPS ≤ 24, nhịp Table D.1, không cho giá lò xo.', 'Annex D', diff=3)
q('M10.6', 'valve', 'For valve bodies, RP 574 uses t = 1.5PD/2SE because B16.34 wall thicknesses are based on:', 'Thân van RP 574 dùng t = 1,5PD/2SE vì chiều dày B16.34 dựa trên:',
  ('1.5 times a simple cylinder thickness at 7000 psi', '1,5 lần trụ đơn giản ở 7000 psi'), [('the flange bolt load only', 'chỉ tải bu lông bích'), ('twice the B31.3 straight-pipe pressure design formula', 'gấp đôi công thức thiết kế áp ống thẳng B31.3'), ('the hydrotest pressure only', 'chỉ áp thử thuỷ lực')], '10.5: B16.34 1,5× (1,35 cho Class 4500) trụ ở 7000 psi.', '10.5', diff=3)
for P, D, S in [(500, 6.0, 20000), (300, 10.0, 17500)]:
    t = 1.5 * P * D / (2 * S)
    q('M10.6', 'valve', f'Estimate the required valve body thickness using t = 1.5PD/2SE with P = {P} psig, D = {D} in., S = {S} psi, E = 1.',
      f'Ước tính chiều dày thân van t = 1,5PD/2SE với P = {P} psig, D = {D} in., S = {S} psi, E = 1.',
      same(f'{t:.3f} in.'), [same(f'{t / 1.5:.3f} in.'), same(f'{2 * t:.3f} in.'), same(f'{t * 1.35 / 1.5:.3f} in.')],
      f'10.5: t = 1,5×{P}×{D}/(2×{S}) = {t:.3f} in.', '10.5', diff=2)
q('M10.6', 'other', 'Hammer testing in modern practice is considered largely obsolete but is still valid for:', 'Thử búa nay gần như lỗi thời nhưng vẫn hợp lệ cho:',
  ('checking bolts and loose parts', 'kiểm bu lông và chi tiết lỏng'), [('measuring wall thickness', 'đo chiều dày thành'), ('sizing cracks', 'định cỡ nứt'), ('alloy verification', 'xác minh hợp kim')], '10.6.', '10.6', book='closed')
q('M10.6', 'other', 'Tell-tale (sentinel) holes, a historical practice, are small pilot holes of about what diameter?', 'Lỗ báo (sentinel), cách làm cũ, là lỗ mồi nhỏ đường kính khoảng:',
  same('1/8 in. (3.2 mm)'), [same('1/2 in. (12.7 mm)'), same('1/32 in. (0.8 mm)'), same('1 in. (25 mm)')], '10.6.6: lỗ ~1/8 in. khoan theo mẫu và độ sâu quy định; đã bị bỏ, cần kế hoạch khi phát hiện rò.', '10.6.6', diff=2)
q('M10.6', 'other', 'A key concern with piping designed with tell-tale holes is:', 'Mối lo chính với ống có lỗ báo:',
  ('holes can be plugged by paint or corrosion products, or leak unseen under insulation', 'lỗ có thể bị sơn/gỉ bịt, hoặc rò không thấy dưới bảo ôn'), [('they always cause brittle fracture', 'luôn gây gãy giòn'), ('they make UT thickness readings impossible on the whole circuit for life', 'làm việc đo UT không thể thực hiện trên cả mạch suốt đời'), ('they raise the MAWP', 'làm tăng MAWP')], '10.6.6.', '10.6.6', diff=2)
q('M10.6', 'frp', 'New FRP piping should receive its first inspection within:', 'Ống FRP mới nên được kiểm lần đầu trong:',
  same('2 years'), [same('5 years'), same('10 years'), same('6 months')], '10.7: kiểm lần đầu trong 2 năm.', '10.7', book='closed')
q('M10.6', 'frp', 'Why is a 1.5× pressure test alone not proof of FRP pipe integrity?', 'Vì sao thử 1,5× áp không đủ chứng minh ống FRP còn tốt?',
  ('pipe with about 85 % disbond has still passed', 'ống bong tới ~85 % vẫn đạt thử'), [('FRP cannot be pressure tested at all without damaging the resin', 'FRP hoàn toàn không thử áp được mà không làm hỏng nhựa'), ('the test always destroys the liner', 'thử luôn phá lớp lót'), ('it is only valid above 300 °F', 'chỉ hợp lệ trên 300 °F')], '10.7: AE khi thử áp có ích hơn.', '10.7', diff=2)
q('M10.6', 'frp', 'Barcol hardness of FRP laminates is measured per:', 'Độ cứng Barcol của lớp FRP đo theo:',
  same('ASTM D2583'), [same('ASTM D2563'), same('ASTM E10'), same('ASTM A370')], '10.7: D2583 (Barcol); D2563 phân loại khuyết tật bằng mắt.', '10.7', diff=3)
q('M10.6', 'pmi', 'In HF alkylation service, PMI of carbon steel for residual elements is addressed by:', 'Trong dịch vụ HF alkyl hoá, PMI nguyên tố dư của thép cacbon theo:',
  same('API RP 751'), [same('API RP 941'), same('API RP 586'), same('API RP 2201')], '10.6: API 751 (HF, RE).', '10.6', diff=2)
q('M10.6', 'htha', 'Advanced UT techniques for detecting HTHA (TOFD, PAUT, FMC) are discussed in:', 'UT nâng cao tìm HTHA (TOFD, PAUT, FMC) nêu trong:',
  same('API RP 941 and API RP 586'), [same('API RP 578 and API RP 751'), same('API RP 2201 only'), same('ASME PCC-1')], '10.6.', '10.6', diff=2)

# ---------- M10.7 kết quả, sửa, thử áp, hồ sơ ----------
q('M10.7', 'eval', 'Rerating a piping system to a lower MAWP typically:', 'Hạ định mức hệ ống xuống MAWP thấp hơn thường:',
  ('reduces tmin and increases the remaining corrosion allowance', 'giảm tmin, tăng dư ăn mòn còn lại'), [('increases tmin', 'tăng tmin'), ('eliminates the need for any review of the relief valve set pressure', 'không cần xem lại áp đặt van an toàn'), ('requires replacing all flanges', 'phải thay mọi bích')], '§12.1.', '§12.1')
q('M10.7', 'eval', 'Assessment of corrosion damage beyond simple screening is performed per:', 'Đánh giá ăn mòn vượt mức sàng lọc theo:',
  same('API 579-1/ASME FFS-1'), [same('API RP 580'), same('ASME PCC-1'), same('API 2001')], '§11: FFS theo API 579-1.', '§11', book='closed')
q('M10.7', 'eval', 'If equipment found below tmin is currently shut down, the normal action is to:', 'Nếu phát hiện dưới tmin khi thiết bị đang dừng, thông thường phải:',
  ('repair or replace (or justify by FFS) before returning to service', 'sửa/thay (hoặc FFS chứng minh) trước khi chạy lại'), [('restart the unit and inspect again at the next planned turnaround', 'chạy lại và kiểm lại ở đợt dừng máy kế tiếp'), ('increase the operating pressure', 'tăng áp vận hành'), ('only update the drawing', 'chỉ cập nhật bản vẽ')], '§11.', '§11')
q('M10.7', 'rep', 'Per RP 574, welding, cutting or grinding on a pipe that is not an alteration is considered:', 'Theo RP 574, hàn, cắt, mài không phải cải tạo được coi là:',
  same('a repair'), [same('an alteration'), same('a rerating'), same('routine maintenance with no records')], '§12.2.', '§12.2', book='closed')
q('M10.7', 'rep', 'Pits deeper than the corrosion allowance should be:', 'Rỗ sâu hơn dư ăn mòn nên được:',
  ('evaluated by API 579-1 or repaired', 'đánh giá theo API 579-1 hoặc sửa'), [('ignored if isolated', 'bỏ qua nếu đơn lẻ'), ('always cut out with the full spool', 'luôn cắt bỏ cả đoạn'), ('painted over', 'sơn phủ lên')], '§12.2.', '§12.2')
q('M10.7', 'rep', 'Before repair welding a crack, removal of the crack should be confirmed by:', 'Trước khi hàn sửa vết nứt, phải xác nhận đã loại hết nứt bằng:',
  same('MT or PT'), [same('visual only'), same('hydrotest'), same('hammer testing')], '§12.2: MT/PT xác nhận, kiểm sau lớp đầu.', '§12.2', book='closed')
q('M10.7', 'rep', 'An insert patch (flush patch) used as a repair should have a joint efficiency:', 'Miếng vá chèn dùng sửa chữa phải có hiệu suất mối nối:',
  ('equal to or greater than the original joint', 'bằng hoặc lớn hơn mối nối gốc'), [('of at least 0.60 always', 'luôn ≥ 0,60'), ('no requirement', 'không yêu cầu'), ('half that of the original', 'bằng nửa mối gốc')], '§12.2.', '§12.2', diff=2)
q('M10.7', 'pt', 'A tightness (leak) test under PCC-2 Article 501 is limited to a pressure of not more than about:', 'Thử kín theo PCC-2 Art. 501 giới hạn áp không quá khoảng:',
  ('35 % of design pressure', '35 % áp thiết kế'), [('110 % of design pressure', '110 % áp thiết kế'), ('150 % of MAWP', '150 % MAWP'), ('the relief valve set pressure', 'áp đặt van an toàn')], '§13.', '§13', diff=2)
q('M10.7', 'pt', 'B31.3 Category D fluid service may be leak tested with the service fluid; Category D limits include design pressure not exceeding:', 'Dịch vụ Category D có thể thử bằng chất vận hành; giới hạn áp thiết kế không quá:',
  same('150 psi (1035 kPa)'), [same('300 psi'), same('50 psi'), same('600 psi')], '§13: Category D ≤ 150 psi, 366 °F.', '§13', diff=2)
q('M10.7', 'pt', 'Category D also limits design temperature to a maximum of:', 'Category D cũng giới hạn nhiệt độ thiết kế tối đa:',
  same('366 °F (186 °C)'), [same('200 °F (93 °C)'), same('650 °F (343 °C)'), same('500 °F (260 °C)')], '§13.', '§13', diff=2)
q('M10.7', 'pt', 'Untreated water left in austenitic stainless steel piping after a hydrotest can cause MIC within about:', 'Nước chưa xử lý để trong ống inox austenit sau thử thuỷ lực có thể gây MIC trong khoảng:',
  same('2 to 5 weeks'), [same('2 to 5 years'), same('24 hours'), same('6 to 12 months')], '§13: MIC 2–5 tuần.', '§13', diff=2)
q('M10.7', 'pt', 'When steam is used as the test medium, the test pressure should not exceed:', 'Khi thử bằng hơi, áp thử không vượt:',
  same('the operating pressure'), [same('1.5 × design pressure'), same('1.1 × design pressure'), same('the hydrotest pressure')], '§13: hơi ≤ áp vận hành.', '§13', diff=2)
q('M10.7', 'pt', 'Compressed air should not be used as a pneumatic test medium where:', 'Không dùng khí nén thử khí ở nơi:',
  ('flammable materials may be present', 'có thể có chất dễ cháy'), [('the pipe is carbon steel', 'ống là thép cacbon'), ('the pipe is above grade', 'ống nổi trên mặt đất'), ('the test is short', 'thử ngắn')], '§13: dùng khí trơ.', '§13', book='closed')
q('M10.7', 'pt', 'During hydrotesting, vents at high points are needed mainly to:', 'Khi thử thuỷ lực, van xả khí ở điểm cao chủ yếu để:',
  ('remove trapped air that stores energy', 'xả khí kẹt chứa năng lượng'), [('add corrosion inhibitor', 'thêm chất ức chế'), ('measure the water hardness during the test', 'đo độ cứng nước trong khi thử'), ('reduce the test temperature', 'hạ nhiệt độ thử')], '§13.', '§13')
q('M10.7', 'rec', 'Process safety management record requirements for piping in the US are set by:', 'Yêu cầu hồ sơ quản lý an toàn quá trình ở Mỹ theo:',
  same('OSHA 29 CFR 1910.119'), [same('OSHA 1926.501'), same('EPA 40 CFR 60'), same('DOT 49 CFR 192')], '§14.', '§14', diff=2)
q('M10.7', 'rec', 'Inspection records should be reviewed:', 'Hồ sơ kiểm tra nên được xem lại:',
  ('promptly after the inspection and updated within weeks', 'ngay sau kiểm và cập nhật trong vài tuần'), [('only at the next turnaround, after all data are collected', 'chỉ ở đợt dừng tới, sau khi gom đủ dữ liệu'), ('only when a leak occurs', 'chỉ khi có rò'), ('once every 10 years', 'mỗi 10 năm một lần')], '§14.', '§14')
q('M10.7', 'stat', 'Per Annex C, localized corrosion data are usually best represented by a:', 'Theo Annex C, dữ liệu ăn mòn cục bộ thường mô tả tốt nhất bằng phân bố:',
  ('log-normal (wide) distribution', 'log chuẩn (rộng)'), [('normal distribution', 'chuẩn'), ('uniform distribution', 'đều'), ('binomial distribution', 'nhị thức')], 'Annex C: đều → chuẩn, cục bộ → log chuẩn.', 'Annex C', diff=3)
q('M10.7', 'stat', 'Per Annex C, CMLs might be regrouped when the coefficient of variation exceeds about:', 'Theo Annex C, có thể nhóm lại CML khi hệ số biến thiên vượt khoảng:',
  same('10 %'), [same('1 %'), same('50 %'), same('90 %')], 'Annex C.', 'Annex C', diff=3)
q('M10.7', 'stat', 'Regarding outlier thickness readings, Annex C advises:', 'Về số đo ngoại lai, Annex C khuyên:',
  ('do not discard them until the cause is understood', 'không loại bỏ khi chưa rõ nguyên nhân'), [('always discard the lowest reading', 'luôn bỏ số thấp nhất'), ('average them with the nominal thickness of the component', 'lấy trung bình với chiều dày danh định của chi tiết'), ('replace them with the previous reading', 'thay bằng số đo lần trước')], 'Annex C.', 'Annex C', diff=2)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
