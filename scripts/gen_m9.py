#!/usr/bin/env python3
"""Sinh ngân hàng câu hỏi chương M9 (API RP 571 3rd Ed. 2020) -> content/certs/api570/questions/M9.json
Câu PHATECO tự soạn; câu tính toán tính bằng Python. Đáp án đúng xoay vòng A–D.
Chạy: python3 scripts/gen_m8.py
"""
import json, os, random

random.seed(5709)
OUT = os.path.join(os.path.dirname(__file__), '..', 'content', 'certs', 'api570', 'questions', 'M9.json')
Q = []
R = "API RP 571-2020"


def add(lesson, topic, stem, stem_vi, correct, distract, explain, ref, book='open', diff=1, bok='V', verify=False):
    pos = len(Q) % 4
    ds = distract[:]
    random.shuffle(ds)
    opts = ds[:pos] + [correct] + ds[pos:]
    assert len(set(o[0] for o in opts)) == 4, stem
    Q.append({'id': f'M9-Q{len(Q) + 1:03d}', 'lesson': lesson, 'type': 'single', 'book': book, 'bok': bok,
              'topic': topic, 'diff': diff, 'stem': stem, 'stem_vi': stem_vi,
              'options': [o[0] for o in opts], 'options_vi': [o[1] for o in opts], 'answer': [pos],
              'explain_vi': explain, 'ref': ref, 'verify': verify})


def same(x):
    return (x, x)


def q(lesson, topic, stem, stem_vi, c, d, ex, ref, book='open', diff=1, v=False):
    add(lesson, topic, stem, stem_vi, c, d, ex, f'{R} {ref}', book=book, diff=diff, verify=v)


# ---------- M9.1 định nghĩa, ăn mòn bên ngoài ----------
q('M9.1', 'def', 'Per RP 571, a low-alloy steel contains up to:', 'Theo RP 571, thép hợp kim thấp chứa tới:',
  same('9 % chromium'), [same('12 % chromium'), same('5 % chromium'), same('2¼ % chromium')], '§2: tới 9 % Cr.', '§2', book='closed')
q('M9.1', 'def', 'Per RP 571, a stainless steel contains at least:', 'Theo RP 571, inox chứa ít nhất:',
  same('10.5 % chromium'), [same('12 % chromium'), same('18 % chromium and 8 % nickel'), same('9 % chromium')], '§2.', '§2', book='closed')
q('M9.1', 'def', 'Nickel-based alloys in RP 571 contain:', 'Hợp kim niken theo RP 571 chứa:',
  same('more than 30 % nickel'), [same('more than 8 % nickel'), same('more than 50 % nickel'), same('more than 18 % nickel')], '§2.', '§2', diff=2)
q('M9.1', 'def', 'The austenitic structure (face-centered cubic) is normally found in:', 'Cấu trúc austenit (lập phương tâm mặt) thường có ở:',
  ('300 series SS and nickel-based alloys', 'inox 300 và hợp kim niken'), [('carbon steel and 400 series SS', 'thép cacbon và inox 400'), ('low-alloy Cr-Mo steels after welding', 'thép Cr-Mo sau khi hàn'), ('martensitic and ferritic 400 series stainless steels', 'inox 400 mactenxit và ferit')], '§2.', '§2')
q('M9.1', 'def', 'HSLA steels achieve higher strength by adding Ti, V or Nb in amounts of:', 'Thép HSLA tăng bền nhờ thêm Ti, V, Nb với lượng:',
  same('less than 0.1 %'), [same('1 % to 2 %'), same('up to 9 %'), same('more than 0.5 %')], '§2.', '§2', diff=2)
q('M9.1', 'def', 'Which is a martensitic stainless steel per RP 571?', 'Mác nào là inox mactenxit theo RP 571?',
  same('Type 410'), [same('Type 304L'), same('Type 430'), same('Alloy 2205')], '§2: 410, 416, 420, 440.', '§2', diff=2)
q('M9.1', 'def', 'The "L" suffix on 300 series SS (e.g., 316L) indicates:', 'Hậu tố "L" ở inox 300 (vd 316L) chỉ:',
  ('a controlled low carbon range', 'dải cacbon thấp được kiểm soát'), [('a controlled high carbon range', 'dải cacbon cao'), ('a low nickel content', 'niken thấp'), ('a lightweight wall pipe', 'ống thành mỏng')], '§2.', '§2')
q('M9.1', 'atm', 'Atmospheric corrosion rates increase with temperature up to about:', 'Tốc độ ăn mòn khí quyển tăng theo nhiệt độ tới khoảng:',
  same('250 °F (120 °C)'), [same('140 °F (60 °C)'), same('350 °F (175 °C)'), same('500 °F (260 °C)')], '3.8.3.', '3.8', book='closed')
q('M9.1', 'atm', 'Typical atmospheric corrosion rate of carbon steel in a marine environment:', 'Tốc độ ăn mòn khí quyển điển hình của thép ở môi trường biển:',
  same('about 20 mpy'), [same('about 1 mpy'), same('about 5 mpy'), same('about 50 mpy')], '3.8.3.', '3.8', diff=2)
q('M9.1', 'atm', 'Typical atmospheric corrosion rate in a dry rural environment:', 'Tốc độ ăn mòn khí quyển ở nông thôn khô:',
  same('less than 1 mpy'), [same('1 to 3 mpy'), same('between 5 and 10 mpy'), same('about 20 mpy')], '3.8.3.', '3.8', diff=2)
q('M9.1', 'atm', 'A location very prone to atmospheric corrosion on piping is:', 'Vị trí rất dễ bị ăn mòn khí quyển trên đường ống:',
  ('where the pipe rests on supports and traps water', 'chỗ ống tựa trên giá đỡ, đọng nước'), [('the inside of a pipe in dry natural gas service, well above the dew point', 'mặt trong ống khí tự nhiên khô, cao hơn điểm sương nhiều'), ('insulated piping operating at 600 °F', 'ống bảo ôn vận hành 600 °F'), ('underground pipe below the frost line', 'ống chôn dưới lớp đất đóng băng')], '3.8.5.', '3.8')
q('M9.1', 'cui', 'For insulated carbon steel, refiners focus CUI efforts on operating temperatures between:', 'Với thép cacbon có bảo ôn, nhà máy tập trung CUI trong dải:',
  same('10 °F and 350 °F (−12 °C and 175 °C)'), [same('140 °F and 350 °F (60 °C and 175 °C)'), same('280 °F and 350 °F (140 °C and 175 °C)'), same('32 °F and 212 °F (0 °C and 100 °C)')], '3.22.3.', '3.22', book='closed')
q('M9.1', 'cui', 'For insulated 300 series SS, where Cl SCC is the concern, the CUI focus range is:', 'Với inox 300 có bảo ôn (lo Cl SCC), dải nhiệt độ cần quan tâm:',
  same('140 °F to 350 °F (60 °C to 175 °C)'), [same('10 °F to 350 °F (−12 °C to 175 °C)'), same('280 °F to 350 °F (140 °C to 175 °C)'), same('212 °F to 500 °F (100 °C to 260 °C)')], '3.22.3.', '3.22', diff=2)
q('M9.1', 'cui', 'For duplex stainless steel under insulation, the focus range is:', 'Với duplex dưới bảo ôn, dải cần quan tâm:',
  same('280 °F to 350 °F (140 °C to 175 °C)'), [same('140 °F to 350 °F (60 °C to 175 °C)'), same('10 °F to 350 °F (−12 °C to 175 °C)'), same('350 °F to 500 °F (175 °C to 260 °C)')], '3.22.3.', '3.22', diff=3)
q('M9.1', 'cui', 'The extent of CUI attack depends mostly on:', 'Mức độ CUI phụ thuộc nhiều nhất vào:',
  ('the total time the equipment remains wet', 'tổng thời gian thiết bị bị ướt'), [('the thickness of the insulation jacket', 'chiều dày vỏ bọc bảo ôn'), ('the pipe schedule and diameter only', 'chỉ schedule và đường kính ống'), ('the age of the plant regardless of wetting', 'tuổi nhà máy, bất kể ướt hay không')], '3.22.3.', '3.22', diff=2)
q('M9.1', 'cui', 'The best mitigation of CUI per RP 571 is:', 'Biện pháp tốt nhất chống CUI theo RP 571:',
  ('applying an appropriate coating before insulating', 'sơn phủ phù hợp trước khi bảo ôn'), [('using thicker calcium silicate insulation', 'dùng bảo ôn canxi silicat dày hơn'), ('removing all insulation jacketing', 'bỏ toàn bộ vỏ bọc bảo ôn'), ('raising the operating temperature above 212 °F to keep the insulation dry', 'nâng nhiệt độ vận hành trên 212 °F để bảo ôn luôn khô')], '3.22.6.', '3.22')
q('M9.1', 'cui', 'Which is a CUI-susceptible location?', 'Vị trí nào dễ bị CUI?',
  ('insulation plug holes left open after UT readings', 'lỗ nút đo dày bị bỏ ngỏ sau khi đo UT'), [('uninsulated pipe on a sunny rack', 'ống không bảo ôn trên giá nắng'), ('insulated pipe operating continuously at 600 °F with no shutdowns', 'ống bảo ôn vận hành liên tục 600 °F, không dừng máy'), ('pipe inside a dry, heated building', 'ống trong nhà khô, có sưởi')], '3.22.5.', '3.22')
q('M9.1', 'cui', 'Older calcium silicate insulation on 300 series SS can cause:', 'Bảo ôn canxi silicat cũ trên inox 300 có thể gây:',
  ('pitting, crevice corrosion and Cl SCC from chlorides', 'rỗ, ăn mòn kẽ và Cl SCC do clorua'), [('sulfidation from sulfur in the binder', 'lưu hoá do lưu huỳnh trong chất kết dính'), ('caustic gouging under the jacket', 'khoét rãnh do xút dưới vỏ'), ('galvanic corrosion between the stainless steel and the aluminum jacket', 'ăn mòn galvanic giữa inox và vỏ bọc nhôm')], '3.22.5.', '3.22', diff=2)
q('M9.1', 'cui', 'Thin aluminum foil wrapped on stainless steel under insulation helps because:', 'Lá nhôm quấn quanh inox dưới bảo ôn có ích vì:',
  ('it is a barrier and its galvanic effect helps prevent Cl SCC', 'là lớp chắn và hiệu ứng galvanic giúp chống Cl SCC'), [('it reflects heat and lowers the metal temperature', 'phản xạ nhiệt, hạ nhiệt độ kim loại'), ('it absorbs and permanently binds all chlorides leached from the insulation', 'hấp thụ và giữ vĩnh viễn mọi clorua rỉ ra từ bảo ôn'), ('it allows UT readings through the insulation', 'cho phép đo UT xuyên qua bảo ôn')], '3.22.6.', '3.22', diff=2)
q('M9.1', 'cui', 'Non-invasive methods such as neutron backscatter and infrared thermography are used to:', 'Neutron tán xạ ngược và ảnh nhiệt được dùng để:',
  ('identify wet insulation, without finding 100 % of damage', 'tìm bảo ôn ướt, không tìm được 100 % hư hỏng'), [('measure the remaining wall thickness exactly at every location on the line', 'đo chính xác chiều dày còn lại ở mọi vị trí trên tuyến'), ('detect Cl SCC cracks in stainless steel', 'phát hiện nứt Cl SCC ở inox'), ('replace insulation removal in all cases', 'thay việc bóc bảo ôn mọi trường hợp')], '3.22.7.', '3.22', diff=2)
q('M9.1', 'cui', 'The most effective way to find all CUI damage is:', 'Cách hiệu quả nhất để tìm mọi hư hỏng CUI:',
  ('complete removal of insulation and inspection', 'bóc toàn bộ bảo ôn và kiểm tra'), [('random UT readings taken through the existing inspection plugs', 'đo UT ngẫu nhiên qua các nút đo sẵn có'), ('infrared thermography of the jacket', 'ảnh nhiệt vỏ bọc'), ('hydrostatic testing of the line', 'thử thuỷ lực đường ống')], '3.22.7.', '3.22')
q('M9.1', 'soil', 'The area of buried piping usually most susceptible to soil corrosion is:', 'Vùng ống chôn thường dễ bị ăn mòn đất nhất:',
  same('the soil-to-air interface'), [('the deepest buried section', 'đoạn chôn sâu nhất'), ('the section under concrete paving', 'đoạn dưới nền bê tông'), ('the welds at road crossings', 'mối hàn ở chỗ băng qua đường')], '3.57.3.', '3.57', book='closed')
q('M9.1', 'soil', 'Regarding soil corrosivity, RP 571 states:', 'Về tính ăn mòn của đất, RP 571 nói:',
  ('no single parameter can determine it', 'không có một thông số duy nhất xác định được'), [('soil resistivity alone fully determines it', 'chỉ điện trở suất là đủ'), ('soil pH alone fully determines it', 'chỉ pH đất là đủ'), ('only the moisture content matters', 'chỉ độ ẩm là quan trọng')], '3.57.3.', '3.57', diff=2)
q('M9.1', 'soil', 'The most effective protection against soil corrosion is:', 'Bảo vệ chống ăn mòn đất hiệu quả nhất:',
  ('a combination of coating and cathodic protection', 'kết hợp lớp phủ và bảo vệ catốt'), [('increasing the pipe wall thickness', 'tăng chiều dày thành ống'), ('backfilling with crushed rock', 'lấp bằng đá dăm'), ('painting only the soil-to-air interface with a high-build coating', 'chỉ sơn mặt phân cách đất–khí bằng sơn dày')], '3.57.6.', '3.57')
q('M9.1', 'soil', 'A pressure test of buried piping:', 'Thử áp đường ống chôn:',
  ('shows whether it leaks now, not the degree of corrosion', 'cho biết hiện có rò không, không cho biết mức ăn mòn'), [('gives the remaining wall thickness', 'cho biết chiều dày còn lại'), ('locates coating holidays', 'định vị lỗ thủng lớp phủ'), ('verifies cathodic protection levels along the entire buried line', 'xác nhận mức bảo vệ catốt dọc toàn tuyến chôn')], '3.57.7.', '3.57', diff=2)
q('M9.1', 'soil', 'A close-interval potential survey on buried piping is used to:', 'Khảo sát điện thế cự ly gần trên ống chôn dùng để:',
  ('verify protective cathodic potential along the line', 'xác nhận điện thế bảo vệ catốt dọc tuyến'), [('measure the wall thickness at each girth weld along the line', 'đo chiều dày ở từng mối hàn vòng dọc tuyến'), ('detect stress corrosion cracks', 'phát hiện nứt ăn mòn ứng suất'), ('find leaks by gas sniffing', 'tìm rò bằng dò khí')], '3.57.7.', '3.57', diff=2)
q('M9.1', 'galv', 'Which is NOT required for galvanic corrosion?', 'Điều nào KHÔNG cần cho ăn mòn galvanic?',
  ('a temperature above 140 °F', 'nhiệt độ trên 140 °F'), [('two metals with different potentials', 'hai kim loại khác điện thế'), ('an electrical connection between them', 'nối điện giữa chúng'), ('a common continuous electrolyte', 'chung một chất điện ly liên tục')], '3.31.3.', '3.31', book='closed')
q('M9.1', 'galv', 'In a galvanic couple, the metal that corrodes faster is:', 'Trong cặp galvanic, kim loại bị ăn mòn nhanh hơn là:',
  ('the more active metal (anode)', 'kim loại hoạt động hơn (cực dương)'), [('the more noble metal (cathode)', 'kim loại quý hơn (cực âm)'), ('whichever has the larger area', 'kim loại có diện tích lớn hơn'), ('whichever is thicker', 'kim loại dày hơn')], '3.31.3.', '3.31', book='closed')
q('M9.1', 'galv', 'The most severe galvanic attack occurs with:', 'Ăn mòn galvanic nặng nhất khi:',
  ('a small anode and a large cathode', 'cực dương nhỏ, cực âm lớn'), [('a large anode and a small cathode', 'cực dương lớn, cực âm nhỏ'), ('equal anode and cathode areas', 'diện tích hai cực bằng nhau'), ('metals close together in the series', 'hai kim loại gần nhau trong dãy')], '3.31.3.', '3.31')
q('M9.1', 'galv', 'Coating only the more active metal of a galvanic couple can be harmful because:', 'Chỉ sơn kim loại hoạt động hơn có thể gây hại vì:',
  ('coating defects create a very small anode area', 'chỗ sơn hỏng tạo cực dương rất nhỏ'), [('the coating becomes the cathode', 'lớp sơn trở thành cực âm'), ('the noble metal then corrodes instead of the active metal', 'kim loại quý lại bị ăn mòn thay cho kim loại hoạt động'), ('coatings conduct current to the soil', 'lớp sơn dẫn dòng xuống đất')], '3.31.6.', '3.31', diff=2)
q('M9.1', 'galv', 'Galvanic corrosion between flanged piping of different metals can be prevented by:', 'Ăn mòn galvanic giữa hai mặt bích khác kim loại được ngăn bằng:',
  ('insulating gaskets and bolt sleeves (isolation flanges)', 'gioăng và ống lót bu lông cách điện'), [('using a thicker spiral wound gasket with a stainless steel inner ring', 'dùng gioăng xoắn dày hơn có vòng trong inox'), ('torquing the bolts to a higher value', 'xiết bu lông chặt hơn'), ('painting only the noble pipe', 'chỉ sơn ống kim loại quý')], '3.31.6.', '3.31', diff=2)

# ---------- M9.2 SCC ----------
q('M9.2', 'amine', 'Amine SCC most often occurs:', 'Amine SCC thường xảy ra:',
  ('at or near non-PWHT carbon steel welds', 'tại hoặc cạnh mối hàn thép cacbon chưa PWHT'), [('in 300 series SS base metal far from welds', 'trong inox 300 xa mối hàn'), ('only in rich amine above 400 °F', 'chỉ ở amin giàu trên 400 °F'), ('on the external surface under insulation', 'mặt ngoài dưới bảo ôn')], '3.3.1.', '3.3', book='closed')
q('M9.2', 'amine', 'Which amine service is more likely to cause amine SCC?', 'Dịch vụ amin nào dễ gây amine SCC hơn?',
  ('lean amine', 'amin nghèo'), [('rich amine', 'amin giàu'), ('pure (anhydrous) alkanolamine', 'alkanolamin nguyên chất'), ('amine vapor with no water', 'hơi amin không có nước')], '3.3.3.', '3.3', book='closed')
q('M9.2', 'amine', 'Which amines are most often associated with amine SCC?', 'Các amin nào hay gắn với amine SCC nhất?',
  same('MEA and DEA'), [same('MDEA and DIPA'), same('DGA only'), same('DIPA only')], '3.3.3.', '3.3', diff=2)
q('M9.2', 'amine', 'The effect of amine concentration on amine SCC is:', 'Ảnh hưởng của nồng độ amin tới amine SCC:',
  ('not significant', 'không đáng kể'), [('cracking only occurs above 30 % amine', 'chỉ nứt khi amin trên 30 %'), ('cracking only occurs below 10 % amine', 'chỉ nứt khi amin dưới 10 %'), ('higher concentration always prevents cracking', 'nồng độ cao luôn ngăn nứt')], '3.3.3.', '3.3', diff=3)
q('M9.2', 'amine', 'Recommended stress-relief temperature to prevent amine SCC of carbon steel welds:', 'Nhiệt độ giảm ứng suất khuyến nghị để chống amine SCC:',
  same('1175 ± 25 °F (635 ± 15 °C)'), [same('1150 °F (620 °C) minimum, 1 h'), same('1000 ± 25 °F (540 ± 15 °C)'), same('1300 ± 25 °F (705 ± 15 °C)')], '3.3.6.', '3.3', diff=2)
q('M9.2', 'amine', 'Amine SCC cracks in carbon steel are typically:', 'Vết nứt amine SCC ở thép cacbon thường:',
  ('intergranular and oxide filled, with some branching', 'theo biên hạt, chứa oxit, có nhánh'), [('transgranular and highly branched, with no oxide inside the crack', 'xuyên hạt, nhiều nhánh, trong vết nứt không có oxit'), ('straight, single cracks with beach marks', 'thẳng, đơn, có vết bãi biển'), ('blisters parallel to the surface', 'phồng rộp song song bề mặt')], '3.3.5.', '3.3', diff=2)
q('M9.2', 'amine', 'Why is PWHT now recommended for amine service regardless of operating temperature?', 'Vì sao PWHT được khuyến nghị cho amin bất kể nhiệt độ vận hành?',
  ('steam out and amine carryover can cause cracking', 'steam out và amin cuốn theo cũng gây nứt'), [('amine is flammable at all temperatures', 'amin dễ cháy ở mọi nhiệt độ'), ('PWHT increases the corrosion allowance', 'PWHT tăng lượng dư ăn mòn'), ('ASME B31.3 requires PWHT for all welds in amine service', 'B31.3 bắt buộc PWHT mọi mối hàn trong dịch vụ amin')], '3.3.3.', '3.3', diff=3)
q('M9.2', 'amine', 'Which method should NOT be the only means of detecting amine SCC?', 'Phương pháp nào KHÔNG nên là cách duy nhất để tìm amine SCC?',
  same('PT'), [same('WFMT'), same('ACFM'), ('angle beam UT', 'UT góc')], '3.3.7: vết nứt chứa oxit, khít.', '3.3', diff=2)
q('M9.2', 'caus', 'Caustic SCC can occur at low caustic levels (50–100 ppm) when:', 'Caustic SCC xảy ra ở mức xút thấp (50–100 ppm) khi:',
  ('a concentrating mechanism is present', 'có cơ chế cô đặc'), [('the temperature is below ambient', 'nhiệt độ dưới nhiệt độ môi trường'), ('the steel has been PWHT\'d', 'thép đã được PWHT'), ('the caustic is free of all contaminants', 'xút không có tạp chất')], '3.15.3.', '3.15', diff=2)
q('M9.2', 'caus', 'An effective stress relief to prevent caustic SCC of carbon steel is:', 'Giảm ứng suất hiệu quả chống caustic SCC thép cacbon:',
  same('1150 °F (620 °C) minimum, held at least 1 h'), [same('1175 ± 25 °F (635 ± 15 °C), held only 15 min'), same('900 °F (480 °C) minimum, held 2 h'), same('1350 °F (730 °C) minimum, held 4 h')], '3.15.6.', '3.15', diff=2)
q('M9.2', 'caus', 'Compared with carbon steel, 300 series SS resistance to caustic SCC is:', 'So với thép cacbon, inox 300 chống caustic SCC:',
  ('little better', 'không hơn bao nhiêu'), [('much better; it is immune', 'tốt hơn nhiều, miễn nhiễm'), ('better only above 300 °F', 'tốt hơn chỉ trên 300 °F'), ('better only in KOH solutions', 'tốt hơn chỉ trong dung dịch KOH')], '3.15.6.', '3.15', diff=2)
q('M9.2', 'caus', 'Alloys most resistant to caustic SCC are:', 'Hợp kim chống caustic SCC tốt nhất:',
  same('nickel-based alloys'), [same('300 series SS'), same('carbon steels'), same('duplex stainless steels')], '3.15.2.', '3.15')
q('M9.2', 'caus', 'Steam out of non-PWHT carbon steel equipment after caustic service:', 'Steam out thiết bị thép chưa PWHT sau khi chứa xút:',
  ('should be avoided; if needed, water wash first and use low-pressure steam briefly', 'nên tránh; nếu cần thì rửa nước trước, dùng hơi áp thấp, ngắn'), [('is recommended to remove caustic quickly', 'được khuyến nghị để tẩy xút nhanh'), ('is acceptable with high-pressure steam', 'chấp nhận được với hơi áp cao'), ('has no effect on cracking', 'không ảnh hưởng tới nứt')], '3.15.6.', '3.15', diff=2)
q('M9.2', 'caus', 'Contaminants in caustic that increase SCC likelihood even at "safe" low temperatures are:', 'Tạp chất trong xút làm tăng nứt cả ở vùng nhiệt độ thấp "an toàn":',
  same('sulfides'), [same('carbonates'), same('nitrates'), same('silicates')], '3.15.3.', '3.15', diff=3)
q('M9.2', 'caus', 'Caustic SCC on the steel surface is often described as:', 'Caustic SCC trên bề mặt thép thường mô tả là:',
  ('a spider web of small cracks', 'mạng nhện vết nứt nhỏ'), [('uniform thinning with red rust', 'mỏng đều có gỉ đỏ'), ('hydrogen blisters', 'phồng rộp hydro'), ('directional grooves', 'rãnh có hướng')], '3.15.5.', '3.15')
q('M9.2', 'causc', 'Caustic gouging is:', 'Khoét rãnh do xút là:',
  ('localized metal loss where caustic concentrates', 'mất kim loại cục bộ nơi xút cô đặc'), [('intergranular cracking of 300 series SS', 'nứt theo biên hạt inox 300'), ('erosion by caustic droplets carried in high-velocity steam', 'xói mòn do giọt xút cuốn theo hơi tốc độ cao'), ('pitting under insulation', 'rỗ dưới bảo ôn')], '3.14.1.', '3.14')
q('M9.2', 'causc', 'High-strength caustic causes general corrosion of carbon steel above about:', 'Xút đậm đặc ăn mòn đều thép cacbon trên khoảng:',
  same('170 °F (75 °C)'), [same('120 °F (50 °C)'), same('300 °F (150 °C)'), same('450 °F (230 °C)')], '3.14.3.', '3.14', diff=2)
q('M9.2', 'causc', 'Deposits in caustic gouging areas may mask damage, so inspection may require:', 'Cặn ở chỗ khoét rãnh do xút che hư hỏng nên kiểm tra có thể cần:',
  ('probing suspect areas with a sharp instrument', 'chọc thử chỗ nghi ngờ bằng dụng cụ nhọn'), [('magnetic particle testing performed directly over the deposits', 'MT làm trực tiếp trên lớp cặn'), ('hardness testing of the deposits', 'đo độ cứng lớp cặn'), ('only acoustic emission testing', 'chỉ thử phát xạ âm')], '3.14.5.', '3.14', diff=2)
q('M9.2', 'causc', 'Which material has much lower corrosion rates in hot high-strength caustic?', 'Vật liệu nào ăn mòn chậm hơn nhiều trong xút đặc nóng?',
  same('Alloy 400'), [same('Type 304 SS'), same('carbon steel'), same('Type 410 SS')], '3.14.6.', '3.14', diff=2)
q('M9.2', 'cl', 'Which material is NOT susceptible to chloride SCC?', 'Vật liệu nào KHÔNG bị Cl SCC?',
  same('carbon steel'), [same('Type 304 SS'), same('Type 316L SS'), same('Type 321 SS')], '3.17.6.', '3.17', book='closed')
q('M9.2', 'cl', 'Chloride SCC usually occurs at metal temperatures above about:', 'Cl SCC thường xảy ra khi nhiệt độ kim loại trên khoảng:',
  same('140 °F (60 °C)'), [same('250 °F (120 °C)'), same('70 °F (21 °C)'), same('400 °F (205 °C)')], '3.17.3.', '3.17', book='closed')
q('M9.2', 'cl', 'Greatest susceptibility to chloride SCC is in stainless steels with nickel content of:', 'Inox nhạy Cl SCC nhất khi niken:',
  same('8 % to 12 %'), [same('18 % to 25 %'), same('35 % to 45 %'), same('2 % to 5 %')], '3.17.3.', '3.17', diff=2)
q('M9.2', 'cl', 'Alloys with nickel content above which value are nearly immune to Cl SCC in refining?', 'Hợp kim có Ni trên mức nào gần như miễn Cl SCC trong lọc dầu?',
  same('45 %'), [same('12 %'), same('25 %'), same('30 %')], '3.17.3.', '3.17', diff=3)
q('M9.2', 'cl', 'Regarding a lower limit of chloride below which Cl SCC cannot occur, RP 571 says:', 'Về ngưỡng clorua dưới đó không thể có Cl SCC, RP 571 nói:',
  ('no practical lower limit exists, because chlorides concentrate', 'không có ngưỡng dưới thực tế vì clorua cô đặc được'), [('the limit is 50 ppm chloride', 'ngưỡng là 50 ppm'), ('the limit is 1 ppm chloride', 'ngưỡng là 1 ppm'), ('the limit depends only on pH', 'ngưỡng chỉ tuỳ pH')], '3.17.3.', '3.17', diff=2)
q('M9.2', 'cl', 'Cl SCC cracks in 300 series SS are typically:', 'Vết nứt Cl SCC ở inox 300 thường:',
  ('transgranular and highly branched', 'xuyên hạt và nhiều nhánh'), [('intergranular and oxide filled', 'theo biên hạt, chứa oxit'), ('single and straight with beach marks', 'đơn, thẳng, có vết bãi biển'), ('wide and filled with sulfide scale', 'rộng, chứa cặn sunfua')], '3.17.5.', '3.17', diff=2)
q('M9.2', 'cl', 'At pH values below about 2, chloride environments tend to cause:', 'Ở pH dưới khoảng 2, môi trường clorua thường gây:',
  ('uniform corrosion rather than SCC', 'ăn mòn đều hơn là SCC'), [('rapid transgranular SCC', 'SCC xuyên hạt nhanh'), ('no corrosion at all', 'không ăn mòn'), ('caustic SCC', 'caustic SCC')], '3.17.3.', '3.17', diff=3)
q('M9.2', 'cl', 'To reduce Cl SCC risk when hydrotesting 300 series SS:', 'Để giảm Cl SCC khi thử thuỷ lực inox 300:',
  ('use low-chloride water and dry out promptly', 'dùng nước ít clorua và làm khô ngay'), [('use seawater and leave it in place', 'dùng nước biển và để nguyên'), ('heat the water above 200 °F', 'đun nước trên 200 °F'), ('add caustic to raise the pH to 12 before filling the system', 'thêm xút nâng pH lên 12 trước khi bơm đầy')], '3.17.6.', '3.17')
q('M9.2', 'cl', 'External Cl SCC of insulated 300 series SS is of most concern between:', 'Cl SCC mặt ngoài inox 300 có bảo ôn đáng lo nhất trong dải:',
  same('140 °F and 400 °F (60 °C and 205 °C)'), [same('10 °F and 140 °F (−12 °C and 60 °C)'), same('400 °F and 800 °F (205 °C and 425 °C)'), same('32 °F and 100 °F (0 °C and 38 °C)')], '3.17.4.', '3.17', diff=2)

# ---------- M9.3 ----------
q('M9.3', 'blr', 'Oxygen corrosion in boiler water systems is normally:', 'Ăn mòn do oxy trong hệ nồi hơi thường là:',
  ('pitting type damage', 'dạng rỗ'), [('smooth grooving', 'rãnh nhẵn'), ('intergranular cracking', 'nứt theo biên hạt'), ('hydrogen blistering', 'phồng rộp hydro')], '3.9.5.', '3.9', book='closed')
q('M9.3', 'blr', 'Carbon dioxide corrosion in condensate systems is normally:', 'Ăn mòn do CO2 trong hệ nước ngưng thường:',
  ('smooth, but can cause grooving', 'nhẵn, có thể thành rãnh'), [('deep isolated pits with tubercles', 'rỗ sâu riêng lẻ có nốt gỉ'), ('branched transgranular cracks', 'nứt xuyên hạt nhiều nhánh'), ('spider-web cracking', 'nứt mạng nhện')], '3.9.5.', '3.9', diff=2)
q('M9.3', 'blr', 'The most critical temperature for flow-accelerated corrosion (FAC) is about:', 'Nhiệt độ nguy nhất cho FAC khoảng:',
  same('300 °F (150 °C)'), [same('140 °F (60 °C)'), same('212 °F (100 °C)'), same('500 °F (260 °C)')], '3.9.3.', '3.9', diff=2)
q('M9.3', 'blr', 'FAC wall thinning typically occurs:', 'Mỏng do FAC thường xảy ra:',
  ('just downstream of flow disturbances such as orifices and elbows', 'ngay sau chỗ xáo trộn dòng như lỗ tiết lưu, co'), [('upstream of control valves only', 'chỉ trước van điều khiển'), ('in stagnant dead-legs', 'ở nhánh cụt nước đọng'), ('at the top of horizontal runs only', 'chỉ ở đỉnh ống nằm ngang')], '3.9.5.', '3.9', diff=2)
q('M9.3', 'blr', 'A BFW pH range often recommended to control FAC is:', 'pH nước cấp nồi hơi thường khuyến nghị để chống FAC:',
  same('9.2 to 9.6'), [same('7.0 to 7.5'), same('8.0 to 8.5'), same('10.5 to 11.0')], '3.9.6.', '3.9', diff=3)
q('M9.3', 'blr', 'Which connections are especially susceptible in boiler water and condensate systems?', 'Mối nối nào đặc biệt dễ bị trong hệ nồi hơi, nước ngưng?',
  same('threaded connections'), [same('flanged connections'), same('butt-welded connections'), same('socket-welded connections')], '3.9.4.', '3.9', diff=2)
q('M9.3', 'blr', 'For boilers, RP 571 states that on-line inspection methods are:', 'Với nồi hơi, RP 571 nói phương pháp kiểm trực tuyến:',
  ('not practical; UT and RT are done offline', 'không thực tế; UT, RT làm khi dừng'), [('routinely performed using guided wave UT from outside', 'làm thường xuyên bằng GWT từ bên ngoài'), ('required monthly by RP 571', 'RP 571 bắt buộc hằng tháng'), ('limited to acoustic emission', 'chỉ dùng phát xạ âm')], '3.9.7.', '3.9', diff=2)
q('M9.3', 'hcl', 'Carbon steel suffers excessive HCl corrosion when the pH is below about:', 'Thép cacbon bị ăn mòn HCl mạnh khi pH dưới khoảng:',
  same('4.5'), [same('6.0'), same('2.0'), same('7.0')], '3.37.3.', '3.37', book='closed')
q('M9.3', 'hcl', 'Resistance of 300 and 400 series SS to HCl is:', 'Inox 300 và 400 chịu HCl:',
  ('not useful at any concentration or temperature', 'không dùng được ở bất kỳ nồng độ, nhiệt độ nào'), [('good in dilute HCl below 200 °F if no oxidizers are present', 'tốt trong HCl loãng dưới 200 °F nếu không có chất oxy hoá'), ('good when oxidizers are present', 'tốt khi có chất oxy hoá'), ('better than Alloy 400 and titanium', 'tốt hơn Alloy 400 và titan')], '3.37.3.', '3.37', book='closed')
q('M9.3', 'hcl', 'Materials with good resistance to dilute HCl in many refinery applications include:', 'Vật liệu chịu HCl loãng tốt trong nhiều ứng dụng:',
  ('Alloy 400 and titanium', 'Alloy 400 và titan'), [('Type 304 and Type 410', 'inox 304 và 410'), ('carbon steel and 1¼Cr steel', 'thép cacbon và thép 1¼Cr'), ('admiralty brass and aluminum', 'đồng admiralty và nhôm')], '3.37.3.', '3.37', diff=2)
q('M9.3', 'hcl', 'In crude unit overheads, HCl corrosion is most severe where:', 'Ở đỉnh tháp chưng cất, ăn mòn HCl nặng nhất ở:',
  ('the first droplets of water condense', 'chỗ giọt nước đầu tiên ngưng tụ'), [('the vapor is superheated and dry', 'hơi quá nhiệt, khô'), ('the reflux drum hydrocarbon outlet line', 'đường ra hydrocacbon của bình hồi lưu'), ('the tower bottom pump discharge', 'đường đẩy bơm đáy tháp')], '3.37.4.', '3.37', diff=2)
q('M9.3', 'hcl', 'A common target for chlorides in the crude tower overhead accumulator water is:', 'Mục tiêu clorua thường dùng ở nước bình tách đỉnh tháp dầu thô:',
  same('20 ppm or less'), [same('200 ppm or less'), same('2 ppm or less'), same('500 ppm or less')], '3.37.6.', '3.37', diff=3)
q('M9.3', 'hcl', 'Neutralizing and filming amines in the crude overhead are injected:', 'Amin trung hoà và tạo màng ở đỉnh tháp dầu thô được phun:',
  ('before the water dew point', 'trước điểm sương của nước'), [('after the overhead accumulator', 'sau bình tách đỉnh'), ('into the crude tower bottoms', 'vào đáy tháp'), ('into the desalter wash water only', 'chỉ vào nước rửa bộ khử muối')], '3.37.6.', '3.37', diff=2)
q('M9.3', 'hcl', 'A visual sign that may indicate HCl corrosion of carbon steel is:', 'Dấu hiệu bằng mắt có thể cho thấy ăn mòn HCl ở thép cacbon:',
  same('orange-yellow discoloration'), [same('black magnetite film'), same('green copper-colored staining'), same('white chalky deposits')], '3.37.7.', '3.37', diff=2)
q('M9.3', 'hcl', 'Which parameter should be checked regularly in the atmospheric tower overhead accumulator boot water?', 'Thông số nào cần kiểm thường xuyên ở nước chân bình tách đỉnh?',
  same('pH'), [same('viscosity'), same('turbidity only'), same('sulfur content of the oil')], '3.37.7.', '3.37')
q('M9.3', 'sw', 'Acidic sour water corrosion per 3.58 involves water containing H2S at a pH between:', 'Ăn mòn nước chua axit theo 3.58 là nước chứa H2S với pH:',
  same('4.5 and 7.0'), [same('2.0 and 4.5'), same('7.0 and 9.5'), same('1.0 and 3.0')], '3.58.1.', '3.58', book='closed')
q('M9.3', 'sw', 'Acidic sour water corrosion primarily affects:', 'Ăn mòn nước chua axit chủ yếu ảnh hưởng:',
  same('carbon steel'), [same('300 series SS'), same('nickel-based alloys'), same('copper alloys')], '3.58.2.', '3.58', book='closed')
q('M9.3', 'sw', 'Above a pH of about 4.5 in sour water, corrosion is limited by:', 'Trên pH khoảng 4,5 trong nước chua, ăn mòn bị hạn chế nhờ:',
  ('a thin protective iron sulfide layer', 'lớp sắt sunfua mỏng bảo vệ'), [('a magnetite layer', 'lớp magnetit'), ('a chromium oxide film', 'màng oxit crôm'), ('ammonium chloride salt deposits on the wall', 'cặn muối amoni clorua trên thành')], '3.58.3.', '3.58', diff=2)
q('M9.3', 'sw', 'Acidic sour water corrosion is a concern in overhead systems of:', 'Ăn mòn nước chua axit là mối lo ở hệ đỉnh của:',
  ('FCC and coker gas fractionation plants', 'phân đoạn khí FCC và coker'), [('boiler feedwater deaerators', 'bộ khử khí nước cấp nồi hơi'), ('amine regenerator bottoms and reboiler piping', 'đáy tháp tái sinh amin và ống reboiler'), ('caustic storage tanks', 'bồn chứa xút')], '3.58.4.', '3.58', diff=2)
q('M9.3', 'sw', '300 series SS may be used in acidic sour water at temperatures below about:', 'Inox 300 dùng được trong nước chua axit dưới khoảng:',
  same('140 °F (60 °C)'), [same('250 °F (120 °C)'), same('400 °F (205 °C)'), same('70 °F (21 °C)')], '3.58.6.', '3.58', diff=2)
q('M9.3', 'sw', 'Corrosion probes in sour water service may give misleading data because of:', 'Đầu dò ăn mòn trong nước chua có thể sai lệch do:',
  ('FeS scale forming on the probe', 'cặn FeS bám trên đầu dò'), [('high conductivity of the water', 'độ dẫn cao của nước'), ('magnetic interference', 'nhiễu từ'), ('ammonia vapor', 'hơi amoniac')], '3.58.7.', '3.58', diff=3)
q('M9.3', 'mic', 'Which material appears to be highly resistant to MIC?', 'Vật liệu nào có vẻ rất bền với MIC?',
  same('titanium'), [same('300 series SS'), same('copper alloys'), same('aluminum alloys')], '3.45.2.', '3.45', book='closed')
q('M9.3', 'mic', 'MIC organisms can survive temperatures from about:', 'Vi sinh gây MIC sống được ở nhiệt độ khoảng:',
  same('0 °F to 235 °F (−17 °C to 113 °C)'), [same('32 °F to 140 °F (0 °C to 60 °C)'), same('100 °F to 400 °F (38 °C to 205 °C)'), same('50 °F to 120 °F (10 °C to 49 °C)')], '3.45.3.', '3.45', diff=2)
q('M9.3', 'mic', 'A flow rate that inhibits colony formation and minimizes MIC is about:', 'Vận tốc dòng hạn chế khuẩn lạc, giảm MIC khoảng:',
  same('3 ft/s (1 m/s)'), [same('0.5 ft/s (0.15 m/s)'), same('10 ft/s (3 m/s)'), same('20 ft/s (6 m/s)')], '3.45.6.', '3.45', diff=2)
q('M9.3', 'mic', 'MIC damage in carbon steel is often characterized by:', 'Hư hỏng MIC ở thép cacbon thường có dạng:',
  ('cup-shaped pits within pits', 'rỗ hình chén lồng nhau'), [('uniform thinning with sulfide scale', 'mỏng đều có cặn sunfua'), ('directional grooves at elbows', 'rãnh có hướng ở co'), ('spider-web cracking at welds', 'nứt mạng nhện ở mối hàn')], '3.45.5.', '3.45', diff=2)
q('M9.3', 'mic', 'Biocides in a system already contaminated with colonies under sludge are:', 'Chất diệt khuẩn trong hệ đã có khuẩn lạc dưới lớp bùn:',
  ('generally not effective until deposits are removed', 'thường không hiệu quả cho tới khi làm sạch cặn'), [('fully effective with a single dose', 'hiệu quả hoàn toàn với một liều'), ('effective only at temperatures above 235 °F', 'chỉ hiệu quả trên 235 °F'), ('not needed because colonies die off naturally within weeks', 'không cần vì khuẩn tự chết trong vài tuần')], '3.45.6.', '3.45', diff=2)
q('M9.3', 'mic', 'Which is a sign that may indicate biological activity?', 'Dấu hiệu nào có thể cho thấy hoạt động vi sinh?',
  ('foul smelling water', 'nước có mùi hôi'), [('blue flame from a vent', 'ngọn lửa xanh ở van xả'), ('increased pH of the water', 'pH nước tăng'), ('sulfide scale on hot surfaces', 'cặn sunfua trên bề mặt nóng')], '3.45.7.', '3.45')
q('M9.3', 'mic', 'MIC is commonly found in equipment where:', 'MIC thường gặp ở thiết bị nơi:',
  ('hydrotest water has not been removed', 'nước thử áp chưa được xả'), [('temperatures exceed 500 °F', 'nhiệt độ vượt 500 °F'), ('dry hydrocarbon gas flows at high velocity', 'khí hydrocacbon khô chảy nhanh'), ('steam is superheated', 'hơi quá nhiệt')], '3.45.4.', '3.45')
q('M9.3', 'mic', 'The presence of tubercles on carbon steel:', 'Sự có mặt của nốt gỉ trên thép cacbon:',
  ('does not by itself prove MIC', 'tự nó không chứng minh là MIC'), [('always proves MIC regardless of other evidence', 'luôn chứng minh là MIC bất kể dấu hiệu khác'), ('proves sulfidation', 'chứng minh lưu hoá'), ('proves galvanic corrosion', 'chứng minh ăn mòn galvanic')], '3.45.5.', '3.45', diff=2)

# ---------- M9.4 ----------
q('M9.4', 'ero', 'In most refinery erosion-corrosion situations, the dominant consideration is:', 'Trong đa số trường hợp xói mòn–ăn mòn ở lọc dầu, yếu tố chiếm ưu thế:',
  same('corrosion'), [same('particle hardness'), same('fluid viscosity'), same('metal hardness')], '3.27.1.', '3.27', diff=2)
q('M9.4', 'ero', 'Materials most affected by erosion in refining are:', 'Vật liệu bị xói mòn nhiều nhất trong lọc dầu:',
  ('carbon steel and copper alloys', 'thép cacbon và hợp kim đồng'), [('titanium and nickel alloys', 'titan và hợp kim niken'), ('300 series SS and duplex', 'inox 300 và duplex'), ('Stellite and tungsten carbide overlays', 'lớp đắp Stellite và cacbit vonfram')], '3.27.2.', '3.27')
q('M9.4', 'ero', 'Increasing the pipe schedule in an erosion-corrosion service may:', 'Tăng schedule ống trong môi trường xói mòn–ăn mòn có thể:',
  ('increase velocity and potentially the corrosion rate', 'tăng vận tốc và có thể tăng tốc độ ăn mòn'), [('always eliminate erosion', 'luôn loại bỏ xói mòn'), ('reduce velocity by enlarging the ID', 'giảm vận tốc vì tăng ID'), ('have no effect on velocity', 'không ảnh hưởng vận tốc')], '3.27.3 (NOTE).', '3.27', diff=3)
q('M9.4', 'ero', 'In liquid lines with particulate at low velocity (< about 5 ft/s), erosion tends to occur at:', 'Ống chất lỏng có hạt ở vận tốc thấp (< khoảng 5 ft/s), xói mòn thường ở:',
  same('the 6 o\'clock position'), [same('the 12 o\'clock position'), same('the 3 and 9 o\'clock positions'), same('random positions')], '3.27.5.', '3.27', diff=2)
q('M9.4', 'ero', 'Erosion damage typically appears as:', 'Hư hỏng xói mòn thường có dạng:',
  ('localized grooves, gullies or waves, often directional', 'rãnh, khe, sóng cục bộ, thường có hướng'), [('uniform thinning over the whole surface with a sulfide scale', 'mỏng đều toàn bề mặt có cặn sunfua'), ('branched cracks with no metal loss', 'nứt nhiều nhánh, không mất kim loại'), ('blisters on the surface', 'phồng rộp bề mặt')], '3.27.5.', '3.27')
q('M9.4', 'ero', 'Improved resistance to mechanical erosion is usually achieved by:', 'Tăng sức chịu xói mòn cơ học thường bằng:',
  ('increasing hardness (harder alloy, hardfacing)', 'tăng độ cứng (hợp kim cứng, đắp cứng)'), [('lowering the material hardness', 'giảm độ cứng vật liệu'), ('adding chlorides to the stream', 'thêm clorua vào dòng'), ('removing impingement plates to reduce turbulence', 'tháo tấm chắn va đập để giảm rối')], '3.27.6.', '3.27')
q('M9.4', 'ero', 'Profile RT used for erosion:', 'RT profile dùng cho xói mòn:',
  ('locates erosion but UT is normally used to quantify wall loss', 'tìm chỗ xói mòn nhưng thường dùng UT để định lượng'), [('gives exact remaining wall without follow-up', 'cho chiều dày chính xác, không cần kiểm thêm'), ('cannot detect erosion at all', 'không phát hiện được xói mòn'), ('is required by RP 571 at every elbow', 'RP 571 bắt buộc ở mọi co')], '3.27.7.', '3.27', diff=2)
q('M9.4', 'fat', 'The most important factor in determining a component\'s resistance to fatigue cracking is:', 'Yếu tố quan trọng nhất quyết định sức chịu mỏi của chi tiết:',
  same('design'), [same('material cost'), same('operating pressure'), same('corrosion allowance')], '3.43.3.', '3.43', book='closed')
q('M9.4', 'fat', 'Which materials have an endurance limit?', 'Vật liệu nào có giới hạn bền mỏi?',
  ('carbon steel, low-alloy steel and titanium', 'thép cacbon, thép hợp kim thấp và titan'), [('300 series SS, aluminum and most copper alloys', 'inox 300, nhôm và đa số hợp kim đồng'), ('400 series SS and copper alloys', 'inox 400 và hợp kim đồng'), ('all non-ferrous alloys', 'mọi kim loại màu')], '3.43.3.', '3.43', diff=2)
q('M9.4', 'fat', 'Typical location for vibration-induced fatigue in piping:', 'Vị trí điển hình mỏi do rung trên đường ống:',
  ('socket welds on small-bore piping near pumps or compressors', 'mối hàn lồng ống nhánh nhỏ gần bơm, máy nén'), [('large-diameter butt welds in tank farms', 'mối hàn đối đầu ống lớn ở khu bồn'), ('buried piping below the frost line', 'ống chôn dưới lớp đóng băng'), ('insulated piping above 600 °F', 'ống bảo ôn trên 600 °F')], '3.43.4.', '3.43', book='closed')
q('M9.4', 'fat', 'The signature mark of a fatigue failure is:', 'Dấu hiệu đặc trưng của gãy mỏi:',
  ('clam-shell pattern with concentric beach marks', 'dạng vỏ sò với vết bãi biển đồng tâm'), [('a spider web of fine branched cracks around the weld', 'mạng nhện nứt mảnh nhiều nhánh quanh mối hàn'), ('a cup-shaped pit within a pit', 'rỗ hình chén lồng nhau'), ('a thick sulfide scale', 'lớp cặn sunfua dày')], '3.43.5.', '3.43', book='closed')
q('M9.4', 'fat', 'Fatigue cracking in vibrating piping is usually best eliminated by:', 'Mỏi ở ống rung thường được loại bỏ tốt nhất bằng:',
  ('proper design, supports and vibration dampening', 'thiết kế đúng, giá đỡ và giảm chấn'), [('upgrading to a higher-alloy, higher-strength material', 'nâng lên vật liệu hợp kim cao, bền hơn'), ('increasing the corrosion allowance', 'tăng lượng dư ăn mòn'), ('adding more insulation', 'thêm bảo ôn')], '3.43.6.', '3.43')
q('M9.4', 'fat', 'Gussets on small-bore connections are installed so that the branch:', 'Gân tăng cứng ở nhánh nhỏ được lắp để nhánh:',
  ('cannot move independently of the larger pipe', 'không dao động riêng so với ống lớn'), [('can expand freely in all directions', 'giãn nở tự do mọi hướng'), ('is isolated electrically from the header by a gasket', 'cách điện với ống góp bằng gioăng'), ('can be removed easily for inspection', 'tháo ra dễ để kiểm tra')], '3.43.6.', '3.43', diff=2)
q('M9.4', 'fat', 'For high-cycle fatigue, relying on routine global NDE is:', 'Với mỏi chu kỳ cao, dựa vào NDE định kỳ toàn bộ là:',
  ('normally impractical, since detectable cracks appear late', 'thường không thực tế, vì vết nứt thấy được xuất hiện muộn'), [('the preferred method of fatigue control in all piping systems', 'cách kiểm soát mỏi được ưa chuộng ở mọi hệ ống'), ('required by RP 571 every 5 years', 'RP 571 bắt buộc mỗi 5 năm'), ('effective only with RT', 'chỉ hiệu quả với RT')], '3.43.7.', '3.43', diff=2)
q('M9.4', 'fat', 'Which may indicate excessive piping vibration?', 'Điều nào có thể cho thấy ống rung quá mức?',
  ('damaged insulation jacketing', 'vỏ bảo ôn bị hư'), [('orange-yellow staining', 'vết ố cam vàng'), ('foul smelling water', 'nước có mùi hôi'), ('a light "B" on a radiograph', 'chữ "B" sáng trên phim')], '3.43.7.', '3.43', diff=2)
q('M9.4', 'sul', 'Sulfidation of iron-based alloys becomes a practical concern above about:', 'Lưu hoá hợp kim nền sắt đáng lo thực tế trên khoảng:',
  same('500 °F (260 °C)'), [same('250 °F (120 °C)'), same('350 °F (175 °C)'), same('800 °F (425 °C)')], '3.61.3.', '3.61', book='closed')
q('M9.4', 'sul', 'Sulfidation (H2-free) of iron-based alloys begins at metal temperatures above:', 'Lưu hoá (không H2) hợp kim nền sắt bắt đầu trên:',
  same('450 °F (230 °C)'), [same('350 °F (175 °C)'), same('600 °F (315 °C)'), same('212 °F (100 °C)')], '3.61.3.', '3.61', diff=2)
q('M9.4', 'sul', 'The alloying element that primarily determines resistance to sulfidation is:', 'Nguyên tố quyết định sức chịu lưu hoá:',
  same('chromium'), [same('molybdenum'), same('manganese'), same('copper')], '3.61.3.', '3.61', book='closed')
q('M9.4', 'sul', 'Carbon steels with silicon content below which value may suffer higher, erratic sulfidation rates?', 'Thép cacbon có Si dưới mức nào bị lưu hoá nhanh, thất thường?',
  same('0.10 %'), [same('0.50 %'), same('0.01 %'), same('1.0 %')], '3.61.3.', '3.61', diff=2)
q('M9.4', 'sul', 'Order of sulfidation susceptibility (most to least):', 'Thứ tự nhạy lưu hoá (nhiều đến ít):',
  same('carbon steel, low-alloy steel, 400 SS, 300 SS'), [same('300 SS, 400 SS, low-alloy steel, carbon steel'), same('low-alloy steel, carbon steel, 300 SS, 400 SS'), same('400 SS, carbon steel, 300 SS, low-alloy steel')], '3.61.2.', '3.61', diff=2)
q('M9.4', 'sul', 'Sulfidation resistance is generally achieved by upgrading to:', 'Tăng sức chịu lưu hoá thường bằng cách nâng lên:',
  same('a higher-chromium steel such as 9Cr-1Mo'), [same('a lower-silicon carbon steel'), same('a copper-based alloy'), same('a high-nickel alloy, but only above 1193 °F (645 °C)')], '3.61.6.', '3.61', diff=2)
q('M9.4', 'sul', 'Sulfidation in the presence of hydrogen is covered in RP 571 under:', 'Lưu hoá khi có hydro thuộc mục nào trong RP 571?',
  ('3.35 High-temperature H2/H2S corrosion', '3.35 ăn mòn H2/H2S nhiệt độ cao'), [('3.61 Sulfidation', '3.61 Lưu hoá'), ('3.58 Sour water corrosion', '3.58 Nước chua'), ('3.37 Hydrochloric acid corrosion', '3.37 Ăn mòn HCl')], '3.61.1.', '3.61', diff=3)
q('M9.4', 'sul', 'To find low-Si carbon steel components in sulfidation service, refiners typically:', 'Để tìm chi tiết thép cacbon Si thấp trong môi trường lưu hoá, nhà máy thường:',
  ('measure the thickness of every component in vulnerable systems', 'đo dày từng chi tiết trong hệ dễ bị'), [('check one random spot per 100 ft', 'đo một điểm ngẫu nhiên mỗi 100 ft'), ('rely only on the original mill certificates', 'chỉ dựa vào chứng chỉ nhà máy cán'), ('perform hydrotests at 1.5 times design', 'thử thuỷ lực 1,5 lần áp thiết kế')], '3.61.7.', '3.61', diff=2)
q('M9.4', 'sul', 'Units where sulfidation commonly occurs include:', 'Phân xưởng thường có lưu hoá:',
  ('crude, vacuum, FCC, coker and visbreaker units', 'dầu thô, chân không, FCC, coker, visbreaker'), [('cooling water, fire water and potable water systems', 'nước làm mát, nước chữa cháy và nước sinh hoạt'), ('amine absorbers below 150 °F', 'tháp hấp thụ amin dưới 150 °F'), ('boiler feedwater deaerators', 'bộ khử khí nước cấp')], '3.61.4.', '3.61')

# ---------- M9.5 nhận diện ----------
cases = [
 ('Cracking found on insulated Type 304 SS piping operating at 250 °F near a cooling tower. No visible corrosion.', 'Nứt trên ống inox 304 bảo ôn, 250 °F, gần tháp giải nhiệt. Không thấy gỉ.', ('chloride SCC (external, CUI-related)', 'Cl SCC (mặt ngoài, liên quan CUI)'), [('amine SCC (internal, at non-PWHT welds)', 'amine SCC (mặt trong, ở mối hàn chưa PWHT)'), ('mechanical fatigue', 'mỏi cơ học'), ('sulfidation', 'lưu hoá')], '3.17, 3.22'),
 ('Carbon steel crude unit piping at 650 °F shows uniform thinning with sulfide scale; one spool is much thinner than adjacent ones.', 'Ống thép dầu thô 650 °F mỏng đều có cặn sunfua; một đoạn mỏng hơn hẳn đoạn bên cạnh.', ('sulfidation (low-Si spool)', 'lưu hoá (đoạn Si thấp)'), [('acidic sour water corrosion', 'ăn mòn nước chua axit'), ('caustic corrosion', 'ăn mòn do xút'), ('atmospheric corrosion', 'ăn mòn khí quyển')], '3.61'),
 ('A 3/4 in. socket-welded drain on a reciprocating compressor discharge cracks at the weld toe.', 'Nhánh xả 3/4 in. hàn lồng trên đường đẩy máy nén piston nứt ở chân mối hàn.', ('mechanical (vibration) fatigue', 'mỏi cơ học (do rung)'), [('chloride SCC of the socket weld', 'Cl SCC ở mối hàn lồng'), ('galvanic corrosion', 'ăn mòn galvanic'), ('MIC', 'MIC')], '3.43'),
 ('Cracks parallel to a non-PWHT weld in a lean MEA regenerator, intergranular and oxide filled.', 'Nứt song song mối hàn chưa PWHT ở tháp tái sinh MEA nghèo, theo biên hạt, chứa oxit.', ('amine SCC', 'amine SCC'), [('chloride SCC', 'Cl SCC'), ('sulfidation', 'lưu hoá'), ('erosion-corrosion', 'xói mòn–ăn mòn')], '3.3'),
 ('Fire water line with stagnant water shows deep pits under tubercles and the water smells foul.', 'Đường nước chữa cháy nước đọng có rỗ sâu dưới nốt gỉ, nước có mùi hôi.', ('microbiologically influenced corrosion', 'ăn mòn do vi sinh (MIC)'), [('oxygen corrosion from boiler feedwater leaks', 'ăn mòn oxy do rò nước cấp nồi hơi'), ('soil corrosion', 'ăn mòn đất'), ('hydrochloric acid corrosion', 'ăn mòn HCl')], '3.45'),
 ('Wall loss in carbon steel crude tower overhead piping at the point where water first condenses; boot water pH 4.', 'Mỏng ống thép đỉnh tháp dầu thô ở chỗ nước bắt đầu ngưng; nước chân bình pH 4.', ('hydrochloric acid corrosion', 'ăn mòn HCl'), [('acidic sour water corrosion', 'ăn mòn nước chua axit'), ('caustic SCC', 'caustic SCC'), ('CUI', 'CUI')], '3.37'),
 ('Grooves on the outer radius of an elbow downstream of a letdown valve in a slurry line.', 'Rãnh ở lưng co sau van giảm áp trên đường bùn.', ('erosion/erosion-corrosion', 'xói mòn/xói mòn–ăn mòn'), [('MIC', 'MIC'), ('sulfidation', 'lưu hoá'), ('caustic SCC', 'caustic SCC')], '3.27'),
 ('Carbon steel pipe bolted to a copper alloy fitting in seawater shows heavy loss next to the joint.', 'Ống thép bắt bu lông với phụ kiện hợp kim đồng trong nước biển mất kim loại nặng cạnh chỗ nối.', ('galvanic corrosion of the carbon steel', 'ăn mòn galvanic ở ống thép'), [('galvanic corrosion of the copper alloy', 'ăn mòn galvanic ở hợp kim đồng'), ('chloride SCC', 'Cl SCC'), ('mechanical fatigue', 'mỏi cơ học')], '3.31'),
 ('Condensate return line in carbon steel shows smooth grooving along the bottom.', 'Đường nước ngưng hồi bằng thép có rãnh nhẵn dọc đáy ống.', ('CO2 (carbonic acid) condensate corrosion', 'ăn mòn nước ngưng do CO2 (axit cacbonic)'), [('oxygen pitting under tubercles from air in-leakage', 'rỗ do oxy dưới nốt gỉ vì lọt khí'), ('caustic SCC', 'caustic SCC'), ('sulfidation', 'lưu hoá')], '3.9'),
 ('FCC gas plant overhead carbon steel piping with high H2S and low NH3; water pH 5.5; general thinning.', 'Ống thép đỉnh phân đoạn khí FCC, nhiều H2S, ít NH3; nước pH 5,5; mỏng đều.', ('acidic sour water corrosion', 'ăn mòn nước chua axit'), [('hydrochloric acid corrosion', 'ăn mòn HCl'), ('amine SCC', 'amine SCC'), ('caustic corrosion', 'ăn mòn do xút')], '3.58'),
]
for en, vi, c, d, ref in cases:
    q('M9.5', 'id', 'Identify the most likely damage mechanism: ' + en, 'Cơ chế hư hỏng có khả năng nhất: ' + vi, c, d, f'Xem {ref}.', ref, diff=2)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fo:
    json.dump(Q, fo, ensure_ascii=False, indent=1)
print(len(Q), 'câu ->', OUT)
