---
id: M3.4
title_vi: Kiểm tra ống chôn ngầm
title_en: Inspection of buried piping
bok: IV · V (API 570 §9)
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §9.1, §9.2.1–9.2.6, Table 4, §9.3.1–9.3.3, §9.4 | API 574 | API 651 | NACE SP0102, SP0169, SP0274, SP0502
objectives_vi: Nêu các phương pháp giám sát ống chôn và tần suất khuyến nghị | Tra Table 4 theo điện trở suất đất | Tính chu kỳ thử kín thay thế có và không có bảo vệ catốt | Biết thủ tục thử kín 8 giờ, yêu cầu đào kiểm tra, ống lồng, sửa lớp bọc và kẹp
objectives_en: State buried piping surveillance methods and suggested frequencies | Use Table 4 by soil resistivity | Determine alternative leak test intervals with and without cathodic protection | Know the 8-hour leak test, excavation, casing, coating and clamp requirements
terms: ống chôn ngầm = buried piping | bảo vệ catốt = cathodic protection (CP) | khảo sát điện thế ống–đất = pipe-to-soil potential survey | khảo sát khoảng ngắn = close-interval potential survey (CIS) | khảo sát lỗ hổng lớp bọc = coating holiday survey | điện trở suất đất = soil resistivity | ống lồng = casing pipe | kiểm tra bằng thiết bị trong ống = in-line inspection | gradient điện áp một chiều = DCVG | máy dò lỗ hổng điện áp cao = high-voltage holiday detector
---
::: dd
## Vì sao ống chôn khó?

Đất ăn mòn mặt ngoài ống mạnh, mà ống lại **không nhìn thấy được**. Vì thế ống chôn (không do Bộ Giao thông Mỹ quản lý) phải có **kế hoạch kiểm tra riêng**: hoặc kiểm tra tình trạng mặt ngoài, hoặc **thử kín định kỳ**. Tài liệu tham khảo: **API 574, API 651**, NACE SP0102, SP0169, SP0274, SP0502.

## Theo dõi bao lâu một lần?

| Việc | Tần suất gợi ý |
|---|---|
| Đi dọc tuyến, nhìn mặt đất (vết dầu, đất lún, lớp bọc lộ ra) | khoảng **6 tháng** |
| Khảo sát điện thế ống–đất (ống bọc kém, điện thế CP không đều) | **3–5 năm** |
| Khảo sát lỗ hổng lớp bọc | khi có dấu hiệu chống ăn mòn kém hiệu quả |
| Đánh giá độ ăn mòn của đất (ống chôn dài > **100 ft**, không có CP) | theo khả năng thay đổi |

## Table 4: đào kiểm tra hay thử kín

| Điện trở suất đất (ohm-cm) | Chu kỳ kiểm tra (năm) | Thử kín thay thế, **có** CP hiệu quả (năm) | Thử kín thay thế, **không** CP hiệu quả (năm) |
|---|---|---|---|
| < 2.000 | **5** | 5 | **2,5** |
| 2.000–10.000 | **10** | 10 | **5** |
| > 10.000 | **15** | 15 | **7,5** |

Đất **điện trở suất thấp** là đất **ăn mòn mạnh** → kiểm tra **dày hơn**. Không có CP thì chu kỳ thử kín chỉ bằng **một nửa**.

## Đào lên kiểm tra

- Ống không có CP: xác định tình trạng ngoài bằng **thiết bị trong ống** (đo được chiều dày) hoặc **đào** theo Table 4.
- Mỗi lần đào: dài **6–8 ft (2–2,5 m)** ở một hay nhiều chỗ **dễ ăn mòn nhất**, kiểm tra **toàn chu vi**.
- Thấy lớp bọc hỏng hay ống ăn mòn: **đào thêm** tới khi biết hết phạm vi. Chiều dày **trung bình** ≤ t<sub>min</sub> thì **sửa hoặc thay**.
- **Ống lồng (casing):** hai đầu nhô **trên mặt đất**, đầu được **bịt kín** nếu không tự thoát nước, ống chịu áp được **bọc**, và **không có tiếp xúc** kim loại hay điện phân giữa ống lồng và ống chịu áp.

## Thử kín thay cho kiểm tra

- Dùng **chất lỏng**, áp suất ít nhất **10 % cao hơn áp suất vận hành lớn nhất**.
- Giữ **8 giờ**. Sau **4 giờ** đầu, ghi áp suất, nếu cần bơm lại tới áp suất ban đầu rồi **cô lập**.
- Thời gian còn lại mà áp **giảm hơn 5 %** → kiểm tra ống (bên ngoài, bên trong) để tìm rò.
- Cách khác: thử thể tích hoặc áp có **hiệu chỉnh nhiệt độ**, **phát xạ âm**, thêm **chất đánh dấu** (heli, SF<sub>6</sub>).

Ví dụ: áp suất vận hành lớn nhất 200 psig → thử ít nhất **220 psig**.

## Sửa chữa ống chôn

- **Lớp bọc** bóc ra phải làm lại và kiểm tra (tốt nhất bởi người kiểm tra lớp phủ có chứng chỉ NACE): bám dính tốt, đủ dẻo, **không có lỗ hổng**, đủ bền, hỗ trợ CP. Có thể thử bằng **máy dò lỗ hổng điện áp cao**.
- **Kẹp bu lông**: nên **tránh**. Nếu đã kẹp rồi lấp lại: **ghi vị trí và ngày** vào hồ sơ, có thể cắm mốc. **Mọi kẹp là tạm**, sửa vĩnh viễn ở dịp bảo dưỡng kế tiếp (trừ khi piping engineer cho kéo dài).
- **Sửa bằng hàn**: theo §8.2.
- Hồ sơ: có bản vẽ vị trí ống chôn, cỡ ống, biện pháp chống ăn mòn ngoài, vị trí và ngày lắp kẹp tạm.

<div class="trap"><b>Đề hay hỏi:</b> đất &lt; 2.000 ohm-cm là ăn mòn nhất (5 năm); không CP thì thử kín chu kỳ một nửa (2,5 / 5 / 7,5 năm); thử kín 10 % trên áp vận hành lớn nhất, 8 giờ, kiểm lại ở 4 giờ, giảm quá 5 % thì tìm rò; đào 6–8 ft.</div>

<div class="tip"><b>Ghi nhớ:</b> "5–10–15 năm theo đất xấu–vừa–tốt; không CP thì chia đôi khi thử kín. Thử: +10 %, 8 giờ, mốc 4 giờ, 5 %."</div>
:::
::: cm
## Tổng quát (§9.1)

- Kiểm tra ống công nghệ chôn ngầm (không do **DOT** quản lý) khác ống thông thường vì đất ăn mòn mạnh mặt ngoài và vùng hư hỏng khó tiếp cận.
- Tham khảo không bắt buộc: **API 574, API 651**, NACE **SP0102, SP0169, SP0274, SP0502**.
- Ống chôn phải được kiểm tra để xác định tình trạng mặt ngoài **hoặc** thử kín định kỳ theo §9.2.6. Phải có **kế hoạch kiểm tra** riêng (hướng dẫn trong API 574), dựa trên đánh giá hiệu quả hệ thống bảo vệ và dữ liệu từ: đánh giá lớp bọc và **CP**; giám sát mặt đất; quan sát khi bảo dưỡng ống tương tự; kiểm tra một phần ống thực; ống chôn cùng dịch vụ; thiết bị đo chiều dày lắp cố định; **thiết bị kiểm tra trong ống**; kiểm tra từ trên mặt đất (**DCVG**), đào cục bộ (đo chiều dày) hoặc tầm xa (**UT tầm xa**).

## Tần suất và phạm vi (§9.2)

- §9.2.1: chủ sở hữu nên khảo sát bằng mắt bề mặt trên và cạnh tuyến ống khoảng **6 tháng** một lần.
- §9.2.2: **khảo sát điện thế khoảng ngắn** trên ống có CP để xác nhận điện thế bảo vệ dọc tuyến. Ống bọc kém, điện thế CP không đều: khảo sát **3–5 năm**. Ống không CP hoặc nơi đã rò do ăn mòn ngoài: khảo sát điện thế ống–đất dọc tuyến; đào hoặc NDE ở chỗ có pin ăn mòn hoạt động.
- §9.2.3: **khảo sát lỗ hổng lớp bọc**: tần suất dựa vào dấu hiệu các biện pháp khác kém hiệu quả (ví dụ điện thế CP giảm dần, rò tại chỗ hỏng lớp bọc).
- §9.2.4: ống chôn dài **> 100 ft (30 m)** không có CP: nên đánh giá **độ ăn mòn của đất** định kỳ; đo **điện trở suất đất** để phân loại tương đối.
- §9.2.5: nếu ăn mòn trong được dự báo từ phần ống trên mặt đất thì điều chỉnh chu kỳ phần chôn; chú ý ăn mòn trong nhanh ở **deadleg**. Ống không CP: xác định tình trạng ngoài bằng **kiểm tra trong ống** (đo chiều dày) hoặc **đào** theo **Table 4**. Ăn mòn ngoài đáng kể có thể cần đào ngay cả khi có CP.
  - Đào kiểm tra: đoạn dài **6–8 ft (2,0–2,5 m)** ở một hay nhiều vị trí **dễ ăn mòn nhất**, kiểm tra **toàn chu vi** (kiểu ăn mòn rỗ hay đều, tình trạng lớp bọc).
  - Lớp bọc hỏng hay ống ăn mòn: **đào thêm** tới khi xác định hết phạm vi. **Chiều dày trung bình ≤ chiều dày yêu cầu tối thiểu** thì **sửa hoặc thay**.
  - **Ống lồng:** kiểm tra nước, đất lọt vào; xác nhận: hai đầu ống lồng nhô **trên mặt đất**; đầu **bịt kín** nếu không tự thoát nước; ống chịu áp được **bọc và quấn** đúng; **không tiếp xúc kim loại hay điện phân** giữa ống lồng và ống chịu áp.
- §9.2.6 **Chu kỳ thử kín**: thay thế hoặc bổ sung cho kiểm tra là thử kín bằng **chất lỏng** ở áp suất **ít nhất 10 % lớn hơn áp suất vận hành tối đa**, chu kỳ **bằng một nửa** Table 4 với ống **không có CP** và **bằng** Table 4 với ống **có CP**. Thử kín nên giữ **8 giờ**; **4 giờ** sau khi tạo áp ban đầu, ghi áp suất, nếu cần bơm lại tới áp suất thử ban đầu và **cô lập** khỏi nguồn. Nếu trong thời gian còn lại áp **giảm hơn 5 %**, ống nên được kiểm tra bên ngoài và/hoặc bên trong để tìm rò và đánh giá ăn mòn. Có thể dùng thử thể tích hoặc áp có **hiệu chỉnh nhiệt độ**, **phát xạ âm**, chất đánh dấu (**heli, SF<sub>6</sub>**); nếu thêm vào lưu chất vận hành, chủ sở hữu xác nhận phù hợp quá trình và sản phẩm.

**Table 4 — Tần suất kiểm tra hoặc thử kín thay thế cho ống chôn:**

| Điện trở suất đất (ohm-cm) | Chu kỳ kiểm tra (năm) | Thử áp thay thế, có CP hiệu quả (năm) | Thử áp thay thế, không có CP hiệu quả (năm) |
|---|---|---|---|
| < 2.000 | 5 | 5 | 2,5 |
| 2.000–10.000 | 10 | 10 | 5 |
| > 10.000 | 15 | 15 | 7,5 |

## Sửa chữa (§9.3) và hồ sơ (§9.4)

- §9.3.1 **Lớp bọc** bóc để kiểm tra phải được làm mới và kiểm tra (nên do người kiểm tra lớp phủ có chứng chỉ **NACE**). Inspector đảm bảo lớp bọc: đủ **bám dính** để ẩm không lọt dưới màng; đủ **dẻo** chống nứt; **không có lỗ rỗng, khe hở (holiday)**; đủ **bền** chịu va chạm và ứng suất đất; **hỗ trợ CP** bổ sung. Có thể thử bằng **máy dò holiday điện áp cao**, điện áp chỉnh theo vật liệu và chiều dày lớp bọc; holiday tìm thấy phải sửa và thử lại.
- §9.3.2 **Kẹp:** nói chung nên **tránh** kẹp bu lông sửa tạm ống chôn. Nếu kẹp rồi lấp lại: **ghi vị trí** kẹp vào hồ sơ và có thể **đánh dấu trên mặt đất**; mốc và hồ sơ ghi **ngày lắp và vị trí**. **Mọi kẹp coi là tạm**; nên sửa vĩnh viễn ở **dịp bảo dưỡng kế tiếp**, trừ khi piping engineer duyệt gia hạn.
- §9.3.3 **Sửa bằng hàn** theo §8.2.
- §9.4: hệ thống hồ sơ theo §7.9; thêm hồ sơ **vị trí và ngày lắp kẹp tạm**; ống chôn nên được thể hiện trên bản vẽ (mặt bằng hoặc ISO) với **cỡ ống** và **biện pháp giảm ăn mòn ngoài**.

<div class="tip"><b>Tóm tắt:</b> giám sát mặt đất ~6 tháng; điện thế 3–5 năm khi CP không đều; > 100 ft không CP thì đánh giá đất. Table 4: 5/10/15 năm theo đất &lt; 2.000 / 2.000–10.000 / &gt; 10.000 ohm-cm; thử kín bằng Table 4 nếu có CP, một nửa nếu không. Thử: ≥ 110 % áp vận hành max, 8 h, mốc 4 h, giảm &gt; 5 % thì kiểm tra. Đào 6–8 ft, toàn chu vi. Kẹp luôn là tạm, ghi vị trí và ngày.</div>
:::
::: en
## General (§9.1)

Buried process piping (not DOT-regulated) suffers corrosive soil conditions and is inaccessible. References: API 574, API 651, NACE SP0102, SP0169, SP0274, SP0502. Buried piping is inspected for external condition **or** periodically leak tested (§9.2.6), under a dedicated **inspection plan** based on protection effectiveness (coatings, **CP**), above-grade surveillance, maintenance observations, representative sections, similar service, permanent thickness monitors, **in-line inspection**, above-ground surveys (**DCVG**), local excavation or **long-range UT**.

## Frequency and extent (§9.2)

- Above-grade visual surveillance at approximately **6-month** intervals.
- Close-interval potential surveys on CP lines; for poorly coated pipe with inconsistent CP, **3-to-5-year** intervals. Pipe-to-soil potential survey for unprotected lines or where external leaks occurred.
- Coating holiday surveys when other corrosion control appears ineffective.
- Soil corrosivity evaluation for buried lengths **> 100 ft (30 m)** without CP; soil resistivity for relative classification.
- Unprotected piping: external condition by **in-line inspection** or **excavation** per **Table 4**. Excavations of **6–8 ft (2.0–2.5 m)** at the most susceptible locations, **full circumference**; extend excavation until the extent is known; **average wall ≤ minimum required → repair or replace**. Casings: ends above grade, sealed if not self-draining, carrier pipe coated, **no metallic or electrolytic contact**.
- **Leak testing** alternative: liquid at **≥ 10 % above maximum operating pressure**, at **half** the Table 4 intervals without CP and the **same** intervals with CP; hold **8 h**, check at **4 h** and repressurize/isolate if needed; a drop of **more than 5 %** in the remaining period triggers inspection. Alternatives: temperature-corrected volumetric/pressure methods, acoustic emission, tracers (helium, SF<sub>6</sub>).

**Table 4:** soil resistivity < 2,000 ohm-cm: 5 / 5 / 2.5 years; 2,000–10,000: 10 / 10 / 5; > 10,000: 15 / 15 / 7.5 (inspection / leak test with effective CP / leak test without effective CP).

## Repairs and records (§9.3, §9.4)

- Coatings removed for inspection are renewed and inspected (preferably by a NACE-certified coating inspector): adhesion, ductility, **holiday-free**, strength, CP compatibility; test with a **high-voltage holiday detector**.
- Bolted clamps should be avoided; if used and reburied, **log location and date**, optionally surface-mark; **all clamps are temporary** and should be permanently repaired at the next maintenance opportunity unless extended by the piping engineer.
- Welded repairs per §8.2. Records per §7.9 plus clamp locations and dates; buried piping shown on a drawing with size and external corrosion mitigation.

<div class="tip"><b>Summary:</b> 6-month surface surveillance; Table 4 5/10/15 years by soil resistivity; leak test at Table 4 intervals with CP, half without; ≥ 110 % MOP, 8 h, 4 h check, > 5 % drop → inspect. Excavate 6–8 ft full circumference. Clamps are temporary and logged.</div>
:::
