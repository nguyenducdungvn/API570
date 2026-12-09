---
id: M5.2
title_vi: Định mức áp suất–nhiệt độ của mặt bích
title_en: Flange pressure–temperature ratings
bok: I (B16.5)
status: reviewed
updated: 2026-12-09
refs: ASME B16.5-2020 (bản dùng cho kỳ thi) và 2025, §2.1–2.5, Table 1.1-1, Table 2-1.1C, Table 2-1.2C, Table 2-2.2C | API 570 BOK 2027 (B16.5 calculations: working pressure, maximum temperature, most cost-effective flange)
objectives_vi: Tra áp suất làm việc tối đa của mặt bích theo vật liệu, class và nhiệt độ | Nội suy theo nhiệt độ (không nội suy giữa các class) | Tìm nhiệt độ tối đa ứng với một áp suất | Chọn class kinh tế nhất | Áp dụng quy tắc mối nối hỗn hợp và nhiệt độ dưới 100 °F
objectives_en: Look up maximum working pressure by material, class and temperature | Interpolate on temperature (never between classes) | Find the maximum temperature for a given pressure | Select the most cost-effective class | Apply mixed-joint and below-100 °F rules
terms: định mức áp suất–nhiệt độ = pressure–temperature rating | áp suất làm việc cho phép tối đa = maximum allowable working pressure | nội suy tuyến tính = linear interpolation | mối nối mặt bích hỗn hợp = mixed flanged joint | nhiệt độ định mức = rating temperature | dão = creep | rò rỉ mối nối = joint leakage | graphit hoá = graphitization
---
::: dd
## Bốn bước tra định mức

1. Từ **mác vật liệu** tìm **nhóm** trong Table 1.1-1 (ví dụ A105 → nhóm 1.1).
2. Mở bảng định mức của nhóm, bảng có đuôi **C** là đơn vị psi và °F (ví dụ **Table 2-1.1C**).
3. Chọn cột **class**, hàng **nhiệt độ**.
4. Nhiệt độ nằm giữa hai hàng thì **nội suy tuyến tính**. **Không bao giờ** nội suy giữa hai class.

**Table 2-1.1C (nhóm 1.1: A105, WCB, A516 Gr. 70), psig, trích:**

| °F | 150 | 300 | 400 | 600 | 900 |
|---|---|---|---|---|---|
| tới 100 | 285 | 740 | 985 | 1.480 | 2.220 |
| 200 | 260 | 680 | 905 | 1.360 | 2.035 |
| 300 | 230 | 655 | 870 | 1.310 | 1.965 |
| 400 | 200 | 635 | 845 | 1.265 | 1.900 |
| 500 | 170 | 605 | 805 | 1.205 | 1.810 |
| 600 | 140 | 570 | 755 | 1.135 | 1.705 |
| 650 | 125 | 550 | 730 | 1.100 | 1.650 |
| 700 | 110 | 530 | 710 | 1.060 | 1.590 |
| 750 | 95 | 505 | 675 | 1.015 | 1.520 |
| 800 | 80 | 410 | 550 | 825 | 1.235 |

## Bốn kiểu câu hỏi

**1. Áp suất tối đa:** mặt bích A105 Class 300 ở 650 °F → **550 psig**.

**2. Nội suy:** Class 300 ở 450 °F → (635 + 605)/2 = **620 psig**.

**3. Nhiệt độ tối đa:** A105 Class 300, áp suất thiết kế 600 psig. Ở 500 °F được 605, ở 600 °F được 570. Nội suy: 500 + 100 × (605 − 600)/(605 − 570) = **514 °F**.

**4. Class kinh tế nhất:** A105, 600 psig ở 650 °F. Class 150 (125) và Class 300 (550) không đủ; **Class 400** (730) là class **nhỏ nhất** đủ chịu.

## Ba quy tắc phụ

- Hàng đầu bảng (bản 2020) là **−20 tới 100 °F**: cùng một định mức. **Lạnh hơn −20 °F**: định mức **không được lớn hơn** định mức ở −20 °F (bản 2025 viết: dưới 100 °F không lớn hơn định mức 100 °F, kết quả như nhau).
- **Mối nối hỗn hợp** (hai mặt bích khác định mức): định mức mối nối là **số nhỏ hơn** của hai mặt bích ở cùng nhiệt độ. Ví dụ A105 Class 300 nối với mặt bích inox 316 Class 300 ở 400 °F: 635 và 515 → **515 psig**.
- Nhiệt độ định mức là nhiệt độ của **thân chịu áp** chi tiết.

<div class="trap"><b>Đề hay hỏi:</b> nội suy giữa hai class (sai); dùng nhầm bảng SI (bar, °C) và bảng C (psi, °F); quên rằng Class 150 nhóm 1.1 tụt nhanh (285 ở 100 °F chỉ còn 125 ở 650 °F); nhầm vật liệu nhóm 1.1 với nhóm 2.2.</div>

<div class="sim" data-sim="b165-calc"></div>

<div class="tip"><b>Ghi nhớ:</b> "Vật liệu → nhóm → bảng C → cột class → hàng nhiệt độ. Nội suy theo nhiệt độ, không nội suy theo class. Hỗn hợp thì lấy số nhỏ."</div>
:::
::: cm
## Nguyên tắc (§2)

- §2.1: định mức áp suất–nhiệt độ là **áp suất làm việc cho phép tối đa (áp suất dư)** ở nhiệt độ cho trong Tables 2-1.1 tới 2-3.19 (bar, °C) và Tables 2-1.1C tới 2-3.19C (psi, °F) theo vật liệu và class. **Được nội suy tuyến tính** cho nhiệt độ trung gian; **không** nội suy giữa các class.
- §2.2: mối nối mặt bích gồm mặt bích, gioăng, bu lông, được lắp bởi người lắp; cần kiểm soát cả bốn yếu tố để kín. Kỹ thuật siết có kiểm soát xem ASME PCC-1.
- §2.3.1: định mức áp dụng cho mối nối có bu lông theo §5.3 và gioăng theo §5.4, lắp đúng thực hành tốt. Ngoài giới hạn đó, người dùng chịu trách nhiệm.
- §2.3.2: **mối nối hỗn hợp**: định mức là **giá trị thấp hơn** trong hai định mức ở nhiệt độ đó.
- §2.4: nhiệt độ định mức là nhiệt độ của **vỏ chịu áp** của chi tiết; thông thường bằng nhiệt độ lưu chất. Bản **2020**: ở nhiệt độ **dưới −29 °C (−20 °F)**, định mức không lớn hơn định mức ở −29 °C (hàng đầu bảng là −20 tới 100 °F). Bản 2025 đổi cách viết: dưới 38 °C (100 °F) định mức không lớn hơn định mức ở 38 °C.
- §2.5.2: ở vùng **dão**, tải bu lông giảm do mặt bích, bu lông, gioăng giãn ứng suất; gradient nhiệt cũng làm giảm tải bu lông. Trên **200 °C (400 °F) với Class 150** và trên **400 °C (750 °F) với các class khác**, mối nối có thể rò nếu không tránh tải ngoài lớn và gradient nhiệt lớn.
- §2.5.3: một số thép cacbon giảm độ dẻo ở nhiệt độ thấp; code có thể có yêu cầu riêng (xem Phụ lục G), người dùng phải báo cho nhà sản xuất trước khi mua.

## Bảng định mức (bản 2025, psig)

**Table 2-1.1C, nhóm 1.1** (A105, A350 LF2, A216 WCB, A515 Gr. 70, A516 Gr. 70):

| °F | 150 | 300 | 400 | 600 | 900 | 1500 | 2500 |
|---|---|---|---|---|---|---|---|
| −20 tới 100 | 285 | 740 | 985 | 1.480 | 2.220 | 3.705 | 6.170 |
| 200 | 260 | 680 | 905 | 1.360 | 2.035 | 3.395 | 5.655 |
| 300 | 230 | 655 | 870 | 1.310 | 1.965 | 3.270 | 5.450 |
| 400 | 200 | 635 | 845 | 1.265 | 1.900 | 3.170 | 5.280 |
| 500 | 170 | 605 | 805 | 1.205 | 1.810 | 3.015 | 5.025 |
| 600 | 140 | 570 | 755 | 1.135 | 1.705 | 2.840 | 4.730 |
| 650 | 125 | 550 | 730 | 1.100 | 1.650 | 2.745 | 4.575 |
| 700 | 110 | 530 | 710 | 1.060 | 1.590 | 2.655 | 4.425 |
| 750 | 95 | 505 | 675 | 1.015 | 1.520 | 2.535 | 4.230 |
| 800 | 80 | 410 | 550 | 825 | 1.235 | 2.055 | 3.430 |
| 850 | 65 | 320 | 425 | 640 | 955 | 1.595 | 2.655 |
| 900 | 50 | 230 | 305 | 460 | 690 | 1.150 | 1.915 |
| 950 | 35 | 135 | 185 | 275 | 410 | 685 | 1.145 |
| 1.000 | 20 | 85 | 115 | 170 | 255 | 430 | 715 |

Ghi chú của bảng: dùng lâu trên **800 °F** được phép nhưng không khuyến nghị (cacbit có thể chuyển thành **graphit**); trên **850 °F** chỉ dùng thép **lắng hoàn toàn**; A516 Gr. 70 và LF6 không dùng trên 500 °F; A537 Cl. 1 không quá 700 °F; LF3 không quá 650 °F.

**Table 2-1.2C, nhóm 1.2** (WCC, LCC), Class 150/300/600: 100 °F 290/750/1.500; 400 °F 200/705/1.405; 650 °F 125/590/1.175.

**Table 2-2.2C, nhóm 2.2** (F316, CF8M, A240 316), Class 150/300/600: 100 °F 275/720/1.440; 400 °F 195/515/1.025; 650 °F 125/440/885.

## Ví dụ tính

1. A105 Class 600 ở 725 °F: nội suy 700–750 °F: 1.060 + (1.015 − 1.060) × 25/50 = **1.037,5 psig**.
2. Nhiệt độ tối đa cho A105 Class 300 ở 600 psig: 500 + 100 × (605 − 600)/(605 − 570) = **514 °F**.
3. Class kinh tế nhất cho WCB, 600 psig, 650 °F: Class 300 (550) không đủ → **Class 400** (730).
4. Mối nối hỗn hợp A105 và F316, cùng Class 300, ở 400 °F: min(635; 515) = **515 psig**.

<div class="tip"><b>Đã đối chiếu bản 2020 (bản dùng cho kỳ thi 2027):</b> nhóm 1.1 và 2.2 giống hệt bản 2025. Nhóm 1.2 ở <b>600 °F</b> bản 2020 là 140 / 605 / 805 / 1.210 / 1.815 / 3.025 / 5.040 psig (bản 2025: 615 / 825 / 1.235 / 1.850 / 3.085 / 5.145); bản 2020 còn có giá trị nhóm 1.2 trên 750 °F (800 °F: 80 / 410 / 550 / 825…). Khi thi, dùng bảng bản 2020.</div>

<div class="sim" data-sim="b165-calc"></div>

<div class="tip"><b>Tóm tắt:</b> vật liệu → nhóm (Table 1.1-1) → bảng 2-x.xC → class → nhiệt độ. Nội suy theo nhiệt độ, không theo class. Lạnh hơn −20 °F dùng giá trị −20 °F. Mối nối hỗn hợp: giá trị nhỏ hơn. Class 150 có nguy cơ rò trên 400 °F, class khác trên 750 °F.</div>
:::
::: en
## Rules (§2)

- §2.1: ratings are **maximum allowable working gage pressures** at the tabulated temperatures (Tables 2-1.1C through 2-3.19C in psi/°F). **Linear interpolation** between temperatures is permitted; interpolation **between classes is not**.
- §2.2: a flanged joint is flanges + gasket + bolting, assembled by the assembler; see ASME PCC-1 for controlled bolting.
- §2.3.1: ratings apply to joints with bolting per §5.3 and gaskets per §5.4 made up by good practice.
- §2.3.2: **mixed flanged joint**: the joint rating is the **lower** of the two flange ratings at that temperature.
- §2.4: rating temperature is that of the **pressure-containing shell**, generally that of the contained fluid. 2020 edition: below **−20 °F** the rating shall not exceed the −20 °F rating (first table row is −20 to 100 °F); the 2025 edition words it as below 100 °F, same result.
- §2.5.2: in the creep range, bolt loads relax; above **400 °F for Class 150** and **750 °F for other classes**, joints may leak unless severe external loads and thermal gradients are avoided.
- §2.5.3: some carbon steels lose ductility at low temperature; see Appendix G and communicate requirements before purchase.

**Table 2-1.1C (Group 1.1: A105, LF2, WCB, A515/A516 Gr. 70), psig:** 100 °F: 285 / 740 / 985 / 1,480 / 2,220 / 3,705 / 6,170 (Classes 150–2500); 400 °F: 200 / 635 / 845 / 1,265 / 1,900 / 3,170 / 5,280; 650 °F: 125 / 550 / 730 / 1,100 / 1,650 / 2,745 / 4,575; 800 °F: 80 / 410 / 550 / 825 / 1,235 / 2,055 / 3,430. Notes: prolonged use above 800 °F not recommended (graphitization); only killed steel above 850 °F.

## Worked examples

1. A105 Class 600 at 725 °F: 1,060 + (1,015 − 1,060) × 25/50 = **1,037.5 psig**.
2. Maximum temperature, A105 Class 300 at 600 psig: 500 + 100 × (605 − 600)/(605 − 570) = **514 °F**.
3. Most cost-effective class, WCB, 600 psig at 650 °F: Class 300 (550) is short → **Class 400** (730).
4. Mixed joint A105 and F316, both Class 300, at 400 °F: min(635, 515) = **515 psig**.

<div class="tip"><b>Checked against B16.5-2020 (exam edition):</b> Groups 1.1 and 2.2 are identical to 2025. Group 1.2 at <b>600 °F</b> in 2020 is 140 / 605 / 805 / 1,210 / 1,815 / 3,025 / 5,040 psig (2025: 615 / 825 / 1,235 / 1,850 / 3,085 / 5,145). Use the 2020 tables for the exam.</div>

<div class="sim" data-sim="b165-calc"></div>

<div class="tip"><b>Summary:</b> material → group → Table 2-x.xC → class → temperature. Interpolate on temperature only. Below −20 °F use the −20 °F value. Mixed joint: the lower rating.</div>
:::
