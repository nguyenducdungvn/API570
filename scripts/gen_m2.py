#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M2 (API 570) -> content/certs/api570/questions/M2.json

- Câu khái niệm: PHATECO tự soạn theo BOK, diễn giải API 570 (không chép đề thật).
- Câu tính toán: số liệu và đáp án đều tính bằng Python ngay trong file này; phương án nhiễu là các lỗi kinh điển.
- Vị trí đáp án đúng được xoay vòng A–D để trải đều.
Chạy: python3 scripts/gen_m2.py
"""
import json, os, random

random.seed(570)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M2.json')
Q = []
REF = 'API 570 (2024+Add.1)'


def add(lesson, topic, book, diff, stem, stem_vi, correct, distract, explain, ref, bok='I.A', verify=False):
    """correct/distract: (en, vi) tuples. Đáp án đúng đặt ở vị trí xoay vòng."""
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    Q.append({
        'id': f'M2-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
        'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
        'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
        'explain_vi': explain, 'ref': ref, 'verify': verify,
    })


def fmt(x, d=4):
    s = f'{x:.{d}f}'.rstrip('0').rstrip('.')
    return s


def vi(x, d=4):
    return fmt(x, d).replace('.', ',')


# ---------------- M2.1 Dữ liệu chiều dày ----------------
add('M2.1', 'data', 'closed', 1,
    'In API 570, t<sub>initial</sub> is the thickness at the same location as t<sub>actual</sub> measured:',
    'Theo API 570, t<sub>initial</sub> là chiều dày tại cùng vị trí với t<sub>actual</sub>, được đo:',
    ('at initial installation or at the commencement of a new corrosion rate environment', 'khi lắp đặt ban đầu hoặc khi bắt đầu một môi trường ăn mòn mới'),
    [('at the most recent previous inspection, or at any inspection chosen by the inspector', 'ở lần kiểm tra gần nhất, hoặc ở bất kỳ lần kiểm tra nào inspector chọn'),
     ('by the pipe manufacturer as the nominal wall thickness shown on the mill certificate', 'do nhà sản xuất công bố là chiều dày danh nghĩa trên chứng chỉ vật liệu'),
     ('after the last hydrostatic test following a repair or alteration', 'sau lần thử thuỷ lực gần nhất sau sửa chữa hoặc cải tạo')],
    't<sub>initial</sub> gắn với thời điểm lắp mới <b>hoặc</b> thời điểm bắt đầu môi trường ăn mòn mới (ví dụ đổi môi chất). Lần đo trước là t<sub>previous</sub>; chiều dày danh nghĩa không phải số đo.',
    f'{REF} §7.1.2')
add('M2.1', 'data', 'closed', 2,
    'The t<sub>required</sub> used in the API 570 remaining life formula is computed by the design formulas:',
    't<sub>required</sub> dùng trong công thức tuổi thọ còn lại của API 570 được tính theo công thức thiết kế:',
    ('before corrosion allowance and manufacturer\'s tolerance are added', 'trước khi cộng dư ăn mòn và dung sai chế tạo'),
    [('after corrosion allowance is added', 'sau khi đã cộng dư ăn mòn'),
     ('after manufacturer\'s tolerance is added but before corrosion allowance', 'sau khi cộng dung sai chế tạo nhưng trước dư ăn mòn'),
     ('as 87.5 % of the nominal wall thickness', 'bằng 87,5 % chiều dày danh nghĩa')],
    'Phần dư ăn mòn chính là phần ống được phép "tiêu" theo thời gian, nên t<sub>required</sub> trong §7.2 chưa gồm dư ăn mòn và dung sai chế tạo.',
    f'{REF} §7.2')
add('M2.1', 'data', 'closed', 1,
    'Per API 570, the required thickness of a pipe shall be:',
    'Theo API 570, chiều dày yêu cầu của ống phải là:',
    ('the greater of the pressure design thickness or the structural minimum thickness', 'giá trị lớn hơn giữa chiều dày thiết kế chịu áp và chiều dày tối thiểu kết cấu'),
    [('the lesser of the pressure design thickness or the structural minimum thickness', 'giá trị nhỏ hơn giữa chiều dày chịu áp và chiều dày kết cấu'),
     ('the pressure design thickness plus the structural minimum thickness', 'tổng chiều dày chịu áp và chiều dày kết cấu'),
     ('the pressure design thickness only', 'chỉ chiều dày thiết kế chịu áp')],
    'API 570 §7.6: lấy giá trị lớn hơn. Ống nhỏ, áp thấp thường do chiều dày kết cấu khống chế.',
    f'{REF} §7.6')
add('M2.1', 'data', 'closed', 2,
    'For piping in high-risk services, API 570 states the piping engineer should consider:',
    'Với đường ống ở dịch vụ rủi ro cao, API 570 nêu kỹ sư đường ống nên cân nhắc:',
    ('increasing the required thickness to allow for unanticipated loads or undiscovered metal loss', 'tăng chiều dày yêu cầu để bù tải trọng chưa lường trước hoặc tổn hao kim loại chưa phát hiện'),
    [('using only the short-term corrosion rate, since it reflects the most recent process conditions', 'chỉ dùng tốc độ ngắn hạn vì nó phản ánh điều kiện quá trình gần nhất'),
     ('extending the Table 1 maximum intervals, since more CMLs are normally installed', 'kéo dài chu kỳ tối đa Table 1 vì thường đã lắp nhiều CML hơn'),
     ('ignoring the structural minimum thickness and using pressure design thickness only', 'bỏ qua chiều dày kết cấu, chỉ dùng chiều dày chịu áp')],
    'API 570 §7.6 khuyến nghị cân nhắc tăng t<sub>required</sub> cho dịch vụ rủi ro cao.',
    f'{REF} §7.6')
add('M2.1', 'data', 'closed', 1,
    'A corrosion rate calculated for a CML is meaningful only when the thickness readings are:',
    'Tốc độ ăn mòn tính cho một CML chỉ có ý nghĩa khi các số đo chiều dày:',
    ('taken at the same location each time', 'được lấy tại cùng một vị trí mỗi lần'),
    [('taken by the same inspector each time', 'do cùng một inspector đo mỗi lần'),
     ('taken at least 10 years apart', 'cách nhau ít nhất 10 năm'),
     ('averaged over the whole piping system', 'lấy trung bình cho toàn hệ thống')],
    'Định nghĩa t<sub>initial</sub> và t<sub>previous</sub> đều nói "tại cùng vị trí với t<sub>actual</sub>".',
    f'{REF} §7.1.2')

# ---------------- M2.2 Tốc độ ăn mòn ----------------
add('M2.2', 'cr', 'closed', 1,
    'The long-term (LT) corrosion rate of an individual CML is calculated from:',
    'Tốc độ ăn mòn dài hạn (LT) của một CML được tính từ:',
    ('(t<sub>initial</sub> − t<sub>actual</sub>) / years between t<sub>initial</sub> and t<sub>actual</sub>', '(t<sub>initial</sub> − t<sub>actual</sub>) / số năm giữa t<sub>initial</sub> và t<sub>actual</sub>'),
    [('(t<sub>previous</sub> − t<sub>actual</sub>) / years between t<sub>previous</sub> and t<sub>actual</sub>', '(t<sub>previous</sub> − t<sub>actual</sub>) / số năm giữa t<sub>previous</sub> và t<sub>actual</sub>'),
     ('(t<sub>actual</sub> − t<sub>required</sub>) / corrosion rate', '(t<sub>actual</sub> − t<sub>required</sub>) / tốc độ ăn mòn'),
     ('(t<sub>initial</sub> − t<sub>required</sub>) / years in service', '(t<sub>initial</sub> − t<sub>required</sub>) / số năm vận hành')],
    'LT dùng t<sub>initial</sub>; ST dùng t<sub>previous</sub>; phương án (t<sub>actual</sub> − t<sub>required</sub>)/CR là tuổi thọ còn lại.',
    f'{REF} §7.1.2')
add('M2.2', 'cr', 'closed', 1,
    'The short-term (ST) corrosion rate uses which two thickness readings?',
    'Tốc độ ăn mòn ngắn hạn (ST) dùng hai số đo chiều dày nào?',
    ('t<sub>previous</sub> and t<sub>actual</sub>', 't<sub>previous</sub> và t<sub>actual</sub>'),
    [('t<sub>initial</sub> and t<sub>actual</sub>', 't<sub>initial</sub> và t<sub>actual</sub>'),
     ('t<sub>initial</sub> and t<sub>previous</sub>', 't<sub>initial</sub> và t<sub>previous</sub>'),
     ('t<sub>actual</sub> and t<sub>required</sub>', 't<sub>actual</sub> và t<sub>required</sub>')],
    'ST so lần đo hiện tại với một (hoặc nhiều) lần đo trước.',
    f'{REF} §7.1.2')
add('M2.2', 'cr', 'closed', 2,
    'Who selects the corrosion rate that best reflects the current process?',
    'Ai chọn tốc độ ăn mòn phản ánh tốt nhất quá trình hiện tại?',
    ('The authorized inspector, in consultation with a corrosion specialist', 'Kiểm tra viên được ủy quyền, có tham vấn chuyên gia ăn mòn'),
    [('The piping engineer, after approval from the owner-operator management', 'Kỹ sư đường ống, sau khi lãnh đạo owner-operator phê duyệt'),
     ('The operations supervisor, in consultation with the jurisdiction', 'Giám sát vận hành, có tham vấn cơ quan quản lý'),
     ('The NDE examiner who took the thickness readings at each CML', 'Người thực hiện NDE đã đo chiều dày tại từng CML')],
    'API 570 §7.1.2: authorized inspector, tham vấn corrosion specialist.',
    f'{REF} §7.1.2')
add('M2.2', 'cr', 'closed', 2,
    'LT and ST corrosion rates should be compared to determine:',
    'Tốc độ ăn mòn LT và ST nên được so sánh để xác định:',
    ('which results in the shortest remaining life', 'tốc độ nào cho tuổi thọ còn lại ngắn nhất'),
    [('which results in the longest inspection interval', 'tốc độ nào cho chu kỳ kiểm tra dài nhất'),
     ('the average of the two to be used for all CMLs', 'giá trị trung bình dùng cho mọi CML'),
     ('whether the piping class must be changed', 'có phải đổi cấp đường ống hay không')],
    'Mục đích so sánh là tìm tốc độ cho tuổi thọ còn lại ngắn nhất, như một phần đánh giá dữ liệu.',
    f'{REF} §7.1.2')
add('M2.2', 'cr', 'closed', 2,
    'API 570 notes that measurement error bands are particularly important when using:',
    'API 570 lưu ý dải sai số đo đặc biệt quan trọng khi dùng:',
    ('short-term corrosion rates', 'tốc độ ăn mòn ngắn hạn'),
    [('long-term corrosion rates', 'tốc độ ăn mòn dài hạn'),
     ('structural minimum thicknesses', 'chiều dày tối thiểu kết cấu'),
     ('Table 1 maximum intervals', 'chu kỳ tối đa Table 1')],
    'Khoảng thời gian ngắn nên sai số vài phần nghìn inch cũng làm tốc độ ST sai lệch lớn.',
    f'{REF} §7.1.2')
add('M2.2', 'cr', 'closed', 2,
    'All of the following are listed by API 570 as appropriate responses to accelerated corrosion rates EXCEPT:',
    'Tất cả các phương án sau đều được API 570 nêu là phản ứng phù hợp khi tốc độ ăn mòn tăng, NGOẠI TRỪ:',
    ('extending the inspection interval to collect more data', 'kéo dài chu kỳ kiểm tra để thu thêm dữ liệu'),
    [('obtaining additional UT thickness readings', 'lấy thêm số đo chiều dày UT'),
     ('using profile RT in lieu of, or to supplement, UT readings', 'dùng RT biên dạng thay thế hoặc bổ sung UT'),
     ('performing UT scans in suspect areas', 'quét UT tại vùng nghi ngờ')],
    'Danh sách (a)–(g) gồm đo thêm UT, RT biên dạng, quét UT, theo dõi thêm, xem lại vận hành, sửa kế hoạch, xử lý không phù hợp. Kéo dài chu kỳ đi ngược tinh thần đó.',
    f'{REF} §7.1.2')
add('M2.2', 'cr', 'closed', 2,
    'Statistical analysis employing point thickness measurements is NOT applicable to piping circuits with:',
    'Phân tích thống kê dựa trên số đo điểm KHÔNG áp dụng cho mạch ống có:',
    ('significant localized, unpredictable corrosion mechanisms', 'cơ chế ăn mòn cục bộ đáng kể, khó dự đoán'),
    [('uniform general corrosion confirmed by previous inspections', 'ăn mòn đều đã được xác nhận qua các lần kiểm tra trước'),
     ('more than 20 CMLs located on straight runs and elbows', 'hơn 20 CML trên đoạn thẳng và co'),
     ('Class 3 service located in off-site tank farm areas', 'dịch vụ Class 3 ở khu bồn chứa ngoài phân xưởng')],
    'Số đo điểm không "bắt" được chỗ mòn cục bộ sâu nhất nên thống kê điểm không phù hợp.',
    f'{REF} §7.1.3')
add('M2.2', 'cr', 'closed', 1,
    'If the owner-operator elects to use a statistical analysis method, the approach:',
    'Nếu owner-operator chọn phương pháp phân tích thống kê thì cách tiếp cận đó:',
    ('shall be documented', 'phải được ghi thành văn bản'),
    [('shall be approved by the jurisdiction', 'phải được cơ quan quản lý phê duyệt'),
     ('may only be used for Class 4 piping', 'chỉ được dùng cho ống Class 4'),
     ('replaces the need for any CMLs', 'thay thế hoàn toàn việc lập CML')],
    'API 570 §7.1.3: any statistical approach shall be documented.',
    f'{REF} §7.1.3')
add('M2.2', 'cr', 'closed', 2,
    'When the ST corrosion rate changes from the anticipated or previously identified rate, the inspector should:',
    'Khi tốc độ ST thay đổi so với tốc độ dự kiến hoặc đã biết, inspector nên:',
    ('consult with a corrosion specialist to determine the cause', 'tham vấn chuyên gia ăn mòn để tìm nguyên nhân'),
    [('immediately remove the piping from service until it is replaced', 'ngừng vận hành ống ngay cho tới khi thay thế'),
     ('discard the ST rate and use only the LT rate for the next interval', 'bỏ tốc độ ST, chỉ dùng LT cho chu kỳ tới'),
     ('perform a hydrostatic test at 1.5 times the design pressure', 'thử thuỷ lực ở 1,5 lần áp suất thiết kế')],
    'API 570 §7.1.2 (tham chiếu RP 574 để có hướng dẫn rộng hơn).',
    f'{REF} §7.1.2')

# ---------------- M2.3 Tuổi thọ còn lại ----------------
add('M2.3', 'rl', 'closed', 1,
    'Remaining life (years) per API 570 is calculated as:',
    'Tuổi thọ còn lại (năm) theo API 570 được tính bằng:',
    ('(t<sub>actual</sub> − t<sub>required</sub>) / corrosion rate', '(t<sub>actual</sub> − t<sub>required</sub>) / tốc độ ăn mòn'),
    [('(t<sub>initial</sub> − t<sub>actual</sub>) / corrosion rate', '(t<sub>initial</sub> − t<sub>actual</sub>) / tốc độ ăn mòn'),
     ('(t<sub>actual</sub> − t<sub>required</sub>) × corrosion rate', '(t<sub>actual</sub> − t<sub>required</sub>) × tốc độ ăn mòn'),
     ('t<sub>actual</sub> / corrosion rate', 't<sub>actual</sub> / tốc độ ăn mòn')],
    'Phần chiều dày còn dư trên t<sub>required</sub> chia cho tốc độ mất chiều dày mỗi năm.',
    f'{REF} §7.2')
add('M2.3', 'rl', 'closed', 2,
    'For small-bore, low-pressure piping, the t<sub>required</sub> used for remaining life is most often governed by:',
    'Với ống đường kính nhỏ, áp thấp, t<sub>required</sub> dùng tính tuổi thọ thường do yếu tố nào khống chế?',
    ('the structural minimum thickness', 'chiều dày tối thiểu kết cấu'),
    [('the pressure design thickness', 'chiều dày thiết kế chịu áp'),
     ('the corrosion allowance', 'dư ăn mòn'),
     ('the mill tolerance', 'dung sai chế tạo')],
    'Áp thấp, đường kính nhỏ cho chiều dày chịu áp rất mỏng; chiều dày kết cấu lớn hơn nên khống chế (API 570 §7.6, RP 574 Section 10).',
    f'{REF} §7.6; API RP 574 Sec. 10')

# ---------------- M2.4 Chu kỳ ----------------
T1 = [('Class 1', 'thickness measurement', 'đo chiều dày', '5 years', '5 năm', ['3 years', '10 years', 'Optional']),
      ('Class 2', 'thickness measurement', 'đo chiều dày', '10 years', '10 năm', ['5 years', '3 years', 'Optional']),
      ('Class 2', 'external visual inspection', 'kiểm tra trực quan bên ngoài', '5 years', '5 năm', ['10 years', '3 years', 'By class']),
      ('Class 3', 'external visual inspection', 'kiểm tra trực quan bên ngoài', '10 years', '10 năm', ['5 years', '3 years', 'Optional']),
      ('injection points', 'thickness measurement', 'đo chiều dày', '3 years', '3 năm', ['5 years', '10 years', 'By class']),
      ('soil-to-air interfaces (SAIs)', 'external visual inspection', 'kiểm tra trực quan bên ngoài', 'By class', 'Theo cấp của ống', ['3 years', '5 years', '10 years'])]
VI_MAP = {'3 years': '3 năm', '5 years': '5 năm', '10 years': '10 năm', 'Optional': 'Tuỳ chọn', 'By class': 'Theo cấp của ống'}
for cls, act, act_vi, ans, ans_vi, ds in T1:
    cls_vi = cls.replace('injection points', 'điểm phun').replace('soil-to-air interfaces (SAIs)', 'mặt tiếp giáp đất–không khí (SAI)')
    add('M2.4', 'interval', 'closed', 1,
        f'Per API 570 Table 1, the recommended maximum {act} interval for {cls} is:',
        f'Theo API 570 Table 1, chu kỳ tối đa khuyến nghị cho {act_vi} của {cls_vi} là:',
        (ans, ans_vi), [(d, VI_MAP[d]) for d in ds],
        'Table 1: Class 1 – 5/5; Class 2 – 10/5; Class 3 – 10/10; Class 4 – tuỳ chọn; điểm phun – đo chiều dày 3 năm, trực quan theo cấp; SAI – trực quan theo cấp (đo chiều dày/trực quan bên ngoài).',
        f'{REF} Table 1')
add('M2.4', 'interval', 'closed', 1,
    'For Class 1, 2 and 3 piping, the period between thickness measurements should not exceed:',
    'Với ống Class 1, 2 và 3, khoảng thời gian giữa các lần đo chiều dày không nên vượt quá:',
    ('one-half the remaining life or the Table 1 maximum, whichever is less', 'một nửa tuổi thọ còn lại hoặc chu kỳ tối đa Table 1, lấy giá trị nhỏ hơn'),
    [('one-half the remaining life or the Table 1 maximum, whichever is greater', 'một nửa tuổi thọ còn lại hoặc Table 1, lấy giá trị lớn hơn'),
     ('the full remaining life', 'toàn bộ tuổi thọ còn lại'),
     ('one-quarter of the remaining life', 'một phần tư tuổi thọ còn lại')],
    'Quy tắc "nửa tuổi thọ hoặc Table 1, lấy nhỏ hơn".',
    f'{REF} §6.3.3')
add('M2.4', 'interval', 'closed', 2,
    'Whenever the remaining life is less than 4 years, the thickness measurement interval may be:',
    'Khi tuổi thọ còn lại nhỏ hơn 4 năm, chu kỳ đo chiều dày có thể là:',
    ('the full remaining life, up to a maximum of 2 years', 'toàn bộ tuổi thọ còn lại, tối đa 2 năm'),
    [('one-half the remaining life, up to a maximum of 1 year', 'một nửa tuổi thọ còn lại, tối đa 1 năm'),
     ('the full remaining life, up to a maximum of 4 years', 'toàn bộ tuổi thọ còn lại, tối đa 4 năm'),
     ('6 months, regardless of class', '6 tháng, bất kể cấp')],
    'Ngoại lệ trong §6.3.3 cho tuổi thọ dưới 4 năm.',
    f'{REF} §6.3.3')
add('M2.4', 'interval', 'closed', 2,
    'For piping in noncontinuous service, the thickness measurement interval may be based on years of actual service provided that, when idled, the piping is:',
    'Với ống vận hành không liên tục, chu kỳ đo chiều dày có thể tính theo số năm vận hành thực tế với điều kiện khi ngừng, ống được:',
    ('isolated from process fluids and not exposed to corrosive internal environments', 'cách ly khỏi môi chất quá trình và không tiếp xúc môi trường ăn mòn bên trong'),
    [('drained of process fluid and left open to the atmosphere to dry out', 'xả hết môi chất và để hở ra khí quyển cho khô'),
     ('kept full of process fluid at normal operating pressure and temperature', 'giữ đầy môi chất ở áp suất và nhiệt độ vận hành bình thường'),
     ('reclassified as Class 4 for the period during which it is idle', 'xếp lại thành Class 4 trong thời gian ngừng')],
    'Ví dụ: nạp khí trơ hoặc chứa hydrocarbon không ăn mòn. Ống ngừng mà không bảo vệ có thể ăn mòn nhanh hơn.',
    f'{REF} §6.3.3')
add('M2.4', 'interval', 'closed', 2,
    'Without RBI, API 570 lists all of the following as criteria for establishing piping inspection intervals EXCEPT:',
    'Khi không dùng RBI, API 570 nêu các tiêu chí sau để đặt chu kỳ kiểm tra, NGOẠI TRỪ:',
    ('the original purchase cost of the piping', 'giá mua ban đầu của đường ống'),
    [('corrosion rate and remaining life calculations', 'tính toán tốc độ ăn mòn và tuổi thọ còn lại'),
     ('the piping service classification', 'phân cấp dịch vụ đường ống'),
     ('the judgment of the inspector, piping engineer or corrosion specialist', 'phán đoán của inspector, kỹ sư đường ống hoặc chuyên gia ăn mòn')],
    'Ba tiêu chí a) b) c) của §6.3.3. Giá mua không phải tiêu chí.',
    f'{REF} §6.3.3')
add('M2.4', 'interval', 'closed', 2,
    'Inspection intervals for injection and mix points can be extended beyond 3 years if:',
    'Chu kỳ kiểm tra điểm phun và điểm trộn có thể kéo dài quá 3 năm nếu:',
    ('they are deemed relatively noncorrosive after review from a corrosion specialist', 'được xác định là tương đối không ăn mòn sau khi chuyên gia ăn mòn xem xét'),
    [('the piping is Class 3 and the injected chemical is a corrosion inhibitor', 'ống là Class 3 và hoá chất phun là chất ức chế ăn mòn'),
     ('the injection rate is less than 10 % of the main process flow rate', 'lưu lượng phun nhỏ hơn 10 % lưu lượng dòng chính'),
     ('the injection quill and the downstream spool are replaced at each turnaround', 'thay ống phun và đoạn ống phía sau ở mỗi kỳ dừng máy')],
    'Ghi chú (a) của Table 1; cũng có thể xác lập bằng RBI hợp lệ theo API 580.',
    f'{REF} Table 1 note a')
add('M2.4', 'interval', 'closed', 2,
    'The piping inspection interval shall be reviewed, and may be adjusted:',
    'Chu kỳ kiểm tra đường ống phải được rà soát và có thể điều chỉnh:',
    ('after each inspection', 'sau mỗi lần kiểm tra'),
    [('only when the piping class changes', 'chỉ khi cấp đường ống thay đổi'),
     ('every 10 years', 'mỗi 10 năm'),
     ('only after a failure or near-miss', 'chỉ sau sự cố hoặc suýt sự cố')],
    '§6.3.3; ngoài ra nên rà soát khi vận hành ngoài ngưỡng IOW.',
    f'{REF} §6.3.3')

# ---------------- M2.5 Phân cấp ----------------
CLS = [
    ('Pressurized C3 and C4 streams that can rapidly vaporize on release are classified as:', 'Dòng C3, C4 có áp, bay hơi nhanh khi rò được xếp:', 'Class 1'),
    ('Piping over a public throughway is classified as:', 'Ống vắt qua đường công cộng được xếp:', 'Class 1'),
    ('A gaseous stream containing more than 3 wt % hydrogen sulfide is classified as:', 'Dòng khí chứa H₂S trên 3 % khối lượng được xếp:', 'Class 1'),
    ('On-site hydrogen, fuel gas and natural gas piping is typically:', 'Ống hydro, khí nhiên liệu, khí tự nhiên trong phân xưởng thường là:', 'Class 2'),
    ('Off-site fuel gas piping is typically:', 'Ống khí nhiên liệu ngoài phân xưởng thường là:', 'Class 3'),
    ('Tank farm piping is typically:', 'Ống khu bồn chứa thường là:', 'Class 3'),
    ('On-site gasoline at ambient temperature (below its boiling point but above its flash point) is:', 'Xăng trong phân xưởng ở nhiệt độ môi trường (dưới điểm sôi, trên điểm chớp cháy) là:', 'Class 2'),
    ('On-site gasoline at 550 °F, where autoignition can occur, should be:', 'Xăng trong phân xưởng ở 550 °F, có thể tự bốc cháy, nên là:', 'Class 1'),
    ('Essentially nonflammable and nontoxic utility services are generally:', 'Dịch vụ phụ trợ về cơ bản không cháy, không độc thường là:', 'Class 4'),
    ('Hydrocarbons operating below their flash point (will not significantly vaporize on release) are:', 'Hydrocarbon vận hành dưới điểm chớp cháy (không bay hơi đáng kể khi rò) là:', 'Class 3'),
]
for st, sv, ans in CLS:
    ds = [c for c in ['Class 1', 'Class 2', 'Class 3', 'Class 4'] if c != ans]
    add('M2.5', 'class', 'closed', 1 if ans in ('Class 1', 'Class 4') else 2, st, sv, (ans, ans), [(d, d) for d in ds],
        'Class 1: nguy cơ khẩn cấp ngay khi rò; Class 2: phần lớn ống trong phân xưởng; Class 3: cháy được nhưng ít bay hơi hoặc ngoài phân xưởng; Class 4: không cháy, không độc.',
        f'{REF} §6.3.4', bok='I.A · IV')
add('M2.5', 'class', 'closed', 2,
    'In API 570 Class 1 criteria, fluids that can rapidly vaporize are those with atmospheric boiling temperatures below:',
    'Trong tiêu chí Class 1, chất bay hơi nhanh là chất có nhiệt độ sôi ở áp suất khí quyển dưới:',
    ('50 °F (10 °C), or below the operating temperature', '50 °F (10 °C), hoặc dưới nhiệt độ vận hành'),
    [('32 °F (0 °C) only', 'chỉ 32 °F (0 °C)'),
     ('100 °F (38 °C), or above the operating temperature', '100 °F (38 °C), hoặc trên nhiệt độ vận hành'),
     ('the flash point of gasoline', 'điểm chớp cháy của xăng')],
    'API 570 §6.3.4.2 b).',
    f'{REF} §6.3.4.2', bok='I.A · IV')
add('M2.5', 'class', 'closed', 2,
    'All process piping systems shall be categorized into piping classes EXCEPT piping that:',
    'Mọi hệ thống ống công nghệ phải được phân cấp, NGOẠI TRỪ ống:',
    ('has been planned based on RBI', 'đã được lập kế hoạch theo RBI'),
    [('is smaller than NPS 2 (DN 50)', 'nhỏ hơn NPS 2 (DN 50)'),
     ('is in noncontinuous service', 'vận hành không liên tục'),
     ('has no CMLs established yet', 'chưa thiết lập CML')],
    'API 570 §6.3.4.1.',
    f'{REF} §6.3.4.1', bok='I.A · IV')

# ---------------- M2.6 Ống mới / thay thế ----------------
add('M2.6', 'new-service', 'closed', 2,
    'For a new piping circuit where none of the methods for estimating a probable corrosion rate can be applied with confidence, the inspection plan shall include:',
    'Với mạch ống mới mà không phương pháp ước tính tốc độ ăn mòn nào áp dụng được một cách tin cậy, kế hoạch kiểm tra phải gồm:',
    ('on-stream direct measurement of wall loss after 6 months of service', 'đo trực tiếp hao hụt thành ống khi đang vận hành sau 6 tháng'),
    [('a hydrostatic leak test of the circuit after 12 months of service', 'thử kín thuỷ lực mạch ống sau 12 tháng vận hành'),
     ('an internal visual inspection at the first scheduled turnaround', 'kiểm tra trực quan bên trong ở kỳ dừng máy đầu tiên'),
     ('assuming zero corrosion until the first Table 1 interval is reached', 'giả định không ăn mòn tới hết chu kỳ đầu tiên của Table 1')],
    'API 570 §7.3: đo trực tiếp sau 6 tháng để không bỏ sót ăn mòn nhanh bất ngờ.',
    f'{REF} §7.3', bok='I.A · IV')
add('M2.6', 'new-service', 'closed', 2,
    'For repaired or in-kind replacement piping, the corrosion rate shall be established based on:',
    'Với ống sửa chữa hoặc thay thế cùng loại, tốc độ ăn mòn được xác lập theo:',
    ('the previous worst-case measured rate at the replacement location or the circuit average rate', 'tốc độ đo xấu nhất trước đây tại vị trí thay hoặc tốc độ trung bình của mạch'),
    [('zero for the first interval, since the replacement pipe is new material', 'bằng 0 cho chu kỳ đầu vì đoạn thay là vật liệu mới'),
     ('the lowest rate measured anywhere in the circuit during the last inspection', 'tốc độ thấp nhất đo được trong mạch ở lần kiểm tra gần nhất'),
     ('published data for the same material in similar service, without field data', 'chỉ dữ liệu công bố cho cùng vật liệu, dịch vụ tương tự, không dùng số đo hiện trường')],
    'API 570 §7.4.',
    f'{REF} §7.4', bok='I.A · IV')
add('M2.6', 'new-service', 'closed', 2,
    'Which is NOT one of the API 570 methods for determining the probable corrosion rate of a new piping system?',
    'Phương án nào KHÔNG phải là cách xác định tốc độ ăn mòn khả dĩ cho hệ thống ống mới theo API 570?',
    ('Assuming the corrosion allowance will be consumed over the design life', 'Giả định dư ăn mòn sẽ bị tiêu hết trong tuổi thọ thiết kế'),
    [('Data from piping in the same or similar service', 'Dữ liệu ống trong dịch vụ giống hoặc tương tự'),
     ('Appropriately placed ultrasonic sensors', 'Cảm biến siêu âm bố trí phù hợp'),
     ('An estimate by a corrosion specialist', 'Ước tính của chuyên gia ăn mòn')],
    'Bốn cách của §7.3: dữ liệu tương tự, cảm biến UT, chuyên gia ăn mòn, dữ liệu công bố.',
    f'{REF} §7.3', bok='I.A · IV')
add('M2.6', 'new-service', 'closed', 1,
    'If it is later determined that an inaccurate corrosion rate was assumed for a new piping system, the rate used in remaining life calculations:',
    'Nếu sau đó phát hiện tốc độ ăn mòn giả định cho hệ thống mới là không chính xác, tốc độ dùng trong tính tuổi thọ còn lại:',
    ('shall be amended to reflect the actual corrosion rate', 'phải được sửa theo tốc độ ăn mòn thực tế'),
    [('may remain unchanged until the next scheduled turnaround', 'có thể giữ nguyên tới kỳ dừng máy kế tiếp'),
     ('shall be doubled for the remainder of the service life', 'phải nhân đôi cho phần tuổi thọ còn lại'),
     ('shall be replaced by the Table 1 maximum interval', 'phải thay bằng chu kỳ tối đa của Table 1')],
    'API 570 §7.3.',
    f'{REF} §7.3', bok='I.A · IV')

# ---------------- M2.7 MAWP khái niệm ----------------
add('M2.7', 'mawp', 'closed', 1,
    'When the MAWP of in-service piping is recalculated, the wall thickness used shall be the actual thickness minus:',
    'Khi tính lại MAWP của ống đang vận hành, chiều dày dùng tính bằng chiều dày thực tế trừ đi:',
    ('twice the estimated corrosion loss before the date of the next inspection', 'hai lần lượng ăn mòn ước tính trước ngày kiểm tra kế tiếp'),
    [('the estimated corrosion loss before the date of the next inspection', 'một lần lượng ăn mòn ước tính trước ngày kiểm tra kế tiếp'),
     ('the original corrosion allowance specified on the design drawings', 'dư ăn mòn ban đầu ghi trên bản vẽ thiết kế'),
     ('the 12.5 % mill under-tolerance plus the original corrosion allowance', 'dung sai âm chế tạo 12,5 % cộng dư ăn mòn ban đầu')],
    'API 570 §7.5: trừ <b>hai lần</b> lượng ăn mòn dự kiến (khái niệm nửa tuổi thọ ăn mòn, Annex C).',
    f'{REF} §7.5', bok='I.C')
add('M2.7', 'mawp', 'closed', 2,
    'For piping of unknown material, MAWP computations may be made assuming:',
    'Với ống không rõ vật liệu, tính MAWP có thể giả định:',
    ('the lowest-grade material and joint efficiency in the applicable code', 'vật liệu cấp thấp nhất và hệ số mối hàn thấp nhất trong code áp dụng'),
    [('the material listed on the original purchase order for the piping', 'vật liệu ghi trên đơn đặt hàng ban đầu của đường ống'),
     ('ASTM A106 Grade B seamless pipe with a joint efficiency of 1.0', 'ống đúc ASTM A106 Grade B với hệ số mối hàn 1,0'),
     ('the average allowable stress of all materials listed in the code', 'ứng suất cho phép trung bình của mọi vật liệu trong code')],
    'API 570 §7.5.',
    f'{REF} §7.5', bok='I.C')
add('M2.7', 'mawp', 'closed', 2,
    'The two MAWP examples in API 570 Annex C illustrate the use of the:',
    'Hai ví dụ tính MAWP ở API 570 Annex C minh hoạ:',
    ('corrosion half-life concept', 'khái niệm nửa tuổi thọ ăn mòn'),
    [('risk-based inspection concept', 'khái niệm kiểm tra dựa trên rủi ro'),
     ('statistical corrosion rate concept', 'khái niệm tốc độ ăn mòn thống kê'),
     ('fitness-for-service Level 2 assessment', 'đánh giá FFS cấp 2')],
    'Annex C: Two Examples of the Calculation of MAWP Illustrating the Use of the Corrosion Half-life Concept.',
    f'{REF} Annex C', bok='I.C')

# ---------------- Câu tính toán (số liệu sinh, đáp án tính bằng Python) ----------------
def calc_lt(ti, ta, yrs, unit='in.', unit_vi='in'):
    lt = (ti - ta) / yrs
    wrong = [(ti - ta) * yrs, (ti - ta) / (yrs + 2), ta / yrs]
    return lt, wrong

CASES_LT = [(0.322, 0.250, 9), (0.500, 0.410, 15), (0.280, 0.226, 6)]
for ti, ta, y in CASES_LT:
    lt = (ti - ta) / y
    add('M2.2', 'cr', 'closed', 1,
        f'A CML had an initial thickness of {fmt(ti)} in. The current reading, {y} years later, is {fmt(ta)} in. The long-term corrosion rate is closest to:',
        f'Một CML có chiều dày ban đầu {vi(ti)} in. Số đo hiện tại sau {y} năm là {vi(ta)} in. Tốc độ ăn mòn dài hạn gần nhất với:',
        (f'{fmt(lt, 4)} in./yr', f'{vi(lt, 4)} in/năm'),
        [(f'{fmt((ti - ta) / (y - 2), 4)} in./yr', f'{vi((ti - ta) / (y - 2), 4)} in/năm'),
         (f'{fmt(ta / y, 4)} in./yr', f'{vi(ta / y, 4)} in/năm'),
         (f'{fmt((ti - ta) / y / 2, 4)} in./yr', f'{vi((ti - ta) / y / 2, 4)} in/năm')],
        f'CR(LT) = ({vi(ti)} − {vi(ta)}) / {y} = {vi(ti - ta, 4)} / {y} = <b>{vi(lt, 4)} in/năm</b>. Nhiễu: chia sai số năm, chia t<sub>actual</sub> cho số năm, chia đôi kết quả.',
        f'{REF} §7.1.2')

for tp, ta, y in [(8.20, 7.45, 5), (6.10, 5.62, 4)]:
    st = (tp - ta) / y
    add('M2.2', 'cr', 'closed', 1,
        f'The previous reading at a CML was {fmt(tp, 2)} mm and the current reading, {y} years later, is {fmt(ta, 2)} mm. The short-term corrosion rate is:',
        f'Số đo trước tại một CML là {vi(tp, 2)} mm, số đo hiện tại sau {y} năm là {vi(ta, 2)} mm. Tốc độ ăn mòn ngắn hạn là:',
        (f'{fmt(st, 3)} mm/yr', f'{vi(st, 3)} mm/năm'),
        [(f'{fmt((tp - ta) * y, 3)} mm/yr', f'{vi((tp - ta) * y, 3)} mm/năm'),
         (f'{fmt(st / 25.4, 4)} mm/yr', f'{vi(st / 25.4, 4)} mm/năm'),
         (f'{fmt((tp - ta) / (y + 1), 3)} mm/yr', f'{vi((tp - ta) / (y + 1), 3)} mm/năm')],
        f'CR(ST) = ({vi(tp, 2)} − {vi(ta, 2)}) / {y} = <b>{vi(st, 3)} mm/năm</b>. Nhiễu: nhân thay vì chia; quy đổi inch không cần thiết; sai số năm.',
        f'{REF} §7.1.2')

for ta, tr, cr in [(0.312, 0.204, 0.012), (0.250, 0.150, 0.008), (9.0, 5.6, 0.25)]:
    u, uv = ('in.', 'in') if ta < 1 else ('mm', 'mm')
    rl = (ta - tr) / cr
    add('M2.3', 'rl', 'closed', 1,
        f't<sub>actual</sub> = {fmt(ta)} {u}, t<sub>required</sub> = {fmt(tr)} {u}, and the governing corrosion rate is {fmt(cr)} {u}/yr. The remaining life is:',
        f't<sub>actual</sub> = {vi(ta)} {uv}, t<sub>required</sub> = {vi(tr)} {uv}, tốc độ ăn mòn dùng để đánh giá là {vi(cr)} {uv}/năm. Tuổi thọ còn lại là:',
        (f'{fmt(rl, 1)} years', f'{vi(rl, 1)} năm'),
        [(f'{fmt(rl / 2, 1)} years', f'{vi(rl / 2, 1)} năm'),
         (f'{fmt(ta / cr, 1)} years', f'{vi(ta / cr, 1)} năm'),
         (f'{fmt(tr / cr, 1)} years', f'{vi(tr / cr, 1)} năm')],
        f'RL = ({vi(ta)} − {vi(tr)}) / {vi(cr)} = <b>{vi(rl, 1)} năm</b>. Nhiễu: lấy ½ RL (đó là giới hạn chu kỳ, không phải RL); quên trừ t<sub>required</sub>; dùng nhầm t<sub>required</sub> làm tử số.',
        f'{REF} §7.2')

# LT vs ST: tuổi thọ ngắn nhất
ti, tp, ta, tr = 0.432, 0.360, 0.330, 0.240
lt, st = (ti - ta) / 14, (tp - ta) / 3
rlL, rlS = (ta - tr) / lt, (ta - tr) / st
add('M2.3', 'rl', 'closed', 3,
    f'CML data: t<sub>initial</sub> = {ti} in. (14 years ago), t<sub>previous</sub> = {tp} in. (3 years ago), t<sub>actual</sub> = {ta} in., t<sub>required</sub> = {tr} in. Comparing LT and ST rates, the shortest remaining life is closest to:',
    f'Dữ liệu CML: t<sub>initial</sub> = {vi(ti)} in (14 năm trước), t<sub>previous</sub> = {vi(tp)} in (3 năm trước), t<sub>actual</sub> = {vi(ta)} in, t<sub>required</sub> = {vi(tr)} in. So sánh LT và ST, tuổi thọ còn lại ngắn nhất gần nhất với:',
    (f'{fmt(min(rlL, rlS), 1)} years', f'{vi(min(rlL, rlS), 1)} năm'),
    [(f'{fmt(max(rlL, rlS), 1)} years', f'{vi(max(rlL, rlS), 1)} năm'),
     (f'{fmt(min(rlL, rlS) / 2, 1)} years', f'{vi(min(rlL, rlS) / 2, 1)} năm'),
     (f'{fmt((ta - tr) / ((lt + st) / 2), 1)} years', f'{vi((ta - tr) / ((lt + st) / 2), 1)} năm')],
    f'CR(LT) = ({vi(ti)} − {vi(ta)})/14 = {vi(lt, 5)} in/năm → RL = {vi(rlL, 1)} năm. CR(ST) = ({vi(tp)} − {vi(ta)})/3 = {vi(st, 5)} in/năm → RL = {vi(rlS, 1)} năm. Tuổi thọ ngắn nhất: <b>{vi(min(rlL, rlS), 1)} năm</b> (theo {"ST" if rlS < rlL else "LT"}).',
    f'{REF} §7.1.2, §7.2')

# Chu kỳ đo chiều dày
TAB = {1: 5, 2: 10, 3: 10}
for cls, rl in [(2, 13.0), (1, 16.0), (3, 26.0), (2, 3.5), (1, 2.4), (3, 7.0)]:
    if rl < 4:
        ans = min(rl, 2.0)
        why = f'RL = {vi(rl, 1)} năm &lt; 4 năm → được dùng toàn bộ RL nhưng tối đa 2 năm → <b>{vi(ans, 1)} năm</b>. (½ RL = {vi(rl / 2, 2)} năm cũng là một lựa chọn bảo thủ hơn, nhưng câu hỏi hỏi chu kỳ tối đa được phép.)'
        ds = [rl / 2, rl, TAB[cls]] if rl > 2 else [rl / 2, 1.0, TAB[cls]]
    else:
        ans = min(rl / 2, TAB[cls])
        why = f'½ RL = {vi(rl / 2, 2)} năm; Table 1 Class {cls} = {TAB[cls]} năm → lấy nhỏ hơn: <b>{vi(ans, 2)} năm</b>.'
        ds = [max(rl / 2, TAB[cls]), rl, TAB[cls] / 2]
    ds = [d for d in ds if abs(d - ans) > 1e-6]
    while len(ds) < 3:
        ds.append(ans + len(ds) + 1)
    add('M2.4', 'interval', 'closed', 2,
        f'A Class {cls} piping circuit has a calculated remaining life of {fmt(rl, 1)} years (no RBI). The maximum interval for the next thickness measurement is:',
        f'Mạch ống Class {cls} có tuổi thọ còn lại tính được {vi(rl, 1)} năm (không dùng RBI). Chu kỳ tối đa cho lần đo chiều dày tiếp theo là:',
        (f'{fmt(ans, 2)} years', f'{vi(ans, 2)} năm'),
        [(f'{fmt(d, 2)} years', f'{vi(d, 2)} năm') for d in ds[:3]],
        why, f'{REF} §6.3.3, Table 1')

# MAWP ống ăn mòn (open-book: cần công thức)
for D, S, E, ta, cr, n in [(10.75, 20000, 1.0, 0.340, 0.010, 5), (6.625, 17100, 0.85, 0.250, 0.006, 4), (12.75, 20000, 1.0, 0.375, 0.012, 6)]:
    t = ta - 2 * cr * n
    p = 2 * S * E * t / D
    p1 = 2 * S * E * (ta - cr * n) / D
    p0 = 2 * S * E * ta / D
    pnoE = 2 * S * t / D
    if E == 1.0:
        pnoE = 2 * S * E * t / (D - 2 * t)  # dùng đường kính trong
        wrong3 = ('dùng đường kính trong thay cho D', pnoE)
    else:
        wrong3 = ('bỏ sót E', pnoE)
    add('M2.7', 'mawp', 'open', 3,
        f'Pipe OD = {D} in., S = {S:,} psi, E = {E}. Current thickness {ta} in., corrosion rate {cr} in./yr, next inspection in {n} years. Using MAWP = 2SEt/D and the API 570 method for corroded thickness, the MAWP is closest to:',
        f'Ống OD = {vi(D, 3)} in, S = {S} psi, E = {vi(E, 2)}. Chiều dày hiện tại {vi(ta)} in, tốc độ ăn mòn {vi(cr)} in/năm, kiểm tra kế tiếp sau {n} năm. Dùng MAWP = 2SEt/D và cách tính chiều dày ăn mòn của API 570, MAWP gần nhất với:',
        (f'{p:,.0f} psig', f'{p:.0f} psig'),
        [(f'{p1:,.0f} psig', f'{p1:.0f} psig'), (f'{p0:,.0f} psig', f'{p0:.0f} psig'), (f'{wrong3[1]:,.0f} psig', f'{wrong3[1]:.0f} psig')],
        f't = {vi(ta)} − 2 × {vi(cr)} × {n} = <b>{vi(t, 4)} in</b>; MAWP = 2 × {S} × {vi(E, 2)} × {vi(t, 4)} / {vi(D, 3)} ≈ <b>{p:.0f} psig</b>. Nhiễu: trừ một lần lượng ăn mòn ({p1:.0f}); không trừ ăn mòn ({p0:.0f}); {wrong3[0]} ({wrong3[1]:.0f}).',
        f'{REF} §7.5, Annex C; ASME B31.3 §304.1.2', bok='I.C')

# Kỳ kiểm tra dài nhất còn giữ được áp suất
D, S, E, ta, cr, P = 8.625, 20000, 1.0, 0.300, 0.010, 1000
tP = P * D / (2 * S * E)
nmax = (ta - tP) / (2 * cr)
add('M2.7', 'mawp', 'open', 3,
    f'NPS 8 pipe (OD 8.625 in.), S = 20,000 psi, E = 1.0, current thickness {ta} in., corrosion rate {cr} in./yr. Using MAWP = 2SEt/D with the API 570 corroded-thickness rule, the longest interval to the next inspection that still allows {P:,} psig is closest to:',
    f'Ống NPS 8 (OD 8,625 in), S = 20000 psi, E = 1,0, chiều dày hiện tại {vi(ta)} in, tốc độ ăn mòn {vi(cr)} in/năm. Dùng MAWP = 2SEt/D với quy tắc chiều dày ăn mòn của API 570, kỳ kiểm tra dài nhất còn giữ được {P} psig gần nhất với:',
    (f'{nmax:.1f} years', f'{vi(nmax, 1)} năm'),
    [(f'{2 * nmax:.1f} years', f'{vi(2 * nmax, 1)} năm'), (f'{nmax / 2:.1f} years', f'{vi(nmax / 2, 1)} năm'), (f'{(ta - tP) / cr / 3:.1f} years', f'{vi((ta - tP) / cr / 3, 1)} năm')],
    f't cần = PD/(2SE) = {P} × 8,625 / 40000 = {vi(tP, 4)} in. Điều kiện: {vi(ta)} − 2 × {vi(cr)} × n ≥ {vi(tP, 4)} → n ≤ ({vi(ta)} − {vi(tP, 4)}) / {vi(2 * cr)} = <b>{vi(nmax, 1)} năm</b>. Nhiễu: quên hệ số 2 ({vi(2 * nmax, 1)}).',
    f'{REF} §7.5', bok='I.C')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(Q, f, ensure_ascii=False, indent=1)
from collections import Counter
print(len(Q), 'câu; vị trí đáp án', Counter(q['answer'][0] for q in Q), '; theo bài', Counter(q['lesson'] for q in Q))
