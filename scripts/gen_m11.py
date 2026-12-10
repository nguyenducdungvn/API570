#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M11 (API RP 576 5th Ed. 2024 §5, 6.1–6.5, 7 + API RP 578 4th Ed. 2023) -> content/certs/api570/questions/M11.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m11.py
"""
import json, os, random

random.seed(5711)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M11.json')
Q = []
R = "API RP 576-2024"
R8 = "API RP 578-2023"


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='V', verify=False):
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    assert len(set(o[0] for o in opts)) == 4, stem
    Q.append({'id': f'M11-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': verify})


def same(x):
    return (x, x)


def q(lesson, topic, stem, stem_vi, c, d, ex, ref, book='open', diff=1, v=False):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R} {ref}', book=book, diff=diff, verify=v)





def q8(lesson, topic, stem, stem_vi, c, d, ex, ref, book='open', diff=1, v=False):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R8} {ref}', book=book, diff=diff, verify=v)


# ---------- M11.1 RP 576 §5 nguyên nhân hoạt động sai ----------
q('M11.1', 'corr', 'According to RP 576, what is a basic cause of many difficulties encountered with PRDs?', 'Theo RP 576, nguyên nhân cơ bản của nhiều trục trặc PRD là gì?',
  same('corrosion'), [same('overpressure'), same('vibration'), same('operator error')], '5.1: ăn mòn là nguyên nhân cơ bản.', '5.1', book='closed')
q('M11.1', 'corr', 'When process or operating conditions change, RP 576 says the evaluation should include:', 'Khi điều kiện vận hành thay đổi, RP 576 nói phải đánh giá:',
  ('the corrosion potential of the relief valve', 'khả năng ăn mòn của van xả áp'), [('the paint color of the relief valve', 'màu sơn của van'), ('only the relief valve set pressure', 'chỉ áp đặt của van'), ('only the size and routing of the outlet discharge header', 'chỉ cỡ và hướng đi của ống góp xả')], '5.1.', '5.1')
q('M11.1', 'corr', 'Which component helps keep foreign particles away from the guiding surfaces of a PRV?', 'Chi tiết nào giúp giữ hạt lạ xa bề mặt dẫn hướng của PRV?',
  same('a bellows'), [same('a lifting lever'), same('a test gag'), same('a blowdown ring')], '5.1: ống xếp giữ hạt lạ xa bề mặt dẫn hướng.', '5.1', diff=2)
q('M11.1', 'corr', 'A leaking PRV contributes to corrosion of its moving parts because:', 'PRV bị rò làm ăn mòn chi tiết chuyển động vì:',
  ('fluid circulates in the upper parts of the valve', 'môi chất lưu thông lên phần trên của van'), [('the spring is cooled below the dew point', 'lò xo bị làm lạnh dưới điểm sương'), ('the set pressure rises with each leak', 'áp đặt tăng sau mỗi lần rò'), ('the bonnet becomes pressurized above its rated backpressure', 'nắp chịu áp vượt định mức áp ngược')], '5.1.', '5.1', diff=2)
q('M11.1', 'corr', 'Which is NOT listed by RP 576 as a cause of bellows fatigue failure?', 'Điều nào KHÔNG được RP 576 nêu là nguyên nhân mỏi ống xếp?',
  ('low set pressure', 'áp đặt thấp'), [('valve chatter', 'rung đập van'), ('excessive backpressure', 'áp ngược quá mức'), ('SCC and/or pitting', 'SCC và/hoặc rỗ')], '5.1: chatter, áp ngược quá mức, SCC/rỗ.', '5.1', diff=2)
q('M11.1', 'corr', 'Bellows material selection should consider:', 'Chọn vật liệu ống xếp phải xét:',
  ('both the discharge header fluid and the atmosphere', 'cả môi chất ống góp xả và khí quyển'), [('only the process fluid present at the valve inlet nozzle', 'chỉ môi chất có tại ống phun đầu vào van'), ('only the spring material', 'chỉ vật liệu lò xo'), ('only the ambient temperature', 'chỉ nhiệt độ môi trường')], '5.1.', '5.1', diff=2)
q('M11.1', 'corr', 'A device that can be installed on the inlet and/or outlet of a PRV to protect valve internals from corrosion is:', 'Thiết bị lắp ở đầu vào và/hoặc đầu ra PRV để bảo vệ chi tiết trong khỏi ăn mòn là:',
  same('a rupture disk'), [same('a snubber'), same('a car seal'), same('a restricted lift device')], '5.1: đĩa nổ trước/sau PRV.', '5.1', book='closed')
q('M11.1', 'corr', 'A limitation of using O-ring or resilient seats to stop seat leakage is that:', 'Hạn chế của O-ring hoặc đế mềm chống rò là:',
  ('elastomers have limited life due to temperature, chemicals, aging or swelling', 'elastome có tuổi thọ giới hạn do nhiệt, hoá chất, lão hoá, trương nở'), [('they cannot be used on any spring-loaded valve design, regardless of the service conditions', 'không dùng được cho bất kỳ van lò xo nào, bất kể điều kiện dịch vụ'), ('they always raise the set pressure by 10 %', 'luôn làm tăng áp đặt 10 %'), ('they are prohibited by ASME Section XIII', 'bị ASME Section XIII cấm')], '5.1.', '5.1', diff=2)
q('M11.1', 'seat', 'To prevent leakage, the flatness of metal seating surfaces should be maintained to about:', 'Để tránh rò, độ phẳng mặt tựa kim loại nên đạt khoảng:',
  same('three light bands'), [same('three thousandths of an inch'), same('one light band'), same('ten light bands')], '5.2: ~ba vân quang theo nhà sản xuất (API 527).', '5.2', diff=2)
q('M11.1', 'seat', 'Chatter caused by high inlet pressure drop happens because:', 'Rung đập do tổn thất áp đầu vào lớn xảy ra vì:',
  ('once flow starts, pressure under the disc falls and the valve closes, then reopens', 'khi có dòng, áp dưới đĩa tụt nên van đóng, rồi lại mở'), [('the spring heats up from the flowing fluid and loses its force permanently over time', 'lò xo bị dòng làm nóng và mất lực vĩnh viễn theo thời gian'), ('backpressure lifts the disc off the seat', 'áp ngược nâng đĩa khỏi đế'), ('the bellows vent is plugged and pressurizes the bonnet', 'lỗ thông ống xếp tắc làm tăng áp nắp')], '5.2 c); xem API 520 Part II.', '5.2', diff=2)
q('M11.1', 'seat', 'Erosion of seating surfaces caused by leakage past the seat is often called:', 'Xói mòn mặt tựa do rò qua đế thường được gọi là:',
  same('wire drawing'), [same('galling'), same('simmer'), same('flutter')], '5.2 e).', '5.2', book='closed')
q('M11.1', 'seat', 'Springs and spring washers of a PRV should be:', 'Lò xo và đĩa đệm lò xo của PRV nên:',
  ('kept together as an assembly during the life of the spring', 'giữ theo bộ trong suốt đời lò xo'), [('replaced separately at every overhaul to restore the spring rate', 'thay riêng mỗi lần đại tu để phục hồi độ cứng lò xo'), ('interchanged between valves of the same size', 'đổi lẫn giữa các van cùng cỡ'), ('lubricated with heavy grease before assembly', 'bôi mỡ đặc trước khi lắp')], '5.2 e).', '5.2', diff=2)
q('M11.1', 'seat', 'Severe oversizing of a PRV for its actual relief loads tends to cause:', 'PRV quá cỡ nhiều so với tải xả thực thường gây:',
  ('cycling with disc and nozzle seat damage', 'đóng mở liên tục, hỏng mặt tựa đĩa và ống phun'), [('a lower set pressure only', 'chỉ làm giảm áp đặt'), ('spring stress corrosion cracking', 'nứt ăn mòn ứng suất lò xo'), ('higher relieving capacity with no harmful side effects', 'tăng lưu lượng xả, không có tác hại')], '5.2 g).', '5.2')
q('M11.1', 'seat', 'Which is a cause of seat damage listed in RP 576?', 'Điều nào là nguyên nhân hỏng mặt tựa nêu trong RP 576?',
  ('venting liquids across vapor PRVs', 'xả lỏng qua PRV thiết kế cho hơi'), [('installing the valve vertically', 'lắp van thẳng đứng'), ('using a balanced bellows design', 'dùng thiết kế ống xếp cân bằng'), ('sealing the inlet and outlet block valves open', 'niêm van chặn vào, ra ở vị trí mở')], '5.2 h).', '5.2', diff=2)
q('M11.1', 'spring', 'A weakened PRV spring typically results in:', 'Lò xo PRV yếu đi thường dẫn tới:',
  ('a lower set pressure and possible premature opening', 'áp đặt giảm, có thể mở sớm'), [('a higher set pressure and later opening than intended', 'áp đặt tăng, mở muộn hơn dự định'), ('no change in set pressure', 'không đổi áp đặt'), ('complete failure to open', 'hoàn toàn không mở')], '5.3.', '5.3', book='closed')
q('M11.1', 'spring', 'A complete break of a PRV spring causes:', 'Lò xo PRV gãy hoàn toàn gây:',
  same('uncontrolled valve opening'), [same('the valve to remain shut'), same('a slight rise in set pressure'), same('no change in operation')], '5.3.', '5.3', book='closed')
q('M11.1', 'spring', 'According to RP 576, failed springs are almost always caused by:', 'Theo RP 576, lò xo hỏng gần như luôn do:',
  same('corrosion'), [same('overloading during testing'), same('manufacturing defects'), same('incorrect installation')], '5.3: ăn mòn bề mặt và SCC.', '5.3', book='closed')
q('M11.1', 'spring', 'A frequent cause of stress corrosion cracking of PRV springs in refineries is:', 'Nguyên nhân thường gặp gây SCC lò xo PRV trong nhà máy lọc dầu:',
  same('hydrogen sulfide (H2S)'), [same('nitrogen'), same('caustic soda only'), same('steam condensate')], '5.3: H2S; xem NACE MR0175, MR0103.', '5.3')
q('M11.1', 'spring', 'Which is NOT a preventive action for spring corrosion in RP 576?', 'Điều nào KHÔNG phải biện pháp chống ăn mòn lò xo trong RP 576?',
  ('increasing the spring set compression above the design', 'nén lò xo vượt thiết kế'), [('using a spring material that resists the corrosive agent involved', 'dùng vật liệu lò xo chịu được tác nhân ăn mòn'), ('isolating the spring with a bellows', 'cách ly lò xo bằng ống xếp'), ('using a corrosion-resistant spring coating', 'dùng lớp phủ chống ăn mòn cho lò xo')], '5.3.', '5.3', diff=2)
q('M11.1', 'set', 'Generally, direct-acting spring-loaded valves should be set:', 'Thường thì van lò xo tác động trực tiếp nên được chỉnh:',
  ('in the maintenance shop on a test block', 'ở xưởng bảo dưỡng trên khối thử'), [('in place on the protected equipment', 'tại chỗ trên thiết bị'), ('by the operator using the lifting lever', 'bởi vận hành bằng cần nâng'), ('only at the manufacturer', 'chỉ tại nhà sản xuất')], '5.4.', '5.4', book='closed')
q('M11.1', 'set', 'A PRV in steam service should normally be set using:', 'PRV dịch vụ hơi nước thường được chỉnh bằng:',
  same('steam'), [same('water'), same('nitrogen'), same('hydraulic oil')], '5.4: khí → khí; hơi → hơi; lỏng → nước.', '5.4', book='closed')
q('M11.1', 'set', 'A PRV in liquid service should be set using:', 'PRV dịch vụ lỏng nên được chỉnh bằng:',
  ('water or another suitable liquid', 'nước hoặc chất lỏng phù hợp'), [('air or inert gas', 'không khí hoặc khí trơ'), ('superheated steam', 'hơi quá nhiệt'), ('any medium, provided a correction is applied', 'bất kỳ môi chất nào, miễn có hiệu chỉnh')], '5.4.', '5.4')
q('M11.1', 'set', 'Pressure gauges used for PRV setting should be calibrated:', 'Đồng hồ dùng chỉnh PRV phải hiệu chuẩn:',
  ('at least annually on a calibrated deadweight tester', 'ít nhất hằng năm trên máy chuẩn quả cân đã hiệu chuẩn'), [('every 5 years by comparison against another shop gauge', 'mỗi 5 năm so với một đồng hồ khác của xưởng'), ('only when a valve fails', 'chỉ khi van trượt'), ('monthly against the plant DCS', 'hằng tháng so với DCS')], '5.4.', '5.4', book='closed')
q('M11.1', 'set', 'The test gauge range should be chosen so that the required set pressure falls:', 'Chọn dải đồng hồ thử sao cho áp đặt nằm:',
  ('within the middle third of the gauge range', 'trong một phần ba giữa dải đồng hồ'), [('at the top of the gauge range', 'ở đỉnh dải đồng hồ'), ('in the lowest quarter of the gauge range for best resolution', 'trong 1/4 dưới cùng của dải để đọc rõ nhất'), ('exactly at the gauge midpoint only', 'chỉ đúng điểm giữa')], '5.4.', '5.4', book='closed')
for spv in [150, 400, 60]:
    q('M11.1', 'set', f'Which test gauge range (0 to maximum) is acceptable for setting a PRV at {spv} psig, using the middle-third rule?',
      f'Dải đồng hồ (0 tới tối đa) nào chấp nhận được để chỉnh PRV {spv} psig theo quy tắc một phần ba giữa?',
      same(f'0–{2 * spv} psig'), [same(f'0–{int(spv * 1.2)} psig'), same(f'0–{4 * spv} psig'), same(f'0–{5 * spv} psig')],
      f'5.4: áp đặt phải trong 1/3 giữa → dải tối đa từ 1,5 tới 3 lần áp đặt ({int(1.5 * spv)}–{3 * spv} psig).', '5.4', diff=2)
q('M11.1', 'set', 'Snubbers on test pressure gauges are generally:', 'Bộ giảm chấn trên đồng hồ thử nói chung:',
  ('not recommended, because they clog and cause pressure lag', 'không khuyến nghị vì dễ tắc, gây trễ áp'), [('required on all test blocks', 'bắt buộc trên mọi khối thử'), ('required only for steam testing', 'chỉ bắt buộc khi thử hơi'), ('recommended to protect the gauge from pressure surges during popping', 'khuyến nghị để bảo vệ đồng hồ khỏi xung áp khi van bật')], '5.4.', '5.4', diff=2)
q('M11.1', 'set', 'Why is it usually impractical to set a specific blowdown on a shop test block?', 'Vì sao thường không thể đặt blowdown chính xác trên khối thử ở xưởng?',
  ('test facilities lack the volume and flow capacity to fully cycle the valve', 'bàn thử thiếu thể tích và lưu lượng để van đóng mở hoàn toàn'), [('blowdown is fixed by the spring design and cannot be changed in the repair shop', 'blowdown do thiết kế lò xo cố định, không đổi được ở xưởng sửa'), ('shop gauges cannot read below set pressure', 'đồng hồ xưởng không đọc dưới áp đặt'), ('blowdown rings are only used on pilot valves', 'vòng blowdown chỉ có ở van phụ')], '5.4.', '5.4', diff=2)
q('M11.1', 'set', 'Insufficient surge volume on a test stand may result in:', 'Thể tích bình thử không đủ có thể gây:',
  ('no distinct pop and an incorrect set pressure', 'không bật rõ, áp đặt sai'), [('a permanently weakened spring and lower set pressure', 'lò xo yếu vĩnh viễn, áp đặt giảm'), ('bellows collapse', 'ống xếp bẹp'), ('a higher blowdown setting', 'blowdown cao hơn')], '5.4.', '5.4', diff=2)
q('M11.1', 'foul', 'In monomer service, PRVs and connected piping may plug because of:', 'Trong dịch vụ monome, PRV và ống nối có thể tắc do:',
  same('polymer formation'), [same('hydrogen blistering'), same('graphitization'), same('chloride pitting')], '5.5.', '5.5')
q('M11.1', 'gall', 'When galling is not due to corrosion or foreign particles, it is often caused by:', 'Khi kẹt xước không do ăn mòn hay hạt lạ, thường do:',
  ('chatter or flutter from improper inlet/outlet piping or oversizing', 'rung đập do ống vào/ra sai hoặc van quá cỡ'), [('operating pressure kept far too low compared with the valve set pressure', 'áp vận hành quá thấp so với áp đặt van'), ('using a balanced bellows', 'dùng ống xếp cân bằng'), ('setting the valve with steam', 'chỉnh van bằng hơi')], '5.6.', '5.6', diff=2)
q('M11.1', 'mat', 'RP 576 gives which as an example of misapplication of materials?', 'RP 576 nêu ví dụ nào về dùng sai vật liệu?',
  ('H2S attack on a carbon steel spring', 'H2S tấn công lò xo thép cacbon'), [('Alloy 400 trim in sour gas', 'chi tiết Alloy 400 trong khí chua'), ('stainless steel bellows used in cooling water service', 'ống xếp inox dùng trong nước làm mát'), ('Stellite seats in steam', 'đế Stellite trong hơi')], '5.7: H2S với lò xo thép cacbon; clorua với đĩa 18Cr-8Ni.', '5.7', diff=2)
q('M11.1', 'mat', 'When service shows a selected valve material is unsuitable, RP 576 recommends:', 'Khi thấy vật liệu van không phù hợp dịch vụ, RP 576 khuyên:',
  ('a system review of PRD materials to find other unsuitable materials', 'rà soát toàn hệ thống PRD tìm vật liệu không phù hợp khác'), [('replacing only that one valve', 'chỉ thay van đó'), ('doubling the test interval for that valve to reduce handling damage', 'gấp đôi chu kỳ thử van đó để giảm hư hỏng do cầm nắm'), ('removing the PRD and using a rupture disk', 'tháo PRD, dùng đĩa nổ thay')], '5.7.', '5.7')
q('M11.1', 'id', 'Some owner-operators help ensure PRDs go back to the right location by:', 'Một số chủ sở hữu đảm bảo PRD lắp đúng vị trí bằng cách:',
  ('stamping the device numbers on the mating pipe flanges', 'đóng số thiết bị lên mặt bích ống nối'), [('painting all PRVs the same color', 'sơn mọi PRV cùng màu'), ('welding the valves to the piping so they cannot be swapped', 'hàn van vào ống để không thể đổi lẫn'), ('removing manufacturer nameplates', 'tháo biển tên nhà sản xuất')], '5.8.', '5.8', diff=2)
q('M11.1', 'hand', 'PRVs, especially large and low-set-pressure valves, should be shipped:', 'PRV, nhất là van lớn và áp đặt thấp, nên được vận chuyển:',
  ('braced in an upright position', 'chằng ở tư thế đứng'), [('lying on their side to lower the center of gravity', 'nằm ngang cho thấp trọng tâm'), ('with the lifting lever wired open', 'với cần nâng buộc ở vị trí mở'), ('without covers to allow drying', 'không bịt để khô')], '5.9.', '5.9', book='closed')
q('M11.1', 'hand', 'Wires used to secure lifting levers during transport must be:', 'Dây buộc cần nâng khi vận chuyển phải được:',
  ('removed before installation', 'tháo trước khi lắp'), [('left in place to prevent tampering', 'để nguyên chống can thiệp'), ('replaced with car seals', 'thay bằng niêm chì'), ('painted red for identification', 'sơn đỏ để nhận biết')], '5.9.', '5.9', book='closed')
q('M11.1', 'hand', 'Which PRVs are required to be vertically mounted?', 'PRV nào bắt buộc lắp thẳng đứng?',
  same('ASME Section I valves'), [same('API 2000 tank vents only'), same('pilot-operated valves only'), same('liquid relief valves only')], '5.9: van Section I bắt buộc lắp đứng; các PRV khác nên lắp đứng.', '5.9', diff=2)
q('M11.1', 'hand', 'Once a rupture disk has been removed from its holder, it should:', 'Khi đã tháo đĩa nổ khỏi giá đỡ thì:',
  ('not be reinstalled', 'không được lắp lại'), [('be reinstalled with a new gasket', 'lắp lại với gioăng mới'), ('be reinstalled in reverse', 'lắp lại theo chiều ngược'), ('be pressure tested and reused', 'thử áp rồi dùng lại')], '5.9: vết in trên đĩa → nổ sớm.', '5.9', book='closed')
q('M11.1', 'hand', 'Some reverse-acting rupture disks installed upside down will:', 'Một số đĩa nổ nghịch lắp ngược chiều sẽ:',
  ('open at a significantly higher burst pressure', 'nổ ở áp cao hơn nhiều'), [('open at a significantly lower burst pressure than marked', 'nổ ở áp thấp hơn nhiều so với nhãn'), ('never open under any pressure', 'không bao giờ nổ'), ('behave exactly the same', 'hoạt động y hệt')], '5.9 a).', '5.9', diff=2)
q('M11.1', 'hand', 'The marked burst pressure of a rupture disk:', 'Áp nổ ghi nhãn của đĩa nổ:',
  ('may differ from the specified pressure but must be within the manufacturing design range', 'có thể khác áp chỉ định nhưng phải trong dải chế tạo'), [('must always equal the specified burst pressure exactly, with zero tolerance', 'luôn bằng đúng áp nổ chỉ định, không dung sai'), ('must be at least 10 % above the MAWP', 'phải cao hơn MAWP ít nhất 10 %'), ('is not affected by temperature', 'không phụ thuộc nhiệt độ')], '5.9 d).', '5.9', diff=3)
q('M11.1', 'hand', 'Why should the surface of a rupture disk not be touched?', 'Vì sao không được chạm vào bề mặt đĩa nổ?',
  ('it could cause localized corrosion and premature failure', 'có thể gây ăn mòn cục bộ, nổ sớm'), [('it magnetizes the disk', 'làm nhiễm từ đĩa'), ('it can shift the disk orientation in the holder', 'có thể làm lệch chiều đĩa trong giá đỡ'), ('it voids the ASME stamp', 'làm mất dấu ASME')], '5.9 e).', '5.9')
q('M11.1', 'diff', 'The differential between operating pressure and set pressure:', 'Khoảng chênh giữa áp vận hành và áp đặt:',
  ('provides seat loading to keep the PRV tightly closed', 'tạo lực ép đế giữ PRV đóng kín'), [('determines the relieving capacity', 'quyết định lưu lượng xả'), ('sets the blowdown automatically', 'tự đặt blowdown'), ('is not important for metal-seated valves in clean service', 'không quan trọng với van đế kim loại ở dịch vụ sạch')], '5.10.', '5.10')
q('M11.1', 'test', 'When hydrostatically testing PRV inlet/outlet piping, RP 576 requires:', 'Khi thử thuỷ lực ống vào/ra của PRV, RP 576 yêu cầu:',
  ('blinds to be installed', 'lắp bích mù'), [('the PRV to be gagged', 'chặn PRV bằng gag'), ('the spring to be removed', 'tháo lò xo'), ('the set pressure to be raised', 'tăng áp đặt')], '5.11: nếu không, bẩn, hỏng ống xếp, dome, quá áp phía xả.', '5.11', book='closed')
q('M11.1', 'test', 'Without blinds during a piping hydrotest, the bellows of a balanced PRV may be damaged by:', 'Không lắp bích mù khi thử thuỷ lực, ống xếp van cân bằng có thể hỏng do:',
  same('excessive backpressure'), [same('thermal shock'), same('chloride pitting'), same('creep')], '5.11 b).', '5.11', diff=2)

# ---------- M11.2 RP 576 6.1–6.4.2 ----------
q('M11.2', 'resp', 'Under RP 576, specifying test intervals and determining allowable pressure settings are typical duties of:', 'Theo RP 576, quy định chu kỳ thử và xác định áp đặt cho phép là nhiệm vụ điển hình của:',
  ('engineering and/or inspection personnel', 'nhân sự kỹ thuật và/hoặc kiểm tra'), [('maintenance personnel', 'nhân sự bảo dưỡng'), ('the valve manufacturer and its authorized repair shop only', 'chỉ nhà sản xuất van và xưởng sửa được uỷ quyền'), ('the purchasing department', 'phòng mua hàng')], '6.1.', '6.1', book='closed')
q('M11.2', 'resp', 'Checking that block valves are locked or sealed in the correct position is listed as a duty of:', 'Kiểm van chặn khoá/niêm đúng vị trí là nhiệm vụ của:',
  ('operations and/or inspection personnel', 'vận hành và/hoặc kiểm tra'), [('the authorized valve repair shop personnel only', 'chỉ nhân sự xưởng sửa van được uỷ quyền'), ('the jurisdiction', 'cơ quan quản lý'), ('purchasing personnel', 'nhân sự mua hàng')], '6.1.', '6.1', diff=2)
q('M11.2', 'resp', 'Attaching identification tags after repair and testing is typically a duty of:', 'Gắn thẻ nhận dạng sau sửa và thử thường là nhiệm vụ của:',
  same('maintenance personnel'), [same('operations personnel'), same('process engineers'), same('the insurer')], '6.1.', '6.1', diff=2)
q('M11.2', 'resp', 'Profile radiography of PRD inlet and outlet piping looking for corrosion and fouling is listed under the duties of:', 'Chụp profile ống vào/ra PRD tìm ăn mòn, bẩn thuộc nhiệm vụ của:',
  ('engineering and/or inspection', 'kỹ thuật và/hoặc kiểm tra'), [('maintenance only', 'chỉ bảo dưỡng'), ('the valve manufacturer', 'nhà sản xuất van'), ('operations only', 'chỉ vận hành')], '6.1 j).', '6.1', diff=2)
q('M11.2', 'hist', 'Which history item is especially important when RBI is used to set PRD intervals?', 'Thông tin lịch sử nào đặc biệt quan trọng khi dùng RBI đặt chu kỳ PRD?',
  ('overpressure demand rate and in-service leakage history', 'tần suất yêu cầu xả và lịch sử rò khi vận hành'), [('the color of the identification tag', 'màu thẻ nhận dạng'), ('the name of the last repair mechanic', 'tên thợ sửa gần nhất'), ('the purchase price and supplier of the valve', 'giá mua và nhà cung cấp van')], '6.2.', '6.2', diff=2)
q('M11.2', 'hist', 'Why does evaluation of PRD leakage often rely on actual in-service history?', 'Vì sao đánh giá rò PRD thường dựa vào lịch sử vận hành thực?',
  ('bench test results can be overly conservative', 'kết quả thử trên bàn có thể quá bảo thủ'), [('bench tests cannot detect any leakage', 'thử trên bàn không phát hiện được rò'), ('API 527 prohibits bench leak testing', 'API 527 cấm thử rò trên bàn'), ('in-service leakage is never recorded by operations', 'vận hành không bao giờ ghi lại rò')], '6.2.', '6.2', diff=2)
q('M11.2', 'why', 'The principal reason for inspecting PRDs is to:', 'Lý do chính để kiểm tra PRD là:',
  ('provide an acceptable level of confidence that they will protect the equipment', 'tạo mức tin cậy chấp nhận được rằng chúng sẽ bảo vệ thiết bị'), [('meet the insurance company inspection schedule and nothing more', 'chỉ đáp ứng lịch kiểm tra của công ty bảo hiểm'), ('reduce maintenance costs', 'giảm chi phí bảo dưỡng'), ('recalibrate the plant pressure gauges', 'hiệu chuẩn lại đồng hồ nhà máy')], '6.3.', '6.3', book='closed')
q('M11.2', 'why', 'Hazards such as operational upsets and external fires that PRDs protect against are discussed in:', 'Các mối nguy như sự cố vận hành, cháy ngoài mà PRD bảo vệ được nêu trong:',
  same('API 521'), [same('API 527'), same('API 2000'), same('API 585')], '6.3.', '6.3', diff=2)
q('M11.2', 'meth', 'Which is one of the three general inspection/testing methods for PRDs in RP 576?', 'Đâu là một trong ba phương pháp kiểm tra/thử chung cho PRD trong RP 576?',
  same('on-stream set point verification'), [same('acoustic emission of the vessel'), same('hydrotest of the PRD inlet'), same('replica metallography')], '6.4.1: mắt khi chạy, xác minh áp đặt khi chạy, xưởng.', '6.4.1', book='closed')
q('M11.2', 'vis', 'During an on-stream visual inspection, the inspector should NOT:', 'Khi kiểm bằng mắt lúc đang chạy, người kiểm KHÔNG được:',
  ('operate the lifting lever', 'thao tác cần nâng'), [('check that seals are intact', 'kiểm niêm còn nguyên'), ('check the bellows vent', 'kiểm lỗ thông ống xếp'), ('check the test date on the tag', 'kiểm ngày thử trên thẻ')], '6.4.2.1 o): cảnh báo không thao tác cần nâng.', '6.4.2.1', book='closed')
q('M11.2', 'vis', 'Bellows vents on balanced PRVs should be:', 'Lỗ thông ống xếp của PRV cân bằng phải:',
  ('open, clear and referenced to atmospheric pressure', 'mở, thông và thông với khí quyển'), [('plugged to prevent leakage', 'bịt kín để tránh rò'), ('connected to the closed discharge header', 'nối vào ống góp xả'), ('pressurized with nitrogen', 'nạp áp nitơ')], '6.4.2.1 g).', '6.4.2.1')
q('M11.2', 'vis', 'If a pressure gauge is installed between a rupture disk and a PRV, the inspector should verify:', 'Nếu có đồng hồ giữa đĩa nổ và PRV, người kiểm phải xác nhận:',
  ('there is no pressure buildup between the disk and the valve', 'không có áp tích tụ giữa đĩa và van'), [('the gauge reads the set pressure', 'đồng hồ chỉ đúng áp đặt'), ('the gauge is isolated from the cavity by a closed root valve', 'đồng hồ bị cô lập khỏi khoang bằng van gốc đóng'), ('the gauge reads at least 50 % of set', 'đồng hồ chỉ ít nhất 50 % áp đặt')], '6.4.2.1 q).', '6.4.2.1', diff=2)
q('M11.2', 'vis', 'Devices used to confirm block valves under PRVs are in the proper position include:', 'Thiết bị xác nhận van chặn dưới PRV đúng vị trí gồm:',
  ('car seals, chains and padlocks, or locking bands', 'niêm chì, xích và khoá, dây khoá nhựa'), [('gags and test clamps installed on the valve bonnet cap', 'gag và kẹp thử lắp trên nắp chụp van'), ('restricted lift devices', 'thiết bị hạn chế hành trình'), ('pressure snubbers', 'bộ giảm chấn áp')], '6.4.2.1 h).', '6.4.2.1')
q('M11.2', 'vis', 'Detecting a PRV leaking past its seat while on-stream may be aided by:', 'Phát hiện PRV rò qua đế khi đang chạy có thể nhờ:',
  ('acoustic methods or infrared thermography', 'phương pháp âm học hoặc ảnh nhiệt hồng ngoại'), [('magnetic particle testing', 'kiểm từ tính'), ('hardness testing of the valve body and bonnet', 'đo độ cứng thân và nắp van'), ('PMI of the bonnet', 'PMI nắp van')], '6.4.2.1 f).', '6.4.2.1', diff=2)
q('M11.2', 'vis', 'PRVs that have opened in service:', 'PRV đã mở khi vận hành:',
  same('frequently leak'), [same('never leak afterwards'), same('always need a new spring'), same('must be replaced')], '6.4.2.1 f).', '6.4.2.1', book='closed')
q('M11.2', 'id', 'Regarding the manufacturer nameplate on a PRV, RP 576 recommends that it:', 'Về biển tên nhà sản xuất trên PRV, RP 576 khuyên:',
  ('always remain on the valve and not be painted over', 'luôn giữ trên van, không sơn đè'), [('be removed after the first shop overhaul and filed', 'được tháo sau lần đại tu đầu và lưu hồ sơ'), ('be replaced by the owner tag', 'thay bằng thẻ chủ sở hữu'), ('be kept in the records file', 'cất trong hồ sơ')], '6.4.2.2.', '6.4.2.2')
q('M11.2', 'id', 'A PRV identification tag should show:', 'Thẻ nhận dạng PRV nên cho biết:',
  ('the equipment number, set pressure and date of last test', 'số thiết bị, áp đặt và ngày thử gần nhất'), [('only the manufacturer serial number and model code', 'chỉ số seri và mã kiểu của nhà sản xuất'), ('the purchase order number', 'số đơn mua hàng'), ('the inspector certification number', 'số chứng chỉ người kiểm')], '6.4.2.2.', '6.4.2.2')
q('M11.2', 'post', 'If a relief valve lifts or is suspected to have lifted in service, an incident investigation should follow the principles of:', 'Nếu van xả áp đã mở hoặc nghi đã mở khi vận hành, điều tra sự cố theo nguyên tắc của:',
  same('API 585'), [same('API 580'), same('API 527'), same('API 2000')], '6.4.2.3.', '6.4.2.3', book='closed')
q('M11.2', 'post', 'Which is NOT one of the factors RP 576 lists for deciding whether a relief valve that lifted needs overhaul?', 'Điều nào KHÔNG thuộc yếu tố RP 576 nêu để quyết định van đã mở có cần đại tu?',
  ('whether the valve paint is still intact', 'sơn van còn nguyên không'), [('whether it relieved within limits of set pressure', 'van xả trong giới hạn áp đặt không'), ('whether it reseated without leakage', 'van đóng lại không rò không'), ('whether lifting may have fouled downstream piping', 'xả có gây bẩn ống phía sau không')], '6.4.2.3.', '6.4.2.3', diff=2)
q('M11.2', 'post', 'A PRV in potentially fouling service that has lifted in service should be:', 'PRV ở dịch vụ dễ bẩn đã mở khi vận hành nên:',
  ('considered for servicing as soon as possible', 'xem xét bảo dưỡng càng sớm càng tốt'), [('left until the next scheduled interval', 'để tới chu kỳ kế tiếp'), ('reset in place to a slightly higher set pressure', 'chỉnh tại chỗ lên áp đặt cao hơn chút'), ('blocked in and left in place', 'chặn lại và để nguyên')], '6.4.2.3.', '6.4.2.3')
q('M11.2', 'post', 'If a PRD fails to open within user-defined limits, it should be:', 'Nếu PRD không mở trong giới hạn do người dùng định, phải:',
  ('assessed immediately', 'đánh giá ngay'), [('retested at the next turnaround', 'thử lại ở đợt dừng tới'), ('ignored if it reseats', 'bỏ qua nếu đóng lại được'), ('replaced by a larger valve', 'thay bằng van lớn hơn')], '6.4.2.3.', '6.4.2.3')

# ---------- M11.3 RP 576 6.4.3–6.5, §7 ----------
q('M11.3', 'inpl', 'Testing a metal-seated PRV in place can give inaccurate results unless the upstream volume allows the valve to open to about:', 'Thử tại chỗ PRV đế kim loại có thể sai nếu thể tích phía trước không đủ cho van mở tới khoảng:',
  same('half of full lift'), [same('10 % of full lift'), same('full lift twice'), same('one-quarter of full lift')], '6.4.3.1, 6.4.3.2.', '6.4.3', diff=2)
q('M11.3', 'inpl', 'If upstream volume is not enough for about half lift when testing through a bleeder, RP 576 recommends:', 'Nếu thể tích không đủ cho nửa hành trình khi thử qua bleeder, RP 576 khuyên:',
  ('a restricted lift device', 'thiết bị hạn chế hành trình'), [('a larger test gauge', 'đồng hồ lớn hơn'), ('removing the spring', 'tháo lò xo'), ('testing with steam instead', 'thử bằng hơi thay thế')], '6.4.3.2.', '6.4.3.2', diff=2)
q('M11.3', 'lift', 'In lift assist testing, the set pressure is computed as:', 'Trong thử lift assist, áp đặt được tính bằng:',
  ('load at opening ÷ seat area + inlet pressure', 'lực lúc mở ÷ diện tích đế + áp đầu vào'), [('load at opening × seat area − inlet pressure', 'lực lúc mở × diện tích đế − áp vào'), ('inlet pressure ÷ seat area', 'áp vào ÷ diện tích đế'), ('spring rate × lift', 'độ cứng lò xo × hành trình')], '6.4.3.3.', '6.4.3.3', book='closed')
for F_, A_, pin_ in [(850, 1.287, 95), (2400, 3.6, 180), (300, 0.785, 40)]:
    ps_ = F_ / A_ + pin_
    q('M11.3', 'lift', f'A lift assist device records an auxiliary load of {F_} lbf at opening on a valve with seat area {A_} in.², inlet pressure {pin_} psig. The set pressure is about:',
      f'Thiết bị lift assist ghi lực phụ {F_} lbf lúc mở, diện tích đế {A_} in.², áp vào {pin_} psig. Áp đặt khoảng:',
      same(f'{ps_:.0f} psig'), [same(f'{F_ / A_:.0f} psig'), same(f'{F_ / A_ - pin_:.0f} psig'), same(f'{F_ * A_ / 10 + pin_:.0f} psig')],
      f'6.4.3.3: {F_}/{A_} + {pin_} = {ps_:.0f} psig.', '6.4.3.3', diff=2)
q('M11.3', 'lift', 'Lift assist testing is NOT possible when:', 'Không thể thử lift assist khi:',
  ('a rupture disk/valve combination exists', 'có tổ hợp đĩa nổ/van'), [('the service is clean', 'dịch vụ sạch'), ('the valve is a direct spring valve', 'van lò xo trực tiếp'), ('the local jurisdiction accepts the test method', 'cơ quan quản lý địa phương chấp nhận phương pháp')], '6.4.3.3 a).', '6.4.3.3', diff=2)
q('M11.3', 'lift', 'Which does lift assist testing verify?', 'Thử lift assist xác minh được điều gì?',
  ('the opening (set) pressure only', 'chỉ áp mở (áp đặt)'), [('blowdown and seat tightness at 90 %', 'blowdown và độ kín ở 90 %'), ('inlet and outlet line fouling', 'ống vào/ra bị bẩn'), ('the condition of all internal parts', 'tình trạng mọi chi tiết bên trong')], '6.4.3.3: cảnh báo.', '6.4.3.3', diff=2)
q('M11.3', 'rem', 'When a PRV with a set pressure above its outlet flange rating has inlet and outlet block valves, the correct sequence is to:', 'PRV có áp đặt cao hơn định mức bích đầu ra và có van chặn vào, ra: trình tự đúng là:',
  ('close the inlet block first, then the outlet, then vent the body', 'đóng van vào trước, rồi van ra, rồi xả thân van'), [('close the outlet block first, then the inlet, then vent', 'đóng van ra trước, rồi van vào, rồi xả'), ('close both at the same time without venting', 'đóng cả hai cùng lúc, không xả'), ('close only the outlet block valve', 'chỉ đóng van ra')], '6.4.4.2.1.', '6.4.4.2', diff=2)
q('M11.3', 'rem', 'Who should isolate a relief device by closing adjacent block valves?', 'Ai được cô lập thiết bị xả áp bằng cách đóng van chặn?',
  same('only a qualified person'), [same('any operator on shift'), same('the valve manufacturer'), same('the shop mechanic only')], '6.4.4.2.2 a); Section XIII Appendix B-4.', '6.4.4.2', book='closed')
q('M11.3', 'rem', 'Where installed spare PRVs exist, the spare valve inlet block valve should be:', 'Khi có PRV dự phòng lắp sẵn, van chặn đầu vào của van dự phòng phải:',
  same('closed'), [same('locked open'), same('throttled'), same('removed')], '6.4.4.2.2 h).', '6.4.4.2', diff=2)
q('M11.3', 'rem', 'Isolation block valves for maintenance are NOT permitted for:', 'Van chặn cô lập để bảo dưỡng KHÔNG được phép cho:',
  ('Section I steam safety valves (except per PG-71.3.1)', 'van an toàn hơi Section I (trừ theo PG-71.3.1)'), [('Section VIII PRDs', 'PRD Section VIII'), ('tank vents on API 650 tanks', 'van thở bể API 650'), ('pilot-operated PRVs installed on Section VIII pressure vessels', 'van phụ lắp trên bình chịu áp Section VIII')], '6.4.4.2.2.', '6.4.4.2', diff=2)
q('M11.3', 'rem', 'Block valves used with relief devices should be verified to have:', 'Van chặn dùng với thiết bị xả áp phải được xác nhận có:',
  ('sufficient flow area, e.g. full port', 'đủ tiết diện, vd full port'), [('a reduced port to limit the relieving flow', 'cửa thu nhỏ để hạn chế lưu lượng xả'), ('a check valve function', 'chức năng van một chiều'), ('a soft seat', 'đế mềm')], '6.4.4.2.2 h).', '6.4.4.2')
q('M11.3', 'tran', 'Rupture disks should be handled:', 'Đĩa nổ nên được cầm:',
  same('by the disk edges'), [same('by the center dome'), same('with bare hands only'), same('with a magnet')], '6.4.4.3 e).', '6.4.4.3', book='closed')
q('M11.3', 'tran', 'Flanged PRVs being transported to the shop should be:', 'PRV có bích khi chở về xưởng nên:',
  ('bolted to pallets in the vertical position', 'bắt bu lông lên pallet ở tư thế đứng'), [('laid flat on padding', 'đặt nằm trên đệm'), ('carried by the lifting lever to keep it upright', 'xách bằng cần nâng để giữ đứng'), ('shipped with flanges uncovered', 'chở với bích không bịt')], '6.4.4.3 a).', '6.4.4.3')
q('M11.3', 'init', 'Why should a visual inspection be made as soon as the valve has been removed from the system?', 'Vì sao phải kiểm bằng mắt ngay khi tháo van khỏi hệ?',
  ('deposits may drop out during transportation to the shop', 'cặn có thể rơi mất khi vận chuyển về xưởng'), [('the spring relaxes within one hour', 'lò xo giãn trong một giờ'), ('regulations require it within 10 minutes of removal from service', 'luật yêu cầu trong 10 phút sau khi tháo khỏi vận hành'), ('the nameplate may fall off', 'biển tên có thể rơi')], '6.4.4.5.', '6.4.4.5')
q('M11.3', 'init', 'PRVs in acid or caustic service should be neutralized:', 'PRV dịch vụ axit hoặc xút nên được trung hoà:',
  ('immediately after the as-received pop test', 'ngay sau thử pop "như nhận"'), [('before the as-received pop test to protect the shop', 'trước thử pop như nhận để bảo vệ xưởng'), ('only after reassembly', 'chỉ sau khi lắp lại'), ('never, to preserve evidence', 'không bao giờ, để giữ chứng cứ')], '6.4.4.5 b).', '6.4.4.5', diff=2)
q('M11.3', 'pop', 'As-received set pressure testing should be performed:', 'Thử áp đặt "như nhận" nên làm:',
  ('before cleaning the valve', 'trước khi làm sạch van'), [('after cleaning and lapping the seats', 'sau khi làm sạch và rà đế'), ('after replacing the spring', 'sau khi thay lò xo'), ('only after reassembly', 'chỉ sau khi lắp lại')], '6.4.4.7.', '6.4.4.7', book='closed')
q('M11.3', 'pop', 'If a valve first opens above the CDTP, RP 576 says the valve should:', 'Nếu van mở lần đầu cao hơn CDTP, RP 576 nói:',
  same('be tested a second time'), [same('be scrapped immediately'), same('be reset without retest'), same('pass if within 20 %')], '6.4.4.7.', '6.4.4.7')
q('M11.3', 'pop', 'Which test result is recorded as the as-received set pressure?', 'Kết quả nào được ghi là áp đặt "như nhận"?',
  same('the first test'), [same('the second test'), same('the average of three tests'), same('the lowest of three tests')], '6.4.4.7.', '6.4.4.7', book='closed')
q('M11.3', 'pop', 'Per RP 576, PRVs that do not relieve at inlet pressures of what percentage of CDTP should be considered stuck shut?', 'Theo RP 576, PRV không xả ở áp vào bằng bao nhiêu % CDTP coi là kẹt đóng?',
  same('150 %'), [same('110 %'), same('121 %'), same('200 %')], '6.4.4.7; 6.4.4.8 (thực hành của nhiều chủ sở hữu).', '6.4.4.7', book='closed')
q('M11.3', 'pop', 'According to API 581 as cited in RP 576, a relief valve that does not relieve at what percentage of set pressure is a failure to open?', 'Theo API 581 (RP 576 dẫn), van không xả ở bao nhiêu % áp đặt là không mở khi có yêu cầu?',
  same('130 %'), [same('110 %'), same('150 %'), same('116 %')], '6.4.4.8.', '6.4.4.8', diff=2)
q('M11.3', 'pop', 'A valve that "leaks too badly to lift" so the test is terminated before set pressure is:', 'Van "rò quá nên không nâng được", dừng thử trước áp đặt, được coi là:',
  same('a failed test'), [same('a passed test'), same('an incomplete test to be ignored'), same('a pass if leakage is water')], '6.4.4.7.', '6.4.4.7', diff=2)
q('M11.3', 'pop', 'An as-received pop pressure below the CDTP may indicate:', 'Áp pop "như nhận" thấp hơn CDTP có thể cho thấy:',
  ('a weakened spring, improper previous setting or damaged seat', 'lò xo yếu, đặt sai lần trước hoặc đế hỏng'), [('deposits holding the valve disc shut against the spring force', 'cặn giữ đĩa van đóng chống lại lực lò xo'), ('a blocked outlet header', 'ống góp xả tắc'), ('a correctly functioning valve', 'van hoạt động đúng')], '6.4.4.7.', '6.4.4.7', diff=2)
q('M11.3', 'pop', 'If a valve is extremely fouled and the as-received test may damage the seats, the owner may:', 'Nếu van quá bẩn, thử "như nhận" có thể hỏng đế, chủ sở hữu có thể:',
  ('waive the as-received test and reduce the interval', 'bỏ thử "như nhận" và rút ngắn chu kỳ'), [('waive the test and extend the interval to reduce handling', 'bỏ thử và kéo dài chu kỳ để bớt cầm nắm'), ('return the valve to service untested', 'đưa van vào vận hành không thử'), ('scrap the valve without review', 'loại bỏ van không xem xét')], '6.4.4.7.', '6.4.4.7', diff=2)
q('M11.3', 'pop', 'Who should define the criteria that constitute an as-received pop test failure?', 'Ai định nghĩa tiêu chí trượt thử pop "như nhận"?',
  same('the owner-operator'), [same('the valve manufacturer'), same('the National Board'), same('the repair shop mechanic')], '6.4.4.8.', '6.4.4.8')
q('M11.3', 'shop', 'Disassembly of a valve after the as-received test may not be required if:', 'Có thể không cần tháo rời van sau thử "như nhận" nếu:',
  ('it was tested at the proper interval and the as-received test was satisfactory', 'van được thử đúng chu kỳ và thử "như nhận" đạt'), [('the valve is less than 5 years old', 'van dưới 5 năm tuổi'), ('the valve is in clean steam service with no deposits found on removal', 'van ở dịch vụ hơi sạch, không thấy cặn khi tháo'), ('the shop is too busy', 'xưởng quá bận')], '6.4.4.9.', '6.4.4.9', diff=2)
q('M11.3', 'shop', 'A collapsed bellows found during shop inspection probably indicates:', 'Ống xếp bị bẹp khi kiểm ở xưởng có thể cho thấy:',
  ('backpressure greater than the bellows design pressure', 'áp ngược lớn hơn áp thiết kế ống xếp'), [('spring corrosion', 'ăn mòn lò xo'), ('low set pressure', 'áp đặt thấp'), ('normal wear', 'mòn bình thường')], '6.4.4.10.', '6.4.4.10', diff=2)
q('M11.3', 'shop', 'During reconditioning, which parts should always be replaced even if apparently undamaged?', 'Khi phục hồi, chi tiết nào luôn phải thay dù trông còn tốt?',
  ('all soft goods and single-use components', 'mọi chi tiết mềm và chi tiết dùng một lần'), [('the valve body, bonnet and flanges', 'thân, nắp và bích van'), ('the nozzle and disc', 'ống phun và đĩa'), ('the nameplate', 'biển tên')], '6.4.4.11.', '6.4.4.11', book='closed')
q('M11.3', 'shop', 'During reassembly, the nozzle and disc seating surfaces should:', 'Khi lắp lại, mặt tựa ống phun và đĩa:',
  same('not be oiled'), [same('be lightly oiled'), same('be coated with anti-seize'), same('be painted')], '6.4.4.12.', '6.4.4.12', book='closed')
q('M11.3', 'tol', 'For an ASME Section VIII PRV set at 50 psig, the allowable set pressure tolerance is:', 'PRV Section VIII đặt 50 psig, dung sai áp đặt cho phép là:',
  same('±2 psi'), [same('±3 %'), same('±5 psi'), same('0 to +10 %')], '6.4.4.13: ≤ 70 psi → ±2 psi.', '6.4.4.13', book='closed')
for sp_ in [300, 150, 1200]:
    q('M11.3', 'tol', f'An ASME Section VIII PRV has a nameplate set pressure of {sp_} psig. What range of popping pressure is acceptable after setting?',
      f'PRV Section VIII áp đặt biển tên {sp_} psig. Dải áp bật chấp nhận sau khi chỉnh là:',
      same(f'{sp_ * 0.97:.1f} to {sp_ * 1.03:.1f} psig'), [same(f'{sp_ - 2} to {sp_ + 2} psig'), same(f'{sp_:.1f} to {sp_ * 1.10:.1f} psig'), same(f'{sp_ * 0.95:.1f} to {sp_ * 1.05:.1f} psig')],
      f'6.4.4.13: > 70 psi → ±3 % = {sp_ * 0.03:.1f} psi.', '6.4.4.13', diff=2)
q('M11.3', 'tol', 'For PRVs complying with Section VIII Div. 1 UG-153(a)(3), the set pressure deviation shall be:', 'PRV theo UG-153(a)(3), sai lệch áp đặt phải:',
  same('0 % to +10 %'), [same('±3 %'), same('−10 % to 0 %'), same('±2 psi')], '6.4.4.13.', '6.4.4.13', diff=3)
q('M11.3', 'tol', 'After adjustment, a valve should be actuated to prove the setting at least:', 'Sau khi chỉnh, van phải được bật để xác nhận ít nhất:',
  ('once (some manufacturers recommend three times)', 'một lần (có nhà sản xuất khuyên ba lần)'), [('five times', 'năm lần'), ('ten times', 'mười lần'), ('not at all', 'không cần bật')], '6.4.4.13.', '6.4.4.13')
q('M11.3', 'tight', 'Seat tightness on the test block is typically checked by raising the pressure to the manufacturer simmer pressure, often:', 'Độ kín đế trên khối thử thường kiểm bằng cách tăng áp tới áp rỉ của nhà sản xuất, thường là:',
  same('90 % of the CDTP'), [same('75 % of the CDTP'), same('100 % of the CDTP'), same('110 % of the CDTP')], '6.4.4.14; API 527.', '6.4.4.14', book='closed')
q('M11.3', 'tight', 'Allowable seat leakage rates for PRVs are found in:', 'Mức rò đế cho phép của PRV nằm trong:',
  same('API 527'), [same('API 526'), same('API 520 Part I'), same('API 2000')], '6.4.4.14.', '6.4.4.14', diff=2)
q('M11.3', 'water', 'Pilot-operated valves tested with water should:', 'Van phụ đã thử bằng nước nên:',
  ('not be exposed to freezing temperatures', 'không để ở nhiệt độ có thể đóng băng'), [('be stored filled with water to protect the seats', 'cất với nước bên trong để bảo vệ đế'), ('be retested with steam', 'được thử lại bằng hơi'), ('have the pilot removed', 'tháo van phụ ra')], '6.4.4.13.', '6.4.4.13', diff=2)
q('M11.3', 'boiler', 'ASME Section I requires boiler safety valves to have a lifting device usable when the boiler pressure is at least:', 'ASME Section I yêu cầu van an toàn nồi hơi có cơ cấu nâng dùng được khi áp nồi hơi ít nhất:',
  same('75 % of set pressure'), [same('50 % of set pressure'), same('90 % of set pressure'), same('100 % of set pressure')], '6.5.', '6.5', diff=2)
q('M11.3', 'boiler', 'Boiler safety valves welded to the boiler are typically tested by:', 'Van an toàn nồi hơi hàn liền thường được thử bằng:',
  ('raising the steam pressure until the valve actuates', 'nâng áp hơi tới khi van tác động'), [('removing them to the shop annually for a bench test', 'tháo về xưởng hằng năm để thử trên bàn'), ('hydrotesting the boiler at 1.5 × MAWP', 'thử thuỷ lực nồi hơi 1,5 × MAWP'), ('radiography of the disc', 'chụp RT đĩa van')], '6.5.', '6.5')
q('M11.3', 'rec', 'Per RP 576 §7, records are considered tools of the program, while reports are:', 'Theo §7, hồ sơ là công cụ của chương trình, còn báo cáo là:',
  ('the means to distribute those tools to participants', 'phương tiện phân phối công cụ đó tới các bên'), [('optional summaries for management', 'tóm tắt tuỳ chọn cho lãnh đạo'), ('only for the jurisdiction', 'chỉ cho cơ quan quản lý'), ('temporary documents that should be discarded after use', 'tài liệu tạm, huỷ sau khi dùng')], '7.1.', '7.1', diff=2)
q('M11.3', 'rec', 'The permanent record of each PRD should include:', 'Hồ sơ lâu dài của mỗi PRD nên gồm:',
  ('specification data including sizing calculations and a cumulative test history', 'dữ liệu thông số gồm tính chọn cỡ và lịch sử thử tích luỹ'), [('only the last test result and the current nameplate set pressure', 'chỉ kết quả thử gần nhất và áp đặt biển tên hiện tại'), ('only the purchase order', 'chỉ đơn mua hàng'), ('only the manufacturer catalog', 'chỉ catalog nhà sản xuất')], '7.2.', '7.2', book='closed')
q('M11.3', 'rec', 'Historical service records of PRDs are especially important because they:', 'Hồ sơ lịch sử PRD đặc biệt quan trọng vì:',
  ('provide a realistic basis for safe, economical inspection intervals', 'là cơ sở thực tế để đặt chu kỳ kiểm an toàn, kinh tế'), [('replace the need for periodic set pressure tests on the test block', 'thay cho việc thử áp đặt định kỳ trên khối thử'), ('are required to buy spare parts', 'bắt buộc để mua phụ tùng'), ('determine the valve purchase price', 'quyết định giá mua van')], '7.2.', '7.2')
q('M11.3', 'rec', 'The format of PRD records and reports in RP 576 is:', 'Định dạng hồ sơ, báo cáo PRD trong RP 576 là:',
  ('a matter of individual company choice (Annex B gives samples)', 'tuỳ công ty chọn (Annex B là mẫu)'), [('mandated by the forms in Annex B for all companies', 'bắt buộc theo biểu mẫu Annex B cho mọi công ty'), ('set by the National Board', 'do National Board quy định'), ('fixed by ASME Section XIII', 'do ASME Section XIII cố định')], '7.3.', '7.3')

# ---------- M11.4 RP 578 §1–5 ----------
q8('M11.4', 'def', 'The purpose of an MVP per RP 578 is to verify that:', 'Mục đích MVP theo RP 578 là xác minh:',
  ('the nominal composition of components and welds matches the specified materials', 'thành phần danh định của chi tiết, mối hàn khớp vật liệu chỉ định'), [('the mechanical strength of each heat meets the ASTM specification', 'độ bền cơ học từng mẻ đạt tiêu chuẩn ASTM'), ('all welds are free of porosity', 'mọi mối hàn không rỗ khí'), ('wall thickness meets the design', 'chiều dày đạt thiết kế')], '§1.1.', '§1.1', book='closed')
q8('M11.4', 'def', 'For the purposes of RP 578, carbon steel is:', 'Theo RP 578, thép cacbon:',
  ('not considered an alloy material', 'không được coi là vật liệu hợp kim'), [('considered a low-alloy material if killed', 'được coi là hợp kim thấp'), ('considered an alloy if Mn > 1 %', 'là hợp kim nếu Mn > 1 %'), ('excluded from all MVPs', 'bị loại khỏi mọi MVP')], '§3.1.1, Note 2.', '§3.1.1', book='closed')
q8('M11.4', 'def', 'An inspection lot in RP 578 does not include items from:', 'Lô kiểm trong RP 578 không gồm chi tiết từ:',
  same('more than one heat'), [same('more than one supplier shipment'), same('more than one size'), same('more than one purchase order')], '§3.1.7.', '§3.1.7', diff=2)
q8('M11.4', 'def', 'Extent of examination is defined as:', 'Mức độ kiểm (extent of examination) được định nghĩa là:',
  ('the percentage of items in an inspection lot to be examined', '% số chi tiết trong lô kiểm được kiểm'), [('the number of chemical elements analyzed at each test location', 'số nguyên tố hoá học phân tích tại mỗi vị trí thử'), ('the depth of surface grinding', 'độ sâu mài bề mặt'), ('the time the analyst spends on each test location', 'thời gian người đo dành cho mỗi vị trí thử')], '§3.1.4.', '§3.1.4')
q8('M11.4', 'def', 'Retroactive PMI refers to PMI performed on:', 'PMI hồi tố là PMI thực hiện trên:',
  ('existing material or equipment already in service', 'vật liệu, thiết bị hiện có đang vận hành'), [('material at the steel mill', 'vật liệu tại nhà máy thép'), ('welding consumables before purchase', 'vật liệu hàn trước khi mua'), ('spare parts held in the warehouse before they are issued', 'phụ tùng trong kho trước khi được xuất')], '§3.1.22.', '§3.1.22')
q8('M11.4', 'def', 'A weld button is:', 'Nút hàn (weld button) là:',
  ('a sample of filler metal deposited on relevant base metal for PMI', 'mẫu kim loại hàn đắp lên kim loại cơ bản phù hợp để PMI'), [('a stamped marker on a weld cap', 'dấu đóng trên lớp hàn phủ'), ('a small weld repair made in a pressure boundary', 'mối hàn sửa nhỏ trên biên chịu áp'), ('a ground spot on the base metal prepared for XRF testing', 'chỗ mài trên kim loại cơ bản chuẩn bị cho XRF')], '§3.1.24.', '§3.1.24')
q8('M11.4', 'where', 'Historically, the greatest number of material nonconformances with serious consequences involved:', 'Trong lịch sử, nhiều sai khác vật liệu hậu quả nghiêm trọng nhất là:',
  ('carbon steel placed in low-alloy steel piping systems', 'thép cacbon lắp vào hệ ống thép hợp kim thấp'), [('316 stainless steel placed in 304 systems', 'inox 316 lắp vào hệ 304'), ('Alloy 625 components placed in carbon steel piping systems', 'chi tiết Alloy 625 lắp vào hệ ống thép cacbon'), ('aluminum placed in copper systems', 'nhôm lắp vào hệ đồng')], '§4.1.', '§4.1', book='closed')
q8('M11.4', 'where', 'Substituting hardenable alloy materials for carbon steel has caused failures (e.g. stress cracking) in services such as:', 'Thay hợp kim dễ tôi cho thép cacbon đã gây hỏng (nứt do ứng suất) ở dịch vụ như:',
  ('wet H2S, HF and sulfuric acid', 'H2S ướt, HF và axit sunfuric'), [('dry air and nitrogen', 'không khí khô và nitơ'), ('cooling water and low-pressure steam', 'nước làm mát và hơi áp thấp'), ('lube oil and fuel gas', 'dầu bôi trơn và khí nhiên liệu')], '§4.2.', '§4.2', diff=2)
q8('M11.4', 'where', 'Which substitution within high-alloy systems is cited by RP 578 as a concern?', 'Sự thay thế nào trong hệ hợp kim cao được RP 578 nêu là đáng lo?',
  ('Type 304 for Type 316 where Mo is needed', '304 thay 316 khi cần Mo'), [('Type 316 for Type 304 in cooling water service', '316 thay 304 trong dịch vụ nước làm mát'), ('Alloy 400 for stainless in HF', 'Alloy 400 thay inox ở HF'), ('duplex for carbon steel in air', 'duplex thay thép cacbon trong không khí')], '§4.3.', '§4.3', diff=2)
q8('M11.4', 'where', 'Residual elements in carbon steel that can increase corrosion in HF alkylation units include:', 'Nguyên tố dư trong thép cacbon làm tăng ăn mòn ở đơn vị HF alkyl hoá gồm:',
  same('Cr, Ni and Cu'), [same('C, Mn and Si'), same('S, P and N'), same('Al, Ti and Nb')], '§4.4; API 751.', '§4.4', diff=2)
q8('M11.4', 'where', 'Carbon steels with silicon content below what value can corrode faster in hydrogen-free sulfidation?', 'Thép cacbon có Si dưới mức nào ăn mòn nhanh hơn khi lưu hoá không có hydro?',
  same('0.10 %'), [same('0.01 %'), same('0.50 %'), same('1.0 %')], '§4.5; API 939-C.', '§4.5', book='closed')
q8('M11.4', 'where', 'As an alternative to PMI for low-silicon carbon steel in sulfidation service, RP 578 suggests:', 'Thay cho PMI thép cacbon Si thấp ở dịch vụ lưu hoá, RP 578 gợi ý:',
  ('thickness measurements on all potentially susceptible carbon steel components', 'đo dày mọi chi tiết thép cacbon có thể bị ảnh hưởng'), [('hardness testing of all welds', 'đo độ cứng mọi mối hàn'), ('replacing all carbon steel with 9Cr', 'thay toàn bộ thép cacbon bằng 9Cr'), ('raising the operating temperature above the sulfidation range', 'nâng nhiệt độ vận hành lên trên dải lưu hoá')], '§4.5.', '§4.5', diff=2)
q8('M11.4', 'where', 'Material specifications and maximum design temperatures for refractory anchors are given in:', 'Vật liệu và nhiệt độ thiết kế tối đa của neo chịu lửa nêu trong:',
  same('API 560'), [same('API 936'), same('API 571'), same('API 751')], '§4.7.', '§4.7', diff=2)
q8('M11.4', 'where', 'Validation that B7M studs were actually received may include:', 'Xác nhận đã nhận đúng bu lông B7M có thể gồm:',
  ('certifications, markings, receiving paperwork and hardness testing', 'chứng chỉ, ký hiệu, giấy nhận hàng và đo độ cứng'), [('radiography of each stud', 'chụp RT từng bu lông'), ('tensile testing of every stud before installation', 'thử kéo từng bu lông trước khi lắp'), ('only visual color checks', 'chỉ kiểm màu bằng mắt')], '§4.8.', '§4.8', diff=2)
q8('M11.4', 'prog', 'According to RP 578, the owner/operator shall:', 'Theo RP 578, chủ sở hữu phải:',
  ('establish a written MVP', 'lập MVP bằng văn bản'), [('perform 100 % PMI on all carbon steel', 'PMI 100 % mọi thép cacbon'), ('rely on MTRs instead of PMI', 'dựa vào MTR thay PMI'), ('use only laboratory analysis', 'chỉ dùng phân tích phòng thí nghiệm')], '§5.1.', '§5.1', book='closed')
q8('M11.4', 'prog', 'For higher-risk systems, RP 578 suggests the extent of examination may be:', 'Với hệ rủi ro cao, RP 578 gợi ý mức độ kiểm có thể:',
  ('up to 100 % rather than random sampling', 'tới 100 % thay vì lấy mẫu ngẫu nhiên'), [('limited to 10 % random sampling in all cases', 'giới hạn 10 % ngẫu nhiên trong mọi trường hợp'), ('reduced if MTRs are available', 'giảm nếu có MTR'), ('only at final installation', 'chỉ khi lắp đặt cuối')], '§5.1.', '§5.1')
q8('M11.4', 'mtr', 'Why are MTRs not considered a substitute for PMI?', 'Vì sao MTR không được coi là thay thế PMI?',
  ('they have historically not always been accurate', 'trong lịch sử chúng không luôn chính xác'), [('they do not list the chemical composition of the heat', 'không ghi thành phần hoá học của mẻ'), ('they are issued only after installation', 'chúng chỉ phát hành sau khi lắp'), ('API prohibits their use', 'API cấm dùng chúng')], '§5.3.', '§5.3', book='closed')
q8('M11.4', 'prog', 'Which is NOT listed as something the owner/operator should specify for an MVP?', 'Điều nào KHÔNG thuộc nội dung chủ sở hữu quy định trong MVP?',
  ('the steel mill melting practice', 'phương pháp luyện thép của nhà máy'), [('acceptable examination methods', 'phương pháp kiểm chấp nhận được'), ('acceptance criteria', 'tiêu chí chấp nhận'), ('qualification requirements for PMI personnel', 'năng lực người làm PMI')], '§5.4.', '§5.4', diff=2)
q8('M11.4', 'prog', 'Materials supplied by stocking distributors should receive:', 'Vật liệu từ nhà phân phối có kho nên được:',
  ('a higher degree of MVP activities including PMI', 'mức hoạt động MVP cao hơn, gồm PMI'), [('no PMI if MTRs are attached', 'không PMI nếu có MTR'), ('the same PMI extent as material bought directly from a mill', 'mức PMI như vật liệu mua trực tiếp từ nhà máy'), ('PMI only if visibly damaged', 'PMI chỉ khi thấy hư hỏng')], '§5.5.4: nhiều bên cầm nắm.', '§5.5.4', diff=2)
q8('M11.4', 'prog', 'The owner/operator should review and approve the MVP testing procedures of fabricators and suppliers:', 'Chủ sở hữu nên xem xét, duyệt quy trình thử MVP của nhà chế tạo, cung cấp:',
  same('prior to fabrication'), [same('after installation'), same('after the first failure'), same('only during turnarounds')], '§5.5.2.', '§5.5.2')
q8('M11.4', 'retro', 'A retro-PMI may NOT be necessary for:', 'PMI hồi tố có thể KHÔNG cần cho:',
  ('stainless steel used only to keep lube oil clean', 'inox chỉ dùng để giữ dầu bôi trơn sạch'), [('9Cr-1Mo piping in hot, hydrogen-rich reactor service', 'ống 9Cr-1Mo trong dịch vụ lò phản ứng nóng giàu hydro'), ('Alloy 400 piping in HF service', 'ống Alloy 400 dịch vụ HF'), ('low-alloy piping in sulfidation service', 'ống hợp kim thấp dịch vụ lưu hoá')], '§5.6.2.2.', '§5.6.2.2', diff=2)
q8('M11.4', 'retro', 'Which component type has a higher likelihood of unapproved material substitution per RP 578?', 'Loại chi tiết nào dễ bị thay vật liệu sai hơn theo RP 578?',
  ('small-bore piping NPS 2 and below', 'ống nhánh nhỏ NPS 2 trở xuống'), [('large-diameter seamless pipe in the main header', 'ống liền đường kính lớn ở ống góp chính'), ('vessel shell plates', 'tấm vỏ bình'), ('heat exchanger shells', 'vỏ thiết bị trao đổi nhiệt')], '§5.6.2.2.', '§5.6.2.2', book='closed')
q8('M11.4', 'retro', 'Risk-based approaches for prioritizing retro-PMI are discussed in:', 'Cách tiếp cận dựa trên rủi ro để ưu tiên PMI hồi tố nêu trong:',
  same('API 580'), [same('API 571'), same('API 560'), same('API 751')], '§5.6.2.1.', '§5.6.2.1', diff=2)
q8('M11.4', 'maint', 'Material identification checks at the warehouse are regarded as:', 'Nhận dạng vật liệu tại kho được coi là:',
  ('a QA practice, not a substitute for specified supplier PMI', 'biện pháp QA, không thay PMI nhà cung cấp đã chỉ định'), [('a full substitute for the certified PMI performed by the supplier', 'thay thế hoàn toàn PMI có chứng nhận do nhà cung cấp làm'), ('unnecessary if MTRs exist', 'không cần nếu có MTR'), ('the final acceptance test', 'thử nghiệm chấp nhận cuối cùng')], '§5.7.3.', '§5.7.3', diff=2)
q8('M11.4', 'weld', 'Why is PMI of the weld cap alone not sufficient to verify an alloy weld?', 'Vì sao chỉ PMI lớp hàn phủ không đủ xác minh mối hàn hợp kim?',
  ('it does not ensure the root and fill passes have the specified chemistry', 'không đảm bảo lớp chân và lớp giữa đúng thành phần'), [('the cap is always heavily diluted by the base metal', 'lớp phủ luôn bị kim loại cơ bản pha loãng nhiều'), ('XRF cannot read weld metal', 'XRF không đọc được kim loại hàn'), ('the cap is ground flush later and is no longer available', 'lớp phủ sẽ bị mài phẳng, không còn để đo')], '§5.7.4.1.', '§5.7.4.1', diff=2)
q8('M11.4', 'weld', 'Weld buttons should be made and tested for:', 'Nút hàn nên được làm và thử cho:',
  ('each heat of bare wire or each lot of covered or flux-cored electrodes', 'mỗi mẻ dây trần hoặc mỗi lô que bọc, que lõi thuốc'), [('each welder, only at the time of welder qualification', 'mỗi thợ hàn, chỉ lúc sát hạch thợ'), ('one per project', 'một nút mỗi dự án'), ('only stainless steel and nickel-based filler metals', 'chỉ vật liệu hàn inox và hợp kim niken')], '§5.7.4.1.', '§5.7.4.1', diff=2)
q8('M11.4', 'weld', 'For autogenous-welded alloy pipe with no repairs, material verification testing should be conducted on:', 'Ống hợp kim hàn không que bù, không sửa, thử xác minh vật liệu trên:',
  same('the base metal only'), [same('the weld metal only'), same('both base and weld metal'), same('the heat-affected zone only')], '§5.7.4.3.', '§5.7.4.3', diff=2)
q8('M11.4', 'weld', 'When evaluating PMI results on dissimilar metal welds and overlays, the inspector should account for:', 'Khi đánh giá PMI mối hàn khác loại và lớp đắp, cần tính tới:',
  same('dilution'), [same('residual stress'), same('preheat temperature'), same('weld reinforcement height')], '§5.7.4.4.', '§5.7.4.4', diff=2)
q8('M11.4', 'maint', 'Incidents have occurred when same-size piping spool pieces were:', 'Sự cố đã xảy ra khi các đoạn ống (spool) cùng cỡ bị:',
  ('removed and reinstalled in the wrong locations', 'tháo ra rồi lắp lại sai vị trí'), [('hydrotested twice', 'thử thuỷ lực hai lần'), ('painted the wrong color', 'sơn sai màu'), ('insulated before PMI could be performed', 'bọc bảo ôn trước khi kịp PMI')], '§5.7.5 a).', '§5.7.5', diff=2)
q8('M11.4', 'maint', 'When a low-alloy valve is substituted for a carbon steel welded-in valve without notice, a likely result is:', 'Khi van hàn thép cacbon bị thay bằng van hợp kim thấp mà không báo, hậu quả có thể là:',
  ('use of the wrong welding procedure leading to cracks', 'dùng sai quy trình hàn dẫn tới nứt'), [('higher flow capacity', 'tăng lưu lượng'), ('lower pressure rating of the line', 'giảm định mức áp của tuyến'), ('galvanic corrosion of the adjacent flange bolts and gaskets', 'ăn mòn galvanic bu lông, gioăng bích kề bên')], '§5.7.5 c).', '§5.7.5', diff=2)

# ---------- M11.5 RP 578 §6–9, Annex A ----------
q8('M11.5', 'xrf', 'Which important elements in carbon steel cannot be detected by XRF analyzers?', 'Nguyên tố quan trọng nào trong thép cacbon XRF không đo được?',
  same('carbon and boron'), [same('chromium and nickel'), same('molybdenum and copper'), same('manganese and silicon')], '§6.5.1: XRF đo từ Mg tới U.', '§6.5.1', book='closed')
q8('M11.5', 'xrf', 'Typical surface preparation before XRF analysis uses a grinding disk of about:', 'Chuẩn bị bề mặt trước XRF thường dùng đĩa mài khoảng:',
  same('60 to 80 grit'), [same('8 to 12 grit'), same('400 to 600 grit'), same('1200 grit polishing')], '§6.5.1.', '§6.5.1', diff=2)
q8('M11.5', 'xrf', 'XRF results can be reported as:', 'Kết quả XRF có thể báo dưới dạng:',
  ('a match to stored reference spectra and/or element percentages', 'khớp phổ tham chiếu lưu sẵn và/hoặc % nguyên tố'), [('Brinell hardness values', 'giá trị độ cứng Brinell'), ('a ferrite number only', 'chỉ số ferit'), ('yield and tensile strength of the material', 'giới hạn chảy và bền kéo')], '§6.5.1.', '§6.5.1')
q8('M11.5', 'oes', 'A key advantage of field-portable laboratory-grade OES analyzers is the ability to analyze:', 'Ưu điểm chính của OES cấp phòng thí nghiệm mang hiện trường là phân tích được:',
  ('more elements, including carbon', 'nhiều nguyên tố hơn, kể cả cacbon'), [('only stainless steels', 'chỉ inox'), ('coatings without surface preparation', 'lớp phủ không cần chuẩn bị bề mặt'), ('wall thickness at the same time', 'đồng thời chiều dày')], '§6.5.2.', '§6.5.2', diff=2)
q8('M11.5', 'oes', 'Before using OES or LIBS in the field, a review shall be conducted because these techniques:', 'Trước khi dùng OES hoặc LIBS hiện trường phải xem xét vì các kỹ thuật này:',
  ('are potential ignition sources (gas testing, hot work permits)', 'là nguồn đánh lửa (đo khí, giấy phép làm việc nóng)'), [('emit gamma radiation', 'phát tia gamma'), ('need the line depressurized', 'cần xả áp đường ống'), ('require a confined space entry permit for the analyst in all cases', 'luôn cần giấy phép vào không gian kín cho người đo')], '§6.5.2.', '§6.5.2', book='closed')
q8('M11.5', 'oes', 'The lightweight OES device evaluated by the operator can typically identify up to how many elements?', 'Máy OES nhẹ do người vận hành đánh giá thường nhận biết tối đa bao nhiêu nguyên tố?',
  same('16'), [same('4'), same('40'), same('92')], '§6.5.2 1).', '§6.5.2', diff=3)
q8('M11.5', 'oes', 'A significant advantage of LIBS technology is:', 'Ưu điểm lớn của công nghệ LIBS là:',
  ('a wide element range, including low-level carbon', 'dải nguyên tố rộng, kể cả cacbon thấp'), [('no ignition hazard at all', 'hoàn toàn không có nguy cơ đánh lửa'), ('no need for calibration', 'không cần hiệu chuẩn'), ('measurement through thick paint without grinding', 'đo xuyên lớp sơn dày không cần mài')], '§6.5.2 3).', '§6.5.2', diff=2)
q8('M11.5', 'sort', 'Thermoelectric (Seebeck) alloy sorters use a heated probe at about:', 'Máy phân loại nhiệt điện (Seebeck) dùng đầu dò nung khoảng:',
  same('300 °F (150 °C)'), [same('1000 °F (540 °C)'), same('100 °F (38 °C)'), same('600 °F (315 °C)')], '§6.4.1.', '§6.4.1', diff=3)
q8('M11.5', 'sort', 'Thermoelectric alloy sorters have not proved consistently capable of sorting:', 'Máy phân loại nhiệt điện không ổn định khi phân loại:',
  ('low-alloy steels (< 5 % Cr) and austenitic stainless steels', 'thép hợp kim thấp (< 5 % Cr) và inox austenit'), [('copper and aluminum alloys', 'hợp kim đồng và nhôm'), ('nickel alloys and titanium', 'hợp kim niken và titan'), ('cast iron and plain carbon steel castings', 'gang và thép cacbon đúc')], '§6.4.1.', '§6.4.1', diff=3)
q8('M11.5', 'sort', 'Eddy current sorting and ferrite meters are considered:', 'Phân loại dòng xoáy và máy đo ferit được coi là:',
  ('qualitative, for limited sorting only', 'định tính, chỉ để phân loại hạn chế'), [('fully quantitative for all grades and elements', 'định lượng đầy đủ cho mọi mác, mọi nguyên tố'), ('equal to laboratory analysis', 'ngang phân tích phòng thí nghiệm'), ('the preferred PMI method', 'phương pháp PMI ưu tiên')], '§6.4.2.', '§6.4.2')
q8('M11.5', 'lab', 'The most accurate analytical results for all elements are provided by:', 'Kết quả phân tích chính xác nhất cho mọi nguyên tố do:',
  same('laboratory chemical analysis'), [same('portable XRF'), same('chemical spot testing on filter paper'), same('thermoelectric sorting')], '§6.6.1.', '§6.6.1', book='closed')
q8('M11.5', 'lab', 'Chemical spot testing is sometimes used to verify that an austenitic stainless steel contains:', 'Thử điểm hoá học đôi khi dùng xác nhận inox austenit có chứa:',
  ('molybdenum (likely Type 316 rather than 304)', 'molypden (khả năng là 316 chứ không phải 304)'), [('carbon (likely 304H)', 'cacbon (khả năng 304H)'), ('titanium (likely stabilized Type 321)', 'titan (khả năng là 321 ổn định hoá)'), ('niobium (likely 347)', 'niobi (khả năng 347)')], '§6.6.2.', '§6.6.2', diff=2)
q8('M11.5', 'cal', 'RP 578 suggests the owner may require routine verification checks of PMI equipment, for example:', 'RP 578 gợi ý chủ sở hữu có thể yêu cầu kiểm định kỳ máy PMI, ví dụ:',
  ('once per shift with certified standards of the same alloy family', 'mỗi ca với mẫu chuẩn có chứng nhận cùng họ hợp kim'), [('once per year at the instrument manufacturer service center', 'mỗi năm tại trung tâm dịch vụ của hãng sản xuất máy'), ('only when results are rejected', 'chỉ khi kết quả bị loại'), ('once per project', 'mỗi dự án một lần')], '§6.5.3.', '§6.5.3', diff=2)
q8('M11.5', 'safe', 'Regarding intrinsic safety, XRF analyzers:', 'Về an toàn nội tại, máy XRF:',
  ('are not intrinsically safe', 'không an toàn nội tại'), [('are intrinsically safe in Zone 0', 'an toàn nội tại ở Zone 0'), ('need no hot work permit anywhere', 'không cần giấy phép làm việc nóng ở đâu'), ('are rated explosion-proof by API', 'được API chứng nhận phòng nổ')], '§6.7.2.1.', '§6.7.2', book='closed')
q8('M11.5', 'eval', 'If any one item of a representative sample is rejected:', 'Nếu một chi tiết bất kỳ trong mẫu đại diện bị loại:',
  ('all items of that inspection lot should be considered suspect', 'mọi chi tiết của lô kiểm đó bị coi là đáng ngờ'), [('only that item is replaced', 'chỉ thay chi tiết đó'), ('the lot is accepted anyway if the MTR for the heat agrees', 'lô vẫn được chấp nhận nếu MTR của mẻ khớp'), ('the test is repeated on the same item until it passes', 'thử lại trên cùng chi tiết tới khi đạt')], '§7.', '§7', book='closed')
q8('M11.5', 'eval', 'When PMI shows alloying elements outside the specification ranges, the owner may still allow use if:', 'Khi PMI cho thấy nguyên tố ngoài dải tiêu chuẩn, chủ sở hữu vẫn có thể cho dùng nếu:',
  ('a person knowledgeable of damage mechanisms confirms satisfactory performance', 'người am hiểu cơ chế hư hỏng xác nhận vẫn làm việc tốt'), [('the supplier offers a discount', 'nhà cung cấp giảm giá'), ('the item is small-bore', 'chi tiết là ống nhánh nhỏ'), ('the MTR for that heat shows the correct grade and chemistry', 'MTR của mẻ đó ghi đúng mác và thành phần')], '§7 c).', '§7', diff=2)
q8('M11.5', 'eval', 'If a portable PMI method leads to potential rejection of a component, RP 578 allows:', 'Nếu PMI cầm tay dẫn tới khả năng loại chi tiết, RP 578 cho phép:',
  ('a more accurate analysis to determine acceptance', 'phân tích chính xác hơn để quyết định chấp nhận'), [('averaging with the MTR values', 'lấy trung bình với giá trị MTR'), ('accepting it after a hydrotest', 'chấp nhận sau thử thuỷ lực'), ('ignoring the result if within 50 % of the specified range', 'bỏ qua nếu sai trong 50 % dải quy định')], '§7 d).', '§7', diff=2)
q8('M11.5', 'ident', 'Persons responsible for reading color-coded materials should:', 'Người đọc mã màu vật liệu phải:',
  ('have their eyesight tested for color blindness', 'được kiểm tra thị lực, không mù màu'), [('hold an ASNT Level III certificate in visual testing', 'có chứng chỉ ASNT Level III kiểm bằng mắt'), ('be the material supplier', 'là nhà cung cấp vật liệu'), ('be API 570 certified', 'có chứng chỉ API 570')], '§8.2.2.', '§8.2.2', book='closed')
q8('M11.5', 'ident', 'Markers used for temporary identification of alloy components should not contain:', 'Bút đánh dấu tạm chi tiết hợp kim không được chứa:',
  ('metallic pigments (Al, Pb, Zn), sulfur or chlorides', 'bột kim loại (Al, Pb, Zn), lưu huỳnh hoặc clorua'), [('water-based solvents', 'dung môi gốc nước'), ('any paint color other than white or yellow on stainless steel', 'màu sơn khác trắng hoặc vàng trên inox'), ('fluorescent dyes', 'thuốc nhuộm huỳnh quang')], '§8.3.', '§8.3', diff=2)
q8('M11.5', 'ident', 'Color coding of alloy materials:', 'Mã màu vật liệu hợp kim:',
  ('is not a substitute for permanent manufacturer markings', 'không thay ký hiệu cố định của nhà sản xuất'), [('replaces the manufacturer markings once PMI has been done', 'thay ký hiệu nhà sản xuất khi đã làm PMI'), ('is mandatory per ASTM', 'bắt buộc theo ASTM'), ('replaces PMI records', 'thay hồ sơ PMI')], '§8.2.1; vd PFI ES-22.', '§8.2', diff=2)
q8('M11.5', 'rec', 'PMI records for new or existing equipment should be kept:', 'Hồ sơ PMI thiết bị mới hoặc hiện có nên lưu:',
  ('as long as the equipment exists in its original location', 'chừng nào thiết bị còn ở vị trí ban đầu'), [('for 5 years', '5 năm'), ('until the next turnaround inspection of the unit is completed', 'tới khi xong đợt kiểm dừng máy kế tiếp của đơn vị'), ('until the warranty expires', 'tới khi hết bảo hành')], '§9.2.', '§9.2', book='closed')
q8('M11.5', 'rec', 'Which is NOT listed as typical content of PMI records?', 'Điều nào KHÔNG thuộc nội dung điển hình hồ sơ PMI?',
  ('the purchase price of the material', 'giá mua vật liệu'), [('date of testing', 'ngày thử'), ('instrument identification number', 'số nhận dạng máy'), ('name of each person performing tests', 'tên người thử')], '§9.3.', '§9.3', diff=2)
q8('M11.5', 'stat', 'The limit of quantitation (LOQ) is typically defined as:', 'Giới hạn định lượng (LOQ) thường được định nghĩa là:',
  ('10 sigma, or 3.33 times the LOD', '10 sigma, hay 3,33 lần LOD'), [('3 sigma, equal to the LOD', '3 sigma, bằng LOD'), ('1 sigma above the mean', '1 sigma trên trung bình'), ('twice the instrument detection limit', 'gấp đôi giới hạn phát hiện của máy')], 'Annex A.', 'Annex A', diff=2)
q8('M11.5', 'stat', 'The limit of detection (LOD) is based on what confidence level?', 'Giới hạn phát hiện (LOD) dựa trên độ tin cậy nào?',
  ('99 % (3-sigma)', '99 % (3 sigma)'), [('68 % (1-sigma)', '68 % (1 sigma)'), ('95 % (2-sigma)', '95 % (2 sigma)'), ('50 % (median)', '50 % (trung vị)')], 'Annex A.', 'Annex A', diff=2)
q8('M11.5', 'stat', 'Bias in PMI measurement is:', 'Độ lệch (bias) trong đo PMI là:',
  ('a systematic error relative to the reference value', 'sai số hệ thống so với giá trị tham chiếu'), [('a random error between repeat readings', 'sai số ngẫu nhiên giữa các lần đo lặp'), ('the closeness of repeat results', 'mức gần nhau của kết quả lặp'), ('the lowest concentration that can be detected', 'nồng độ thấp nhất phát hiện được')], 'Annex A.', 'Annex A', diff=2)
q8('M11.5', 'stat', 'Precision describes:', 'Độ chụm (precision) mô tả:',
  ('closeness of agreement between independent test results', 'mức gần nhau giữa các kết quả thử độc lập'), [('closeness of a single result to the accepted reference value', 'mức gần của một kết quả với giá trị tham chiếu'), ('the systematic error', 'sai số hệ thống'), ('the detection limit', 'giới hạn phát hiện')], 'Annex A.', 'Annex A', diff=2)
q8('M11.5', 'stat', 'Reproducibility refers to duplicate analyses performed:', 'Độ tái lập là phép phân tích lặp được thực hiện:',
  ('by a different person, preferably with a different method or instrument', 'bởi người khác, tốt nhất bằng phương pháp hoặc máy khác'), [('by the same person using the same method within the shortest possible time', 'bởi cùng người, cùng phương pháp, trong thời gian ngắn nhất'), ('on a blank sample', 'trên mẫu trắng'), ('by the manufacturer only', 'chỉ bởi nhà sản xuất')], 'Annex A.', 'Annex A', diff=2)
for sd_ in [0.01, 0.004, 0.02]:
    q8('M11.5', 'stat', f'A PMI analyzer shows a standard deviation of {sd_} % on a blank for an element. Using RP 578 Annex A, the LOD and LOQ are about:',
       f'Máy PMI có độ lệch chuẩn {sd_} % trên mẫu trắng cho một nguyên tố. Theo Annex A, LOD và LOQ khoảng:',
       same(f'LOD {3 * sd_:.3f} %, LOQ {10 * sd_:.3f} %'), [same(f'LOD {sd_:.3f} %, LOQ {3 * sd_:.3f} %'), same(f'LOD {2 * sd_:.3f} %, LOQ {6 * sd_:.3f} %'), same(f'LOD {3 * sd_:.3f} %, LOQ {6 * sd_:.3f} %')],
       f'Annex A: LOD = 3σ = {3 * sd_:.3f} %; LOQ = 10σ = {10 * sd_:.3f} %.', 'Annex A', diff=3)
q8('M11.5', 'stat', 'For a normal distribution, about what percentage of data lies within two standard deviations of the mean?', 'Với phân bố chuẩn, khoảng bao nhiêu % dữ liệu nằm trong ±2 độ lệch chuẩn?',
  same('95 %'), [same('68 %'), same('99.7 %'), same('50 %')], 'Annex A.', 'Annex A')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
