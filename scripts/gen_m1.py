#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M1 (API 570) -> content/certs/api570/questions/M1.json
Câu hỏi PHATECO tự soạn theo BOK, diễn giải API 570 §1, §3, §4, §5.1–5.3, Annex A. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m1.py
"""
import json, os, random

random.seed(5701)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M1.json')
Q = []
REF = 'API 570 (2024+Add.1)'


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='closed', diff=1, bok='IV'):
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    Q.append({'id': f'M1-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': False})


# ---------- M1.1 Phạm vi ----------
add('M1.1', 'scope', 'API 570 covers inspection, rating, repair and alteration of:',
    'API 570 áp dụng cho kiểm tra, định mức, sửa chữa và cải tạo:',
    ('metallic piping systems and their associated PRDs that have been placed in service', 'đường ống kim loại và PRD đi kèm đã đưa vào vận hành'),
    [('new metallic and nonmetallic piping systems and their associated PRDs during shop fabrication and field erection', 'đường ống kim loại và phi kim mới cùng PRD đi kèm trong quá trình chế tạo tại xưởng và lắp dựng'),
     ('all piping, tubing and exchanger tubes in a refinery, whether or not in service', 'mọi ống, ống nhỏ và ống trao đổi nhiệt trong nhà máy lọc dầu, kể cả chưa vận hành'),
     ('metallic piping only, excluding the pressure-relieving devices installed on it', 'chỉ đường ống kim loại, không gồm thiết bị giảm áp lắp trên ống')],
    'Phạm vi: đường ống <b>kim loại đã đưa vào vận hành</b> và <b>PRD</b> đi kèm. Ống trao đổi nhiệt bị loại trừ; chế tạo mới không thuộc API 570.', f'{REF} §1.1.1')
add('M1.1', 'scope', 'Which of the following is excluded from the scope of API 570?',
    'Thiết bị nào sau đây nằm ngoài phạm vi API 570?',
    ('Exchanger tubes and control valves', 'Ống trao đổi nhiệt và van điều khiển'),
    [('Flare system piping in a refinery process unit', 'Ống hệ thống đuốc trong phân xưởng lọc dầu'),
     ('Catalyst lines between reactor and regenerator', 'Ống xúc tác giữa lò phản ứng và lò tái sinh'),
     ('Sour water piping from the overhead accumulator', 'Ống nước chua từ bình chứa đỉnh tháp')],
    'API 570 không bao gồm thiết bị chuyên dụng: ống đo/ống tín hiệu, ống trao đổi nhiệt, van điều khiển. Flare, xúc tác, nước chua là dịch vụ bắt buộc.', f'{REF} §1.1.1, §1.2.1')
add('M1.1', 'scope', 'Piping that has been mothballed (preserved for potential future use) is:',
    'Đường ống được bảo quản chờ dùng lại (mothballed) thì:',
    ('still covered by API 570', 'vẫn thuộc phạm vi API 570'),
    [('no longer covered by API 570 until it is returned to service', 'không còn thuộc API 570 cho tới khi vận hành lại'),
     ('covered only if it was originally built to ASME B31.3', 'chỉ thuộc API 570 nếu ban đầu chế tạo theo ASME B31.3'),
     ('treated the same as piping that is abandoned in place', 'được xử lý giống đường ống bỏ lại tại chỗ')],
    'Ống tạm ngừng hoặc mothballed vẫn thuộc API 570. Chỉ ống đã ngừng hẳn và bỏ lại tại chỗ (abandoned-in-place) mới ra khỏi phạm vi.', f'{REF} §1.1.1')
add('M1.1', 'scope', 'When the requirements of API 570 are more stringent than the jurisdictional regulatory requirements:',
    'Khi yêu cầu của API 570 khắt khe hơn quy định của cơ quan có thẩm quyền:',
    ('the requirements of API 570 govern', 'theo yêu cầu của API 570'),
    [('the jurisdictional requirements always govern', 'luôn theo quy định của cơ quan có thẩm quyền'),
     ('the owner-operator chooses whichever is more economical', 'owner-operator chọn bên nào kinh tế hơn'),
     ('the original construction code governs', 'theo code chế tạo ban đầu')],
    'API 570 không được dùng trái luật, nhưng nếu API 570 khắt khe hơn thì API 570 chi phối.', f'{REF} §1.1.3')
add('M1.1', 'scope', 'Gaseous nitrogen piping is a mandatory API 570 service when its pressure exceeds:',
    'Ống khí nitơ là dịch vụ bắt buộc theo API 570 khi áp suất vượt quá:',
    ('150 psig', '150 psig'),
    [('15 psig', '15 psig'), ('50 psig', '50 psig'), ('300 psig', '300 psig')],
    'Khí He, H₂, O₂, N₂ ở áp suất <b>trên 150 psig</b> thuộc nhóm bắt buộc.', f'{REF} §1.2.1(f)')
add('M1.1', 'scope', 'Which service is OPTIONAL when applying API 570?',
    'Dịch vụ nào là TUỲ CHỌN khi áp dụng API 570?',
    ('Steam and boiler feed water', 'Hơi nước và nước cấp lò hơi'),
    [('Hydrogen piping in a hydrotreater', 'Ống hydro trong phân xưởng xử lý bằng hydro'),
     ('Liquid oxygen (cryogenic) piping', 'Ống oxy lỏng (cryo)'),
     ('Hazardous waste stream piping', 'Ống dòng chất thải nguy hại')],
    'Nước (kể cả chữa cháy), hơi, nước ngưng, nước cấp lò hơi, Category D là tuỳ chọn. Hydro, cryo, chất thải nguy hại là bắt buộc.', f'{REF} §1.2.2')
add('M1.1', 'scope', 'Category D fluid services as defined in ASME B31.3 are, with respect to API 570:',
    'Lưu chất Category D theo ASME B31.3, đối với API 570, là:',
    ('optional', 'tuỳ chọn'),
    [('mandatory, as Class 3 piping', 'bắt buộc, xếp Class 3'),
     ('mandatory only if above 150 psig', 'bắt buộc nếu trên 150 psig'),
     ('prohibited from using API 570', 'không được phép áp dụng API 570')],
    'Category D nằm trong danh sách tuỳ chọn §1.2.2(b).', f'{REF} §1.2.2(b)')
add('M1.1', 'scope', 'Source inspection of newly fabricated piping at a supplier\'s shop is addressed by:',
    'Việc kiểm tra tại xưởng nhà cung cấp đối với ống mới chế tạo được hướng dẫn trong:',
    ('API 588', 'API 588'),
    [('API 570', 'API 570'), ('API 574', 'API 574'), ('API 580', 'API 580')],
    'API 570 không bao gồm source inspection; xem API 588.', f'{REF} §1.1.2')
add('M1.1', 'scope', 'Fitness-For-Service assessment procedures referenced by API 570 are given in:',
    'Quy trình đánh giá Fitness-For-Service mà API 570 viện dẫn nằm trong:',
    ('API 579-1/ASME FFS-1', 'API 579-1/ASME FFS-1'),
    [('API 580', 'API 580'), ('API 581', 'API 581'), ('ASME PCC-2', 'ASME PCC-2')],
    'FFS: API 579-1/ASME FFS-1. RBI: API 580 (yếu tố tối thiểu) và API 581 (phương pháp).', f'{REF} §1.3')

# ---------- M1.2 Thuật ngữ ----------
add('M1.2', 'definitions', 'A physical change in a component that has design implications affecting the pressure-containing capability of a piping system beyond the scope of existing data reports is a(n):',
    'Thay đổi vật lý có ảnh hưởng thiết kế tới khả năng chịu áp, vượt phạm vi hồ sơ hiện có, gọi là:',
    ('alteration', 'cải tạo (alteration)'),
    [('repair', 'sửa chữa (repair)'), ('rerating', 'định mức lại (rerating)'), ('renewal', 'thay mới (renewal)')],
    'Đây là định nghĩa alteration. Rerating là đổi nhiệt độ/áp suất thiết kế hoặc MAWP.', f'{REF} §3.1.3')
add('M1.2', 'definitions', 'Which of the following is NOT considered an alteration?',
    'Việc nào sau đây KHÔNG được coi là cải tạo?',
    ('An in-kind replacement of a section of pipe', 'Thay một đoạn ống cùng loại'),
    [('Adding a new NPS 8 branch that requires reinforcement', 'Thêm nhánh NPS 8 mới cần gia cường'),
     ('Changing a line\'s routing so that design loads on it change', 'Đổi hướng tuyến ống làm thay đổi tải thiết kế'),
     ('A major repair that raises the MAWP of the circuit', 'Sửa chữa lớn làm tăng MAWP của mạch')],
    'Thay thế tương đương, thay cùng loại và thêm nhánh nhỏ không cần gia cường đều không phải alteration.', f'{REF} §3.1.3, §3.1.58')
add('M1.2', 'definitions', 'A major repair that results in a change to the MAWP shall be:',
    'Sửa chữa lớn làm thay đổi MAWP thì phải:',
    ('considered an alteration, with rerating requirements satisfied', 'coi là cải tạo và đáp ứng yêu cầu định mức lại'),
    [('documented as a temporary repair until the next inspection', 'ghi là sửa chữa tạm tới kỳ kiểm tra sau'),
     ('approved by the examiner who performed the NDE on the repaired area before return to service', 'được examiner đã làm NDE vùng sửa chữa phê duyệt trước khi vận hành lại'),
     ('treated as routine maintenance not requiring the inspector', 'coi như bảo trì thường xuyên, không cần inspector')],
    'Nếu sửa chữa đổi nhiệt độ thiết kế, MAT hoặc MAWP thì thành alteration và phải làm rerating.', f'{REF} §3.1.58')
add('M1.2', 'definitions', 'A change in the design temperature, design pressure, or MAWP of a piping system is called:',
    'Thay đổi nhiệt độ thiết kế, áp suất thiết kế hoặc MAWP của hệ thống ống gọi là:',
    ('rerating', 'định mức lại (rerating)'),
    [('alteration', 'cải tạo (alteration)'), ('renewal', 'thay mới (renewal)'), ('repair', 'sửa chữa (repair)')],
    'Rerating có thể tăng, giảm hoặc kết hợp. Hạ định mức là cách tạo thêm dư ăn mòn.', f'{REF} §3.1.94')
add('M1.2', 'definitions', 'A discontinuity that by nature or accumulated effect renders a part unable to meet minimum acceptance standards is a(n):',
    'Bất liên tục mà bản chất hoặc tác động cộng dồn làm chi tiết không đạt tiêu chí chấp nhận gọi là:',
    ('defect', 'khiếm khuyết bị loại (defect)'),
    [('indication', 'chỉ thị (indication)'), ('imperfection', 'bất liên tục (imperfection)'), ('flaw', 'khuyết tật (flaw)')],
    'Defect mang nghĩa <b>bị loại</b>. Indication, flaw, imperfection chưa chắc vượt tiêu chí.', f'{REF} §3.1.23')
add('M1.2', 'definitions', 'A response from the application of NDE that may be nonrelevant, a flaw or a defect upon further analysis is a(n):',
    'Phản hồi từ NDE mà sau phân tích có thể là không liên quan, là flaw hoặc defect gọi là:',
    ('indication', 'chỉ thị (indication)'),
    [('defect', 'defect'), ('non-conformance', 'điểm không phù hợp (non-conformance)'), ('hold point', 'điểm dừng (hold point)')],
    'Indication là tín hiệu ban đầu, chưa kết luận.', f'{REF} §3.1.41')
add('M1.2', 'definitions', 'Locations where water, steam, chemicals or process additives are introduced into a process stream at relatively low rates compared with the parent stream are:',
    'Vị trí đưa nước, hơi, hoá chất, phụ gia vào dòng công nghệ với lưu lượng tương đối nhỏ so với dòng chính là:',
    ('injection points', 'điểm phun (injection point)'),
    [('mixing points', 'điểm trộn (mixing point)'), ('deadlegs', 'nhánh cụt (deadleg)'), ('contact points', 'điểm tiếp xúc (contact point)')],
    'Định nghĩa injection point. Chỗ hai dòng công nghệ gặp nhau là mixing point.', f'{REF} §3.1.43')
add('M1.2', 'definitions', 'A location where two process streams join is defined in API 570 as a(n):',
    'Vị trí hai dòng công nghệ nhập nhau được API 570 định nghĩa là:',
    ('mixing point', 'điểm trộn'),
    [('injection point', 'điểm phun'), ('deadleg', 'nhánh cụt'), ('examination point', 'điểm đo')],
    'Injection point không gồm chỗ hai dòng công nghệ nhập nhau (xem ghi chú 3.1.43); đó là mixing point (3.1.65).', f'{REF} §3.1.43, §3.1.65')
add('M1.2', 'definitions', 'Components of a piping system that normally have little or no significant flow are:',
    'Bộ phận của hệ thống ống bình thường có ít hoặc không có dòng chảy đáng kể là:',
    ('deadlegs', 'nhánh cụt (deadleg)'),
    [('auxiliary piping', 'ống phụ trợ máy'), ('secondary process piping', 'ống công nghệ phụ'), ('idle piping', 'ống tạm ngừng')],
    'Đây là định nghĩa deadleg.', f'{REF} §3.1.21')
add('M1.2', 'definitions', 'Per API 570, the soil-to-air interface zone generally extends from:',
    'Theo API 570, vùng tiếp giáp đất–không khí (SAI) thường kéo dài từ:',
    ('at least 12 in. (305 mm) below to 6 in. (150 mm) above the soil surface', 'ít nhất 12 in (305 mm) dưới tới 6 in (150 mm) trên mặt đất'),
    [('6 in. (150 mm) below to 12 in. (305 mm) above the soil surface', '6 in (150 mm) dưới tới 12 in (305 mm) trên mặt đất'),
     ('at least 24 in. (610 mm) below to 12 in. (305 mm) above the soil surface', 'ít nhất 24 in (610 mm) dưới tới 12 in (305 mm) trên mặt đất'),
     ('the soil surface to 6 in. (150 mm) above it only', 'chỉ từ mặt đất lên 6 in (150 mm)')],
    '12 in dưới, 6 in trên. Ống chạy song song và tiếp xúc mặt đất cũng tính.', f'{REF} §3.1.99', diff=2)
add('M1.2', 'definitions', 'Small-bore piping (SBP) is defined as pipe or pipe components:',
    'Ống nhỏ (SBP) được định nghĩa là ống hoặc bộ phận ống:',
    ('less than or equal to NPS 2', 'nhỏ hơn hoặc bằng NPS 2'),
    [('less than NPS 2', 'nhỏ hơn NPS 2'), ('less than or equal to NPS 1½', 'nhỏ hơn hoặc bằng NPS 1½'), ('less than or equal to NPS 3', 'nhỏ hơn hoặc bằng NPS 3')],
    'SBP ≤ NPS 2 (bao gồm cả NPS 2).', f'{REF} §3.1.98')
add('M1.2', 'definitions', 'Process piping downstream of a block valve that can be valved off without significantly affecting process unit operability is:',
    'Ống công nghệ sau van chặn, khoá được mà không ảnh hưởng đáng kể tới vận hành phân xưởng là:',
    ('secondary process piping', 'ống công nghệ phụ (secondary)'),
    [('primary process piping', 'ống công nghệ chính (primary)'), ('utility piping', 'ống phụ trợ tiện ích (utility)'), ('off-site piping', 'ống ngoài phân xưởng (off-site)')],
    'Secondary process piping, thường là SBP. Primary là loại không khoá được hoặc khoá lại ảnh hưởng đáng kể.', f'{REF} §3.1.97')
add('M1.2', 'definitions', 'The term "test point" is no longer used in API 570 for locations within a CML because:',
    'API 570 không còn dùng thuật ngữ "test point" cho vị trí trong CML vì:',
    ('"test" in the code refers to mechanical or physical tests such as pressure tests', '"test" trong code chỉ thử cơ học hoặc vật lý như thử áp'),
    [('CMLs now contain only one examination point, so a separate name for points inside a CML is no longer needed', 'CML giờ chỉ có một điểm đo nên không cần tên riêng cho điểm bên trong CML'),
     ('the term was replaced by "thickness monitoring location"', 'thuật ngữ đã được thay bằng "thickness monitoring location"'),
     ('test points apply only to buried piping', 'test point chỉ áp dụng cho ống chôn ngầm')],
    'Dùng examination/recording/measurement point. "Test" trong API 570 là thử áp hoặc thử cơ tính.', f'{REF} §3.1.28, §3.1.103', diff=2)
add('M1.2', 'definitions', 'A thickness greater than the required thickness that provides early warning for managing future service life is the:',
    'Chiều dày lớn hơn chiều dày yêu cầu, dùng để cảnh báo sớm và quản lý tuổi thọ là:',
    ('minimum alert thickness', 'chiều dày cảnh báo tối thiểu'),
    [('structural minimum thickness', 'chiều dày kết cấu tối thiểu'),
     ('pressure design thickness', 'chiều dày thiết kế chịu áp'),
     ('corrosion allowance', 'dư ăn mòn')],
    'Minimum alert thickness (flag thickness) &gt; t<sub>required</sub>, là mốc cảnh báo.', f'{REF} §3.1.62')
add('M1.2', 'definitions', 'A point in the repair or alteration process beyond which work may not proceed until the required inspection or NDE has been performed is a:',
    'Điểm trong quá trình sửa chữa/cải tạo mà công việc không được tiếp tục tới khi đã kiểm tra hoặc NDE là:',
    ('hold point', 'điểm dừng (hold point)'),
    [('due date', 'ngày đến hạn'), ('deferral', 'hoãn (deferral)'), ('authorization', 'sự cho phép (authorization)')],
    'Định nghĩa hold point.', f'{REF} §3.1.38')

# ---------- M1.3 Tổ chức ----------
add('M1.3', 'organization', 'Who is responsible for the activities relating to the rating, repair and alteration of piping systems?',
    'Ai chịu trách nhiệm về định mức, sửa chữa và cải tạo hệ thống ống?',
    ('The owner-operator', 'Owner-operator'),
    [('The authorized piping inspector', 'Inspector được ủy quyền'),
     ('The repair organization', 'Tổ chức sửa chữa'),
     ('The jurisdiction', 'Cơ quan có thẩm quyền')],
    'Owner-operator chịu trách nhiệm chung về chương trình và về rating, repair, alteration.', f'{REF} §4.1')
add('M1.3', 'organization', 'Which of the following is NOT one of the authorized inspection agencies defined in API 570?',
    'Đơn vị nào sau đây KHÔNG thuộc các cơ quan kiểm tra được ủy quyền theo API 570?',
    ('The inspection department of a piping manufacturer for piping intended for sale', 'Bộ phận kiểm tra của nhà sản xuất ống đối với ống để bán'),
    [('The inspection organization of the jurisdiction where the piping is used', 'Tổ chức kiểm tra của cơ quan có thẩm quyền nơi đặt ống'),
     ('The inspection organization of an insurance company licensed to insure piping', 'Tổ chức kiểm tra của công ty bảo hiểm được phép bảo hiểm đường ống'),
     ('An owner-operator\'s inspection organization for its own equipment', 'Tổ chức kiểm tra của owner-operator cho thiết bị của mình')],
    'Tổ chức của owner-operator chỉ được kiểm tra thiết bị của mình, không phải ống để bán hoặc bán lại.', f'{REF} §3.1.6', diff=2)
add('M1.3', 'organization', 'All examination results performed by NDE personnel shall be evaluated and accepted by the:',
    'Mọi kết quả kiểm tra do nhân sự NDE thực hiện phải được đánh giá và chấp nhận bởi:',
    ('authorized piping inspector', 'inspector đường ống được ủy quyền'),
    [('examiner\'s Level III', 'Level III của examiner'),
     ('piping engineer', 'kỹ sư đường ống'),
     ('operations supervisor', 'trưởng ca vận hành')],
    'Nhân sự NDE không cần là inspector, nhưng mọi kết quả phải được inspector đánh giá và chấp nhận.', f'{REF} §4.3.3.2')
add('M1.3', 'organization', 'An examiner performing NDE under API 570:',
    'Examiner thực hiện NDE theo API 570:',
    ('need not be certified per Annex A or be an employee of the owner-operator', 'không cần chứng nhận theo Annex A và không cần là nhân viên owner-operator'),
    [('shall be an API 570 certified inspector', 'phải là inspector có chứng chỉ API 570'),
     ('shall be an employee of the owner-operator and hold an API 570 certificate issued under Annex A', 'phải là nhân viên owner-operator và có chứng chỉ API 570 theo Annex A'),
     ('shall evaluate results per API 570 without further review', 'tự đánh giá kết quả theo API 570 không cần xem xét thêm')],
    'Examiner cần chứng chỉ NDE phù hợp (SNT-TC-1A, CP-189, CWI, QUTE…) nhưng không cần chứng chỉ API 570.', f'{REF} §4.3.3.3')
add('M1.3', 'organization', 'Who maintains certification records of the examiners?',
    'Ai lưu giữ hồ sơ chứng chỉ của examiner?',
    ('The examiner\'s employer, with the records available to the inspector', 'Đơn vị sử dụng examiner, sẵn sàng cho inspector xem'),
    [('The authorized piping inspector, who files them with each inspection report', 'Inspector, lưu kèm mỗi báo cáo kiểm tra'),
     ('API, as part of the individual certification program database', 'API, trong cơ sở dữ liệu chứng chỉ cá nhân'),
     ('The jurisdiction', 'Cơ quan có thẩm quyền')],
    'Chủ sử dụng examiner giữ hồ sơ, gồm ngày và kết quả đánh giá năng lực.', f'{REF} §4.3.3.3')
add('M1.3', 'organization', 'The owner-operator\'s QA system shall include a process to increase confidence that inspectors:',
    'Hệ thống QA của owner-operator phải có quy trình bảo đảm inspector:',
    ('have an annual vision test and can read J-1 letters on a Jaeger near-vision chart', 'được kiểm tra thị lực hằng năm và đọc được chữ J-1 trên bảng Jaeger'),
    [('have a vision test every 3 years at recertification', 'kiểm tra thị lực mỗi 3 năm khi tái chứng nhận'),
     ('have a vision test every 3 years and can read J-2 letters on a Jaeger chart at a distance of 12 in.', 'kiểm tra thị lực mỗi 3 năm và đọc được chữ J-2 trên bảng Jaeger ở 12 in'),
     ('pass a color-contrast test before each RT interpretation', 'đạt bài thử phân biệt màu trước mỗi lần đọc phim')],
    'Yêu cầu §4.3.1.1(s): thị lực hằng năm, J-1 Jaeger.', f'{REF} §4.3.1.1(s)', diff=2)
add('M1.3', 'organization', 'Who shall be involved in the approval process for changes that may affect piping integrity under the MOC process?',
    'Trong quy trình MOC, ai phải tham gia phê duyệt các thay đổi có thể ảnh hưởng toàn vẹn ống?',
    ('The inspection group', 'Nhóm kiểm tra'),
    [('Only the operations manager', 'Chỉ trưởng phòng vận hành'),
     ('The jurisdiction', 'Cơ quan có thẩm quyền'),
     ('The repair organization', 'Tổ chức sửa chữa')],
    'MOC phải có chuyên môn vật liệu/ăn mòn và nhóm kiểm tra phải tham gia phê duyệt.', f'{REF} §4.3.1.3')
add('M1.3', 'organization', 'A National Board VR-stamp holder is qualified as a repair organization for:',
    'Đơn vị có dấu VR của National Board là tổ chức sửa chữa cho:',
    ('repair and servicing of relief valves', 'sửa chữa và bảo dưỡng van an toàn'),
    [('repair and alteration of pressure vessels', 'sửa chữa và cải tạo bình áp lực'),
     ('repair of buried piping', 'sửa chữa ống chôn ngầm'),
     ('visual and NDE inspection of in-service piping', 'kiểm tra trực quan và NDE đường ống đang vận hành')],
    'R-stamp: sửa bình áp lực. VR-stamp: sửa chữa và bảo dưỡng van an toàn.', f'{REF} §4.3.2(d)')
add('M1.3', 'organization', 'Who is responsible to the owner-operator for design, engineering review, rating, analysis or evaluation of piping systems and PRDs?',
    'Ai chịu trách nhiệm trước owner-operator về thiết kế, xem xét kỹ thuật, định mức, phân tích, đánh giá đường ống và PRD?',
    ('The piping engineer', 'Kỹ sư đường ống'),
    [('The examiner', 'Examiner'), ('The inspection supervisor', 'Trưởng kiểm tra'), ('The corrosion specialist', 'Chuyên gia ăn mòn')],
    'Đó là vai trò của piping engineer.', f'{REF} §4.3.3.1')
add('M1.3', 'organization', 'The authorized piping inspector is responsible for all of the following EXCEPT:',
    'Inspector chịu trách nhiệm cho tất cả các việc sau, TRỪ:',
    ('approving the design calculations for a rerating on behalf of the piping engineer', 'thay kỹ sư đường ống phê duyệt tính toán thiết kế cho việc định mức lại'),
    [('being directly involved in inspection activities, usually in the field', 'trực tiếp tham gia kiểm tra, thường tại hiện trường'),
     ('extending the inspection scope where justified by findings', 'mở rộng phạm vi kiểm tra khi kết quả cho thấy cần'),
     ('notifying the owner-operator in a timely manner of non-conformances', 'báo kịp thời cho owner-operator khi có điểm không phù hợp')],
    'Bốn trách nhiệm của inspector ở §4.3.3.2 (a)–(d). Tính toán thiết kế là việc của kỹ sư.', f'{REF} §4.3.3.2', diff=2)
add('M1.3', 'certification', 'API 570 inspector certification shall be renewed (recertified) every:',
    'Chứng chỉ inspector API 570 phải tái chứng nhận sau mỗi:',
    ('3 years', '3 năm'),
    [('1 year', '1 năm'), ('5 years', '5 năm'), ('6 years', '6 năm')],
    'Tái chứng nhận mỗi 3 năm. Mỗi 6 năm có thêm yêu cầu chứng minh hiểu biết về thay đổi tài liệu.', f'{REF} Annex A.3.1')
add('M1.3', 'certification', '"Actively engaged as an authorized piping inspector" requires, over the most recent 3-year period, a minimum of:',
    '"Đang hành nghề inspector" yêu cầu, trong 3 năm gần nhất, tối thiểu:',
    ('20 % of time spent in inspection, supervision or engineering support of inspection', '20 % thời gian làm, giám sát hoặc hỗ trợ kỹ thuật cho kiểm tra'),
    [('50 % of time spent personally performing field inspections of API 570 piping systems', '50 % thời gian tự mình kiểm tra hiện trường đường ống API 570'),
     ('10 % of time spent performing, supervising or providing engineering support to inspection activities', '10 % thời gian làm, giám sát hoặc hỗ trợ kỹ thuật cho kiểm tra'),
     ('1,000 hours of field inspection', '1.000 giờ kiểm tra hiện trường')],
    'Tối thiểu 20 %. Không đạt thì phải thi lại.', f'{REF} Annex A.3.2')
add('M1.3', 'certification', 'A candidate with only a high school diploma needs how many years of piping experience (1 year of it in inspection) to sit the API 570 exam?',
    'Ứng viên chỉ tốt nghiệp phổ thông cần bao nhiêu năm kinh nghiệm đường ống (trong đó 1 năm kiểm tra) để dự thi API 570?',
    ('3 years', '3 năm'),
    [('1 year', '1 năm'), ('2 years', '2 năm'), ('5 years', '5 năm')],
    'Cử nhân: 1 năm; cao đẳng 2 năm: 2 năm; phổ thông: 3 năm; không bằng cấp: 5 năm.', f'{REF} Annex A.2(c)', diff=2)
add('M1.3', 'certification', 'The CPD requirement for API 570 recertification (for certificates expiring on or after 1 January 2025) is:',
    'Yêu cầu CPD khi tái chứng nhận API 570 (chứng chỉ hết hạn từ 01/01/2025) là:',
    ('24 CPD hours per 3-year period', '24 giờ CPD cho mỗi chu kỳ 3 năm'),
    [('12 CPD hours per year', '12 giờ CPD mỗi năm'),
     ('40 CPD hours per 3-year period', '40 giờ CPD cho mỗi chu kỳ 3 năm'),
     ('No CPD hours are required', 'Không yêu cầu giờ CPD')],
    'Annex A.3.3: đủ 24 CPD.', f'{REF} Annex A.3.3', diff=2)

# ---------- M1.4 Kế hoạch & RBI ----------
add('M1.4', 'plans', 'Piping circuits are often defined at which drawing level?',
    'Mạch ống thường được xác định ở mức bản vẽ nào?',
    ('Process and instrumentation diagram (P&ID)', 'Sơ đồ P&ID'),
    [('Process flow diagram (PFD) of the whole unit', 'Sơ đồ công nghệ (PFD) của cả phân xưởng'),
     ('Plot plan', 'Mặt bằng tổng thể'),
     ('Isometric drawing only', 'Chỉ bản vẽ isometric')],
    'Hệ thống thường ở mức PFD; mạch ở mức P&ID.', f'{REF} §5.1.1')
add('M1.4', 'plans', 'The inspection plan shall be developed by:',
    'Kế hoạch kiểm tra phải do ai lập?',
    ('the inspector and/or engineer', 'inspector và/hoặc kỹ sư'),
    [('the operations superintendent', 'trưởng vận hành'),
     ('the NDE examiner', 'examiner NDE'),
     ('the jurisdiction', 'cơ quan có thẩm quyền')],
    'Kế hoạch do inspector và/hoặc kỹ sư lập, phải tham vấn chuyên gia ăn mòn.', f'{REF} §5.1.2')
add('M1.4', 'plans', 'When developing the inspection plan, a corrosion specialist shall be consulted to:',
    'Khi lập kế hoạch kiểm tra, phải tham vấn chuyên gia ăn mòn để:',
    ('identify susceptibilities to credible damage mechanisms and potential locations', 'xác định mức nhạy cảm với cơ chế hư hỏng khả dĩ và vị trí có thể xảy ra'),
    [('approve the final inspection intervals and sign off the plan on behalf of the inspector', 'phê duyệt chu kỳ kiểm tra cuối cùng và ký kế hoạch thay inspector'),
     ('perform the thickness measurements and evaluate the results against the required thickness', 'đo chiều dày và đánh giá kết quả so với chiều dày yêu cầu'),
     ('certify the NDE examiners', 'cấp chứng chỉ cho examiner NDE')],
    'Chuyên gia ăn mòn giúp nhận diện cơ chế hư hỏng và vị trí (ăn mòn cục bộ, nứt, CUF, luyện kim, trên 750 °F, dưới nhiệt độ chuyển dẻo–giòn).', f'{REF} §5.1.2')
add('M1.4', 'plans', 'Per API 570, piping systems operating above which temperature are an example requiring corrosion specialist input to the inspection plan?',
    'Theo API 570, ống vận hành trên nhiệt độ nào là ví dụ cần chuyên gia ăn mòn góp ý cho kế hoạch kiểm tra?',
    ('750 °F (400 °C)', '750 °F (400 °C)'),
    [('400 °F (205 °C)', '400 °F (205 °C)'), ('550 °F (290 °C)', '550 °F (290 °C)'), ('1000 °F (540 °C)', '1000 °F (540 °C)')],
    'Ví dụ (e) trong §5.1.2: nhiệt độ cao trên 750 °F (400 °C).', f'{REF} §5.1.2(e)', diff=2)
add('M1.4', 'plans', 'Which of the following is NOT listed by API 570 as a factor to consider when scheduling examinations in the inspection plan?',
    'Yếu tố nào sau đây KHÔNG có trong danh sách API 570 cần xét khi lên lịch kiểm tra?',
    ('The remaining budget for the year', 'Ngân sách còn lại của năm'),
    [('Capability of the NDE method to identify the damage', 'Khả năng của phương pháp NDE phát hiện hư hỏng'),
     ('Recent operating history, including IOW exceedances', 'Lịch sử vận hành gần đây, kể cả vượt IOW'),
     ('MOC records that may impact inspection plans', 'Hồ sơ MOC có thể ảnh hưởng kế hoạch')],
    'Chín yếu tố §5.1.2 (a)–(i) đều là kỹ thuật; ngân sách không có trong danh sách.', f'{REF} §5.1.2')
add('M1.4', 'plans', 'The inspection plan:',
    'Kế hoạch kiểm tra:',
    ('may or may not exist in a single document, but its contents should be readily accessible', 'có thể không nằm trong một tài liệu, nhưng nội dung phải tra cứu dễ dàng'),
    [('shall always be a single controlled document approved by the jurisdiction before the next inspection', 'luôn phải là một tài liệu kiểm soát duy nhất, được cơ quan có thẩm quyền duyệt trước kỳ kiểm tra'),
     ('is required only for Class 1 and Class 2 piping', 'chỉ bắt buộc cho Class 1 và Class 2'),
     ('is not required for PRDs', 'không bắt buộc cho PRD')],
    'Kế hoạch bắt buộc cho mọi mạch và PRD; có thể nằm rải rác nhưng phải dễ truy cập trong hệ thống dữ liệu.', f'{REF} §5.1.2, §5.1.3')
add('M1.4', 'rbi', 'When an owner-operator chooses to conduct an RBI assessment, it shall include the minimum program requirements established by:',
    'Khi owner-operator chọn đánh giá RBI, đánh giá phải bao gồm các yêu cầu tối thiểu theo:',
    ('API 580', 'API 580'),
    [('API 581', 'API 581'), ('API 579-1/ASME FFS-1', 'API 579-1/ASME FFS-1'), ('API 574', 'API 574')],
    'API 580: yêu cầu tối thiểu. API 581: phương pháp bán định lượng.', f'{REF} §5.2.1')
add('M1.4', 'rbi', 'An RBI assessment determines risk by combining:',
    'Đánh giá RBI xác định rủi ro bằng cách kết hợp:',
    ('the probability and the consequence of failure', 'xác suất và hậu quả hư hỏng'),
    [('the corrosion rate and the remaining life of each CML in the circuit', 'tốc độ ăn mòn và tuổi thọ còn lại của từng CML trong mạch'),
     ('the piping class and the Table 1 interval', 'cấp đường ống và chu kỳ Table 1'),
     ('the design pressure and the MAWP', 'áp suất thiết kế và MAWP')],
    'Rủi ro = xác suất × hậu quả.', f'{REF} §5.2.1')
add('M1.4', 'rbi', 'The effectiveness of past inspections is an important input to assessing the:',
    'Hiệu quả của các lần kiểm tra trước là đầu vào quan trọng để đánh giá:',
    ('probability of failure', 'xác suất hư hỏng'),
    [('consequence of failure', 'hậu quả hư hỏng'),
     ('piping service class', 'cấp dịch vụ đường ống'),
     ('MAWP', 'MAWP')],
    'Xác suất: cơ chế hư hỏng, tình trạng hiện tại, hiệu quả kiểm tra trước. Hậu quả: môi chất, thương tích, môi trường, thời gian dừng.', f'{REF} §5.2.1', diff=2)
add('M1.4', 'rbi', 'An RBI assessment used to set inspection intervals shall be reviewed, updated as necessary and approved by the engineer and inspector at intervals not to exceed:',
    'Đánh giá RBI dùng để đặt chu kỳ phải được kỹ sư và inspector rà soát, cập nhật và phê duyệt với chu kỳ không quá:',
    ('10 years', '10 năm'),
    [('5 years', '5 năm'), ('3 years', '3 năm'), ('15 years', '15 năm')],
    'Tối đa 10 năm, ngoài ra cập nhật sau mỗi lần kiểm tra và khi có thay đổi/phát hiện bất ngờ.', f'{REF} §5.2.3')
add('M1.4', 'rbi', 'When RBI is used to set inspection intervals, the RBI assessment shall be updated:',
    'Khi RBI dùng để đặt chu kỳ, đánh giá RBI phải được cập nhật:',
    ('after each equipment inspection', 'sau mỗi lần kiểm tra thiết bị'),
    [('only at the 10-year review', 'chỉ ở lần rà soát 10 năm'),
     ('only when a leak occurs', 'chỉ khi có rò rỉ'),
     ('every 3 years with the inspector\'s recertification', 'mỗi 3 năm cùng lúc tái chứng nhận inspector')],
    'Cập nhật sau mỗi lần kiểm tra, khi thay đổi đáng kể, khi có hỏng/phát hiện bất ngờ; và duyệt lại ≤ 10 năm.', f'{REF} §5.2.3')
add('M1.4', 'plans', 'Before performing any required inspection, inspectors shall:',
    'Trước khi thực hiện kiểm tra, inspector phải:',
    ('familiarize themselves with the prior history of the piping system', 'nắm lịch sử trước đây của hệ thống ống'),
    [('perform a hydrostatic test of the circuit to confirm it is safe to approach', 'thử thuỷ lực mạch ống để xác nhận an toàn khi tiếp cận'),
     ('obtain approval from the jurisdiction', 'xin phép cơ quan có thẩm quyền'),
     ('re-establish all CMLs from the original construction isometrics', 'thiết lập lại toàn bộ CML theo bản vẽ isometric chế tạo ban đầu')],
    'Records review: kết quả cũ, sửa chữa cũ, kế hoạch hiện tại, kinh nghiệm dịch vụ tương tự, lịch sử vận hành gần đây.', f'{REF} §5.3.2')

# ---------- M1.5 (Bổ sung 10/12/2026) Ma trận trách nhiệm ----------
def r(stem, stem_vi, c, ds, ex, ref, diff=1):
    add('M1.5', 'roles', stem, stem_vi, c, ds, '<b>[Bổ sung]</b> ' + ex, f'{REF} {ref}', diff=diff)
INS=('the authorized piping inspector','inspector đường ống được ủy quyền')
ENG=('the piping engineer','piping engineer')
OWN=('the owner-operator','owner-operator')
EXA=('the examiner','examiner (người làm NDE)')
REP=('the repair organization','tổ chức sửa chữa')
JUR=('the jurisdiction','cơ quan có thẩm quyền')
r('Before any repair work on a piping system may begin, it shall be authorized by:',
  'Trước khi bắt đầu bất kỳ việc sửa chữa nào trên đường ống, việc đó phải được ai cho phép?',
  INS,[ENG,OWN,JUR],'Mọi việc sửa chữa và cải tạo phải được <b>inspector</b> cho phép trước khi bắt đầu.','§8.1.2')
r('Authorization for alteration work may NOT be given by the inspector without prior consultation with, and approval by:',
  'Inspector KHÔNG được cho phép cải tạo nếu chưa tham vấn và được phê duyệt bởi:',
  ENG,[OWN,REP,('the inspection supervisor','trưởng bộ phận kiểm tra')],'Cải tạo (alteration) cần <b>piping engineer</b> phê duyệt trước, rồi inspector mới cho phép.','§8.1.2')
r('Who may give prior general authorization for limited or routine repairs?',
  'Ai được cho phép chung trước cho các sửa chữa hạn chế, thường lệ?',
  ('The inspector, if satisfied with the competency of the repair organization','Inspector, nếu tin năng lực của tổ chức sửa chữa'),
  [('The piping engineer, for any repair that does not involve welding','Piping engineer, cho mọi sửa chữa không có hàn'),
   ('The repair organization, under its own quality system','Tổ chức sửa chữa, theo hệ thống chất lượng của chính họ'),
   ('Nobody; every repair needs a separate authorization','Không ai; mỗi sửa chữa đều cần cho phép riêng')],
  'Inspector có thể cho phép chung trước cho sửa chữa hạn chế/thường lệ khi tin năng lực tổ chức sửa chữa.','§8.1.2',2)
r('Inspection hold points during a repair or alteration are designated by:',
  'Các điểm dừng kiểm tra trong quá trình sửa chữa hoặc cải tạo do ai chỉ định?',
  INS,[REP,ENG,OWN],'Inspector chỉ định hold point và nghiệm thu tại các điểm này và khi hoàn thành.','§8.1.2, §8.1.3')
r('Approval of on-stream welding is required from:',
  'Hàn khi đường ống đang vận hành (on-stream welding) cần sự phê duyệt của:',
  OWN,[INS,ENG,REP],'Theo §8.1.3, <b>owner-operator</b> phải phê duyệt hàn on-stream. Bẫy hay gặp: chọn inspector.','§8.1.3',2)
r('Welding repair of cracks that occurred in service should not be attempted without prior consultation with:',
  'Không nên hàn sửa vết nứt phát sinh trong vận hành khi chưa tham vấn:',
  ENG,[EXA,REP,('the welding inspector of the repair organization','giám sát hàn của tổ chức sửa chữa')],'Phải tham vấn piping engineer để xác định và khắc phục nguyên nhân nứt (rung, chu kỳ nhiệt, giãn nở, nứt do môi trường).','§8.1.3')
r('The design of a temporary full-encirclement welded split sleeve shall be approved by:',
  'Thiết kế ống bọc hàn tạm bao quanh toàn chu vi phải được ai phê duyệt?',
  ENG,[INS,REP,OWN],'Ống bọc và hộp bao tạm do piping engineer thiết kế và phê duyệt.','§8.1.4.1')
r('Longitudinal cracks may be repaired with a temporary welded sleeve only when:',
  'Vết nứt dọc chỉ được sửa bằng ống bọc hàn tạm khi:',
  ('the piping engineer has determined the cracks would not be expected to propagate from under the sleeve','piping engineer xác định nứt không lan ra ngoài ống bọc'),
  [('the inspector has confirmed the crack length is less than the sleeve length','inspector xác nhận vết nứt ngắn hơn ống bọc'),
   ('the crack has been removed by grinding and verified by MT','vết nứt đã được mài bỏ và kiểm tra bằng MT'),
   ('the owner-operator accepts the risk in writing','owner-operator chấp nhận rủi ro bằng văn bản')],
  'Nứt dọc không được bọc tạm trừ khi piping engineer kết luận nứt không lan ra ngoài ống bọc.','§8.1.4.1',2)
r('Exceptions to the preheat requirements for a temporary repair shall be approved by:',
  'Ngoại lệ về gia nhiệt trước cho sửa chữa tạm phải được ai phê duyệt?',
  ENG,[INS,OWN,REP],'Ngoại lệ gia nhiệt và PWHT cho sửa tạm do piping engineer phê duyệt.','§8.2.3.2')
r('Thickness measurements shall be obtained by:',
  'Đo chiều dày phải do ai thực hiện?',
  ('the inspector, or the examiner at the direction of the inspector','inspector, hoặc examiner theo chỉ đạo của inspector'),
  [('a level III UT examiner only','chỉ kiểm tra viên UT bậc III'),
   ('the piping engineer or a corrosion specialist','piping engineer hoặc chuyên gia ăn mòn'),
   ('any operator, provided the gauge is calibrated','bất kỳ vận hành viên nào, miễn máy đo đã hiệu chuẩn')],
  'Đo chiều dày do inspector hoặc examiner theo chỉ đạo của inspector; owner-operator đảm bảo người đo được đào tạo.','§5.5.4')
r('NDE may be performed by personnel who are not authorized piping inspectors. Their examination results shall be:',
  'NDE có thể do người không phải inspector thực hiện. Kết quả của họ phải:',
  ('evaluated and accepted by the authorized piping inspector','được inspector đánh giá và chấp nhận'),
  [('accepted automatically if the examiner holds SNT-TC-1A Level II','tự động được chấp nhận nếu examiner có SNT-TC-1A bậc II'),
   ('approved by the piping engineer','được piping engineer phê duyệt'),
   ('submitted to the jurisdiction','nộp cho cơ quan có thẩm quyền')],
  'Mọi kết quả kiểm tra phải được inspector đánh giá và chấp nhận.','§4.3.3')
r('Which statement about the examiner is correct?',
  'Phát biểu nào đúng về examiner?',
  ('The examiner need not be certified per Annex A nor be an employee of the owner-operator','Examiner không cần chứng chỉ theo Annex A và không cần là nhân viên owner-operator'),
  [('The examiner shall hold API 570 certification','Examiner phải có chứng chỉ API 570'),
   ('The examiner shall be an employee of the owner-operator','Examiner phải là nhân viên owner-operator'),
   ('The examiner evaluates and accepts the NDE results','Examiner đánh giá và chấp nhận kết quả NDE')],
  'Examiner làm NDE theo yêu cầu công việc, phải có chứng chỉ phương pháp nhưng không cần chứng chỉ API 570.','§4.3.3.3')
r('Certification records of examiners shall be maintained by:',
  'Hồ sơ chứng chỉ của examiner do ai lưu giữ?',
  ("the examiner's employer, available to the inspector",'công ty chủ quản của examiner, sẵn cho inspector xem'),
  [('the owner-operator only','chỉ owner-operator'),('API','API'),('the jurisdiction','cơ quan có thẩm quyền')],
  'Công ty chủ quản của examiner lưu hồ sơ, gồm ngày và kết quả đánh giá năng lực.','§4.3.3.3',2)
r('The selection of the corrosion rate (long-term or short-term) that best reflects the current process is made by:',
  'Ai chọn tốc độ ăn mòn (dài hạn hay ngắn hạn) phản ánh đúng nhất quá trình hiện tại?',
  ('the authorized inspector in consultation with a corrosion specialist','inspector phối hợp với chuyên gia ăn mòn'),
  [('the piping engineer alone','riêng piping engineer'),('the examiner who took the readings','examiner đã đo'),('the process engineer','kỹ sư công nghệ')],
  'So sánh LT và ST; inspector cùng chuyên gia ăn mòn chọn tốc độ phù hợp.','§7.1.2',2)
r('Revisions to the inspection plan shall be approved by:',
  'Sửa đổi kế hoạch kiểm tra phải được ai phê duyệt?',
  ('the inspector and/or piping engineer','inspector và/hoặc piping engineer'),
  [('the owner-operator management only','chỉ ban quản lý owner-operator'),('the jurisdiction','cơ quan có thẩm quyền'),('the RBI team leader','trưởng nhóm RBI')],
  'Sửa đổi kế hoạch kiểm tra do inspector và/hoặc piping engineer phê duyệt.','§5.5.1')
r('Rerating calculations are performed by:',
  'Tính toán định mức lại (rerating) do ai thực hiện?',
  ('the piping engineer or the inspector','piping engineer hoặc inspector'),
  [('the piping engineer only','chỉ piping engineer'),('the original manufacturer only','chỉ nhà chế tạo ban đầu'),('the repair organization','tổ chức sửa chữa')],
  'Điều kiện (a) của rerating: tính toán do piping engineer <b>hoặc</b> inspector.','§8.3',2)
r('Who shall specify owner-operator-approved or industry-qualified UT angle beam examiners when required?',
  'Ai chỉ định kiểm tra viên UT góc nghiêng được duyệt hoặc có chứng chỉ ngành khi cần?',
  OWN,[INS,ENG,('the NDE contractor','nhà thầu NDE')],'Owner-operator chỉ định kiểm tra viên UT góc nghiêng (§5.7.6).','§5.7.6')
r('The need for, and extent of, a material verification program consistent with API 578 is assessed by:',
  'Ai đánh giá nhu cầu và phạm vi chương trình xác minh vật liệu theo API 578?',
  OWN,[INS,EXA,ENG],'Owner-operator đánh giá; sau đó owner-operator và inspector cùng chuyên gia ăn mòn lập lịch thay chi tiết không đạt.','§5.12.1')
r('The role responsible for leading the mechanical integrity programs under API 570 (e.g. chief inspector) is designated by:',
  'Vai trò dẫn dắt chương trình toàn vẹn cơ khí theo API 570 (ví dụ chief inspector) do ai chỉ định?',
  OWN,[('API','API'),JUR,INS],'Owner-operator chỉ định inspection supervisor (chief inspector, inspection authority).','§4.3.3.4')
r('Records of welding procedures and welder performance qualifications for a repair shall be available to the inspector:',
  'Hồ sơ WPS và chứng chỉ thợ hàn cho việc sửa chữa phải sẵn cho inspector xem khi nào?',
  ('prior to the start of welding','trước khi bắt đầu hàn'),
  [('before the final pressure test','trước khi thử áp cuối'),('within 90 days after completion','trong 90 ngày sau khi xong'),('only on request of the jurisdiction','chỉ khi cơ quan có thẩm quyền yêu cầu')],
  'Tổ chức sửa chữa lưu hồ sơ và đưa inspector xem trước khi hàn.','§8.2.2')
r('Operating and maintenance personnel who become aware of an issue that may affect piping integrity shall:',
  'Nhân viên vận hành, bảo trì phát hiện vấn đề có thể ảnh hưởng toàn vẹn đường ống phải:',
  ('notify the inspector and/or engineer in a timely manner','báo kịp thời cho inspector và/hoặc engineer'),
  [('record it in the next turnaround worklist only','chỉ ghi vào danh sách việc của đợt dừng máy sau'),
   ('stop the unit immediately in all cases','dừng phân xưởng ngay trong mọi trường hợp'),
   ('repair it and inform the inspector afterwards','tự sửa rồi báo inspector sau')],
  'Nhân sự khác có kiến thức chuyên môn phải báo kịp thời cho inspector và/hoặc engineer.','§4.3.3.5')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(Q, f, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
