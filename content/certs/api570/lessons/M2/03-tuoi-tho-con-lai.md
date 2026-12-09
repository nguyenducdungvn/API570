---
id: M2.3
title_vi: Tuổi thọ còn lại
title_en: Remaining life
bok: I.A (b)
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §7.2, §7.6 | API RP 574, 5th Ed. (2024), Section 10
objectives_vi: Tính tuổi thọ còn lại từ t actual, t required và tốc độ ăn mòn | Dùng tốc độ ăn mòn cho tuổi thọ ngắn nhất khi so LT và ST | Nhận ra khi nào chiều dày kết cấu khống chế t required | Đọc đúng ý nghĩa của kết quả tuổi thọ
objectives_en: Calculate remaining life from t actual, t required and corrosion rate | Use the rate giving the shortest life when comparing LT and ST | Recognize when structural thickness governs t required | Interpret the result correctly
terms: tuổi thọ còn lại = remaining life (RL) | chiều dày thiết kế chịu áp = pressure design thickness | chiều dày tối thiểu kết cấu = structural minimum thickness | kỹ sư đường ống = piping engineer | tổn hao kim loại = metal loss
---
::: dd
## "Còn bao nhiêu năm nữa thì chạm vạch đỏ?"

Có tốc độ ăn mòn rồi, việc còn lại như tính **xăng còn đi được bao xa**: lấy phần xăng còn trên mức báo động chia cho mức hao mỗi km.

<div class="f">Tuổi thọ còn lại (năm) = (t<sub>actual</sub> − t<sub>required</sub>) ÷ tốc độ ăn mòn</div>

- **t<sub>actual</sub> − t<sub>required</sub>**: phần "thịt" còn dư so với vạch đỏ.
- **Tốc độ ăn mòn**: mỗi năm mất bao nhiêu.

### Tiếp ví dụ bài trước

t<sub>actual</sub> = 0,270 in, t<sub>required</sub> = 0,180 in. Phần dư = 0,090 in.

- Theo LT (0,00875 in/năm): 0,090 ÷ 0,00875 ≈ **10,3 năm**
- Theo ST (0,0075 in/năm): 0,090 ÷ 0,0075 = **12,0 năm**

Lấy con số **ngắn hơn** để xem xét trước: khoảng **10,3 năm**. Con số chính thức dùng để lập kế hoạch là tốc độ mà kiểm tra viên và chuyên gia ăn mòn chọn (bài M2.2).

## Ống nhỏ: vạch đỏ đôi khi do "độ cứng" chứ không do áp suất

Ống nhỏ, áp thấp thì chiều dày chịu áp rất mỏng, có khi chỉ 0,04 in. Nhưng mỏng thế thì ống **không tự đỡ nổi**, dễ móp, dễ gãy khi rung. Vì vậy t<sub>required</sub> lấy **số lớn hơn** giữa chiều dày chịu áp và **chiều dày tối thiểu kết cấu**.

Ví dụ ống nhỏ: chiều dày chịu áp 0,040 in, chiều dày kết cấu 0,070 in, t<sub>actual</sub> = 0,118 in, tốc độ ăn mòn 0,006 in/năm.
- Dùng đúng t<sub>required</sub> = 0,070: (0,118 − 0,070) ÷ 0,006 = **8 năm**.
- Nếu dùng nhầm 0,040: ra 13 năm, **lạc quan sai**.

<div class="trap"><b>Bẫy hay gặp:</b> (1) Trừ nhầm thứ tự (t<sub>required</sub> − t<sub>actual</sub>) ra số âm. (2) Dùng chiều dày danh nghĩa thay cho t<sub>actual</sub>. (3) Lấy t<sub>required</sub> đã cộng dư ăn mòn.</div>

<div class="sim" data-sim="cr-chart"></div>

<div class="tip"><b>Ghi nhớ:</b> "Phần còn dư chia tốc độ mòn." Tuổi thọ là năm còn lại tới vạch đỏ, không phải năm phải thay ống ngay.</div>
:::
::: cm
## Công thức (API 570 §7.2)

<div class="f">Tuổi thọ còn lại (năm) = (t<sub>actual</sub> − t<sub>required</sub>) / tốc độ ăn mòn [in/năm hoặc mm/năm]</div>

trong đó t<sub>actual</sub> là chiều dày thực đo tại vị trí hoặc chi tiết khi kiểm tra (theo §5.7), và t<sub>required</sub> là chiều dày yêu cầu tại cùng vị trí, tính theo công thức thiết kế (áp suất, kết cấu) trước khi cộng dư ăn mòn và dung sai chế tạo.

### Ví dụ tính (tiếp M2.2)

t<sub>actual</sub> = 0,270 in; t<sub>required</sub> = 0,180 in; CR(LT) = 0,00875 in/năm; CR(ST) = 0,0075 in/năm.

1. RL(LT) = (0,270 − 0,180) / 0,00875 = 0,090 / 0,00875 ≈ **10,29 năm**
2. RL(ST) = 0,090 / 0,0075 = **12,00 năm**
3. So sánh: tốc độ LT cho tuổi thọ ngắn hơn (≈ 10,3 năm). Inspector và chuyên gia ăn mòn quyết định tốc độ dùng cho kế hoạch.

## Chiều dày yêu cầu (API 570 §7.6)

t<sub>required</sub> là **giá trị lớn hơn** của chiều dày thiết kế chịu áp và chiều dày tối thiểu kết cấu. Với ống đường kính nhỏ, áp suất thấp, chiều dày kết cấu thường khống chế. Ví dụ: chiều dày chịu áp 0,040 in, chiều dày kết cấu 0,070 in, t<sub>actual</sub> 0,118 in, CR 0,006 in/năm → RL = (0,118 − 0,070)/0,006 = **8,0 năm** (dùng nhầm 0,040 sẽ ra 13,0 năm).

Với dịch vụ rủi ro cao, kỹ sư đường ống nên cân nhắc tăng t<sub>required</sub>. Chi tiết về chiều dày kết cấu và chiều dày cảnh báo: API RP 574 Section 10.

<div class="trap"><b>Lỗi thường gặp trong đề thi:</b> dùng chiều dày danh nghĩa thay cho t<sub>actual</sub>; dùng t<sub>m</sub> của B31.3 (đã gồm các phần dư) làm t<sub>required</sub>; nhầm đơn vị mil/inch/mm.</div>

<div class="sim" data-sim="cr-chart"></div>

<div class="tip"><b>Tóm tắt:</b> RL = (t<sub>actual</sub> − t<sub>required</sub>) / CR; t<sub>required</sub> = max(chịu áp, kết cấu), chưa gồm dư ăn mòn và dung sai.</div>
:::
::: en
## Formula (API 570 §7.2)

<div class="f">Remaining life (years) = (t<sub>actual</sub> − t<sub>required</sub>) / corrosion rate [in./yr or mm/yr]</div>

t<sub>actual</sub> is the thickness measured at inspection for a given location or component (per §5.7); t<sub>required</sub> is the required thickness at the same location from the design formulas (pressure and structural), before corrosion allowance and manufacturer's tolerance.

### Worked example (continued from M2.2)

t<sub>actual</sub> = 0.270 in.; t<sub>required</sub> = 0.180 in.; CR(LT) = 0.00875 in./yr; CR(ST) = 0.0075 in./yr.

1. RL(LT) = (0.270 − 0.180) / 0.00875 = 0.090 / 0.00875 ≈ **10.29 years**
2. RL(ST) = 0.090 / 0.0075 = **12.00 years**
3. The LT rate gives the shorter life (≈ 10.3 years). The inspector and corrosion specialist decide which rate is used for planning.

## Required thickness (API 570 §7.6)

t<sub>required</sub> is the **greater** of the pressure design thickness and the structural minimum thickness. For small-bore, low-pressure piping the structural thickness usually governs. Example: pressure thickness 0.040 in., structural 0.070 in., t<sub>actual</sub> 0.118 in., CR 0.006 in./yr → RL = (0.118 − 0.070)/0.006 = **8.0 years** (using 0.040 by mistake gives 13.0 years).

For high-risk services the piping engineer should consider increasing t<sub>required</sub>. See API RP 574 Section 10 for structural and alert thicknesses.

<div class="trap"><b>Common exam mistakes:</b> using nominal thickness instead of t<sub>actual</sub>; using B31.3 t<sub>m</sub> (which includes allowances) as t<sub>required</sub>; mixing mils, inches and millimetres.</div>

<div class="sim" data-sim="cr-chart"></div>

<div class="tip"><b>Summary:</b> RL = (t<sub>actual</sub> − t<sub>required</sub>) / CR; t<sub>required</sub> = max(pressure, structural), excluding corrosion allowance and tolerance.</div>
:::
