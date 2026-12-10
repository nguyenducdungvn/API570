---
id: M6.2
title_vi: Biến số của WPS theo từng quá trình hàn
title_en: WPS variables by welding process
bok: II (ASME IX)
status: reviewed
updated: 2026-12-10
refs: ASME BPVC Section IX-2023 (bản thi 2027; đã đối chiếu bản 2025), Tables QW-253, QW-254, QW-255, QW-256, QW-402.4, QW-403.8, QW-403.9, QW-403.11, QW-403.12, QW-404.4, QW-404.5, QW-404.30, QW-406.1, QW-406.3, QW-407.1, QW-408.2, QW-409.1, QW-410.64, QW-424.1 | API 570 BOK 2027
objectives_vi: Nhận ra biến cốt yếu của SMAW, GTAW, GMAW, SAW | Giải nghĩa các biến hay gặp: chiều dày, P-No., F-No., A-No., gia nhiệt, PWHT, khí | Xếp đúng điều kiện PWHT theo QW-407.1 với nhiệt độ quy ước của đề | Biết biến nào chỉ cần sửa WPS
objectives_en: Identify essential variables for SMAW, GTAW, GMAW and SAW | Interpret common variables: thickness, P-No., F-No., A-No., preheat, PWHT, gas | Classify PWHT conditions under QW-407.1 using the exam transformation temperatures | Recognize variables that need only a WPS revision
terms: rãnh hàn = groove design | tấm lót = backing | gia nhiệt trước = preheat | nhiệt độ giữa các lớp = interpass temperature | xử lý nhiệt sau hàn = postweld heat treatment (PWHT) | năng lượng đường = heat input | khí bảo vệ = shielding gas | khí lót mặt sau = backing gas | dạng chuyển dịch kim loại = transfer mode | đường kính que = electrode diameter | phân loại que hàn = AWS classification
---
::: dd
## Cách đọc bảng biến QW-25x

Mỗi quá trình có một bảng: SMAW là **QW-253**, SAW **QW-254**, GMAW (kể cả FCAW) **QW-255**, GTAW **QW-256**. Mỗi dòng là một biến, đánh dấu ở cột **Essential**, **Supplementary Essential** hoặc **Nonessential**. Số hiệu như **QW-404.4** nghĩa là nhóm 404 (kim loại điền đầy), mục 4 (F-No.).

Các nhóm: **402** mối nối, **403** vật liệu cơ bản, **404** kim loại điền đầy, **405** tư thế, **406** gia nhiệt, **407** PWHT, **408** khí, **409** đặc tính điện, **410** kỹ thuật.

## Bộ biến cốt yếu "xương sống" (chung cho cả bốn quá trình)

| Biến | Nghĩa ngắn |
|---|---|
| QW-403.8 | Chiều dày vật liệu cơ bản ra ngoài phạm vi QW-451 |
| QW-403.11 | Vật liệu ghi trong WPS phải được PQR phủ theo QW-424 (P-No.) |
| QW-404.4 | Đổi F-No. |
| QW-404.5 | Đổi A-No. (A-1 ↔ A-2 được) |
| QW-404.30 | Chiều dày kim loại mối hàn ra ngoài phạm vi QW-451 |
| QW-406.1 | **Giảm** nhiệt độ gia nhiệt trước **quá 100 °F** (55 °C) |
| QW-407.1 | Đổi điều kiện PWHT |
| QW-410.64 | Dùng quá trình nhiệt (cắt, khoét) cho vật liệu đặc biệt |

Thêm riêng từng quá trình:

- **SMAW, SAW, GMAW**: **QW-403.9**: có lớp hàn nào dày **hơn ½ in.** thì chiều dày vật liệu tối đa chỉ được **1,1 lần** mẫu thử.
- **SAW**: đổi phân loại thuốc/dây (404.9), thuốc hợp kim (404.10), thêm/bớt kim loại bổ sung (404.24), thành phần hợp kim (404.27), loại thuốc (404.34), xỉ nghiền lại (404.36).
- **GMAW**: dạng sản phẩm dây (404.23), kim loại bổ sung (404.24), 404.27, **khí bảo vệ** đổi loại/hỗn hợp/tỷ lệ (408.2), bỏ hoặc đổi **khí lót** (408.9), khí kéo theo (408.10).
- **GTAW**: thêm/bớt **kim loại điền đầy** (404.14), dạng sản phẩm (404.23), khí 408.2, 408.9, 408.10, hàn trong buồng kín ra ngoài (410.11).

## Những biến chỉ cần sửa WPS (không cốt yếu)

Rãnh hàn, **tấm lót** (với quy trình), khe hở chân, **đường kính que**, **tư thế hàn**, hướng hàn đứng lên/xuống (với quy trình), duy trì gia nhiệt, dòng điện và cực tính (SMAW), khoảng dòng và áp, hàn thẳng hay dao động, cách làm sạch, khoét mặt sau, búa gõ…

<div class="trap"><b>Bẫy hay gặp:</b> với <b>quy trình (WPS)</b>, tư thế hàn và tấm lót là <b>không cốt yếu</b>. Với <b>thợ hàn (WPQ)</b>, tư thế, bỏ tấm lót và đổi hướng hàn đứng lại là <b>cốt yếu</b>. Đừng lẫn hai bảng.</div>

## Gia nhiệt trước (QW-406.1)

PQR hàn ở 200 °F thì WPS được ghi gia nhiệt tối thiểu **100 °F** (giảm đúng 100 °F vẫn được), **không được 90 °F**. Tăng gia nhiệt thì không bị giới hạn bởi biến cốt yếu.

## PWHT (QW-407.1): năm ô, mỗi ô một PQR

Với P-No. 1 đến 6 (đề chỉ có 1, 3, 4, 5), mỗi điều kiện sau cần PQR riêng:

1. **Không PWHT**.
2. PWHT **dưới** nhiệt độ chuyển biến dưới (đề: **dưới 1330 °F**). Đây là PWHT khử ứng suất thông thường (ví dụ 1100–1200 °F).
3. PWHT **trên** nhiệt độ chuyển biến trên (đề: **trên 1600 °F**), ví dụ thường hoá.
4. Trên 1600 °F **rồi** dưới 1330 °F (thường hoá + ram, tôi + ram).
5. **Giữa** 1330 và 1600 °F.

Ví dụ: PQR ram ở 1150 °F (ô 2), WPS ghi "không PWHT" (ô 1) → **sai**, cần PQR khác.

## Năng lượng đường (QW-409.1)

Là biến **cốt yếu bổ sung** (chỉ khi có yêu cầu va đập), nên trong đề API 570 nó **không** làm WPS hỏng.

<div class="tip"><b>Tóm tắt:</b> cốt yếu chung: 403.8, 403.11, 404.4, 404.5, 404.30, 406.1, 407.1. SMAW/SAW/GMAW thêm 403.9 (lớp > ½ in. → 1,1T). GMAW/GTAW thêm khí 408.2, 408.9, 408.10. Gia nhiệt chỉ được giảm tối đa 100 °F. PWHT có năm ô, mỗi ô một PQR.</div>

<div class="tip"><b>Phiên bản:</b> đã đối chiếu với ASME IX-2023 (bản đề thi 2027) và bản 2025: các biến cốt yếu trong bài giống nhau. Biến cốt yếu bổ sung QW-409.30, QW-410.87 đã có từ bản 2023; bản 2025 thêm QW-410.92. BOK nói đề không hỏi biến cốt yếu bổ sung.</div>
:::

::: cm
## Cấu trúc biến (Article IV)

QW-402 mối nối; QW-403 vật liệu cơ bản; QW-404 kim loại điền đầy; QW-405 tư thế; QW-406 gia nhiệt trước; QW-407 PWHT; QW-408 khí; QW-409 đặc tính điện; QW-410 kỹ thuật. Bảng QW-253 (SMAW), QW-254 (SAW), QW-255 (GMAW/FCAW), QW-256 (GTAW) chỉ ra phân loại của từng biến.

## Biến cốt yếu theo quá trình (quy trình hàn)

| Biến | SMAW | SAW | GMAW | GTAW |
|---|---|---|---|---|
| 403.8 phạm vi T | X | X | X | X |
| 403.9 lớp > ½ in. → 1,1T | X | X | X | — |
| 403.11 P-No. đã đánh giá | X | X | X | X |
| 404.4 F-No. | X | X | X | X |
| 404.5 A-No. | X | X | X | X |
| 404.30 phạm vi t | X | X | X | X |
| 404.9 / 404.10 / 404.34 / 404.36 thuốc hàn | — | X | — | — |
| 404.14 thêm/bớt kim loại điền đầy | — | — | — | X |
| 404.23 dạng sản phẩm dây | — | — | X | X |
| 404.24 kim loại bổ sung; 404.27 nguyên tố hợp kim | — | X | X | — |
| 406.1 giảm gia nhiệt > 100 °F | X | X | X | X |
| 407.1 điều kiện PWHT | X | X | X | X |
| 408.2 khí bảo vệ; 408.9 khí lót; 408.10 khí kéo theo | — | — | X | X |
| 410.11 buồng kín → ngoài | — | — | — | X |
| 410.64 dùng quá trình nhiệt | X | X | X | X |

Biến cốt yếu bổ sung (không có trong đề): 403.5 group number, 403.6 giới hạn T khi va đập, 404.12 phân loại que (SMAW), 406.3 tăng nhiệt độ giữa lớp > 100 °F, 407.2 PWHT (dải nhiệt độ và thời gian), 409.1 năng lượng đường, và các biến mới của bản 2025.

## Diễn giải các biến chính

- **QW-403.8**: thay đổi chiều dày vật liệu cơ bản ngoài phạm vi QW-451 (xem bài M6.3).
- **QW-403.9**: hàn một lớp hoặc nhiều lớp mà có lớp dày hơn ½ in. (13 mm): chiều dày vật liệu tối đa = 1,1 lần chiều dày mẫu thử.
- **QW-403.11 / QW-424.1**: mẫu PQR bằng một vật liệu thuộc một P-No. đạt cho mọi vật liệu cùng P-No.; vật liệu khác P-No. cần PQR khác (đề không có mối nối khác vật liệu).
- **QW-404.4**: đổi từ một F-No. sang F-No. khác, hoặc sang kim loại điền đầy không có trong Table QW-432.
- **QW-404.5**: chỉ áp dụng cho kim loại đen; đổi A-No.; A-1 và A-2 đạt cho nhau.
- **QW-404.30**: chiều dày kim loại mối hàn đắp ngoài phạm vi QW-451 (quy trình) hoặc QW-452 (thợ).
- **QW-406.1**: giảm nhiệt độ gia nhiệt trước quá 100 °F (55 °C) so với PQR; WPS phải ghi nhiệt độ hàn tối thiểu.
- **QW-407.1**: với P-No. 1–6 và 9–15F, cần PQR riêng cho: (1) không PWHT; (2) PWHT dưới nhiệt độ chuyển biến dưới; (3) PWHT trên nhiệt độ chuyển biến trên; (4) trên nhiệt độ chuyển biến trên rồi dưới nhiệt độ chuyển biến dưới; (5) giữa hai nhiệt độ chuyển biến. Đề quy ước 1330 °F và 1600 °F.
- **QW-408.2**: đổi khí bảo vệ đơn sang hỗn hợp, hoặc đổi tỷ lệ danh định của hỗn hợp.
- **QW-408.9**: bỏ khí lót hoặc đổi thành phần danh định của khí lót (với vật liệu cần khí lót như P-8).

## Biến không cốt yếu điển hình của quy trình

QW-402.1 thiết kế rãnh; 402.4 bỏ tấm lót; 402.10 khe hở chân; 404.6 đường kính que; 405.1 thêm tư thế; 405.3 hướng hàn đứng; 406.2 duy trì gia nhiệt; 409.4 dòng/cực tính (SMAW); 409.8 dải dòng và áp; 410.1 hàn thẳng/dao động; 410.5 làm sạch; 410.6 khoét mặt sau; 410.26 búa gõ.

<div class="trap"><b>Lưu ý:</b> tư thế, tấm lót, hướng hàn đứng là biến không cốt yếu với quy trình nhưng là biến cốt yếu với thợ hàn (QW-353 đến QW-356).</div>

<div class="tip"><b>Tóm tắt:</b> soát WPS theo bảng QW-25x của đúng quá trình; mọi biến cốt yếu trên WPS phải nằm trong phạm vi PQR cho phép.</div>

:::

::: en
## Variable groups

QW-402 joints, 403 base metals, 404 filler metals, 405 positions, 406 preheat, 407 PWHT, 408 gas, 409 electrical characteristics, 410 technique. Tables: QW-253 SMAW, QW-254 SAW, QW-255 GMAW/FCAW, QW-256 GTAW.

## Procedure essential variables

| Variable | SMAW | SAW | GMAW | GTAW |
|---|---|---|---|---|
| 403.8 T range | X | X | X | X |
| 403.9 pass > ½ in. → 1.1T | X | X | X | — |
| 403.11 P-No. qualified | X | X | X | X |
| 404.4 F-No.; 404.5 A-No.; 404.30 t range | X | X | X | X |
| SAW flux variables (404.9, .10, .34, .36) | — | X | — | — |
| 404.14 ± filler | — | — | — | X |
| 404.23 filler product form | — | — | X | X |
| 404.24, 404.27 | — | X | X | — |
| 406.1 preheat decrease > 100 °F | X | X | X | X |
| 407.1 PWHT condition | X | X | X | X |
| 408.2, 408.9, 408.10 gases | — | — | X | X |
| 410.64 thermal processes | X | X | X | X |

Supplementary essentials (not on the exam) include 403.5, 403.6, 406.3, 407.2 and 409.1 heat input.

## Key points

- QW-406.1: preheat may drop by up to 100 °F (55 °C) from the PQR value; a larger drop requires requalification.
- QW-407.1: separate PQRs for (1) no PWHT, (2) below the lower transformation temperature, (3) above the upper, (4) above the upper followed by below the lower, (5) between the two. Exam values: 1330 °F and 1600 °F.
- QW-403.9: if any pass exceeds ½ in., maximum T is 1.1 times the coupon.
- Position, backing and vertical progression are nonessential for procedures but essential for welders.

<div class="tip"><b>Summary:</b> core essentials 403.8, 403.11, 404.4, 404.5, 404.30, 406.1, 407.1; plus 403.9 for SMAW/SAW/GMAW and gas variables for GMAW/GTAW.</div>

<div class="tip"><b>Edition:</b> checked against ASME IX-2023 (the 2027 exam edition) and 2025: essential variables are the same; QW-409.30 and QW-410.87 already exist in 2023, 2025 adds QW-410.92.</div>
:::
