---
id: M2.2
title_vi: Tốc độ ăn mòn dài hạn và ngắn hạn
title_en: Long-term and short-term corrosion rates
bok: I.A (a)
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §7.1.1, §7.1.2, §7.1.3 | API RP 574, 5th Ed. (2024) — phân tích thống kê dữ liệu chiều dày
objectives_vi: Tính tốc độ ăn mòn dài hạn (LT) và ngắn hạn (ST) theo phương pháp điểm-điểm | Biết ai chọn tốc độ ăn mòn dùng để đánh giá và theo tiêu chí nào | Kể được các phản ứng phù hợp khi tốc độ ăn mòn tăng đột ngột | Biết khi nào không dùng được phân tích thống kê
objectives_en: Calculate LT and ST corrosion rates with the point-to-point method | Know who selects the governing rate and on what basis | List appropriate responses to accelerated corrosion | Know the limits of statistical analysis
terms: tốc độ ăn mòn = corrosion rate (CR) | dài hạn = long-term (LT) | ngắn hạn = short-term (ST) | phương pháp điểm-điểm = point-to-point method | phân tích thống kê = statistical analysis | chuyên gia ăn mòn = corrosion specialist | kiểm tra viên được ủy quyền = authorized inspector | sai số đo = measurement error | chụp ảnh phóng xạ biên dạng = profile radiography (profile RT)
---
::: dd
## Mỗi năm ống mỏng đi bao nhiêu?

Giống như theo dõi cân nặng: lấy **số cũ trừ số mới, chia cho số năm**, ra mức giảm trung bình mỗi năm. Với ống, ta có hai cách "nhìn lại":

- **Nhìn xa (dài hạn – LT):** so với lúc ống mới lắp.
- **Nhìn gần (ngắn hạn – ST):** so với lần đo trước.

<div class="f">CR(LT) = (t<sub>initial</sub> − t<sub>actual</sub>) ÷ số năm giữa hai lần đo</div>
<div class="f">CR(ST) = (t<sub>previous</sub> − t<sub>actual</sub>) ÷ số năm giữa hai lần đo</div>

### Ví dụ ở xưởng

Một đoạn ống lắp năm 2012 dày 0,375 in. Năm 2020 đo được 0,300 in. Năm 2024 đo được 0,270 in.

- LT: (0,375 − 0,270) ÷ 12 = **0,00875 in/năm**
- ST: (0,300 − 0,270) ÷ 4 = **0,0075 in/năm**

Ở đây ăn mòn **gần đây chậm lại** một chút. Nếu ngược lại, ST lớn hơn LT nhiều, thì có chuyện gì đó mới xảy ra: đổi nguyên liệu, nhiệt độ tăng, hoá chất phun vào… Đó là lúc phải đi tìm nguyên nhân.

## Chọn con số nào?

Cả hai đều tính, rồi **so xem con số nào cho tuổi thọ ngắn hơn**. Người quyết định dùng con số nào là **kiểm tra viên được ủy quyền**, có bàn với **chuyên gia ăn mòn**, sao cho con số đó **phản ánh đúng tình hình hiện tại** của quá trình.

<div class="trap"><b>Cẩn thận với số đo ngắn hạn:</b> máy đo nào cũng có sai số. Hai lần đo cách nhau ngắn thì sai số vài phần nghìn inch cũng làm tốc độ ăn mòn "nhảy múa". Vì vậy ST cần đo cẩn thận, cùng vị trí, cùng cách đo.</div>

## Khi ăn mòn bỗng tăng nhanh thì làm gì?

Bàn với chuyên gia ăn mòn để tìm nguyên nhân, và có thể:

1. đo thêm điểm bằng siêu âm (UT);
2. chụp phóng xạ biên dạng (profile RT) thay cho hoặc bổ sung UT;
3. quét UT ở vùng nghi ngờ;
4. theo dõi thêm ăn mòn hoặc theo dõi quá trình;
5. xem lại thay đổi vận hành;
6. sửa lại kế hoạch kiểm tra;
7. xử lý các điểm không phù hợp.

## Còn cách thống kê?

Chủ sở hữu có thể dùng **thống kê** (ví dụ biểu đồ xác suất) để ước tính tốc độ ăn mòn và tuổi thọ cho cả mạch ống, nhưng phải **ghi lại cách làm**. Thống kê theo điểm đo **không phù hợp** khi mạch có ăn mòn cục bộ khó lường (như rỗ cục bộ), vì vài điểm đo không "bắt" được chỗ mòn sâu nhất.

<div class="tip"><b>Ghi nhớ:</b> "Xa thì so lúc mới, gần thì so lần trước; số nào cho tuổi thọ ngắn hơn thì xem kỹ."</div>
:::
::: cm
## Phương pháp điểm-điểm (API 570 §7.1.2)

Chủ sở hữu/người vận hành có thể dùng phương pháp điểm-điểm, phương pháp thống kê, hoặc kết hợp cả hai để xác định tốc độ ăn mòn dài hạn (LT) và ngắn hạn (ST) (§7.1.1). Với từng CML, phương pháp điểm-điểm tính như sau:

<div class="f">CR(LT) = (t<sub>initial</sub> − t<sub>actual</sub>) / thời gian (năm) giữa t<sub>initial</sub> và t<sub>actual</sub></div>
<div class="f">CR(ST) = (t<sub>previous</sub> − t<sub>actual</sub>) / thời gian (năm) giữa t<sub>previous</sub> và t<sub>actual</sub></div>

### Ví dụ tính

Dữ liệu tại một CML: t<sub>initial</sub> = 0,375 in (2012); t<sub>previous</sub> = 0,300 in (2020); t<sub>actual</sub> = 0,270 in (2024).

1. CR(LT) = (0,375 − 0,270) / 12 = 0,105 / 12 = **0,00875 in/năm**
2. CR(ST) = (0,300 − 0,270) / 4 = 0,030 / 4 = **0,0075 in/năm**

Cùng ví dụ theo SI (9,53 mm; 7,62 mm; 6,86 mm): CR(LT) = 2,67 / 12 ≈ **0,223 mm/năm**; CR(ST) = 0,76 / 4 = **0,19 mm/năm**.

## Lựa chọn tốc độ ăn mòn dùng để đánh giá

- Cần **so sánh** LT và ST để xác định tốc độ nào cho tuổi thọ còn lại ngắn nhất, như một phần của đánh giá dữ liệu.
- **Kiểm tra viên được ủy quyền**, tham vấn **chuyên gia ăn mòn**, chọn tốc độ phản ánh tốt nhất quá trình hiện tại (xem §6.3.3 về xác định chu kỳ kiểm tra).
- Sai số đo tồn tại trong mọi hệ thống, cần được xác định rõ và giữ trong dải hẹp; điều này đặc biệt quan trọng với tốc độ ST, vì dải sai số có thể dẫn tới quyết định sai.
- Khi tốc độ ST thay đổi so với tốc độ dự kiến hoặc đã biết, inspector nên tham vấn chuyên gia ăn mòn để tìm nguyên nhân.

## Phản ứng khi tốc độ ăn mòn tăng (API 570 §7.1.2)

Các phản ứng phù hợp có thể gồm: (a) lấy thêm số đo chiều dày UT; (b) dùng RT biên dạng thay thế hoặc bổ sung UT; (c) quét UT tại vùng nghi ngờ; (d) theo dõi ăn mòn/quá trình bổ sung; (e) xem xét thay đổi vận hành/quá trình; (f) sửa đổi kế hoạch kiểm tra đường ống; (g) xử lý các điểm không phù hợp.

Ngoài ra, tốc độ ăn mòn của mạch nên được **ước tính trước** dựa trên cơ chế hư hỏng dự kiến và điều kiện vận hành, kèm một dải dung sai. Tốc độ đo được vượt dải này là tín hiệu cần xem lại nguyên nhân và điều chỉnh kế hoạch kiểm tra.

## Phương pháp thống kê (API 570 §7.1.3)

Có thể dùng phân tích thống kê (ví dụ biểu đồ xác suất) để xác định tốc độ ăn mòn đại diện, tuổi thọ còn lại và/hoặc ngày kiểm tra lại; mọi cách tiếp cận thống kê **phải được ghi thành văn bản**. Thống kê dựa trên số đo điểm **không áp dụng** cho mạch có cơ chế ăn mòn cục bộ đáng kể, khó dự đoán. RP 574 có thêm hướng dẫn.

<div class="tip"><b>Tóm tắt:</b> LT so với t<sub>initial</sub>, ST so với t<sub>previous</sub>; so sánh cả hai theo tuổi thọ còn lại; inspector + chuyên gia ăn mòn chọn tốc độ phản ánh quá trình hiện tại.</div>
:::
::: en
## Point-to-point method (API 570 §7.1.2)

The owner-operator may use the point-to-point method, a statistical method, or both to determine long-term (LT) and short-term (ST) corrosion rates (§7.1.1). For an individual CML:

<div class="f">CR(LT) = (t<sub>initial</sub> − t<sub>actual</sub>) / years between t<sub>initial</sub> and t<sub>actual</sub></div>
<div class="f">CR(ST) = (t<sub>previous</sub> − t<sub>actual</sub>) / years between t<sub>previous</sub> and t<sub>actual</sub></div>

### Worked example

CML data: t<sub>initial</sub> = 0.375 in. (2012); t<sub>previous</sub> = 0.300 in. (2020); t<sub>actual</sub> = 0.270 in. (2024).

1. CR(LT) = (0.375 − 0.270) / 12 = 0.105 / 12 = **0.00875 in./yr**
2. CR(ST) = (0.300 − 0.270) / 4 = 0.030 / 4 = **0.0075 in./yr**

Same example in SI (9.53, 7.62, 6.86 mm): CR(LT) = 2.67 / 12 ≈ **0.223 mm/yr**; CR(ST) = 0.76 / 4 = **0.19 mm/yr**.

## Selecting the governing rate

- LT and ST rates should be **compared** to see which gives the shortest remaining life.
- The **authorized inspector**, in consultation with a **corrosion specialist**, selects the rate that best reflects the current process.
- Measurement error exists in every system and should be understood and kept in narrow bands, especially for ST rates.
- When the ST rate departs from the anticipated or previously identified rate, the inspector should consult a corrosion specialist to find the cause.

## Responses to accelerated corrosion

Appropriate responses may include: (a) additional UT readings; (b) profile RT in lieu of or in addition to UT; (c) UT scans of suspect areas; (d) additional corrosion/process monitoring; (e) reviewing operating/process changes; (f) revising the inspection plan; (g) addressing non-conformances.

Circuit corrosion rates should also be **estimated in advance** from the expected damage mechanisms and operating conditions, with a tolerance range. Measured rates outside that range signal a need to review causes and adjust the plan.

## Statistical analysis (API 570 §7.1.3)

Statistical methods (e.g. probability plots) may be used for a representative corrosion rate, remaining life and/or re-inspection date; any statistical approach **shall be documented**. Statistics based on point readings are **not applicable** to circuits with significant localized, unpredictable corrosion. See RP 574 for more.

<div class="tip"><b>Summary:</b> LT uses t<sub>initial</sub>, ST uses t<sub>previous</sub>; compare both by remaining life; the inspector, with a corrosion specialist, selects the rate that reflects the current process.</div>
:::
