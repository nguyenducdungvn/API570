---
id: M4.5
title_vi: Gia nhiệt trước và xử lý nhiệt sau hàn
title_en: Preheating and postweld heat treatment
bok: I · III (B31.3)
status: reviewed
updated: 2026-12-09
refs: ASME B31.3-2024 §330.1, Table 330.1.1-1, §330.1.3, §330.2.2 | §331.1.1, Table 331.1.1-1, Table 331.1.2-1, §331.1.3, Table 331.1.3-1, §331.1.4 | API 570 BOK 2027 (B31.3 heat treatment)
objectives_vi: Tra nhiệt độ gia nhiệt tối thiểu theo P-No., chiều dày, cacbon và độ bền | Tra khoảng nhiệt độ PWHT và thời gian giữ | Biết khi nào được miễn PWHT và cách lấy chiều dày kiểm soát | Biết phương án hạ nhiệt độ, kéo dài thời gian
objectives_en: Look up minimum preheat by P-No., thickness, carbon and strength | Look up PWHT temperature range and holding time | Know PWHT exemptions and how control thickness is set | Know the alternate lower-temperature, longer-time option
terms: gia nhiệt trước = preheating | nhiệt độ giữa các lớp = interpass temperature | xử lý nhiệt sau hàn = postweld heat treatment (PWHT) | thời gian giữ = holding time | chiều dày kiểm soát = control thickness | chiều dày danh nghĩa = nominal thickness | vùng gia nhiệt = preheat zone | hàn nhiều lớp = multilayer welding | độ bền kéo tối thiểu quy định = specified minimum tensile strength (SMTS)
---
::: dd
## Gia nhiệt trước để làm gì?

Hàn thép dày hoặc thép hợp kim mà để nguội nhanh thì vùng ảnh hưởng nhiệt **cứng và dễ nứt** (nhất là nứt do hydro). Gia nhiệt trước làm mối hàn **nguội chậm hơn**, đuổi bớt hơi ẩm.

## Bảng nhiệt độ gia nhiệt tối thiểu (Table 330.1.1-1, trích)

| Nhóm vật liệu | Điều kiện | Gia nhiệt tối thiểu |
|---|---|---|
| P-No. 1 (thép cacbon) | dày ≤ 1 in | 50 °F (10 °C) |
| P-No. 1 | dày > 1 in và C ≤ 0,30 % | 50 °F |
| P-No. 1 | dày > 1 in và C > 0,30 % | **200 °F (95 °C)** |
| P-No. 3 | dày ≤ 1/2 in, SMTS ≤ 65 ksi | 50 °F |
| P-No. 3 | dày > 1/2 in, hoặc SMTS > 65 ksi | 200 °F |
| P-No. 4 | mọi chiều dày | 250 °F (120 °C) |
| P-No. 5A, 5B | SMTS ≤ 60 ksi / > 60 ksi | 300 °F / 400 °F |
| P-No. 6 | mọi chiều dày | 400 °F (nhiệt độ giữa các lớp tối đa 600 °F) |
| Vật liệu khác | | 50 °F |

Chiều dày dùng tra là **chiều dày danh nghĩa của chi tiết dày hơn**. Hai vật liệu khác P-No. thì lấy **mức gia nhiệt cao hơn**.

**Vùng gia nhiệt:** ra mỗi bên mối hàn ít nhất **3 in hoặc 1,5 lần chiều dày** (lấy số lớn hơn).

## PWHT: nung bao nhiêu, giữ bao lâu?

| P-No. | Khoảng nhiệt độ PWHT |
|---|---|
| 1, 3 | **1.100–1.200 °F** (595–650 °C) |
| 4 | 1.200–1.300 °F |
| 5A, 5B | 1.250–1.400 °F |
| 6 | 1.400–1.475 °F |
| 8 (thép không gỉ austenit) | **không yêu cầu** |

Thời gian giữ cho P-No. 1 và 3: **1 giờ cho mỗi inch** chiều dày (tối thiểu 15 phút) tới 2 in; dày hơn 2 in thì **2 giờ cộng 15 phút** cho mỗi inch vượt 2 in.

Ví dụ: chiều dày kiểm soát 3 in → 2 h + 15 min = **2 h 15 min**. Chiều dày 3/4 in → 45 phút.

## Khi nào được miễn PWHT? (Table 331.1.3-1)

- **P-No. 1**, mọi chiều dày: miễn nếu đã gia nhiệt **200 °F** khi chiều dày danh nghĩa > 1 in, và **hàn nhiều lớp** khi chiều dày > 3/16 in.
- **P-No. 3** tới 5/8 in: gia nhiệt 200 °F khi > 1/2 in, C ≤ 0,25 %, hàn nhiều lớp.
- **P-No. 5B**: **không** được miễn.

"Chiều dày" để quyết định PWHT là **chiều dày kiểm soát**: số **nhỏ hơn** giữa chiều dày mối hàn và chiều dày vật liệu.

## Không nung được đủ nóng?

Với P-No. 1 và 3 được hạ nhiệt độ và kéo dài thời gian (Table 331.1.2-1): hạ **50 °F → giữ 2 h**; hạ **100 °F → 4 h**. Hạ sâu hơn (150 °F → 10 h, 200 °F → 20 h) **chỉ cho P-No. 1 Gr. 1 và 2**.

<div class="trap"><b>Đề hay hỏi:</b> lấy chiều dày chi tiết <b>dày hơn</b> để tra gia nhiệt nhưng lấy <b>chiều dày kiểm soát</b> (số nhỏ hơn) để quyết định PWHT; P-No. 8 không cần PWHT; P-No. 5B không có miễn trừ.</div>

<div class="tip"><b>Ghi nhớ:</b> "Thép cacbon: gia nhiệt 50 °F, dày trên 1 in và C trên 0,30 % thì 200 °F. PWHT 1.100–1.200 °F, 1 giờ/inch."</div>
:::
::: cm
## Gia nhiệt trước (§330)

- §330.1: nhiệt độ gia nhiệt tối thiểu trong **Table 330.1.1-1** là yêu cầu bắt buộc, trừ khi WPS quy định cao hơn. Dùng cho mọi loại hàn kể cả hàn đính, hàn sửa, hàn kín.
- Chiều dày dùng cho bảng là **chiều dày danh nghĩa của chi tiết dày hơn** tại mối hàn.
- Mối hàn giữa vật liệu **khác P-No.**: dùng **mức cao hơn** trong bảng của hai vật liệu.
- §330.1.3: **vùng gia nhiệt** kéo dài ít nhất **75 mm (3 in) hoặc 1,5 lần chiều dày danh nghĩa lớn hơn**, lấy số lớn hơn, ra mỗi phía mối hàn; với hàn đính ít nhất 25 mm (1 in). Nhiệt độ phải được kiểm tra trước khi hàn bằng bút chỉ thị nhiệt, cặp nhiệt hoặc dụng cụ phù hợp.
- §330.2.2: nếu hàn bị gián đoạn, phải kiểm soát tốc độ nguội hoặc dùng biện pháp khác để tránh hại cho ống; gia nhiệt lại trước khi hàn tiếp.

**Table 330.1.1-1 (trích):**

| P-No. | Chiều dày danh nghĩa lớn hơn | Điều kiện thêm | Nhiệt độ tối thiểu |
|---|---|---|---|
| 1 | ≤ 25 mm (1 in) | – | 10 °C (50 °F) |
| 1 | > 25 mm | C ≤ 0,30 % | 10 °C (50 °F) |
| 1 | > 25 mm | C > 0,30 % | 95 °C (200 °F) |
| 3 | ≤ 13 mm (1/2 in) | SMTS ≤ 450 MPa (65 ksi) | 10 °C (50 °F) |
| 3 | > 13 mm | SMTS ≤ 450 MPa | 95 °C (200 °F) |
| 3 | mọi chiều dày | SMTS > 450 MPa | 95 °C (200 °F) |
| 4 | mọi chiều dày | – | 120 °C (250 °F) |
| 5A, 5B | mọi chiều dày | SMTS ≤ 414 MPa (60 ksi) | 150 °C (300 °F) |
| 5A, 5B | mọi chiều dày | SMTS > 414 MPa | 200 °C (400 °F) |
| 6 | mọi chiều dày | nhiệt độ giữa lớp tối đa 315 °C (600 °F) | 200 °C (400 °F) |
| 9A / 9B | mọi chiều dày | – | 120 °C (250 °F) / 150 °C (300 °F) |
| 10I | mọi chiều dày | – | 150 °C (300 °F) |
| 15E | mọi chiều dày | – | 200 °C (400 °F) |
| Vật liệu khác | – | – | 10 °C (50 °F) |

## Xử lý nhiệt sau hàn (§331)

**Table 331.1.1-1 (trích), khoảng nhiệt độ giữ:**

| P-No. | Nhiệt độ | Thời gian giữ |
|---|---|---|
| 1, 3 | 595–650 °C (1.100–1.200 °F) | 1 h/25 mm, tối thiểu 15 min, tới 50 mm; > 50 mm: 2 h + 15 min cho mỗi 25 mm vượt 50 mm |
| 4 | 650–705 °C (1.200–1.300 °F) | theo bảng |
| 5A, 5B | 675–760 °C (1.250–1.400 °F) | theo bảng |
| 6 | 760–800 °C (1.400–1.475 °F) | theo bảng |
| 7 | 730–775 °C (1.350–1.425 °F) | theo bảng |
| 8 | không yêu cầu | – |
| 9A, 9B | 595–650 °C (1.100–1.200 °F) | theo bảng |
| 10I | 730–815 °C (1.350–1.500 °F) | theo bảng |
| 15E | 705–775 °C (1.300–1.425 °F) | theo bảng |

**Table 331.1.2-1, nhiệt độ thay thế cho P-No. 1 và 3** (khi không đạt được nhiệt độ tối thiểu):

| Hạ dưới nhiệt độ tối thiểu | Thời gian giữ tối thiểu tại nhiệt độ đã hạ (cho 25 mm) |
|---|---|
| 30 °C (50 °F) | 2 h |
| 55 °C (100 °F) | 4 h |
| 85 °C (150 °F) | 10 h |
| 110 °C (200 °F) | 20 h |

Hạ quá 55 °C (100 °F) chỉ áp dụng cho **P-No. 1 Gr. 1 và 2**. Cộng thêm 15 min cho mỗi 25 mm vượt 25 mm.

## Chiều dày kiểm soát và miễn trừ (§331.1.3)

- **Chiều dày kiểm soát** là số **nhỏ hơn** giữa chiều dày mối hàn và chiều dày vật liệu tại mối nối. Ví dụ với mối hàn nhánh, chiều dày mối hàn tính theo kích thước mối hàn quy định.
- **Table 331.1.3-1 (trích):**
  - P-No. 1, mọi chiều dày: miễn khi gia nhiệt tối thiểu 95 °C (200 °F) cho chiều dày danh nghĩa > 25 mm và hàn nhiều lớp khi chiều dày > 5 mm (3/16 in).
  - P-No. 3, chiều dày ≤ 16 mm (5/8 in): miễn khi gia nhiệt 95 °C cho > 13 mm, C ≤ 0,25 %, hàn nhiều lớp.
  - P-No. 4 và 5A, chiều dày ≤ 16 mm: miễn theo các điều kiện riêng (C ≤ 0,15 %, gia nhiệt, hàn nhiều lớp).
  - P-No. 5B: không có miễn trừ.
- §331.1.4: tốc độ nung và làm nguội **trên 315 °C (600 °F)** không vượt **335 °C/h (600 °F/h) chia cho nửa chiều dày lớn nhất (inch)**, và không bao giờ quá 335 °C/h.

<div class="verify"><b>Cần kiểm chứng:</b> điều kiện miễn PWHT đầy đủ cho P-No. 4 và 5A (giới hạn cacbon, SMTS, nhiệt độ gia nhiệt) cần đọc đúng Table 331.1.3-1 trong bản PDF; bài chỉ tóm ý chính.</div>

<div class="tip"><b>Tóm tắt:</b> gia nhiệt tra theo chiều dày danh nghĩa lớn hơn; PWHT quyết định theo chiều dày kiểm soát (số nhỏ hơn). P-No. 1/3: 1.100–1.200 °F, 1 h/in. Được hạ nhiệt độ, kéo dài thời gian theo Table 331.1.2-1.</div>
:::
::: en
## Preheating (§330)

- §330.1: minimum preheat temperatures in **Table 330.1.1-1** are mandatory unless the WPS specifies higher. They apply to all welding, including tack, repair and seal welds.
- Thickness for the table is the **nominal thickness of the thicker component** at the joint.
- Joints between **different P-Nos.**: use the **higher** of the two preheat values.
- §330.1.3: the **preheat zone** extends at least **3 in. (75 mm) or 1.5 times the greater nominal thickness**, whichever is larger, beyond each edge of the weld; for tack welds at least 1 in. (25 mm). Temperature is checked before welding with temperature-indicating crayons, thermocouples or other suitable means.
- §330.2.2: if welding is interrupted, cooling rate shall be controlled or other means used to prevent detrimental effects; reheat before resuming.

**Table 330.1.1-1 (extract):**

| P-No. | Greater nominal thickness | Additional | Min. preheat |
|---|---|---|---|
| 1 | ≤ 1 in. | – | 50 °F (10 °C) |
| 1 | > 1 in. | C ≤ 0.30 % | 50 °F |
| 1 | > 1 in. | C > 0.30 % | 200 °F (95 °C) |
| 3 | ≤ 1/2 in. | SMTS ≤ 65 ksi | 50 °F |
| 3 | > 1/2 in. | SMTS ≤ 65 ksi | 200 °F |
| 3 | all | SMTS > 65 ksi | 200 °F |
| 4 | all | – | 250 °F (120 °C) |
| 5A, 5B | all | SMTS ≤ 60 ksi / > 60 ksi | 300 °F / 400 °F |
| 6 | all | max interpass 600 °F | 400 °F |
| 9A / 9B | all | – | 250 °F / 300 °F |
| 10I | all | – | 300 °F |
| 15E | all | – | 400 °F |
| All other | – | – | 50 °F |

## Postweld heat treatment (§331)

| P-No. | Holding temperature | Holding time |
|---|---|---|
| 1, 3 | 1,100–1,200 °F (595–650 °C) | 1 h/in., 15 min minimum, up to 2 in.; over 2 in.: 2 h plus 15 min for each additional inch |
| 4 | 1,200–1,300 °F | per table |
| 5A, 5B | 1,250–1,400 °F | per table |
| 6 | 1,400–1,475 °F | per table |
| 7 | 1,350–1,425 °F | per table |
| 8 | none required | – |
| 9A, 9B | 1,100–1,200 °F | per table |
| 10I | 1,350–1,500 °F | per table |
| 15E | 1,300–1,425 °F | per table |

**Table 331.1.2-1, alternate PWHT for P-Nos. 1 and 3:** decrease 50 °F → 2 h; 100 °F → 4 h; 150 °F → 10 h; 200 °F → 20 h (per inch; add 15 min/in. over 1 in.). Decreases of more than 100 °F apply only to **P-No. 1 Gr. 1 and 2**.

## Control thickness and exemptions (§331.1.3)

- **Control thickness** is the **lesser** of the weld thickness and the material thickness at the joint.
- **Table 331.1.3-1 (extract):** P-No. 1, all thicknesses: exempt with 200 °F preheat for nominal thickness > 1 in. and multilayer welds above 3/16 in.; P-No. 3 ≤ 5/8 in.: 200 °F preheat above 1/2 in., C ≤ 0.25 %, multilayer welds; P-Nos. 4 and 5A ≤ 5/8 in. with their own conditions; P-No. 5B: no exemption.
- §331.1.4: above 600 °F, heating and cooling rates shall not exceed **600 °F/h divided by one-half the maximum thickness (in.)**, and never more than 600 °F/h.

<div class="verify"><b>Check:</b> full exemption conditions for P-Nos. 4 and 5A must be read from Table 331.1.3-1 in the PDF; only the key points are summarized here.</div>

<div class="tip"><b>Summary:</b> preheat uses the thicker component's nominal thickness; PWHT uses the control thickness (the lesser). P-Nos. 1/3: 1,100–1,200 °F, 1 h/in. Lower temperature with longer time per Table 331.1.2-1.</div>
:::
