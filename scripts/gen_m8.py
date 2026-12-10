#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M8 (ASME BPVC Section V-2023, đã đối chiếu 2025) -> content/certs/api570/questions/M8.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m8.py
"""
import json, os, random

random.seed(5708)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M8.json')
Q = []
R = "ASME V-2023"


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='III', verify=False):
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    assert len(set(o[0] for o in opts)) == 4, stem
    Q.append({'id': f'M8-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': verify})


def same(x):
    return (x, x)


def q(lesson, topic, stem, stem_vi, c, d, ex, ref, book='open', diff=1, v=False):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R} {ref}', book=book, diff=diff, verify=v)


# ---------- M8.1 Article 1 ----------
q('M8.1', 'gen', 'The requirements of Section V become mandatory:', 'Yêu cầu của Section V trở thành bắt buộc khi:',
  ('only to the extent referenced by another Code Section or document', 'chỉ trong phạm vi được bộ luật hoặc tài liệu khác viện dẫn'),
  [('for all pressure equipment built in the United States or registered with the National Board', 'cho mọi thiết bị áp lực chế tạo tại Mỹ hoặc đăng ký với National Board'), ('whenever the owner-user performs any examination', 'khi chủ sở hữu thực hiện bất kỳ phép kiểm tra nào'), ('six months after the date of issue in every case', 'trong mọi trường hợp sau 6 tháng kể từ ngày phát hành')], 'T-110: chỉ bắt buộc khi được viện dẫn.', 'T-110', book='closed')
q('M8.1', 'gen', 'A new edition of Section V becomes mandatory, unless modified by the referencing document:', 'Bản mới của Section V trở thành bắt buộc, trừ khi tài liệu viện dẫn quy định khác:',
  same('6 months after the date of issuance'), [same('on the date of issuance'), same('12 months after the date of issuance'), same('3 months after the date of issuance')], 'T-110: bắt buộc sau 6 tháng.', 'T-110', diff=2)
q('M8.1', 'gen', 'When Subsection A and Subsection B of Section V conflict:', 'Khi Subsection A và B của Section V mâu thuẫn:',
  ('Subsection A takes precedence', 'Subsection A được ưu tiên'), [('Subsection B takes precedence', 'Subsection B được ưu tiên'), ('the more conservative rule applies', 'áp dụng quy tắc thận trọng hơn'), ('the Inspector decides which applies', 'Inspector quyết định')], 'T-120.', 'T-120', book='closed')
q('M8.1', 'gen', 'Subsection B standards (e.g., SE-797) are mandatory:', 'Tiêu chuẩn ở Subsection B (ví dụ SE-797) bắt buộc:',
  ('only to the extent specified by a reference', 'chỉ trong phạm vi được viện dẫn'), [('always, in their entirety', 'luôn luôn, toàn bộ'), ('never; they are information only', 'không bao giờ, chỉ để tham khảo'), ('only for vessels built to Section VIII and stamped with the U designator', 'chỉ cho bình theo Section VIII có dấu U')], 'T-120.', 'T-120')
q('M8.1', 'gen', 'A reference to paragraph T-270 includes:', 'Viện dẫn đoạn T-270 bao gồm:',
  ('all rules in T-271 through T-277.3', 'mọi quy tắc từ T-271 đến T-277.3'), [('only the text of T-270 itself', 'chỉ chữ của T-270'), ('only T-271, the first subparagraph', 'chỉ T-271'), ('T-270 and the Mandatory Appendices', 'T-270 và các phụ lục bắt buộc')], 'T-120: viện dẫn gồm mọi đoạn con.', 'T-120', diff=2)
q('M8.1', 'gen', 'In Section V, the term "inspection" applies to functions performed by:', 'Trong Section V, "inspection" là việc do ai làm?',
  same('the Inspector'), [('the NDE examiner employed by the organization', 'nhân viên NDE của tổ chức'), ('the Level III who wrote the procedure', 'Level III soạn quy trình'), ('the welding supervisor of the contractor', 'giám sát hàn của nhà thầu')], 'T-170: inspection là của Inspector; examination là của nhân viên tổ chức.', 'T-170', book='closed')
q('M8.1', 'gen', 'Quality control functions performed by personnel employed by the organization are called:', 'Chức năng kiểm soát chất lượng do nhân viên của tổ chức thực hiện gọi là:',
  same('examination'), [same('inspection'), same('surveillance'), same('verification')], 'T-170.', 'T-170', book='closed')
q('M8.1', 'proc', 'A copy of each NDE procedure shall be readily available to the NDE personnel and:', 'Bản sao mỗi quy trình NDE phải sẵn có cho nhân viên NDE và:',
  ('to the Inspector upon request', 'cho Inspector khi được yêu cầu'), [('to the owner-user before purchase', 'cho chủ sở hữu trước khi mua'), ('to the jurisdiction at all times', 'cho cơ quan quản lý mọi lúc'), ('posted at the examination location', 'dán tại vị trí kiểm tra')], 'T-150(a).', 'T-150')
q('M8.1', 'proc', 'Unless the referencing Code says otherwise, the Inspector shall be satisfied with a procedure by its application on a sample with:', 'Trừ khi bộ luật viện dẫn nói khác, Inspector phải hài lòng với quy trình qua trình diễn trên mẫu có:',
  ('at least one known discontinuity', 'ít nhất một bất liên tục đã biết'), [('at least three artificial notches', 'ít nhất ba rãnh nhân tạo'), ('no discontinuities, to verify noise', 'không bất liên tục, để kiểm nhiễu'), ('discontinuities known only to the examiner', 'bất liên tục chỉ người kiểm biết')], 'T-150(a).', 'T-150', diff=2)
q('M8.1', 'proc', 'Special procedures developed for unusual configurations shall be:', 'Quy trình riêng cho cấu hình đặc biệt phải:',
  ('equivalent or superior to the methods in Section V', 'tương đương hoặc tốt hơn phương pháp của Section V'), [('approved by ASME before use', 'được ASME duyệt trước khi dùng'), ('limited to visual examination', 'giới hạn ở kiểm tra bằng mắt'), ('qualified by the material supplier and accepted by the jurisdiction', 'được nhà cung cấp vật liệu đánh giá và cơ quan quản lý chấp nhận')], 'T-150(b).', 'T-150', diff=2)
q('M8.1', 'proc', 'When procedure qualification is required, the qualification demonstration is supervised by a Level III and witnessed by:', 'Khi phải đánh giá quy trình, việc trình diễn do Level III giám sát và được chứng kiến bởi:',
  same('the Inspector'), [('the owner-user engineer', 'kỹ sư của chủ sở hữu'), ('a second Level III', 'một Level III khác'), ('the National Board', 'National Board')], 'T-150(d).', 'T-150', diff=2)
q('M8.1', 'pers', 'Personnel qualification per Article 1 may be based on SNT-TC-1A, in which case:', 'Khi dùng SNT-TC-1A theo Article 1 thì:',
  ('"should" is read as "shall" for minimum requirements', 'chữ "should" được đọc là "shall"'), [('it remains a recommended practice only', 'vẫn chỉ là khuyến nghị'), ('no written practice is needed', 'không cần thông lệ viết'), ('only Level III personnel need certification; Level I and II need none', 'chỉ Level III cần chứng nhận; Level I và II không cần')], 'T-120(e).', 'T-120', diff=2)
q('M8.1', 'pers', 'If the referencing Code does not specify personnel qualifications, qualification may involve:', 'Nếu bộ luật viện dẫn không quy định trình độ nhân viên, có thể chỉ cần:',
  ('a demonstration of competence per the organization\'s procedures', 'trình diễn năng lực theo quy trình của tổ chức'), [('ASNT Level III certification for every examiner', 'mọi người có chứng chỉ ASNT bậc III'), ('an API individual certification for the method', 'chứng chỉ cá nhân API cho phương pháp'), ('no qualification of any kind at all', 'không cần bất kỳ trình độ nào')], 'T-120(i).', 'T-120', diff=2)
q('M8.1', 'rec', 'Which is NOT one of the minimum T-190 examination record items?', 'Mục nào KHÔNG thuộc hồ sơ tối thiểu theo T-190?',
  ('cost of the examination', 'chi phí kiểm tra'), [('date of the examination', 'ngày kiểm tra'), ('procedure identification and revision', 'số và phiên bản quy trình'), ('results of the examination', 'kết quả kiểm tra')], 'T-190(a).', 'T-190')
q('M8.1', 'rec', 'Acceptance criteria for NDE performed to Section V are found:', 'Tiêu chí chấp nhận NDE làm theo Section V nằm ở:',
  ('in the referencing Code Section, which takes precedence', 'bộ luật viện dẫn, và bộ luật đó được ưu tiên'), [('only in Section V Article 1', 'chỉ trong Article 1 của Section V'), ('in SNT-TC-1A', 'trong SNT-TC-1A'), ('in the NDE contractor\'s written practice approved by the Level III', 'trong thông lệ viết của nhà thầu NDE được Level III duyệt')], 'T-180.', 'T-180', book='closed')
q('M8.1', 'rec', 'Retention time of radiographs and other NDE records is:', 'Thời gian lưu phim và hồ sơ NDE:',
  ('as specified by the referencing Code Section', 'theo bộ luật viện dẫn'), [('5 years in all cases', '5 năm mọi trường hợp'), ('the full service life of the equipment, in all cases', 'suốt tuổi thọ thiết bị, mọi trường hợp'), ('until the Inspector signs the report', 'đến khi Inspector ký báo cáo')], 'T-190.', 'T-190')
q('M8.1', 'cal', 'Responsibility for ensuring that required equipment calibrations are performed rests with:', 'Trách nhiệm bảo đảm làm đủ các hiệu chuẩn thuộc về:',
  same('the organization'), [same('the Inspector'), ('the equipment manufacturer', 'nhà sản xuất thiết bị'), ('the jurisdiction', 'cơ quan quản lý')], 'T-160.', 'T-160')

# ---------- M8.2 Article 2 RT ----------
q('M8.2', 'rt', 'Which item is required in a written RT procedure per T-221.1?', 'Mục nào phải có trong quy trình RT theo T-221.1?',
  ('source size (F)', 'kích thước nguồn (F)'), [('name of the radiographer', 'tên thợ chụp'), ('exposure date', 'ngày chụp'), ('weld acceptance criteria', 'tiêu chí chấp nhận mối hàn')], 'T-221.1.', 'T-221.1')
q('M8.2', 'rt', 'The lead symbol "B" for backscatter shall be at least:', 'Chữ "B" chì kiểm tán xạ ngược có kích thước tối thiểu:',
  same('7/16 in. high and 1/16 in. thick'), [same('1/4 in. high and 1/32 in. thick'), same('1/2 in. high and 1/8 in. thick'), same('3/8 in. high and 1/16 in. thick')], 'T-223.', 'T-223', book='closed', diff=2)
q('M8.2', 'rt', 'The lead "B" is placed:', 'Chữ "B" được đặt:',
  ('on the back of each film holder or cassette', 'sát mặt sau mỗi cassette'), [('on the source side of the part, next to the IQI', 'phía nguồn của vật, cạnh IQI'), ('on the IQI', 'trên IQI'), ('on the weld centerline', 'trên tâm mối hàn')], 'T-223.', 'T-223', book='closed')
q('M8.2', 'rt', 'A light image of the "B" on a darker background of the radiograph means:', 'Hình "B" sáng trên nền tối hơn nghĩa là:',
  ('backscatter protection is insufficient; the radiograph is unacceptable', 'chống tán xạ ngược không đủ; phim bị loại'),
  [('backscatter protection is adequate and the film may be read', 'chống tán xạ ngược đạt và đọc phim được'), ('the film was overexposed and must be redeveloped', 'phim bị dư sáng, phải tráng lại'), ('the radiograph is acceptable if the IQI is visible', 'phim đạt nếu thấy IQI')], 'T-284.', 'T-284')
q('M8.2', 'rt', 'If the "B" image does not appear on the radiograph:', 'Nếu không thấy hình "B" trên phim:',
  ('it is not cause for rejection if T-223 was met', 'không phải lý do loại nếu đã làm đúng T-223'), [('the radiograph shall be rejected', 'phim phải bị loại'), ('a second exposure is always required with a new cassette', 'luôn phải chụp lần hai với cassette mới'), ('density must be increased by 15 %', 'phải tăng độ đen 15 %')], 'T-284.', 'T-284', diff=2)
q('M8.2', 'rt', 'Radiograph identification shall include, in addition to the part and weld identification:', 'Nhận dạng trên phim ngoài số chi tiết và mối hàn còn có:',
  ('the Manufacturer\'s symbol or name and the date', 'ký hiệu hoặc tên nhà sản xuất và ngày chụp'), [('the radiographer\'s name and certification level', 'tên và bậc chứng nhận của thợ chụp'), ('the source strength in curies', 'hoạt độ nguồn (Ci)'), ('the Inspector\'s stamp', 'dấu của Inspector')], 'T-224.', 'T-224', diff=2)
q('M8.2', 'cal', 'Densitometers shall be calibrated at least every:', 'Máy đo độ đen phải hiệu chuẩn ít nhất mỗi:',
  same('3 months'), [same('6 months'), same('12 months'), same('8 hours of use')], 'T-262.1.', 'T-262.1', book='closed')
q('M8.2', 'cal', 'A densitometer is acceptable if its readings do not vary from the step tablet by more than:', 'Máy đo độ đen đạt nếu sai lệch với bậc chuẩn không quá:',
  same('±0.05 density units'), [same('±0.10 density units'), same('±0.15 density units'), same('±0.02 density units')], 'T-262.1(d).', 'T-262.1', diff=2)
q('M8.2', 'cal', 'Step wedge comparison films are acceptable if readings do not vary by more than ±0.1 and are verified:', 'Phim bậc so sánh đạt nếu lệch ≤ ±0,1 và được kiểm:',
  same('annually'), [same('every 3 months'), same('at the start of each shift'), same('every 5 years')], 'T-262.2, T-262.3(b).', 'T-262.3', diff=2)
q('M8.2', 'cal', 'Periodic densitometer verification checks are performed:', 'Kiểm tra định kỳ máy đo độ đen được làm:',
  ('at the start of each shift, after 8 h of continuous use, or after change of apertures', 'đầu ca, sau 8 h dùng liên tục, hoặc khi đổi khẩu độ'),
  [('once per week, after 40 h of use, or after a battery change', 'mỗi tuần, sau 40 h dùng, hoặc khi thay pin'), ('only when a reading is questioned by the Inspector', 'chỉ khi Inspector nghi ngờ một số đọc'), ('monthly, with results recorded step by step', 'mỗi tháng, ghi từng bậc')], 'T-262.3(a).', 'T-262.3', diff=2)
q('M8.2', 'tech', 'Double-wall viewing (DWE/DWV) is permitted for components with nominal OD of:', 'Chụp hai thành, xem hai thành được dùng cho chi tiết có OD danh định:',
  same('3½ in. (89 mm) or less'), [same('2 in. (50 mm) or less'), same('6 in. (150 mm) or less'), same('any diameter if single-wall is impractical')], 'T-271.2(b).', 'T-271.2', book='closed')
q('M8.2', 'tech', 'For double-wall exposure, single-wall viewing of a circumferential weld with complete coverage, the minimum number of exposures is:', 'DWE/SWV mối hàn vòng phủ toàn bộ cần tối thiểu:',
  same('3 exposures 120° apart'), [same('2 exposures 90° apart'), same('4 exposures 90° apart'), same('2 exposures 180° apart')], 'T-271.2(a).', 'T-271.2')
q('M8.2', 'tech', 'For DWE/DWV with the beam offset (elliptical image), complete coverage requires at least:', 'DWE/DWV chụp lệch (elip) phủ toàn bộ cần tối thiểu:',
  same('2 exposures 90° apart'), [same('3 exposures 120° apart'), same('1 exposure'), same('4 exposures 45° apart')], 'T-271.2(b)(1).', 'T-271.2', diff=2)
q('M8.2', 'tech', 'For DWE/DWV with superimposed images, complete coverage requires at least:', 'DWE/DWV chụp chồng hình phủ toàn bộ cần tối thiểu:',
  same('3 exposures at 60° or 120°'), [same('2 exposures at 90°'), same('4 exposures at 90° to each other'), same('6 exposures at 60°')], 'T-271.2(b)(2).', 'T-271.2', diff=2)
q('M8.2', 'iqi', 'For double-wall viewing, the IQI shall be placed:', 'Với DWV, IQI đặt ở:',
  ('on the source side only', 'chỉ phía nguồn'), [('on the film side with an "F"', 'phía phim kèm chữ "F"'), ('on both source and film sides', 'cả hai phía'), ('on a separate block only', 'chỉ trên khối riêng')], 'T-271.2(b).', 'T-271.2', diff=2)
q('M8.2', 'loc', 'Location markers shall be placed:', 'Dấu vị trí phải đặt:',
  ('on the part or weld, not on the film holder', 'trên vật hoặc mối hàn, không trên cassette'), [('on the cassette, not on the part or weld', 'trên cassette, không trên vật'), ('only on the weld map, not on the part', 'chỉ trên sơ đồ mối hàn'), ('on the IQI, beside the essential hole', 'trên IQI, cạnh lỗ cốt yếu')], 'T-275.', 'T-275', book='closed')
q('M8.2', 'loc', 'For a longitudinal seam in a cylinder (single-wall viewing), location markers go on the:', 'Mối hàn dọc của thân trụ (xem một thành), dấu vị trí đặt:',
  same('source side'), [same('film side'), ('either side', 'phía nào cũng được'), ('weld map only', 'chỉ trên sơ đồ')], 'T-275.1(a)(1).', 'T-275.1', diff=2)
q('M8.2', 'loc', 'Concave side toward the source and source-to-material distance greater than the inside radius: markers go on the:', 'Mặt lõm hướng nguồn, khoảng cách nguồn–vật lớn hơn bán kính trong: dấu vị trí đặt:',
  same('film side'), [same('source side'), ('either side', 'phía nào cũng được'), ('centerline of the weld only', 'chỉ trên tâm mối hàn')], 'T-275.1(b)(1).', 'T-275.1', diff=3)
q('M8.2', 'loc', 'Location markers may be placed on either side when the source is:', 'Dấu vị trí đặt phía nào cũng được khi nguồn:',
  ('at the center of curvature (distance equals inside radius)', 'ở tâm cong (khoảng cách bằng bán kính trong)'), [('outside a convex surface at any distance', 'ngoài mặt lồi ở khoảng cách bất kỳ'), ('more than 24 in. from the part surface', 'cách mặt vật trên 24 in.'), ('inside a vessel and offset from the axis', 'trong bình và lệch trục')], 'T-275.1(c).', 'T-275.1', diff=3)
q('M8.2', 'iqi', 'The thickness on which IQI selection is based for a weld with reinforcement is:', 'Chiều dày để chọn IQI cho mối hàn có phần nhô là:',
  ('nominal single-wall thickness plus estimated reinforcement on both sides', 'chiều dày một thành danh định cộng phần nhô ước tính hai mặt'),
  [('nominal single-wall thickness plus the backing ring thickness and the crown height', 'chiều dày một thành cộng vòng lót và chiều cao mặt mối hàn'), ('twice the nominal wall thickness for any technique used', 'gấp đôi chiều dày thành cho mọi kỹ thuật'), ('the measured total thickness including any backing strip', 'tổng chiều dày đo được kể cả tấm lót')], 'T-276.2(a).', 'T-276.2')
q('M8.2', 'iqi', 'IQIs shall be selected from the same alloy group or from one with:', 'IQI chọn cùng nhóm hợp kim hoặc nhóm có:',
  ('less radiation absorption than the material', 'hấp thụ bức xạ ít hơn vật liệu'), [('greater radiation absorption than the material', 'hấp thụ bức xạ nhiều hơn vật liệu'), ('the same density but a different grade', 'cùng tỉ trọng, khác mác'), ('a higher atomic number than lead', 'số nguyên tử cao hơn chì')], 'T-276.1.', 'T-276.1', diff=2)
q('M8.2', 'iqi', 'For a weld joining dissimilar materials, IQI material selection is based on:', 'Mối hàn khác vật liệu: chọn vật liệu IQI theo:',
  same('the weld metal'), [('the thinner base metal', 'kim loại cơ bản mỏng hơn'), ('the thicker base metal', 'kim loại cơ bản dày hơn'), ('carbon steel in all cases', 'thép cacbon mọi trường hợp')], 'T-276.3.', 'T-276.3', diff=3)
q('M8.2', 'iqi', 'A film-side IQI requires:', 'IQI đặt phía phim phải có:',
  ('a lead letter "F" adjacent to or on the IQI', 'chữ "F" chì cạnh hoặc trên IQI'), [('a lead letter "B" under the IQI', 'chữ "B" chì dưới IQI'), ('a shim 15 % thicker than the IQI placed under the essential hole', 'miếng đệm dày hơn IQI 15 % đặt dưới lỗ cốt yếu'), ('two IQIs instead of one', 'hai IQI thay vì một')], 'T-277.1(b).', 'T-277.1')
q('M8.2', 'iqi', 'Wire IQIs placed on welds shall have the wires oriented:', 'IQI dây đặt trên mối hàn với dây:',
  ('transverse to the longitudinal axis of the weld', 'vuông góc trục dọc mối hàn'), [('parallel to the weld axis and centered on the weld crown', 'song song trục mối hàn, nằm giữa mặt mối hàn'), ('at 45° to the weld axis', 'nghiêng 45° với trục'), ('in the heat-affected zone', 'nằm trong HAZ')], 'T-277.1(d).', 'T-277.1', diff=2)
q('M8.2', 'iqi', 'With the source on the axis of a pipe and the complete circumference radiographed in one exposure, the minimum number of IQIs is:', 'Nguồn trên trục ống, chụp toàn chu vi một lần, số IQI tối thiểu:',
  same('3, spaced approximately 120°'), [same('1 per film holder, placed at the top'), same('2, spaced 180°'), same('4, spaced 90°')], 'T-277.2(b)(1).', 'T-277.2', diff=2)
q('M8.2', 'iqi', 'A shim under a hole-type IQI is used so that the density in the area of interest is no more than:', 'Miếng đệm dưới IQI lỗ dùng để độ đen vùng cần đọc không nhạt hơn quá:',
  same('15 % lighter than through the IQI'), [same('30 % lighter than through the IQI'), same('15 % darker than through the IQI'), same('10 % lighter than through the IQI')], 'T-277.3.', 'T-277.3', diff=2)
q('M8.2', 'den', 'Minimum density through the IQI and area of interest for a single film viewed, gamma source:', 'Độ đen tối thiểu qua IQI và vùng cần đọc, xem một phim, nguồn gamma:',
  same('2.0'), [same('1.8'), same('1.5'), same('2.5')], 'T-282.1.', 'T-282.1', book='closed')
q('M8.2', 'den', 'Minimum density for a single film viewed, X-ray source:', 'Độ đen tối thiểu, xem một phim, tia X:',
  same('1.8'), [same('2.0'), same('1.3'), same('2.3')], 'T-282.1.', 'T-282.1', book='closed')
q('M8.2', 'den', 'The density anywhere in the area of interest shall not vary from the density through the IQI by more than:', 'Độ đen trong vùng cần đọc không lệch so với qua IQI quá:',
  same('minus 15 % or plus 30 %'), [same('minus 30 % or plus 15 %'), same('±15 %'), same('±30 %')], 'T-282.2.', 'T-282.2', book='closed')
q('M8.2', 'rev', 'Who is responsible for review, interpretation, evaluation and acceptance of completed radiographs under Article 2?', 'Ai chịu trách nhiệm xem, giải đoán, đánh giá và chấp nhận phim theo Article 2?',
  same('the Manufacturer'), [same('the Inspector'), ('the film supplier', 'nhà cung cấp phim'), ('the owner-user only', 'chỉ chủ sở hữu')], 'T-285.', 'T-285', diff=2)
q('M8.2', 'iqi', 'The essential hole for the designated hole-type IQI per Table T-276 is:', 'Lỗ cốt yếu của IQI lỗ theo Table T-276 là:',
  same('2T'), [same('1T'), same('4T'), same('3T')], 'Table T-276.', 'Table T-276', book='closed')
for t, rf, side in [(0.375, 0.125, 's'), (0.28, 0.0, 's'), (0.5, 0.125, 'f'), (0.875, 0.25, 's'), (1.5, 0.25, 'f'), (0.237, 0.06, 's')]:
    T276 = [[0.25, 12, 5, 10, 4], [0.375, 15, 6, 12, 5], [0.5, 17, 7, 15, 6], [0.75, 20, 8, 17, 7], [1.0, 25, 9, 20, 8], [1.5, 30, 10, 25, 9], [2.0, 35, 11, 30, 10], [2.5, 40, 12, 35, 11]]
    T = t + rf
    row = next(x for x in T276 if T <= x[0] + 1e-9)
    ans = row[3] if side == 'f' else row[1]
    alts = []
    for v in (row[1], row[3], ans + 5, ans - 5 if ans > 10 else ans + 10, ans + 3):
        if v != ans and v not in alts:
            alts.append(v)
    sd_en = 'film side' if side == 'f' else 'source side'
    sd_vi = 'phía phim' if side == 'f' else 'phía nguồn'
    q('M8.2', 'iqi', f'Nominal wall {t} in., total weld reinforcement {rf} in., backing ring 0.125 in. Hole-type IQI, {sd_en}, per Table T-276:',
      f'Thành danh định {t} in., tổng phần nhô {rf} in., vòng lót 0,125 in. IQI lỗ, {sd_vi}, theo Table T-276:',
      same(str(ans)), [same(str(a)) for a in alts[:3]], f'Chiều dày = {t} + {rf} = {T:.3f} in. (không cộng vòng lót) → IQI {ans}.', 'Table T-276', diff=2)
for F, D, d, tt in [(0.12, 24, 1.5, 1.5), (0.2, 12, 2.0, 1.0), (0.08, 30, 3.5, 3.0), (0.15, 20, 1.0, 0.5)]:
    ug = F * d / D
    lim = 0.020 if tt < 2 else (0.030 if tt <= 3 else (0.040 if tt <= 4 else 0.070))
    ok = ug <= lim
    q('M8.2', 'ug', f'F = {F} in., D = {D} in., d = {d} in., thickness {tt} in. Is Ug within the T-274.2 recommended maximum?',
      f'F = {F} in., D = {D} in., d = {d} in., chiều dày {tt} in. Ug có trong giới hạn khuyến nghị T-274.2 không?',
      ((f'Yes, Ug = {ug:.4f} in. ≤ {lim:.3f} in.', f'Có, Ug = {ug:.4f} in. ≤ {lim:.3f} in.') if ok else (f'No, Ug = {ug:.4f} in. > {lim:.3f} in.', f'Không, Ug = {ug:.4f} in. > {lim:.3f} in.')),
      [((f'No, Ug = {ug:.4f} in. > {lim / 2:.3f} in.', f'Không, Ug = {ug:.4f} in. > {lim / 2:.3f} in.') if ok else (f'Yes, Ug = {ug:.4f} in. ≤ {2 * lim:.3f} in.', f'Có, Ug = {ug:.4f} in. ≤ {2 * lim:.3f} in.')),
       (f'Yes, Ug = {F * D / d:.4f} in. ≤ 0.070 in.', f'Có, Ug = {F * D / d:.4f} in. ≤ 0,070 in.'), (f'No, Ug = {F * d:.4f} in. > {lim:.3f} in.', f'Không, Ug = {F * d:.4f} in. > {lim:.3f} in.')],
      f'Ug = Fd/D = {ug:.4f} in.; giới hạn {lim:.3f} in.', 'T-274', diff=2)
for di, src, da in [(2.6, 'X-ray', 3.3), (2.4, 'gamma', 2.0), (3.2, 'X-ray', 4.1)]:
    mn = 1.8 if src == 'X-ray' else 2.0
    lo = max(round(di * 0.85, 1), mn); hi = min(round(di * 1.3, 1), 4.0)
    ok = lo - 1e-9 <= da <= hi + 1e-9
    q('M8.2', 'den', f'Density through the IQI is {di} ({src}). A reading of {da} in the area of interest is:', f'Độ đen qua IQI {str(di).replace(".", ",")} ({"tia X" if src == "X-ray" else "gamma"}). Vùng cần đọc đo được {str(da).replace(".", ",")}:',
      (('acceptable', 'chấp nhận') if ok else ('not acceptable; an additional IQI and retake are needed', 'không chấp nhận; thêm IQI và chụp lại')),
      [(('not acceptable; an additional IQI and retake are needed', 'không chấp nhận; thêm IQI và chụp lại') if ok else ('acceptable', 'chấp nhận')), ('acceptable only for gamma sources', 'chỉ chấp nhận với nguồn gamma'), ('acceptable if the "B" is not visible', 'chấp nhận nếu không thấy "B"')],
      f'Dải cho phép {lo:.1f}–{hi:.1f} (−15 %/+30 %, trong {mn}–4,0).', 'T-282', diff=3)

# ---------- M8.3 Article 6 PT ----------
q('M8.3', 'pt', 'PT detects discontinuities that are:', 'PT phát hiện bất liên tục:',
  ('open to the surface of nonporous materials', 'hở ra bề mặt vật liệu không xốp'), [('just below the surface of ferromagnetic materials', 'ngay dưới bề mặt vật liệu sắt từ'), ('anywhere in the volume of the weld metal', 'ở bất kỳ đâu trong khối kim loại hàn'), ('on the surface of porous ceramics and castings', 'trên bề mặt gốm xốp và vật đúc xốp')], 'T-620.', 'T-620', book='closed')
q('M8.3', 'pt', 'Which is NOT one of the three penetrant techniques of T-651?', 'Kỹ thuật nào KHÔNG thuộc ba kỹ thuật thẩm thấu T-651?',
  same('magnetically removable'), [same('water washable'), same('post-emulsifying'), same('solvent removable')], 'T-651.', 'T-651', book='closed')
q('M8.3', 'pt', 'Before PT, the surface and adjacent areas shall be dry and clean within at least:', 'Trước PT, bề mặt và vùng lân cận phải khô, sạch trong ít nhất:',
  same('1 in. (25 mm)'), [same('1/2 in. (13 mm)'), same('2 in. (50 mm)'), same('6 in. (150 mm)')], 'T-642(b).', 'T-642', book='closed')
q('M8.3', 'pt', 'Standard temperature range for PT (penetrant and part surface):', 'Dải nhiệt độ chuẩn cho PT:',
  same('40 °F to 125 °F (5 °C to 52 °C)'), [same('50 °F to 100 °F (10 °C to 38 °C)'), same('32 °F to 150 °F (0 °C to 66 °C)'), same('60 °F to 125 °F (16 °C to 52 °C)')], 'T-652.', 'T-652', book='closed')
q('M8.3', 'pt', 'Minimum penetrant dwell time for welds (cracks, lack of fusion, porosity) at 50–125 °F per Table T-672:', 'Thời gian ngấm tối thiểu cho mối hàn ở 50–125 °F theo Table T-672:',
  same('5 min'), [same('10 min'), same('2 min'), same('15 min')], 'Table T-672.', 'Table T-672', book='closed')
q('M8.3', 'pt', 'Minimum penetrant dwell time for laps and cracks in wrought plate or forgings at 50–125 °F:', 'Thời gian ngấm tối thiểu cho chồng mép, nứt ở tấm cán hoặc rèn, 50–125 °F:',
  same('10 min'), [same('5 min'), same('20 min'), same('30 min')], 'Table T-672.', 'Table T-672', diff=2)
q('M8.3', 'pt', 'For a weld examined at 45 °F, the minimum penetrant dwell time is:', 'Mối hàn kiểm ở 45 °F, thời gian ngấm tối thiểu là:',
  same('10 min'), [same('5 min'), same('20 min'), ('not permitted without Appendix III qualification', 'không được phép nếu chưa đánh giá Phụ lục III')], 'Table T-672 Note (1): 40–50 °F gấp đôi.', 'Table T-672', diff=3)
q('M8.3', 'pt', 'Maximum penetrant dwell time (unless qualified by demonstration):', 'Thời gian ngấm tối đa (trừ khi đã trình diễn):',
  same('2 h'), [same('1 h'), same('30 min'), same('4 h')], 'T-672.', 'T-672', diff=2)
q('M8.3', 'pt', 'If the penetrant dries during the dwell time:', 'Nếu chất thẩm thấu bị khô trong thời gian ngấm:',
  ('the examination is repeated starting with cleaning', 'làm lại từ bước làm sạch'), [('more penetrant is applied over the dried layer and the dwell time restarts', 'phủ thêm chất thẩm thấu lên lớp khô và tính lại thời gian ngấm'), ('the dwell time is doubled from that point', 'gấp đôi thời gian ngấm từ lúc đó'), ('developer is applied immediately', 'phủ chất hiện ngay')], 'T-672.', 'T-672')
q('M8.3', 'pt', 'Water spray for removing water-washable penetrant shall not exceed:', 'Nước rửa chất thẩm thấu rửa nước không vượt:',
  same('50 psi and 110 °F'), [same('40 psi and 125 °F'), same('100 psi and 110 °F'), same('50 psi and 150 °F')], 'T-673.1.', 'T-673.1', diff=2)
q('M8.3', 'pt', 'For solvent removable penetrants, which is prohibited?', 'Với chất tẩy bằng dung môi, điều gì bị cấm?',
  ('flushing the surface with solvent before developing', 'xối dung môi lên bề mặt trước khi phủ chất hiện'), [('wiping with a clean, dry, lint-free cloth', 'lau bằng khăn khô sạch không xơ'), ('wiping with a cloth lightly moistened with solvent', 'lau bằng khăn ẩm dung môi'), ('drying by normal evaporation or blotting', 'sấy bay hơi tự nhiên hoặc thấm')], 'T-673.3.', 'T-673.3')
q('M8.3', 'pt', 'With color contrast penetrants, the developer used shall be:', 'Với chất màu tương phản, chất hiện phải là:',
  ('wet developer only', 'chỉ hiện ướt'), [('dry developer only', 'chỉ hiện khô'), ('wet or dry developer', 'ướt hoặc khô'), ('no developer is required', 'không cần chất hiện')], 'T-675.', 'T-675', book='closed')
q('M8.3', 'pt', 'Final interpretation of PT shall be made:', 'Giải đoán cuối của PT làm trong khoảng:',
  ('10 to 60 min after the developer is dry', '10 đến 60 phút sau khi chất hiện khô'), [('5 to 30 min after penetrant removal', '5 đến 30 phút sau khi tẩy'), ('immediately after the developer is applied', 'ngay sau khi phủ chất hiện'), ('at least 2 h after the developer is applied', 'ít nhất 2 h sau khi phủ chất hiện')], 'T-676.1.', 'T-676.1', book='closed')
q('M8.3', 'pt', 'Indications with a light pink color in color contrast PT may indicate:', 'Chỉ thị màu hồng nhạt trong PT màu tương phản có thể cho thấy:',
  same('excessive cleaning'), [same('inadequate cleaning'), same('excessive developer'), same('overly long dwell')], 'T-676.3.', 'T-676.3', diff=2)
q('M8.3', 'pt', 'Minimum white light intensity at the surface for color contrast PT:', 'Cường độ ánh sáng trắng tối thiểu cho PT màu tương phản:',
  same('100 fc (1 076 lx)'), [same('50 fc (538 lx)'), same('20 fc (215 lx)'), same('200 fc (2 152 lx)')], 'T-676.3.', 'T-676.3', book='closed')
q('M8.3', 'pt', 'For fluorescent PT, maximum ambient white light at the surface is:', 'PT huỳnh quang: ánh sáng trắng nền tối đa:',
  same('2 fc (21.5 lx)'), [same('10 fc (108 lx)'), same('20 fc (215 lx)'), same('0.5 fc (5 lx)')], 'T-676.4(a).', 'T-676.4', diff=2)
q('M8.3', 'pt', 'Examiners performing fluorescent PT shall be in the darkened area before examination for at least:', 'Người đọc PT huỳnh quang phải ở chỗ tối trước khi đọc ít nhất:',
  same('5 min'), [same('1 min'), same('10 min'), same('15 min')], 'T-676.4(b).', 'T-676.4', diff=2)
q('M8.3', 'pt', 'Minimum UV-A intensity at the examination surface for fluorescent PT:', 'Cường độ UV-A tối thiểu trên bề mặt khi PT huỳnh quang:',
  same('1000 µW/cm²'), [same('800 µW/cm²'), same('100 µW/cm²'), same('2000 µW/cm²')], 'T-676.4(d).', 'T-676.4', diff=2)
q('M8.3', 'pt', 'Which is an essential variable of a PT procedure in Table T-621.1?', 'Biến nào là biến thiết yếu của quy trình PT (Table T-621.1)?',
  ('decrease in penetrant dwell time', 'giảm thời gian ngấm'), [('personnel qualification requirements', 'yêu cầu trình độ nhân viên'), ('post-examination cleaning technique', 'cách làm sạch sau kiểm tra'), ('materials, shapes or sizes to be examined', 'vật liệu, hình dạng, kích thước được kiểm')], 'Table T-621.1.', 'Table T-621.1', diff=2)
q('M8.3', 'pt', 'Which change to a PT procedure is a nonessential variable?', 'Thay đổi nào là biến không thiết yếu của quy trình PT?',
  ('post-examination cleaning technique', 'cách làm sạch sau kiểm tra'), [('method of removing excess penetrant', 'cách tẩy chất thẩm thấu thừa'), ('method of applying the developer', 'cách phủ chất hiện'), ('minimum light intensity at the surface', 'cường độ ánh sáng tối thiểu')], 'Table T-621.1.', 'Table T-621.1', diff=2)
q('M8.3', 'pt', 'Which is prohibited by T-653?', 'T-653 cấm điều gì?',
  ('fluorescent PT following a color contrast PT', 'PT huỳnh quang sau PT màu tương phản'), [('color contrast PT on austenitic stainless steel', 'PT màu tương phản trên inox austenit'), ('solvent removable PT on carbon steel welds', 'PT tẩy dung môi trên mối hàn thép cacbon'), ('PT performed at a temperature of 100 °F', 'làm PT ở 100 °F')], 'T-653.', 'T-653', diff=2)
q('M8.3', 'cont', 'Penetrant materials used on austenitic stainless steel are limited to total chlorine plus fluorine of:', 'Vật tư PT dùng cho inox austenit giới hạn tổng clo + flo:',
  same('0.1 % by weight'), [same('1 % by weight'), same('0.5 % by weight'), same('0.01 % by weight')], 'App. II-642.', 'App. II-642', book='closed')
q('M8.3', 'cont', 'For nickel-base alloys, penetrant materials are analyzed for:', 'Với hợp kim niken, vật tư PT được phân tích:',
  ('sulfur content, not to exceed 0.1 % by weight', 'hàm lượng lưu huỳnh, ≤ 0,1 %'), [('chlorine content, not to exceed 0.1 % by weight', 'hàm lượng clo, ≤ 0,1 %'), ('fluorine content, not to exceed 1 % by weight', 'hàm lượng flo, ≤ 1 %'), ('halogen content, not to exceed 0.5 % by weight', 'hàm lượng halogen, ≤ 0,5 %')], 'App. II-641.', 'App. II-641', diff=2)
q('M8.3', 'cont', 'Potable water used for precleaning before PT on stainless steel:', 'Nước sinh hoạt dùng làm sạch trước PT trên inox:',
  ('is not required to be analyzed', 'không cần phân tích'), [('must be analyzed for chlorine and fluorine before each use', 'phải phân tích clo và flo trước mỗi lần dùng'), ('must be deionized before use', 'phải khử ion trước khi dùng'), ('is not permitted at all', 'hoàn toàn không được dùng')], 'App. II-643.', 'App. II-643', diff=2)
q('M8.3', 'cont', 'Certifications for penetrant contaminant content shall include:', 'Chứng nhận tạp chất của vật tư PT phải ghi:',
  ('the manufacturer\'s batch numbers and test results', 'số lô của nhà sản xuất và kết quả thử'), [('the examiner\'s name, certification level and employer', 'tên, bậc chứng nhận và đơn vị của người kiểm'), ('the weld numbers that were examined', 'số mối hàn đã kiểm'), ('the expiry date of the developer only', 'chỉ hạn dùng chất hiện')], 'T-641; App. II-690.', 'T-641', diff=2)
q('M8.3', 'nst', 'PT at a temperature outside 40–125 °F requires:', 'PT ở nhiệt độ ngoài 40–125 °F cần:',
  ('qualification using comparator blocks per Appendix III', 'đánh giá bằng khối so sánh theo Phụ lục III'), [('doubling the dwell time and developing time without any qualification', 'gấp đôi thời gian ngấm và hiện mà không cần đánh giá'), ('switching to fluorescent penetrant only', 'chuyển sang chất huỳnh quang'), ('approval from the penetrant manufacturer', 'chấp thuận của hãng chất thẩm thấu')], 'T-652, T-653; App. III.', 'App. III', diff=2)
q('M8.3', 'nst', 'The Appendix III comparator block is made of:', 'Khối so sánh của Phụ lục III làm bằng:',
  same('aluminum 2024, 3/8 in. thick'), [same('carbon steel, 1/2 in. thick'), same('stainless steel 304, 1/4 in. thick'), same('titanium, 3/8 in. thick')], 'III-630.', 'III-630', diff=2)
q('M8.3', 'nst', 'A procedure qualified at 20 °F per Appendix III may be used:', 'Quy trình đánh giá ở 20 °F theo Phụ lục III được dùng:',
  same('from 20 °F to 40 °F'), [same('only at exactly 20 °F'), same('from 20 °F to 125 °F'), same('from 0 °F to 40 °F')], 'III-641.1.', 'III-641.1', diff=3)
q('M8.3', 'pt', 'Rejectable PT indications shall be recorded with, as a minimum:', 'Chỉ thị PT bị loại phải ghi tối thiểu:',
  ('type (linear or rounded), location and extent', 'loại (thẳng hay tròn), vị trí và kích thước'), [('a photograph of each indication', 'ảnh chụp từng chỉ thị'), ('only the number of indications found in each weld', 'chỉ số lượng chỉ thị trong mỗi mối hàn'), ('the depth measured by grinding', 'chiều sâu đo bằng mài')], 'T-691.2.', 'T-691.2')
q('M8.3', 'cal', 'Visible light meters and UV-A radiometers used for PT shall be calibrated:', 'Máy đo ánh sáng và máy đo UV-A dùng cho PT hiệu chuẩn:',
  ('at least once a year or when repaired', 'ít nhất mỗi năm hoặc khi sửa chữa'), [('every 3 months', 'mỗi 3 tháng'), ('before each examination and after each battery change', 'trước mỗi lần kiểm và sau mỗi lần thay pin'), ('every 5 years', 'mỗi 5 năm')], 'T-660.', 'T-660')

# ---------- M8.4 Article 7 MT ----------
q('M8.4', 'mt', 'MT is most sensitive to linear discontinuities oriented:', 'MT nhạy nhất với bất liên tục thẳng có hướng:',
  same('perpendicular to the lines of flux'), [same('parallel to the lines of flux'), same('at 45° to the lines of flux'), ('parallel to the surface and located deep below it', 'song song bề mặt và nằm sâu dưới bề mặt')], 'T-720.', 'T-720', book='closed')
q('M8.4', 'mt', 'Each area examined by MT shall be examined at least:', 'Mỗi vùng kiểm MT phải kiểm ít nhất:',
  ('twice, with flux directions approximately perpendicular', 'hai lần, đường sức gần vuông góc nhau'), [('once, along the weld axis', 'một lần, dọc trục mối hàn'), ('three times, at 60° to each other', 'ba lần, lệch nhau 60°'), ('twice, with the same flux direction', 'hai lần, cùng hướng đường sức')], 'T-772.', 'T-772', book='closed')
q('M8.4', 'mt', 'Examinations per Article 7 shall be done by:', 'Kiểm tra theo Article 7 dùng:',
  same('the continuous method'), [same('the residual method'), ('either method at the examiner\'s option', 'phương pháp nào cũng được'), ('the residual method for yokes only', 'phương pháp dư cho gông')], 'T-773.', 'T-773', diff=2)
q('M8.4', 'yoke', 'Minimum lifting power of an AC electromagnetic yoke at maximum pole spacing:', 'Lực nâng tối thiểu của gông điện từ AC ở khoảng cách cực lớn nhất:',
  same('10 lb (4.5 kg)'), [same('40 lb (18 kg)'), same('20 lb (9 kg)'), same('5 lb (2.3 kg)')], 'T-762(b).', 'T-762', book='closed')
q('M8.4', 'yoke', 'Minimum lifting power of a DC or permanent magnet yoke:', 'Lực nâng tối thiểu của gông DC hoặc nam châm vĩnh cửu:',
  same('40 lb (18 kg)'), [same('10 lb (4.5 kg)'), same('30 lb (13.6 kg)'), same('50 lb (23 kg)')], 'T-762(c).', 'T-762', book='closed')
q('M8.4', 'yoke', 'Yoke lifting power shall be verified:', 'Lực nâng của gông phải kiểm:',
  ('prior to use each day, and after damage or repair', 'trước khi dùng mỗi ngày, và sau hư hỏng hoặc sửa chữa'), [('once a year during calibration only', 'chỉ mỗi năm khi hiệu chuẩn'), ('every 3 months in the laboratory', 'mỗi 3 tháng tại phòng thí nghiệm'), ('only when no indications are found during an examination', 'chỉ khi không thấy chỉ thị trong lần kiểm')], 'T-762(a).', 'T-762', diff=2)
q('M8.4', 'prod', 'For the prod technique, the magnetizing current shall be:', 'Kỹ thuật que dùng dòng:',
  same('direct or rectified current'), [same('alternating current only'), same('half-wave AC only'), ('any current type at the examiner\'s option', 'loại nào cũng được')], 'T-752.2.', 'T-752.2', book='closed')
q('M8.4', 'prod', 'For sections 3/4 in. thick or greater, prod current shall be:', 'Chi tiết dày từ 3/4 in. trở lên, dòng que là:',
  same('100 to 125 A per inch of prod spacing'), [same('90 to 110 A per inch of prod spacing'), same('300 to 800 A per inch of diameter'), same('125 to 150 A per inch of prod spacing')], 'T-752.2.', 'T-752.2', diff=2)
q('M8.4', 'prod', 'Maximum prod spacing per T-752.3:', 'Khoảng cách que tối đa theo T-752.3:',
  same('8 in. (200 mm)'), [same('6 in. (150 mm)'), same('12 in. (300 mm)'), same('3 in. (75 mm)')], 'T-752.3.', 'T-752.3', book='closed')
q('M8.4', 'prod', 'Prod spacings of less than 3 in. are usually not practical because of:', 'Khoảng cách que dưới 3 in. thường không thực tế vì:',
  ('banding of the particles around the prods', 'bột dồn thành dải quanh que'), [('excessive heating of the prod tips', 'đầu que nóng quá mức'), ('insufficient current from the unit', 'máy không đủ dòng'), ('arc strikes at every contact', 'hồ quang ở mọi điểm tiếp xúc')], 'T-752.3.', 'T-752.3', diff=2)
q('M8.4', 'prod', 'A remote control switch on prods is required to:', 'Công tắc từ xa trên que dùng để:',
  ('avoid arcing by applying current only after the prods are positioned', 'tránh hồ quang, chỉ bật dòng khi que đã đặt'), [('measure the current at the prod tips', 'đo dòng tại đầu que'), ('demagnetize the part after examination', 'khử từ sau khi kiểm'), ('reverse the current direction automatically for a second magnetizing shot', 'tự đảo chiều dòng cho lần từ hoá thứ hai')], 'T-752.1.', 'T-752.1')
for tp, sp in [(1.0, 6), (0.5, 6), (0.75, 5), (0.375, 4)]:
    a = (100, 125) if tp >= 0.75 else (90, 110)
    c = f'{a[0] * sp} A to {a[1] * sp} A'
    alt = [(100 * sp, 125 * sp), (90 * sp, 110 * sp), (300 * sp, 800 * sp), (80 * sp, 100 * sp)]
    ds = [f'{x} A to {y} A' for x, y in alt if f'{x} A to {y} A' != c][:3]
    q('M8.4', 'prod', f'Prod technique on {tp} in. thick plate with prods {sp} in. apart. Required current:', f'Kỹ thuật que trên tấm dày {tp} in., que cách {sp} in. Dòng cần:',
      same(c), [same(x) for x in ds], f'{"≥" if tp >= 0.75 else "<"} 3/4 in. → {a[0]}–{a[1]} A/in. × {sp} in.', 'T-752.2', diff=2)
q('M8.4', 'cal', 'MT units with an ammeter shall be calibrated at least once a year and the meter reading shall not deviate by more than:', 'Máy MT có ampe kế hiệu chuẩn mỗi năm, sai lệch không quá:',
  same('±10 % of full scale'), [same('±5 % of full scale'), same('±10 % of the reading'), same('±20 % of full scale')], 'T-761.1.', 'T-761.1', diff=2)
q('M8.4', 'cal', 'When calibrating an MT unit ammeter, comparative readings are taken at least at:', 'Khi hiệu chuẩn ampe kế máy MT, so sánh ở ít nhất:',
  same('three current output levels'), [same('one current output level'), same('five current output levels'), same('the maximum output only')], 'T-761.1(b).', 'T-761.1', diff=2)
q('M8.4', 'susp', 'Required settling volume for fluorescent wet particle suspensions (per 100 mL):', 'Thể tích lắng yêu cầu cho dung dịch bột huỳnh quang (trên 100 mL):',
  same('0.1 to 0.4 mL'), [same('1.2 to 2.4 mL'), same('0.5 to 1.0 mL'), same('2.0 to 4.0 mL')], 'T-765.2.', 'T-765.2', diff=2)
q('M8.4', 'susp', 'Required settling volume for nonfluorescent wet particle suspensions (per 100 mL):', 'Thể tích lắng yêu cầu cho dung dịch bột không huỳnh quang (trên 100 mL):',
  same('1.2 to 2.4 mL'), [same('0.1 to 0.4 mL'), same('2.5 to 5.0 mL'), same('0.4 to 1.2 mL')], 'T-765.2.', 'T-765.2', diff=2)
q('M8.4', 'susp', 'Settling time for a petroleum distillate suspension sample is approximately:', 'Thời gian lắng mẫu dung dịch gốc dầu khoảng:',
  same('60 min'), [same('30 min'), same('15 min'), same('2 h')], 'T-765.1.', 'T-765.1', diff=3)
q('M8.4', 'mt', 'When using dry particles, the magnetizing current shall:', 'Khi dùng bột khô, dòng từ hoá phải:',
  ('remain on while particles are applied and excess is removed', 'bật suốt khi rắc bột và khi thổi bột thừa'), [('be turned on only after particles are applied', 'chỉ bật sau khi rắc bột'), ('be turned off before excess particles are removed', 'tắt trước khi thổi bột thừa'), ('be pulsed once after the particles have settled', 'bật một xung sau khi bột lắng')], 'T-773(a).', 'T-773')
q('M8.4', 'mt', 'Half-wave rectified current measured with a DC test meter: the readings shall be:', 'Đo dòng chỉnh lưu nửa sóng bằng đồng hồ một chiều: số đọc phải:',
  same('multiplied by two'), [same('divided by two'), same('used as read'), same('multiplied by 1.41')], 'T-775(d).', 'T-775', diff=3)
q('M8.4', 'mt', 'Minimum white light intensity for visible (color contrast) MT evaluation:', 'Cường độ ánh sáng trắng tối thiểu khi đánh giá MT màu:',
  same('100 fc (1 076 lx)'), [same('50 fc (538 lx)'), same('2 fc (21.5 lx)'), same('1000 µW/cm²')], 'T-777.1.', 'T-777.1', book='closed')
q('M8.4', 'mt', 'MT interpretation classifies each indication as:', 'Giải đoán MT phân loại chỉ thị thành:',
  ('false, nonrelevant or relevant', 'giả, không liên quan hoặc liên quan'), [('linear, rounded or aligned only', 'chỉ thẳng, tròn hoặc thẳng hàng'), ('acceptable or rejectable only', 'chỉ đạt hoặc loại'), ('surface, subsurface or internal', 'bề mặt, sát bề mặt hoặc bên trong')], 'T-777.', 'T-777', diff=2)
q('M8.4', 'mt', 'When nonmagnetic coatings are left on the part, it shall be:', 'Khi để lại lớp phủ không từ tính, phải:',
  ('demonstrated that indications can be detected through the maximum coating thickness', 'trình diễn phát hiện được chỉ thị qua chiều dày phủ lớn nhất'), [('removed if thicker than 1 mil regardless of any demonstration', 'loại bỏ nếu dày hơn 1 mil, bất kể trình diễn'), ('examined using prods only, never with a yoke', 'chỉ kiểm bằng que, không dùng gông'), ('accepted without demonstration if the coating is paint', 'chấp nhận không trình diễn nếu là sơn')], 'T-741.1(d).', 'T-741.1', diff=2)
q('M8.4', 'mt', 'Demagnetization after MT is required:', 'Khử từ sau MT được yêu cầu:',
  ('when residual magnetism could interfere with subsequent processing or usage', 'khi từ dư có thể ảnh hưởng gia công hoặc sử dụng sau đó'), [('after every yoke or prod examination, in all cases, before any coating', 'sau mọi lần kiểm bằng gông hoặc que, mọi trường hợp, trước khi sơn'), ('only for austenitic stainless steels', 'chỉ cho inox austenit'), ('never; it is prohibited by Article 7', 'không bao giờ, Article 7 cấm')], 'T-778.', 'T-778')
q('M8.4', 'mt', 'Which item is NOT required in an MT examination record per T-793?', 'Mục nào KHÔNG bắt buộc trong hồ sơ MT theo T-793?',
  ('the yoke serial number calibration certificate', 'giấy hiệu chuẩn theo số sêri của gông'), [('magnetic particle equipment and type of current', 'thiết bị và loại dòng'), ('map or record of indications', 'sơ đồ chỉ thị'), ('material and thickness', 'vật liệu và chiều dày')], 'T-793.', 'T-793', diff=2)
q('M8.4', 'mt', 'When placing a pie-shaped field indicator, the copper-plated side faces:', 'Khi đặt dưỡng hình bánh, mặt mạ đồng hướng:',
  ('away from the inspected surface', 'ra ngoài, không áp vào bề mặt kiểm'), [('toward the inspected surface', 'áp vào bề mặt kiểm'), ('toward the nearest yoke leg', 'về phía chân gông gần nhất'), ('perpendicular to the inspected surface', 'vuông góc bề mặt kiểm')], 'T-764.2(a).', 'T-764.2', diff=2)

# ---------- M8.5 Article 9 VT, Article 10 LT ----------
q('M8.5', 'vt', 'Direct visual examination per Article 9 may usually be made when the eye is within:', 'Kiểm tra trực tiếp theo Article 9 khi mắt cách bề mặt trong vòng:',
  same('24 in. (600 mm), at an angle not less than 30°'), [same('12 in. (300 mm), at an angle not less than 45°'), same('36 in. (900 mm), at an angle not less than 30°'), same('24 in. (600 mm), at an angle not less than 60°')], 'T-952.', 'T-952', book='closed')
q('M8.5', 'vt', 'Minimum light intensity for direct visual examination:', 'Ánh sáng tối thiểu cho kiểm tra trực tiếp:',
  same('100 fc (1 076 lx)'), [same('50 fc (538 lx)'), same('15 fc (161 lx)'), same('500 fc (5 380 lx)')], 'T-952.', 'T-952', book='closed')
q('M8.5', 'vt', 'Visual examination personnel shall have a near-vision test:', 'Nhân viên VT kiểm thị lực gần:',
  ('annually, reading J-1 letters on a Jaeger chart', 'mỗi năm, đọc chữ J-1 trên bảng Jaeger'), [('every 3 years, reading J-2 letters on a Jaeger chart', 'mỗi 3 năm, đọc chữ J-2'), ('annually, reading 20/40 on a Snellen chart', 'mỗi năm, đọc 20/40 bảng Snellen'), ('only at initial certification', 'chỉ khi chứng nhận lần đầu')], 'T-923.', 'T-923', book='closed')
q('M8.5', 'vt', 'Remote visual examination systems shall have:', 'Hệ thống kiểm tra từ xa phải có:',
  ('resolution and lighting at least equivalent to direct observation', 'độ phân giải và ánh sáng ít nhất bằng nhìn trực tiếp'), [('a magnification of at least 10× in all cases and a recording function', 'độ phóng đại ít nhất 10× mọi trường hợp và chức năng ghi hình'), ('a recording function for every image taken', 'chức năng ghi mọi hình ảnh'), ('approval by the camera manufacturer', 'chấp thuận của hãng camera')], 'T-953.', 'T-953', diff=2)
q('M8.5', 'vt', 'Translucent visual examination is:', 'Kiểm tra xuyên sáng là:',
  ('a supplement to direct VT using artificial directional lighting', 'bổ sung cho VT trực tiếp, dùng ánh sáng nhân tạo có hướng'), [('a substitute for radiography on thick welds in composite or steel piping', 'thay thế RT cho mối hàn dày trong ống composite hoặc thép'), ('visual examination using UV-A light only', 'VT chỉ dùng đèn UV-A'), ('remote examination through a borescope', 'kiểm tra từ xa qua ống soi')], 'T-954.', 'T-954', diff=2)
q('M8.5', 'vt', 'A fine line used to demonstrate a VT procedure is typically:', 'Vạch mảnh dùng trình diễn quy trình VT thường:',
  same('1/32 in. (0.8 mm) or less in width'), [same('1/16 in. (1.5 mm) or less in width'), same('1/8 in. (3 mm) or less in width'), same('0.010 in. (0.25 mm) or less in width')], 'T-921.3.', 'T-921.3', diff=2)
q('M8.5', 'vt', 'Per T-980, the tool used to plan VT and verify that required observations were performed is:', 'Theo T-980, công cụ để lập kế hoạch VT và xác nhận đã quan sát đủ là:',
  ('an examination checklist', 'danh mục kiểm tra (checklist)'), [('a weld map with marker positions', 'sơ đồ mối hàn có vị trí dấu'), ('the WPS for the joint', 'WPS của mối nối'), ('a photograph log of each weld', 'nhật ký ảnh từng mối hàn')], 'T-980(b).', 'T-980', diff=2)
q('M8.5', 'vt', 'Light meters for VT shall be calibrated:', 'Máy đo ánh sáng cho VT hiệu chuẩn:',
  ('at least once a year or whenever repaired', 'ít nhất mỗi năm hoặc khi sửa chữa'), [('every 6 months', 'mỗi 6 tháng'), ('before each shift', 'trước mỗi ca'), ('only when first purchased', 'chỉ khi mới mua')], 'T-955.', 'T-955')
q('M8.5', 'vt', 'Must every viewing and every dimensional check made during VT be documented?', 'Có phải ghi hồ sơ mọi lần nhìn và mọi lần đo khi VT không?',
  ('No; only observations and checks required by the referencing Code', 'Không; chỉ những gì bộ luật viện dẫn yêu cầu'), [('Yes, every viewing and check must be recorded', 'Có, phải ghi mọi lần'), ('Yes, but only dimensional checks over 1 in.', 'Có, nhưng chỉ phép đo trên 1 in.'), ('No; VT never requires any documentation', 'Không, VT không cần hồ sơ')], 'T-991.', 'T-991', diff=2)
R23 = "ASME V-2023"


def q3(lesson, topic, stem, stem_vi, c, d, ex, ref, book='open', diff=1):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R23} {ref}', book=book, diff=diff)


q3('M8.5', 'lt', 'Dial pressure gages for leak testing should preferably have a range of about:', 'Đồng hồ áp dùng thử kín nên có dải khoảng:',
  ('double the intended maximum pressure', 'gấp đôi áp tối đa dự định'), [('equal to the intended maximum pressure', 'bằng áp tối đa dự định'), ('ten times the intended maximum pressure', 'gấp 10 lần áp tối đa dự định'), ('half the intended maximum pressure', 'một nửa áp tối đa dự định')], 'T-1031(a): khoảng gấp đôi áp tối đa dự định.', 'T-1031', book='closed')
q3('M8.5', 'lt', 'The range of a leak-test dial pressure gage shall not be:', 'Dải đồng hồ áp thử kín không được:',
  same('less than 1½ times nor more than 4 times the test pressure'), [same('less than 2 times nor more than 5 times the test pressure'), same('less than 1 time nor more than 3 times the test pressure'), same('less than 1¼ times nor more than 2 times the test pressure')], 'T-1031(a): 1½–4 lần; không áp dụng cho đồng hồ chân không.', 'T-1031')
for p, g in [(150, 300), (100, 450), (80, 100), (200, 600)]:
    k = g / p
    ok = 1.5 <= k <= 4
    q3('M8.5', 'lt', f'Leak test at {p} psi using a gage with a {g} psi range. The gage is:', f'Thử kín ở {p} psi, đồng hồ dải {g} psi. Đồng hồ:',
      (('acceptable', 'đạt') if ok else ('not acceptable', 'không đạt')),
      [(('not acceptable', 'không đạt') if ok else ('acceptable', 'đạt')), ('acceptable only if recalibrated first', 'chỉ đạt nếu hiệu chuẩn lại trước'), ('acceptable only for vacuum box tests', 'chỉ đạt cho thử hộp chân không')],
      f'{g}/{p} = {k:.2f} lần; cho phép 1,5–4 lần.', 'T-1031', diff=2)
q3('M8.5', 'lt', 'Leak-test pressure gages shall be calibrated against a deadweight tester, a calibrated master gage or a mercury column:', 'Đồng hồ thử kín hiệu chuẩn với cân áp chuẩn, đồng hồ mẫu hoặc cột thuỷ ngân:',
  ('at least once a year, unless otherwise specified', 'ít nhất mỗi năm một lần, trừ khi có quy định khác'), [same('every 3 months, whatever the use'), same('before each test'), same('every 5 years')], 'T-1061(a).', 'T-1061')
q3('M8.5', 'lt', 'Unless otherwise specified, a component shall not be leak tested at a pressure exceeding:', 'Trừ khi có quy định khác, không thử kín ở áp vượt quá:',
  same('25 % of the design pressure'), [same('50 % of the design pressure'), same('the design pressure'), same('1.5 times the design pressure')], 'T-1044.', 'T-1044', book='closed', diff=2)
q3('M8.5', 'lt', 'Per T-1052, when a leak test and a hydrostatic test are both required, it is recommended that the leak test be performed:', 'Theo T-1052, khi cần cả thử kín và thử thuỷ lực, nên thử kín:',
  ('before the hydrostatic test', 'trước thử thuỷ lực'), [('after the hydrostatic test only', 'chỉ sau thử thuỷ lực'), ('at the same time as the hydrostatic test', 'cùng lúc với thử thuỷ lực'), ('after any post-weld heat treatment and hydrotest', 'sau nhiệt luyện và thử thuỷ lực')], 'T-1052: khuyến nghị thử kín trước thử thuỷ lực.', 'T-1052', diff=2)
q3('M8.5', 'lt', 'Before a leak test, the surfaces to be examined shall be:', 'Trước thử kín, bề mặt cần kiểm phải:',
  ('clean and dry, free of oil, grease, paint or other contaminants that could mask a leak', 'sạch và khô, không dầu mỡ, sơn hay chất bẩn có thể che vết rò'), [('coated with a primer to prevent corrosion', 'sơn lót chống gỉ'), ('wetted with water to improve bubble formation', 'làm ướt bằng nước để dễ tạo bọt'), ('grit blasted to a near-white finish in all cases', 'phun hạt tới gần trắng trong mọi trường hợp')], 'T-1041.', 'T-1041')
q3('M8.5', 'lt', 'For a direct-pressure bubble test, before examination the test pressure shall be held for a minimum of:', 'Thử bọt áp trực tiếp: trước khi kiểm phải giữ áp tối thiểu:',
  same('15 min'), [same('5 min'), same('30 min'), same('60 min')], 'I-1071.', 'App. I, I-1071', book='closed')
q3('M8.5', 'lt', 'As a standard technique, the surface temperature during a direct-pressure bubble test shall be within:', 'Theo kỹ thuật chuẩn, nhiệt độ bề mặt khi thử bọt áp trực tiếp phải trong khoảng:',
  same('40 °F to 125 °F (5 °C to 50 °C)'), [same('50 °F to 125 °F (10 °C to 50 °C)'), same('40 °F to 200 °F (5 °C to 93 °C)'), same('60 °F to 100 °F (16 °C to 38 °C)')], 'I-1072; ngoài khoảng này phải chứng minh quy trình.', 'App. I, I-1072', diff=2)
q3('M8.5', 'lt', 'In a direct-pressure bubble test, leakage is indicated by:', 'Trong thử bọt áp trực tiếp, rò được nhận biết bởi:',
  ('continuous bubble growth on the surface', 'bọt lớn dần liên tục trên bề mặt'), [('a pressure drop of 10 % on the gage', 'áp trên đồng hồ giảm 10 %'), ('foam that appears once during application of the solution', 'bọt xuất hiện một lần khi phủ dung dịch'), ('discoloration of the bubble solution', 'dung dịch bọt đổi màu')], 'I-1076, I-1081.', 'App. I, I-1076')
q3('M8.5', 'lt', 'Which is NOT acceptable as a bubble-forming solution?', 'Dung dịch nào KHÔNG được dùng để tạo bọt?',
  ('household soap or detergent substituted for the solution', 'xà phòng, nước rửa gia dụng thay dung dịch'), [('a solution producing a film that does not break away', 'dung dịch tạo màng không tự vỡ'), ('a solution compatible with the surface temperature', 'dung dịch phù hợp nhiệt độ bề mặt'), ('a commercial solution meeting the procedure', 'dung dịch thương mại đúng quy trình')], 'I-1032.', 'App. I, I-1032', diff=2)
q3('M8.5', 'lt', 'Which is an ESSENTIAL variable of a direct-pressure bubble test procedure (Table I-1021)?', 'Biến số THIẾT YẾU của quy trình thử bọt áp trực tiếp (Bảng I-1021)?',
  ('the bubble-forming solution brand name or type', 'nhãn hoặc loại dung dịch tạo bọt'), [('the pressurizing gas, air or inert gas', 'khí tạo áp, không khí hay khí trơ'), ('the solution applicator', 'dụng cụ phủ dung dịch'), ('the post-test cleaning technique', 'cách làm sạch sau thử')], 'Bảng I-1021: dung dịch, nhiệt độ bề mặt, chuẩn bị bề mặt, giảm ánh sáng là thiết yếu; khí, dụng cụ phủ, làm sạch sau thử là không thiết yếu.', 'App. I, Table I-1021', diff=3)
q3('M8.5', 'lt', 'When leakage is observed in a bubble test, the correct sequence is:', 'Khi thấy rò trong thử bọt, trình tự đúng:',
  ('mark the leak, depressurize, repair per the referencing Code, then retest', 'đánh dấu, xả áp, sửa theo bộ luật viện dẫn, rồi thử lại'), [('repair under pressure and continue the test', 'sửa khi còn áp rồi thử tiếp'), ('raise the pressure to confirm, then repair', 'tăng áp để xác nhận rồi sửa'), ('record the leak and accept if under 1 bubble per second', 'ghi lại và chấp nhận nếu dưới 1 bọt/giây')], 'I-1082.', 'App. I, I-1082', diff=2)

# ---------- M8.6 SE-797 (ASME V-2023, identical with ASTM E797/E797M-21) ----------
q3('M8.6', 'ut', 'In pulse-echo contact thickness measurement, thickness equals:', 'Trong đo dày xung phản hồi tiếp xúc, chiều dày bằng:',
  ('velocity × round-trip time ÷ 2', 'vận tốc × thời gian đi về ÷ 2'), [('velocity × round-trip time', 'vận tốc × thời gian đi về'), ('velocity ÷ round-trip time', 'vận tốc ÷ thời gian đi về'), ('2 × velocity × round-trip time', '2 × vận tốc × thời gian đi về')], 'SE-797 §4.1: T = Vt/2.', 'Art. 23 SE-797 §4.1', book='closed')
q3('M8.6', 'ut', 'SE-797 applies, as written, to materials at temperatures not exceeding about:', 'SE-797 áp dụng cho vật liệu ở nhiệt độ không quá khoảng:',
  same('93 °C (200 °F)'), [same('52 °C (125 °F)'), same('260 °C (500 °F)'), same('540 °C (1000 °F)')], 'SE-797 §1.1; trên mức này xem §9.5.', 'Art. 23 SE-797 §1', diff=2)
q3('M8.6', 'ut', 'One or more reference blocks used with SE-797 shall have:', 'Khối chuẩn dùng theo SE-797 phải có:',
  ('known velocity, or be of the same material to be examined', 'vận tốc đã biết hoặc cùng vật liệu với vật đo'), [('a polished surface finish of 63 µin.', 'bề mặt bóng 63 µin.'), ('a calibration certificate from the instrument maker issued each year', 'giấy hiệu chuẩn hằng năm của hãng máy'), ('side-drilled holes for DAC', 'lỗ khoan ngang để dựng DAC')], 'SE-797 §4.4.', 'Art. 23 SE-797 §4.4')
q3('M8.6', 'ut', 'SE-797 divides thickness instruments into three groups. Which is NOT one of them?', 'SE-797 chia máy đo dày thành ba nhóm. Nhóm nào KHÔNG thuộc?',
  ('phased-array instruments with sectorial scan', 'máy mảng pha quét quạt'), [('flaw detectors with an A-scan display readout', 'máy dò khuyết tật hiển thị A-scan'), ('flaw detectors with an A-scan display and direct thickness readout', 'máy dò có A-scan và số đọc chiều dày'), ('direct thickness readout instruments', 'máy đọc số chiều dày trực tiếp')], 'SE-797 §7.1.', 'Art. 23 SE-797 §7.1', diff=2)
q3('M8.6', 'ut', 'Which instrument type does NOT allow the operator to see the echo pattern?', 'Loại máy nào KHÔNG cho người đo thấy dạng tín hiệu?',
  same('direct thickness readout meter'), [same('flaw detector with A-scan display'), ('flaw detector with A-scan and readout', 'máy dò khuyết tật có A-scan và số'), ('flaw detector with A-scan used as readout', 'máy dò dùng A-scan làm số đọc')], 'SE-797 §7.1.3, §9.7.1.', 'Art. 23 SE-797 §7.1.3')
q3('M8.6', 'ut', 'For measuring very thin sections (below about 0.6 mm / 0.025 in.), SE-797 notes that generally used are:', 'Đo vật rất mỏng (dưới khoảng 0,6 mm) SE-797 nêu thường dùng:',
  ('high-frequency (10 MHz or higher) delay line search units', 'đầu dò đường trễ tần số cao (10 MHz trở lên)'), [('low-frequency (1 MHz) single-element search units', 'đầu dò đơn biến tử tần số thấp (1 MHz)'), ('angle-beam shear wave search units', 'đầu dò góc sóng ngang'), ('large-diameter immersion search units at 2.25 MHz', 'đầu dò nhúng đường kính lớn 2,25 MHz')], 'SE-797 §7.2.', 'Art. 23 SE-797 §7.2', diff=2)
q3('M8.6', 'ut', 'Dual search units have an inherent nonlinearity error that increases as thickness decreases below about:', 'Đầu dò kép có sai số phi tuyến tăng khi chiều dày giảm dưới khoảng:',
  same('3 mm (0.125 in.)'), [same('10 mm (0.4 in.)'), same('25 mm (1.0 in.)'), same('0.25 mm (0.010 in.)')], 'SE-797 §8.3.1 (Case III).', 'Art. 23 SE-797 §8.3', diff=2)
q3('M8.6', 'ut', 'Which SE-797 case uses a delayed sweep so that only the increment above a multiple of the block thickness is displayed?', 'Trường hợp nào của SE-797 trễ quét để chỉ hiển thị phần tăng thêm?',
  ('Case IV, thick sections', 'Case IV, tiết diện dày'), [('Case I, direct contact single element', 'Case I, tiếp xúc đơn biến tử'), ('Case II, delay line single element', 'Case II, đường trễ đơn biến tử'), ('Case III, dual search units', 'Case III, đầu dò kép')], 'SE-797 §8.4.', 'Art. 23 SE-797 §8.4', diff=2)
for blk, echo, rd in [(10, 5, 4), (10, 5, 7), (25, 2, 6)]:
    tot = blk * echo + rd
    q3('M8.6', 'ut', f'Case IV: the {echo}th back-wall echo of a {blk} mm block is set at the 0 reference and the reading on the part is {rd} mm. Total thickness:', f'Case IV: phản hồi đáy thứ {echo} của khối {blk} mm đặt ở mốc 0, số đọc trên vật {rd} mm. Chiều dày tổng:',
       same(f'{tot} mm'), [same(f'{rd} mm'), same(f'{blk * (echo - 1) + rd} mm'), same(f'{blk * (echo + 1) + rd} mm')], f'{echo} × {blk} + {rd} = {tot} mm (SE-797 §8.4.6).', 'Art. 23 SE-797 §8.4.6', diff=3)
q3('M8.6', 'ut', 'On rough or pitted back surfaces, dual search units are effective because:', 'Trên mặt sau sần hoặc rỗ, đầu dò kép hiệu quả vì:',
  ('only the first returned echo, e.g. from the bottom of a pit, is used', 'chỉ dùng phản hồi về đầu tiên, ví dụ từ đáy vết rỗ'), [('they average all echoes from the back wall', 'lấy trung bình mọi phản hồi mặt sau'), ('they ignore echoes from pits', 'bỏ qua phản hồi từ vết rỗ'), ('they need no standardization', 'không cần chuẩn hoá')], 'SE-797 §9.1; cần quét dò cục bộ tìm chiều dày còn lại nhỏ nhất.', 'Art. 23 SE-797 §9.1', diff=2)
q3('M8.6', 'ut', 'Per SE-797, A-scan displays are recommended where:', 'Theo SE-797, nên dùng hiển thị A-scan khi:',
  ('reflecting surfaces are rough, pitted or corroded', 'mặt phản xạ sần, rỗ hoặc ăn mòn'), [('the part is new plate with parallel surfaces', 'vật là tấm mới, hai mặt song song'), ('measurements are made below 93 °C only', 'chỉ đo dưới 93 °C'), ('the operator is certified Level III', 'người đo có chứng chỉ Level III')], 'SE-797 §9.7.', 'Art. 23 SE-797 §9.7')
q3('M8.6', 'ut', 'The maximum scanning speed for UT thickness measurement should be:', 'Tốc độ quét tối đa khi đo dày UT nên:',
  ('stated in the procedure', 'ghi trong quy trình'), [('6 in. per second in all cases', '6 in./giây mọi trường hợp'), ('chosen freely by the examiner', 'người đo tự chọn'), ('fixed by the instrument maker', 'do hãng máy cố định')], 'SE-797 §9.3.', 'Art. 23 SE-797 §9.3', diff=2)
q3('M8.6', 'ut', 'Apparent thickness readings on hot steel walls are:', 'Số đọc chiều dày trên thành thép nóng:',
  ('high (too thick) by about 1 % per 55 °C (100 °F)', 'cao hơn thật khoảng 1 % mỗi 55 °C (100 °F)'), [('low by about 1 % per 55 °C (100 °F)', 'thấp hơn thật khoảng 1 % mỗi 55 °C'), ('high by about 10 % per 55 °C (100 °F)', 'cao hơn thật khoảng 10 % mỗi 55 °C'), ('unaffected below 540 °C (1000 °F)', 'không ảnh hưởng dưới 540 °C')], 'SE-797 §9.5 (quy tắc kinh nghiệm cho thép).', 'Art. 23 SE-797 §9.5', diff=2)
q3('M8.6', 'ut', 'With specially designed instruments, search units and couplants, thickness may be measured on materials up to about:', 'Với máy, đầu dò và chất tiếp âm chuyên dụng, đo được vật nóng tới khoảng:',
  same('540 °C (1000 °F)'), [same('93 °C (200 °F)'), same('260 °C (500 °F)'), same('815 °C (1500 °F)')], 'SE-797 §9.5.', 'Art. 23 SE-797 §9.5', diff=2)
for rd, tc, tm in [(0.412, 70, 470), (0.500, 70, 370), (0.280, 70, 570)]:
    c = 0.01 * (tm - tc) / 100
    ans = rd * (1 - c)
    q3('M8.6', 'ut', f'Standardized at {tc} °F, a reading of {rd} in. is taken on steel at {tm} °F. Corrected thickness is approximately:', f'Chuẩn hoá ở {tc} °F, đo thép ở {tm} °F được {rd} in. Chiều dày hiệu chỉnh khoảng:',
       same(f'{ans:.3f} in.'), [same(f'{rd * (1 + c):.3f} in.'), same(f'{rd:.3f} in.'), same(f'{rd * (1 - 10 * c):.3f} in.')], f'Cao hơn khoảng {100 * c:.0f} % → {rd} × (1 − {c:.2f}) = {ans:.3f} in.', 'Art. 23 SE-797 §9.5', diff=3)
q3('M8.6', 'ut', 'A direct-thickness readout may read a different half cycle of the back-wall wavetrain when:', 'Máy đọc số trực tiếp có thể đọc lệch nửa chu kỳ của chuỗi sóng đáy khi:',
  ('back-wall amplitude on the part differs from that on the standardization blocks', 'biên độ phản hồi đáy trên vật khác trên khối chuẩn'), [('the couplant is water instead of gel', 'chất tiếp âm là nước thay vì gel'), ('the block and part are both at room temperature', 'khối và vật cùng ở nhiệt độ phòng'), ('the probe cable is longer than 2 m', 'cáp đầu dò dài hơn 2 m')], 'SE-797 §9.6; giảm bằng khối có suy giảm tương đương hoặc máy có AGC.', 'Art. 23 SE-797 §9.6', diff=3)
q3('M8.6', 'ut', 'On nonparallel surfaces, the reading obtained is generally:', 'Trên bề mặt không song song, số đọc thường là:',
  ('that of the thinnest portion of the section in the sound beam', 'chiều dày phần mỏng nhất trong chùm âm'), [('the average thickness under the probe', 'chiều dày trung bình dưới đầu dò'), ('that of the thickest portion in the beam', 'chiều dày phần dày nhất trong chùm âm'), ('always unusable', 'luôn không dùng được')], 'SE-797 §9.4.1.', 'Art. 23 SE-797 §9.4', diff=2)
q3('M8.6', 'ut', 'Under SE-797, personnel qualification to a standard such as SNT-TC-1A or ISO 9712 is required:', 'Theo SE-797, đòi hỏi chứng nhận nhân sự theo SNT-TC-1A, ISO 9712…:',
  ('only if specified in the contractual agreement', 'chỉ khi hợp đồng quy định'), [('always, at Level II minimum', 'luôn luôn, tối thiểu Level II'), ('never; any trained person may measure', 'không bao giờ; ai được huấn luyện cũng đo được'), ('only for temperatures above 93 °C', 'chỉ khi đo trên 93 °C')], 'SE-797 §6.2.1.', 'Art. 23 SE-797 §6.2', diff=2)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
