---
id: M4.6
title_vi: Giãn nở nhiệt của ống
title_en: Thermal expansion of piping
bok: I (B31.3)
status: reviewed
updated: 2026-12-09
refs: ASME B31.3-2024 Appendix C, Table C-1C (tổng giãn nở tuyến tính, in./100 ft, từ 70 °F) | §319.1 (mục đích phân tích độ mềm dẻo) | API 570 BOK 2027 (B31.3 Appendix C)
objectives_vi: Đọc Table C-1C đúng nhóm vật liệu | Tính độ giãn dài của một đoạn ống giữa hai nhiệt độ | Hiểu vì sao phải để ống "mềm" (vòng giãn nở, giá đỡ trượt)
objectives_en: Read Table C-1C for the right material group | Calculate the length change of a run between two temperatures | Understand why piping needs flexibility (loops, sliding supports)
terms: giãn nở nhiệt = thermal expansion | tổng giãn nở tuyến tính = total linear thermal expansion | hệ số giãn nở = coefficient of thermal expansion | độ mềm dẻo = flexibility | vòng giãn nở = expansion loop | khớp giãn nở = expansion joint | nội suy tuyến tính = linear interpolation | thép cacbon = carbon steel | thép không gỉ austenit = austenitic stainless steel
---
::: dd
## Nóng thì dài ra

Ống thép nóng lên sẽ **dài ra**, lạnh đi sẽ **co lại**. Nếu ống bị kẹp chặt hai đầu mà không có chỗ "co giãn", lực rất lớn sẽ đè lên mặt bích, vòi bình, bơm và có thể làm **nứt** hoặc **rò**.

## Tra bảng C-1C

Bảng C-1C cho sẵn **tổng độ giãn dài tính bằng inch trên mỗi 100 ft ống**, tính **từ 70 °F**. Chỉ cần tra đúng **nhóm vật liệu**:

| Nhiệt độ | Thép cacbon (nhóm 1) | Thép không gỉ austenit (nhóm 3) |
|---|---|---|
| −325 °F | −2,6 | |
| −150 °F | −1,6 | |
| −50 °F | −0,9 | |
| 200 °F | 1,0 | 1,4 |
| 300 °F | 1,9 | 2,5 |
| 400 °F | 2,8 | 3,8 |
| 500 °F | 3,7 | 5,0 |
| 600 °F | 4,7 | 6,3 |

## Tính trong ba bước

1. Tra giá trị **ở nhiệt độ cuối** và **ở nhiệt độ đầu** (cùng nhóm vật liệu).
2. Lấy **hiệu** hai giá trị (in/100 ft). Nếu nhiệt độ đầu là 70 °F thì giá trị đầu bằng 0.
3. Nhân với **chiều dài ống / 100**.

Ví dụ: đoạn ống thép cacbon dài **250 ft**, lắp ở 70 °F, chạy ở 400 °F → 2,8 × 250/100 = **7,0 in**.

Ví dụ 2: ống thép cacbon **100 ft** chạy từ 200 °F lên 500 °F → (3,7 − 1,0) × 1 = **2,7 in**.

Ví dụ 3: ống thép không gỉ **150 ft** từ 70 °F lên 300 °F → 2,5 × 1,5 = **3,75 in**.

<div class="trap"><b>Đề hay hỏi:</b> dùng nhầm cột thép cacbon cho ống inox (inox giãn nhiều hơn khoảng 1,3 lần); quên trừ giá trị ở nhiệt độ đầu khi nhiệt độ đầu không phải 70 °F; quên chia chiều dài cho 100.</div>

<div class="tip"><b>Ghi nhớ:</b> "Thép cacbon: 200 °F được 1 in, 400 °F gần 3 in, 600 °F gần 5 in cho mỗi 100 ft."</div>
:::
::: cm
## Cơ sở (B31.3 Appendix C, §319)

- §319.1: hệ thống ống phải đủ **mềm dẻo** để giãn nở hoặc co ngót nhiệt, và chuyển vị của giá đỡ, đầu nối không gây hư hỏng: nứt ống, rò mặt bích, ứng suất quá mức lên thiết bị nối (bơm, bình, tua bin).
- **Table C-1C** (bản 2024, đơn vị US) cho **tổng giãn nở tuyến tính** tính bằng **in./100 ft** giữa **70 °F** và nhiệt độ chỉ định, theo nhóm vật liệu. Giá trị âm nghĩa là co lại khi lạnh hơn 70 °F. Giữa các nhiệt độ trong bảng được **nội suy tuyến tính**.

**Table C-1C (trích, in./100 ft):**

| Nhiệt độ, °F | Nhóm 1: thép cacbon, thép hợp kim thấp (tới 3 Cr-Mo) | Nhóm 3: thép không gỉ austenit (18Cr-8Ni…) |
|---|---|---|
| −325 | −2,6 | – |
| −150 | −1,6 | – |
| −50 | −0,9 | – |
| 70 | 0 | 0 |
| 200 | 1,0 | 1,4 |
| 300 | 1,9 | 2,5 |
| 400 | 2,8 | 3,8 |
| 500 | 3,7 | 5,0 |
| 600 | 4,7 | 6,3 |

## Công thức

<div class="f">ΔL = (e<sub>2</sub> − e<sub>1</sub>) × L / 100</div>

e<sub>1</sub>, e<sub>2</sub>: giá trị bảng ở nhiệt độ đầu và cuối (in./100 ft); L: chiều dài đoạn ống (ft); ΔL: độ thay đổi chiều dài (in.).

**Ví dụ:** ống thép cacbon dài 250 ft, nhiệt độ lắp đặt 70 °F, nhiệt độ vận hành 400 °F: ΔL = 2,8 × 2,5 = **7,0 in.**

**Nội suy:** ở 350 °F, nhóm 1: 1,9 + (2,8 − 1,9) × 50/100 = **2,35 in./100 ft**.

## Ứng dụng trong kiểm tra

Khi kiểm tra bên ngoài theo API 570, người kiểm tra để ý dấu hiệu ống **không giãn được tự do**: giá đỡ trượt bị kẹt, ống bị cong vênh, chân đế bị kéo lệch, lò xo treo ở giới hạn hành trình, khớp giãn nở bị biến dạng. Đó là hệ quả trực tiếp của giãn nở nhiệt không được hấp thụ.

<div class="verify"><b>Cần kiểm chứng:</b> tên nhóm vật liệu trong tiêu đề cột của Table C-1C (nhóm 1 và nhóm 3) lấy theo bản Markdown; hãy đối chiếu bản PDF khi tra các nhóm khác (đồng, nhôm, thép 5Cr–9Cr…).</div>

<div class="tip"><b>Tóm tắt:</b> ΔL = (e<sub>2</sub> − e<sub>1</sub>) × L/100, e tra Table C-1C theo nhóm vật liệu, mốc 70 °F. Thép cacbon: 1,0 / 1,9 / 2,8 / 3,7 / 4,7 in. ở 200–600 °F.</div>
:::
::: en
## Basis (B31.3 Appendix C, §319)

- §319.1: piping systems shall have sufficient **flexibility** to prevent thermal expansion or contraction, or movements of supports and terminals, from causing failure of piping or supports, leakage at joints, or detrimental stresses or distortion in connected equipment.
- **Table C-1C** (2024, US units) gives **total linear thermal expansion** in **in./100 ft** between **70 °F** and the indicated temperature, by material group. Negative values mean contraction below 70 °F. Interpolate linearly between tabulated temperatures.

**Table C-1C (extract, in./100 ft):**

| Temperature, °F | Group 1: carbon and low alloy steels (to 3 Cr-Mo) | Group 3: austenitic stainless steels |
|---|---|---|
| −325 | −2.6 | – |
| −150 | −1.6 | – |
| −50 | −0.9 | – |
| 70 | 0 | 0 |
| 200 | 1.0 | 1.4 |
| 300 | 1.9 | 2.5 |
| 400 | 2.8 | 3.8 |
| 500 | 3.7 | 5.0 |
| 600 | 4.7 | 6.3 |

## Formula

<div class="f">ΔL = (e<sub>2</sub> − e<sub>1</sub>) × L / 100</div>

**Example:** a 250 ft carbon steel run installed at 70 °F and operated at 400 °F: ΔL = 2.8 × 2.5 = **7.0 in.**

**Interpolation:** at 350 °F, Group 1: 1.9 + (2.8 − 1.9) × 50/100 = **2.35 in./100 ft**.

## Use in inspection

During external inspection under API 570, look for piping that cannot expand freely: stuck sliding supports, bowed lines, dislodged shoes, spring hangers at the end of travel, distorted expansion joints.

<div class="verify"><b>Check:</b> the material group headings of Table C-1C were taken from the Markdown copy; confirm against the PDF when using other groups.</div>

<div class="tip"><b>Summary:</b> ΔL = (e<sub>2</sub> − e<sub>1</sub>) × L/100 with e from Table C-1C, referenced to 70 °F. Carbon steel: 1.0 / 1.9 / 2.8 / 3.7 / 4.7 in. at 200–600 °F.</div>
:::
