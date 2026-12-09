---
id: M5.3
title_vi: Kích thước, bề mặt làm kín, bu lông và thử áp
title_en: Dimensions, facings, bolting and pressure testing
bok: I · V (B16.5)
status: reviewed
updated: 2026-12-09
refs: ASME B16.5-2020 (bản dùng cho kỳ thi) và 2025, §2.6, §2.7, §6.4.1–6.4.6, §6.5, §6.6, §8.1–8.2.5, Table 3C, Table 7C, Table 8C, Table 10C, Table 11C | API 570 BOK 2027 (B16.5: dimensions, test; minimum/maximum system hydrostatic test pressure)
objectives_vi: Tra chiều dày tối thiểu, đường kính ngoài, vòng bu lông, số và cỡ bu lông | Biết chiều cao mặt gờ và việc nó không nằm trong chiều dày tối thiểu | Biết độ nhám bề mặt làm kín và khuyết tật cho phép | Tính áp suất thử thuỷ lực hệ thống và thử vỏ phụ kiện
objectives_en: Look up minimum thickness, outside diameter, bolt circle, number and size of bolts | Know raised face height is in addition to minimum thickness | Know facing finish and permissible imperfections | Calculate system hydrostatic and fitting shell test pressures
terms: chiều dày tối thiểu của mặt bích = minimum flange thickness (tf) | mặt gờ = raised face | mặt phẳng = flat face | đường kính vòng bu lông = bolt circle diameter | lỗ bu lông = bolt hole | gu-giông kèm đai ốc = stud bolt with nuts | bề mặt rãnh xoắn = serrated spiral finish | rãnh đồng tâm = serrated concentric finish | thử vỏ = shell pressure test | thử thuỷ lực hệ thống = system hydrostatic test
---
::: dd
## Mặt bích "dày bao nhiêu" là đủ?

Bảng kích thước cho **chiều dày tối thiểu t<sub>f</sub>**. Đo thực tế mỏng hơn t<sub>f</sub> là **không đạt**.

- Class **150 và 300**: mặt gờ (raised face) cao **0,06 in (1,5 mm)**.
- Class **400 trở lên**: mặt gờ cao **0,25 in (6,4 mm)**.
- Chiều cao mặt gờ **không tính** vào t<sub>f</sub>; nó được **cộng thêm** vào.

**Kích thước hay tra (in):**

| NPS | Class 150: OD / t<sub>f</sub> | Class 150: vòng bu lông / số × cỡ bu lông | Class 300: OD / t<sub>f</sub> | Class 300: vòng bu lông / số × cỡ bu lông |
|---|---|---|---|---|
| 2 | 6,00 / 0,69 | 4,75 / 4 × 5/8 | 6,50 / 0,81 | 5,00 / 8 × 5/8 |
| 4 | 9,00 / 0,88 | 7,50 / 8 × 5/8 | 10,00 / 1,19 | 7,88 / 8 × 3/4 |
| 6 | 11,00 / 0,94 | 9,50 / 8 × 3/4 | 12,50 / 1,38 | 10,62 / 12 × 3/4 |
| 8 | 13,50 / 1,06 | 11,75 / 8 × 3/4 | 15,00 / 1,56 | 13,00 / 12 × 7/8 |
| 12 | 19,00 / 1,19 | 17,00 / 12 × 7/8 | 20,50 / 1,94 | 17,75 / 16 × 1 1/8 |

Ví dụ: mặt bích Class 150 NPS 4 có mặt gờ, đo cả gờ được 0,92 in. Trừ gờ 0,06 → 0,86 in < 0,88 in → **không đạt**.

## Bu lông và bề mặt

- Số lỗ bu lông luôn là **bội số của 4**, cách đều, từng **cặp lỗ nằm hai bên** đường tâm.
- Bề mặt mặt gờ thông thường: rãnh **xoắn hoặc đồng tâm**, độ nhám **125–250 μin** Ra, khoảng **45–55 rãnh/in**.
- Mặt **ring joint**: thành rãnh không nhám hơn **63 μin**. Mặt lưỡi–rãnh, mặt nam–nữ nhỏ: không quá **125 μin**.
- Vết xước trên mặt làm kín: giới hạn theo **Table 3C** theo NPS. Ví dụ NPS 4: vết nông không sâu quá đáy rãnh dài tối đa **0,25 in** theo phương bán kính; vết sâu hơn đáy rãnh tối đa **0,12 in**. Hai vết phải cách nhau ít nhất **4 lần** độ dài vết lớn nhất.

## Thử áp

- **Mặt bích** không bắt buộc nhà sản xuất thử. Chúng được thử cùng **thử áp hệ thống**.
- **Phụ kiện có mặt bích** (co, tê…): mỗi chiếc phải **thử vỏ** ở **1,5 lần định mức ở 100 °F**, **làm tròn lên** bội số **25 psi** gần nhất. Nước thử không nóng quá **125 °F**. Thời gian: NPS ≤ 2: **1 phút**; NPS 2½–8: **2 phút**; NPS ≥ 10: **3 phút**. Không được thấy rò qua thành.
- **Thử thuỷ lực hệ thống** (bản **2020**, dùng cho kỳ thi): mối nối và phụ kiện có mặt bích được thử ở **1,5 lần định mức ở 100 °F**, **làm tròn lên** bội số **25 psi**; cao hơn là trách nhiệm người dùng. Bản 2025 nâng lên tới **1,6 lần**.

Ví dụ: A105 Class 300, định mức 100 °F là 740 psig. 1,5 × 740 = 1.110 → làm tròn lên **1.125 psig**.

<div class="trap"><b>Đề hay hỏi:</b> cộng nhầm mặt gờ vào t<sub>f</sub>; quên làm tròn <b>lên</b> 25 psi (1.110 → 1.125, không phải 1.100); dùng định mức ở nhiệt độ vận hành thay vì định mức <b>ở 100 °F</b> để tính áp suất thử.</div>

<div class="tip"><b>Ghi nhớ:</b> "Gờ 0,06 cho 150/300, gờ 0,25 cho 400 trở lên, gờ không nằm trong t<sub>f</sub>. Thử: 1,5 × định mức 100 °F, làm tròn lên 25 psi."</div>
:::
::: cm
## Bề mặt làm kín (§6.4)

- §6.4.1: Class 150 và 300 thường có **mặt gờ 1,5 mm (0,06 in)**; Class 400, 600, 900, 1500, 2500 có **mặt gờ 6,4 mm (0,25 in)**. Mặt gờ là phần **cộng thêm** vào chiều dày tối thiểu t<sub>f</sub>.
- §6.4.2.1: mặt gờ, mặt lưỡi, mặt nam: phải có đủ t<sub>f</sub> rồi mới cộng phần gờ.
- §6.4.2.2: mặt ring joint, mặt rãnh, mặt nữ: có đủ t<sub>f</sub>, rồi thêm chiều dày để đáy rãnh nằm cùng mặt phẳng với mép mặt bích đủ dày.
- Mặt bích phẳng (§6.3.2, Table 8C Note 4): có thể là t<sub>f</sub> + 0,06 in hoặc t<sub>f</sub> sau khi bỏ mặt gờ.
- §6.4.4: mặt bích mù không cần gia công mặt ở giữa nếu phần lồi có đường kính nhỏ hơn đường kính trong phụ kiện cùng class (hoặc ống nối) ít nhất 25 mm (1 in).
- §6.4.5: độ nhám đánh giá bằng **so sánh mắt** với mẫu Ra (ASME B46.1), không dùng máy đo đầu dò:
  - lưỡi–rãnh, nam–nữ nhỏ: ≤ **3,2 μm (125 μin)**;
  - thành rãnh ring joint: ≤ **1,6 μm (63 μin)**;
  - mặt khác: rãnh **đồng tâm hoặc xoắn**, **3,2–6,3 μm (125–250 μin)**, dao bán kính ≈ 1,5 mm (0,06 in) trở lên, **1,8–2,2 rãnh/mm (45–55 rãnh/in)**.
- §6.4.6 và Table 3C: khuyết tật mặt làm kín không vượt kích thước bảng; khoảng cách giữa hai khuyết tật kề nhau ít nhất **4 lần** hình chiếu bán kính lớn nhất; khuyết tật sâu chưa tới nửa chiều sâu rãnh không phải lý do loại bỏ; **không** cho phép chỗ lồi trên rãnh.

**Table 3C (trích, in):**

| NPS | Hình chiếu bán kính tối đa, khuyết tật không sâu hơn đáy rãnh | Hình chiếu bán kính tối đa, khuyết tật sâu hơn đáy rãnh | Chiều sâu tối đa, khuyết tật sâu hơn đáy rãnh |
|---|---|---|---|
| ½ – 2½ | 0,12 | 0,06 | 0,06 |
| 3 | 0,18 | 0,06 | 0,06 |
| 3½ – 6 | 0,25 | 0,12 | 0,12 |
| 8 – 12 | 0,31 | 0,18 | 0,18 |

## Lỗ bu lông, mặt tựa bu lông, cổ hàn

- §6.5: lỗ bu lông là **bội số của 4**, cách đều, các cặp lỗ nằm **hai bên** đường tâm phụ kiện.
- §6.6: mặt tựa bu lông song song mặt bích trong **1°**; vát mặt sau hay khoả mặt không được làm t<sub>f</sub> nhỏ hơn bảng (theo MSS SP-9).
- §2.7: định mức mặt bích cổ hàn dựa trên cổ ở đầu hàn có chiều dày ít nhất bằng ống có **giới hạn chảy tối thiểu 40.000 psi (276 MPa)**; từ NPS 2 trở lên, đường kính lỗ B không vượt B<sub>max</sub> theo công thức trong §2.7. Định mức mặt bích cổ hàn độc lập với chi tiết hàn vào nó.

## Kích thước (Table 7C, 8C, 10C, 11C; in)

| NPS | Class 150: O | t<sub>f</sub> | W (vòng BL) | Lỗ | Số BL × cỡ | Class 300: O | t<sub>f</sub> | W | Lỗ | Số BL × cỡ |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 6,00 | 0,69 | 4,75 | 3/4 | 4 × 5/8 | 6,50 | 0,81 | 5,00 | 3/4 | 8 × 5/8 |
| 3 | 7,50 | 0,88 | 6,00 | 3/4 | 4 × 5/8 | – | – | – | – | – |
| 4 | 9,00 | 0,88 | 7,50 | 3/4 | 8 × 5/8 | 10,00 | 1,19 | 7,88 | 7/8 | 8 × 3/4 |
| 6 | 11,00 | 0,94 | 9,50 | 7/8 | 8 × 3/4 | 12,50 | 1,38 | 10,62 | 7/8 | 12 × 3/4 |
| 8 | 13,50 | 1,06 | 11,75 | 7/8 | 8 × 3/4 | 15,00 | 1,56 | 13,00 | 1 | 12 × 7/8 |
| 10 | 16,00 | 1,12 | 14,25 | 1 | 12 × 7/8 | 17,50 | 1,81 | 15,25 | 1 1/8 | 16 × 1 |
| 12 | 19,00 | 1,19 | 17,00 | 1 | 12 × 7/8 | 20,50 | 1,94 | 17,75 | 1 1/4 | 16 × 1 1/8 |

Chiều dày ở trên là cho mặt bích có mặt gờ 0,06 in thông thường, **chưa gồm** mặt gờ (Table 8C Note 5). Đường kính lỗ cổ hàn (cột B) tương ứng đường kính trong ống tiêu chuẩn (standard wall) theo B36.10M.

## Thử áp (§2.6, §8)

- §8.1: **mặt bích không bắt buộc thử áp** (bản 2020). Bản 2025 nói thêm: mặt bích được thử cùng **thử áp hệ thống** khi code yêu cầu.
- §8.2: **mỗi phụ kiện có mặt bích** phải thử vỏ:
  - §8.2.2 áp suất **không nhỏ hơn 1,5 lần định mức ở 38 °C (100 °F)**, **làm tròn lên** bội số **1 bar (25 psi)** kế tiếp;
  - §8.2.3 lưu chất: nước (có thể có chất ức chế ăn mòn) hoặc dầu hoả, hoặc lưu chất có độ nhớt không lớn hơn nước; nhiệt độ ≤ **50 °C (125 °F)**;
  - §8.2.4 thời gian: NPS ≤ 2: **60 s**; 2½ ≤ NPS ≤ 8: **120 s**; NPS ≥ 10: **180 s**;
  - §8.2.5 **không** được thấy rò qua thành chịu áp.
- §2.6 (bản **2020**): mối nối và phụ kiện có mặt bích được **thử thuỷ lực hệ thống** ở **1,5 lần định mức ở 38 °C (100 °F), làm tròn lên bội số 1 bar (25 psi)**; thử cao hơn là trách nhiệm người dùng, xét yêu cầu code áp dụng. Bản 2025 đổi thành tới **1,6 lần**.

**Ví dụ (nhóm 1.1):** Class 150: 1,5 × 285 = 427,5 → **450 psig**. Class 300: 1,5 × 740 = 1.110 → **1.125 psig**. Class 600: 1,5 × 1.480 = 2.220 → **2.225 psig**. Giới hạn thử hệ thống bản 2025 cho Class 300: 1,6 × 740 = **1.184 psig**.

<div class="tip"><b>Đã đối chiếu bản 2020:</b> §2.6, §8.1, §8.2, §6.4, §6.5 và các bảng kích thước 7C, 8C, 10C, 11C khớp với nội dung trên. Khác biệt duy nhất với bản 2025 là mức thử hệ thống (2020: 1,5 lần làm tròn lên 25 psi; 2025: tới 1,6 lần). Khi thi, dùng mức 1,5 lần.</div>

<div class="tip"><b>Tóm tắt:</b> mặt gờ 0,06 in (Class 150/300) hoặc 0,25 in (Class ≥ 400), cộng thêm ngoài t<sub>f</sub>. Lỗ bu lông bội số 4. Mặt gờ 125–250 μin, ring joint 63 μin. Thử vỏ phụ kiện 1,5 × định mức 100 °F làm tròn lên 25 psi, 1/2/3 phút theo cỡ.</div>
:::
::: en
## Facings (§6.4)

- §6.4.1: Classes 150 and 300 are regularly furnished with a **0.06 in. (1.5 mm) raised face**; Classes 400–2500 with a **0.25 in. (6.4 mm) raised face**, in **addition** to the minimum flange thickness t<sub>f</sub>.
- §6.4.2: for raised, tongue or male faces, t<sub>f</sub> is provided first and the face added; for ring joint, groove or female faces, t<sub>f</sub> is provided plus enough so the groove bottom is in the plane of a full-thickness flange edge.
- §6.4.5: finish judged by **visual comparison** with Ra standards: tongue-and-groove and small male/female ≤ **125 μin.**; ring joint groove side walls ≤ **63 μin.**; other facings serrated **concentric or spiral**, **125–250 μin.** Ra, **45–55 grooves/in.**, tool radius ≈ 0.06 in. or larger.
- §6.4.6 and Table 3C: imperfections limited by NPS; adjacent imperfections separated by at least **4 times** the maximum radial projection; imperfections shallower than half the serration depth are not rejectable; no protrusions above serrations. Table 3C (in.): NPS ½–2½: 0.12 / 0.06 / 0.06; NPS 3: 0.18 / 0.06 / 0.06; NPS 3½–6: 0.25 / 0.12 / 0.12; NPS 8–12: 0.31 / 0.18 / 0.18.

## Bolt holes, bearing surfaces, welding necks

- §6.5: bolt holes in **multiples of four**, equally spaced, pairs **straddling** centerlines.
- §6.6: bolting bearing surfaces parallel to the face within **1 deg**; spot or back facing shall not reduce t<sub>f</sub> below the table value.
- §2.7: welding neck ratings assume the hub at the weld end is at least as thick as pipe with **40,000 psi** SMYS; bore B limited to B<sub>max</sub> for NPS 2 and larger.

## Dimensions (in.)

| NPS | Class 150 O / t<sub>f</sub> / W / bolts | Class 300 O / t<sub>f</sub> / W / bolts |
|---|---|---|
| 2 | 6.00 / 0.69 / 4.75 / 4 × 5/8 | 6.50 / 0.81 / 5.00 / 8 × 5/8 |
| 4 | 9.00 / 0.88 / 7.50 / 8 × 5/8 | 10.00 / 1.19 / 7.88 / 8 × 3/4 |
| 6 | 11.00 / 0.94 / 9.50 / 8 × 3/4 | 12.50 / 1.38 / 10.62 / 12 × 3/4 |
| 8 | 13.50 / 1.06 / 11.75 / 8 × 3/4 | 15.00 / 1.56 / 13.00 / 12 × 7/8 |
| 12 | 19.00 / 1.19 / 17.00 / 12 × 7/8 | 20.50 / 1.94 / 17.75 / 16 × 1 1/8 |

## Pressure testing (§2.6, §8)

- §8.1: **flanges are not required to be pressure tested** (2020); 2025 adds that they are tested in the system test when required.
- §8.2: each **flanged fitting** gets a shell test at **not less than 1.5 times the 100 °F rating, rounded up to the next 25 psi**; water (may contain inhibitor), kerosene or a fluid no more viscous than water, at ≤ **125 °F**; duration NPS ≤ 2: **60 s**, NPS 2½–8: **120 s**, NPS ≥ 10: **180 s**; **no visible leakage** through the wall.
- §2.6 (**2020**, exam edition): system hydrostatic test at **1.5 times the 100 °F rating rounded up to the next 25 psi**; higher is the user's responsibility. The 2025 edition allows up to **1.6 times**.

**Examples (Group 1.1):** Class 150: 1.5 × 285 = 427.5 → **450 psig**; Class 300: 1.5 × 740 = 1,110 → **1,125 psig**; Class 600: 1.5 × 1,480 = 2,220 → **2,225 psig**.

<div class="tip"><b>Checked against B16.5-2020:</b> §2.6, §8, §6.4, §6.5 and Tables 7C, 8C, 10C, 11C match. The only difference from 2025 is the system test level (2020: 1.5 × rounded up to 25 psi; 2025: up to 1.6 ×). Use 1.5 × for the exam.</div>

<div class="tip"><b>Summary:</b> raised face 0.06 in. (Classes 150/300) or 0.25 in. (≥ 400), added to t<sub>f</sub>. Bolt holes in multiples of 4. Serrated finish 125–250 μin., ring joint 63 μin. Shell test 1.5 × 100 °F rating rounded up to 25 psi; 1 / 2 / 3 min by size.</div>
:::
