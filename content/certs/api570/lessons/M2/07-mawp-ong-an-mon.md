---
id: M2.7
title_vi: MAWP của ống đã ăn mòn tới kỳ kiểm tra sau
title_en: MAWP of corroded piping to the next inspection
bok: I.C
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §7.5 và Annex C | ASME B31.3-2024 §304.1.1, §304.1.2 eq. (3a), Table 304.1.1-1 (hệ số Y)
objectives_vi: Giải thích quy tắc trừ hai lần lượng ăn mòn dự kiến khi tính lại MAWP | Tính MAWP bằng công thức đơn giản 2SEt/D và bằng B31.3 eq. (3a) giải ngược | Quyết định khi MAWP tính lại thấp hơn áp suất cần giữ | Biết cách xử lý vật liệu không rõ nguồn gốc
objectives_en: Explain the "twice the estimated corrosion loss" rule for MAWP | Calculate MAWP with 2SEt/D and with B31.3 eq. (3a) solved for P | Decide what to do when the recalculated MAWP is too low | Handle unknown materials
terms: áp suất làm việc tối đa cho phép = maximum allowable working pressure (MAWP) | lượng ăn mòn dự kiến = estimated corrosion loss | ứng suất cho phép = allowable stress (S) | hệ số chất lượng mối hàn dọc = longitudinal weld joint quality factor (E) | hệ số giảm bền mối hàn = weld joint strength reduction factor (W) | hệ số Y = coefficient Y | vật liệu không rõ = unknown material | khái niệm nửa tuổi thọ ăn mòn = corrosion half-life concept
---
::: dd
## Ý tưởng: tính áp suất cho ống "của tương lai"

MAWP là áp suất cao nhất ống được phép chịu. Ống mòn dần thì MAWP cũng giảm dần. Câu hỏi là: **tới lần kiểm tra sau, ống còn chịu nổi áp suất vận hành không?**

API 570 bảo: khi tính lại MAWP, lấy chiều dày đo hôm nay **trừ đi HAI lần** lượng sẽ mòn tới lần kiểm tra sau.

<div class="f">t dùng để tính = t<sub>actual</sub> − 2 × (tốc độ ăn mòn × số năm tới kỳ sau)</div>

Vì sao **hai lần**? Đó là "hệ số an toàn" cho chuyện ước tính tốc độ mòn có thể sai, cùng tinh thần với quy tắc "nửa tuổi thọ" (khái niệm nửa tuổi thọ ăn mòn – *corrosion half-life*).

## Công thức áp suất

Ví dụ ở Annex C của API 570 dùng công thức gọn:

<div class="f">MAWP = 2 · S · E · t ÷ D</div>

S là ứng suất cho phép, E là hệ số mối hàn dọc, t là chiều dày đã trừ như trên, D là đường kính ngoài. Công thức đầy đủ trong ASME B31.3 (eq. 3a) có thêm hệ số W và Y, cho kết quả cao hơn một chút: MAWP = 2SEWt ÷ (D − 2Yt).

### Ví dụ ở xưởng

Ống NPS 8 (D = 8,625 in), giả sử đề cho S = 20.000 psi, E = 1,0. Đo hôm nay t<sub>actual</sub> = 0,280 in, tốc độ ăn mòn 0,008 in/năm. Cần giữ áp suất 900 psig.

**Nếu hẹn 4 năm nữa kiểm tra:** mòn dự kiến 0,032 in → t = 0,280 − 2 × 0,032 = 0,216 in → MAWP = 2 × 20.000 × 1 × 0,216 ÷ 8,625 ≈ **1.002 psig** → **đạt**.

**Nếu hẹn 6 năm:** mòn dự kiến 0,048 in → t = 0,184 in → MAWP ≈ **853 psig** → **không đạt** 900 psig.

Không đạt thì làm gì? **Rút ngắn kỳ kiểm tra**, hoặc **chắc chắn áp suất vận hành không vượt MAWP mới** trong thời gian đó, hoặc **thay ống** trước thời điểm ấy.

<div class="sim" data-sim="mawp-calc"></div>

## Vật liệu không rõ

Không biết ống làm bằng vật liệu gì? Tính theo **vật liệu cấp thấp nhất** và **hệ số mối hàn thấp nhất** mà code cho phép. Thà tính thấp còn hơn tính sai.

<div class="trap"><b>Bẫy:</b> (1) Trừ <b>một</b> lần lượng ăn mòn thay vì <b>hai</b>. (2) Dùng đường kính trong thay cho đường kính ngoài D. (3) Quên E. (4) Lẫn psi với ksi.</div>

<div class="tip"><b>Ghi nhớ:</b> "MAWP tương lai: trừ hai lần mòn, rồi 2SEt chia D."</div>
:::
::: cm
## Quy tắc của API 570 §7.5

MAWP để tiếp tục sử dụng đường ống phải được xác lập theo code áp dụng. Có thể tính cho vật liệu đã biết nếu các chi tiết cốt yếu sau phù hợp nguyên tắc của code: (a) giới hạn nhiệt độ trên/dưới của vật liệu; (b) chất lượng vật liệu và tay nghề; (c) yêu cầu kiểm tra; (d) gia cường lỗ khoét; (e) yêu cầu đối với dịch vụ chu kỳ.

- **Vật liệu không rõ:** có thể tính với giả định **vật liệu cấp thấp nhất** và **hệ số mối hàn thấp nhất** trong code áp dụng.
- **Chiều dày dùng tính lại MAWP** = chiều dày thực tế xác định khi kiểm tra **trừ hai lần** lượng ăn mòn ước tính trước ngày kiểm tra kế tiếp (xem §6.3.3).
- Phải xét các tải trọng khác theo code; cho phép các dung sai về dao động áp suất và nhiệt độ so với MAWP khi thoả mãn mọi tiêu chí liên quan của code.
- Annex C có hai ví dụ minh hoạ khái niệm nửa tuổi thọ ăn mòn.

<div class="f">t = t<sub>actual</sub> − 2 × CR × n &nbsp;&nbsp;(n: số năm tới kỳ kiểm tra kế tiếp)</div>

## Công thức áp suất

- **Dạng đơn giản** (dùng trong ví dụ Annex C, ghi chú dẫn tới B31.3): MAWP = 2SEt / D
- **ASME B31.3 §304.1.2 eq. (3a)** cho chiều dày thiết kế: t = PD / [2(SEW + PY)]. Giải ngược theo P: **MAWP = 2SEWt / (D − 2Yt)**, với Y theo Table 304.1.1-1 (Y = 0,4 cho thép ferit ở 900 °F/482 °C trở xuống), áp dụng khi t &lt; D/6.

<div class="verify">Đề thi có thể chỉ định một trong hai dạng công thức. Hãy làm theo đúng dữ liệu đề cho (có cho Y, W hay không).</div>

### Ví dụ tính

NPS 8, D = 8,625 in; S = 20.000 psi (giá trị giả định cho bài tập); E = 1,0; W = 1,0; Y = 0,4; t<sub>actual</sub> = 0,280 in; CR = 0,008 in/năm; áp suất cần giữ 900 psig.

| Kỳ kiểm tra tới | Lượng ăn mòn dự kiến | t tính toán | 2SEt/D | eq. (3a) giải ngược | Kết luận |
|---|---|---|---|---|---|
| 4 năm | 0,032 in | 0,216 in | ≈ 1.002 psig | ≈ 1.022 psig | Đạt |
| 6 năm | 0,048 in | 0,184 in | ≈ 853 psig | ≈ 868 psig | Không đạt |

Với 2SEt/D, chiều dày tối thiểu để giữ 900 psig là PD/(2SE) ≈ 0,194 in, nên kỳ kiểm tra dài nhất ≈ (0,280 − 0,194)/(2 × 0,008) ≈ **5,4 năm**.

Khi MAWP tính lại thấp hơn áp suất cần giữ (theo tinh thần kết luận ở Annex C): rút ngắn chu kỳ kiểm tra; hoặc xác định áp suất vận hành bình thường sẽ không vượt MAWP mới trong giai đoạn đó; hoặc thay ống trước thời điểm đó.

<div class="sim" data-sim="mawp-calc"></div>

<div class="trap"><b>Lỗi thường gặp:</b> trừ một lần thay vì hai lần lượng ăn mòn; dùng đường kính trong; bỏ sót E; lẫn đơn vị psi/ksi hoặc in/mm.</div>

<div class="tip"><b>Tóm tắt:</b> t = t<sub>actual</sub> − 2 × CR × n; MAWP = 2SEt/D (hoặc 2SEWt/(D − 2Yt)); vật liệu không rõ → cấp thấp nhất, E thấp nhất.</div>
:::
::: en
## API 570 §7.5 rules

The MAWP for continued use shall be established with the applicable code. It may be computed for known materials if the essential details comply with the code: (a) upper/lower temperature limits; (b) quality of materials and workmanship; (c) inspection requirements; (d) reinforcement of openings; (e) cyclic service requirements.

- **Unknown materials:** compute assuming the **lowest-grade material** and **lowest joint efficiency** in the applicable code.
- **Thickness for the recalculated MAWP** = actual thickness from inspection **minus twice** the estimated corrosion loss before the next inspection date (see §6.3.3).
- Other loadings shall be allowed for per the code; code allowances for pressure/temperature variations are permitted when all criteria are met.
- Annex C gives two examples illustrating the corrosion half-life concept.

<div class="f">t = t<sub>actual</sub> − 2 × CR × n &nbsp;&nbsp;(n = years to the next inspection)</div>

## Pressure formulas

- **Simple form** (used in the Annex C examples, which reference B31.3): MAWP = 2SEt / D
- **ASME B31.3 §304.1.2 eq. (3a)** for design thickness: t = PD / [2(SEW + PY)]. Solved for P: **MAWP = 2SEWt / (D − 2Yt)**, with Y from Table 304.1.1-1 (Y = 0.4 for ferritic steels at or below 900 °F/482 °C), valid for t &lt; D/6.

<div class="verify">An exam problem may specify either form. Use the data given (whether Y and W are provided).</div>

### Worked example

NPS 8, D = 8.625 in.; S = 20,000 psi (assumed for the exercise); E = 1.0; W = 1.0; Y = 0.4; t<sub>actual</sub> = 0.280 in.; CR = 0.008 in./yr; pressure to maintain 900 psig.

| Next inspection | Estimated loss | Calc. t | 2SEt/D | eq. (3a) solved | Result |
|---|---|---|---|---|---|
| 4 years | 0.032 in. | 0.216 in. | ≈ 1,002 psig | ≈ 1,022 psig | OK |
| 6 years | 0.048 in. | 0.184 in. | ≈ 853 psig | ≈ 868 psig | Not OK |

With 2SEt/D the minimum thickness for 900 psig is PD/(2SE) ≈ 0.194 in., so the longest interval ≈ (0.280 − 0.194)/(2 × 0.008) ≈ **5.4 years**.

When the recalculated MAWP is too low (as in the Annex C conclusion): shorten the inspection interval; or confirm normal operating pressure will not exceed the new MAWP during that period; or renew the piping before then.

<div class="sim" data-sim="mawp-calc"></div>

<div class="trap"><b>Common mistakes:</b> subtracting the corrosion loss once instead of twice; using inside diameter; forgetting E; mixing psi/ksi or in./mm.</div>

<div class="tip"><b>Summary:</b> t = t<sub>actual</sub> − 2 × CR × n; MAWP = 2SEt/D (or 2SEWt/(D − 2Yt)); unknown material → lowest grade and lowest E.</div>
:::
