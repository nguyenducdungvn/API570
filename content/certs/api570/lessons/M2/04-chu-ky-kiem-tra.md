---
id: M2.4
title_vi: Chu kỳ kiểm tra khi không dùng RBI (Table 1)
title_en: Inspection intervals without RBI (Table 1)
bok: I.A (c)
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §6.3.1–6.3.3 và Table 1 | API 570 §5.5.7 (kiểm tra bổ sung) | API RP 580 (RBI)
objectives_vi: Nêu ba căn cứ đặt chu kỳ kiểm tra khi không dùng RBI | Áp dụng quy tắc "nửa tuổi thọ hoặc Table 1, lấy giá trị nhỏ hơn" | Áp dụng ngoại lệ khi tuổi thọ còn lại dưới 4 năm | Nhớ chu kỳ tối đa của Table 1 cho Class 1–4, điểm phun và SAI | Xử lý ống vận hành không liên tục
objectives_en: State the three bases for setting intervals without RBI | Apply the "half remaining life or Table 1, whichever is less" rule | Apply the exception for remaining life under 4 years | Recall Table 1 maximum intervals for Classes 1–4, injection points and SAIs | Handle piping in noncontinuous service
terms: chu kỳ kiểm tra = inspection interval | đo chiều dày = thickness measurement | kiểm tra trực quan bên ngoài = external visual inspection | kiểm tra dựa trên rủi ro = risk-based inspection (RBI) | điểm phun = injection point | điểm trộn = mix point | mặt tiếp giáp đất–không khí = soil-to-air interface (SAI) | vận hành không liên tục = noncontinuous service | giới hạn vận hành toàn vẹn = integrity operating window (IOW) | kiểm tra bổ sung = supplemental inspection
---
::: dd
## Bao lâu khám lại một lần?

Nếu nhà máy **không** dùng phương pháp dựa trên rủi ro (RBI), chủ sở hữu hoặc kiểm tra viên đặt chu kỳ dựa trên **ba thứ**:

1. tốc độ ăn mòn và tuổi thọ còn lại;
2. cấp của đường ống (Class 1, 2, 3, 4 – bài M2.5);
3. kinh nghiệm và phán đoán của inspector, kỹ sư đường ống, chuyên gia ăn mòn (lịch sử kiểm tra, kết quả hiện tại, điều kiện vận hành…).

## Quy tắc vàng: "nửa tuổi thọ, hoặc bảng, lấy cái nhỏ hơn"

Với Class 1, 2, 3: khoảng cách giữa hai lần **đo chiều dày** không quá **một nửa tuổi thọ còn lại**, và cũng không quá mức tối đa trong **Table 1**. Hai số đó, **lấy số nhỏ hơn**.

Vì sao lại một nửa? Để lỡ tốc độ ăn mòn tính sai một chút thì lần khám sau ống vẫn còn dư "thịt".

| Loại mạch | Đo chiều dày (tối đa) | Trực quan bên ngoài (tối đa) |
|---|---|---|
| Class 1 | 5 năm | 5 năm |
| Class 2 | 10 năm | 5 năm |
| Class 3 | 10 năm | 10 năm |
| Class 4 | Tuỳ chủ sở hữu | Tuỳ chủ sở hữu |
| Điểm phun | 3 năm | Theo cấp của ống |
| Mặt tiếp giáp đất–không khí (SAI) | — | Theo cấp của ống |

*Số liệu tóm tắt theo API 570 Table 1; hãy học thuộc vì đây là phần closed-book.*

Mẹo nhớ: **"Một năm năm, hai mười năm, ba mười mười; phun ba năm."** (Class 1: 5–5; Class 2: 10–5; Class 3: 10–10; điểm phun: đo 3 năm.)

## Ngoại lệ: ống sắp "hết đát"

Khi tuổi thọ còn lại **dưới 4 năm**, chu kỳ đo chiều dày **được phép** bằng **toàn bộ tuổi thọ còn lại**, nhưng **tối đa 2 năm**.

### Ba ví dụ

- Class 2, RL = 10,3 năm → ½ RL = 5,1 năm; bảng cho 10 năm → chọn **5,1 năm**.
- Class 1, RL = 14 năm → ½ RL = 7 năm; bảng cho 5 năm → chọn **5 năm**.
- Class 3, RL = 3 năm → ½ RL = 1,5 năm; nhưng RL < 4 nên được dùng cả RL, tối đa 2 năm → **2 năm**.

<div class="sim" data-sim="cr-calc"></div>

## Mấy chuyện hay hỏi thêm

- **Điểm phun, điểm trộn** có thể kéo dài quá 3 năm nếu chuyên gia ăn mòn xem xét thấy ít ăn mòn, hoặc theo đánh giá RBI hợp lệ.
- **Class 4** (nước làm mát, khí nén…): chu kỳ do chủ sở hữu quyết định theo nhu cầu tin cậy và kinh doanh.
- **Ống chạy lúc có lúc không** (vận hành không liên tục): được tính chu kỳ theo **số năm thực sự vận hành**, với điều kiện lúc nghỉ ống được **cách ly** khỏi môi chất và **không** tiếp xúc môi trường ăn mòn (ví dụ được nạp khí trơ). Nghỉ mà không bảo vệ thì có khi còn mòn nhanh hơn.
- Chu kỳ **phải xem lại sau mỗi lần kiểm tra**, và nên xem lại khi vận hành vượt ngưỡng IOW.

<div class="tip"><b>Ghi nhớ:</b> "Nửa tuổi thọ hay bảng – lấy nhỏ; dưới 4 năm – được cả, không quá 2."</div>
:::
::: cm
## Căn cứ đặt chu kỳ (API 570 §6.3.3)

Chủ sở hữu/người vận hành hoặc inspector phải thiết lập chu kỳ đo chiều dày và kiểm tra trực quan bên ngoài, và khi áp dụng, chu kỳ kiểm tra bên trong và kiểm tra bổ sung. Khi **không dùng RBI**, chu kỳ nên được xác lập theo:

a) tính toán tốc độ ăn mòn và tuổi thọ còn lại;
b) phân cấp dịch vụ đường ống (§6.3.4);
c) phán đoán của inspector, kỹ sư đường ống, người giám sát kỹ sư đường ống hoặc chuyên gia ăn mòn, dựa trên điều kiện vận hành, lịch sử kiểm tra, kết quả hiện tại và các điều kiện cần kiểm tra bổ sung (§5.5.7).

Nếu dùng RBI theo API RP 580, kết quả đánh giá có thể xác định chu kỳ hoặc ngày đến hạn và phạm vi kiểm tra (§6.3.2), và có thể điều chỉnh các chu kỳ tối đa của Table 1.

## Quy tắc chu kỳ đo chiều dày

Với ống **Class 1, 2 và 3**, khoảng thời gian giữa các lần đo chiều dày tại CML hoặc mạch **không nên vượt quá một nửa tuổi thọ còn lại** hoặc **chu kỳ tối đa khuyến nghị trong Table 1**, lấy giá trị **nhỏ hơn**.

**Ngoại lệ:** khi tuổi thọ còn lại **nhỏ hơn 4 năm**, chu kỳ đo chiều dày **có thể** bằng toàn bộ tuổi thọ còn lại, **tối đa 2 năm**.

## Table 1 — Chu kỳ kiểm tra tối đa khuyến nghị (tóm tắt)

| Loại mạch | Đo chiều dày | Trực quan bên ngoài |
|---|---|---|
| Class 1 | 5 năm | 5 năm |
| Class 2 | 10 năm | 5 năm |
| Class 3 | 10 năm | 10 năm |
| Class 4 | Tuỳ chọn | Tuỳ chọn |
| Điểm phun (injection point) | 3 năm | Theo cấp |
| SAI | — | Theo cấp |

Ghi chú của Table 1 (diễn giải): đo chiều dày áp dụng cho hệ thống đã thiết lập CML theo §5.6; chu kỳ của điểm phun/điểm trộn có thể xác lập bằng RBI hợp lệ, hoặc kéo dài quá 3 năm nếu chuyên gia ăn mòn xác nhận tương đối không ăn mòn; xem RP 574 về SAI; chu kỳ tối đa có thể được owner-operator điều chỉnh khi áp dụng RBI đáp ứng API RP 580. Chu kỳ tối đa của Class 4 do owner-operator quyết định theo độ tin cậy và nhu cầu kinh doanh.

### Ví dụ áp dụng

| Trường hợp | ½ RL | Table 1 | Chu kỳ đo chiều dày tối đa |
|---|---|---|---|
| Class 2, RL = 10,29 năm | 5,14 | 10 | **5,14 năm** |
| Class 1, RL = 14 năm | 7 | 5 | **5 năm** |
| Class 3, RL = 3 năm | 1,5 | 10 | **2 năm** (RL &lt; 4: được dùng toàn bộ RL, tối đa 2) |

<div class="sim" data-sim="cr-calc"></div>

## Vận hành không liên tục và rà soát chu kỳ

- Ống vận hành **không liên tục** có thể tính chu kỳ đo chiều dày theo **số năm vận hành thực tế** thay cho năm lịch, với điều kiện khi ngừng ống được (a) cách ly khỏi môi chất quá trình và (b) không tiếp xúc môi trường ăn mòn bên trong (ví dụ nạp khí trơ hoặc hydrocarbon không ăn mòn). Ống ngừng mà không được bảo vệ có thể ăn mòn bên trong nhanh hơn; cần xem kỹ tốc độ ăn mòn trước khi đặt chu kỳ.
- Chu kỳ **phải được rà soát và có thể điều chỉnh sau mỗi lần kiểm tra**; cũng nên rà soát khi vận hành ngoài ngưỡng IOW định trước.
- Khi đặt chu kỳ phải xét ăn mòn đều, ăn mòn cục bộ, rỗ, nứt do môi trường và các dạng suy giảm khác (§5.4, API 571).

<div class="tip"><b>Tóm tắt:</b> chu kỳ đo chiều dày = min(½ RL, Table 1); RL &lt; 4 năm → có thể dùng toàn bộ RL, tối đa 2 năm. Table 1: C1 5/5, C2 10/5, C3 10/10, điểm phun 3 năm.</div>
:::
::: en
## Bases for setting intervals (API 570 §6.3.3)

The owner-operator or inspector shall establish intervals for thickness measurements and external visual inspections, and where applicable internal and supplemental inspections. **Without RBI**, intervals should be based on:

a) corrosion rate and remaining life calculations;
b) piping service classification (§6.3.4);
c) the judgment of the inspector, piping engineer, piping engineer supervisor or corrosion specialist, based on operating conditions, inspection history, current results and conditions that may warrant supplemental inspection (§5.5.7).

With RBI per API RP 580, the assessment may set the intervals or due dates and extent of inspection (§6.3.2) and may modify the Table 1 maxima.

## Thickness-measurement interval rule

For **Class 1, 2 and 3** piping, the interval between thickness measurements **should not exceed one-half the remaining life** or the **maximum interval in Table 1**, **whichever is less**.

**Exception:** when the remaining life is **less than 4 years**, the interval **may** be the full remaining life, **up to a maximum of 2 years**.

## Table 1 — Recommended maximum intervals (summary)

| Circuit type | Thickness measurements | Visual external |
|---|---|---|
| Class 1 | 5 years | 5 years |
| Class 2 | 10 years | 5 years |
| Class 3 | 10 years | 10 years |
| Class 4 | Optional | Optional |
| Injection points | 3 years | By class |
| SAIs | — | By class |

Table 1 notes (paraphrased): thickness measurements apply where CMLs are established per §5.6; injection/mix point intervals may be set by a valid RBI analysis, or extended beyond 3 years if a corrosion specialist finds them relatively noncorrosive; see RP 574 for SAIs; the owner-operator may modify the maxima with RBI meeting API RP 580. Class 4 maxima are left to the owner-operator based on reliability and business needs.

### Applying the rule

| Case | ½ RL | Table 1 | Max thickness interval |
|---|---|---|---|
| Class 2, RL = 10.29 yr | 5.14 | 10 | **5.14 years** |
| Class 1, RL = 14 yr | 7 | 5 | **5 years** |
| Class 3, RL = 3 yr | 1.5 | 10 | **2 years** (RL &lt; 4: full RL allowed, max 2) |

<div class="sim" data-sim="cr-calc"></div>

## Noncontinuous service and interval review

- For piping in **noncontinuous service**, the interval may be based on **actual years in service** instead of calendar years, provided that when idle the piping is (a) isolated from process fluids and (b) not exposed to a corrosive internal environment (e.g. inert-gas purged or filled with noncorrosive hydrocarbons). Unprotected idle piping may corrode faster; review the rates carefully.
- The interval **shall be reviewed, and may be adjusted, after each inspection**; it should also be reviewed when operating outside a predetermined IOW threshold.
- General and localized corrosion, pitting, environmental cracking and other deterioration (§5.4, API 571) shall be considered.

<div class="tip"><b>Summary:</b> thickness interval = min(½ RL, Table 1); RL &lt; 4 yr → may use the full RL, max 2 yr. Table 1: C1 5/5, C2 10/5, C3 10/10, injection points 3 yr.</div>
:::
