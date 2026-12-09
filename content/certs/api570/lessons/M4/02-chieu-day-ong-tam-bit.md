---
id: M4.2
title_vi: Chiều dày ống thẳng chịu áp trong và tấm bịt cố định
title_en: Pressure design of straight pipe and permanent blanks
bok: I (B31.3)
status: reviewed
updated: 2026-12-09
refs: ASME B31.3-2024 §304.1.1 eq. (2), Table 304.1.1-1, §304.1.2 eq. (3a)/(3b), §304.5.3 eq. (15), Figure 304.5.3-1 | API 570 §7.6 (chiều dày yêu cầu khi đang vận hành)
objectives_vi: Tính chiều dày thiết kế chịu áp t và chiều dày tối thiểu t<sub>m</sub> | Chọn đúng hệ số Y và hiểu giới hạn t &lt; D/6 | Bù dư ăn mòn và dung sai âm chế tạo khi chọn ống | Tính chiều dày tấm bịt cố định
objectives_en: Calculate pressure design thickness t and minimum required thickness t<sub>m</sub> | Choose Y correctly and know the t &lt; D/6 limit | Account for corrosion allowance and mill under-tolerance | Calculate permanent blank thickness
terms: chiều dày thiết kế chịu áp = pressure design thickness (t) | chiều dày tối thiểu yêu cầu = minimum required thickness (tm) | tổng dư = sum of allowances (c) | hệ số Y = coefficient Y | hệ số giảm bền mối hàn = weld joint strength reduction factor (W) | dung sai âm chế tạo = mill (manufacturer's) minus tolerance | tấm bịt cố định = permanent blank | đường kính trong gioăng = gasket inside diameter (dg) | áp suất thiết kế = design pressure
---
::: dd
## Ống cần dày bao nhiêu?

Hai bước:
1. Tính **t**: phần dày đủ để **chịu áp suất**.
2. Cộng **c**: phần "để dành" cho **ăn mòn, xói mòn** và phần mất đi do **ren, rãnh**. Được **t<sub>m</sub> = t + c**.

Công thức hay dùng nhất, eq. (3a):

<div class="f">t = P·D / [2(S·E·W + P·Y)]</div>

- P: áp suất thiết kế; D: **đường kính ngoài**; S: ứng suất cho phép (Table A-1) ở nhiệt độ thiết kế;
- E: E<sub>j</sub> hoặc E<sub>c</sub> (bài M4.1); W: hệ số giảm bền mối hàn, **bằng 1,0 khi nhiệt độ chưa cao**;
- Y: thường **0,4** với thép ở **≤ 900 °F (482 °C)**.

Công thức chỉ đúng khi **t &lt; D/6** (ống không quá dày).

## Ví dụ: ống NPS 8 liền, A106 B

P = 600 psig, D = 8,625 in, S = 20.000 psi, E = 1, W = 1, Y = 0,4, dư ăn mòn c = 0,0625 in (1/16 in).

- t = 600 × 8,625 / [2(20.000 + 240)] = **0,128 in**
- t<sub>m</sub> = 0,128 + 0,0625 = **0,190 in**
- Ống mua có dung sai âm **12,5 %**, nên chiều dày danh nghĩa cần ≥ 0,190 / 0,875 = **0,218 in**. Ống NPS 8 Sch 20 dày 0,250 in: 0,250 × 0,875 = 0,219 in ≥ 0,190 → **đạt**.

Nếu là ống **ERW** (E = 0,85): t = 0,150 in, t<sub>m</sub> = 0,213 in. Ống hàn phải dày hơn.

## Tấm bịt cố định (permanent blank)

<div class="f">t<sub>m</sub> = d<sub>g</sub> × √(3P / 16SEW) + c</div>

d<sub>g</sub>: **đường kính trong của gioăng** (mặt bích mặt phẳng hoặc mặt nhô), hoặc **đường kính vòng chia gioăng** với bích ring-joint.

Ví dụ: P = 600 psig, d<sub>g</sub> = 8,5 in, S = 20.000, E = W = 1, c = 0,0625 → t<sub>m</sub> = 8,5 × √(1.800/320.000) + 0,0625 = 0,638 + 0,0625 = **0,700 in**.

Thử ngay ở **Tính toán & mô phỏng → ASME B31.3**.

<div class="trap"><b>Bẫy hay gặp:</b> dùng đường kính trong thay cho đường kính ngoài D; quên cộng c; quên dung sai âm 12,5 %; dùng d<sub>g</sub> là đường kính ngoài gioăng.</div>

<div class="tip"><b>Ghi nhớ:</b> "t = PD/2(SEW + PY), Y = 0,4; t<sub>m</sub> = t + c. Tấm bịt: d<sub>g</sub> căn 3P trên 16SEW."</div>
:::
::: cm
## Ký hiệu và công thức (ASME B31.3 §304.1.1)

Chiều dày yêu cầu của ống thẳng: **t<sub>m</sub> = t + c** (eq. 2). Chiều dày tối thiểu T của ống được chọn, có xét dung sai âm của nhà sản xuất, không được nhỏ hơn t<sub>m</sub>.

- **c**: tổng dư cơ khí (chiều sâu ren hoặc rãnh) cộng dư ăn mòn và xói mòn. Với chi tiết ren, dùng chiều sâu ren danh nghĩa (kích thước h của ASME B1.20.1). Bề mặt gia công hoặc rãnh không ghi dung sai: lấy thêm 0,5 mm (0,02 in) ngoài chiều sâu cắt.
- **D**: đường kính ngoài theo tiêu chuẩn hoặc đo thực tế; **d**: đường kính trong (giá trị lớn nhất cho phép theo tiêu chuẩn mua hàng).
- **E**: hệ số chất lượng từ Table A-2 (đúc) hoặc Table A-3 (hàn). **S**: ứng suất cho phép, Table A-1. **W**: hệ số giảm bền mối hàn theo §302.3.5(e). **P**: áp suất thiết kế (gauge).
- **Y**: theo Table 304.1.1-1, áp dụng khi t &lt; D/6. Thép ferit: 0,4 tới 482 °C (900 °F), 0,5 ở 510 °C (950 °F), 0,7 từ 538 °C (1.000 °F). Thép austenit: 0,4 tới 566 °C (1.050 °F), 0,5 ở 593 °C (1.100 °F), 0,7 từ 621 °C (1.150 °F). Gang xám: 0,0. Kim loại dẻo khác: 0,4. Được nội suy. Khi t ≥ D/6: Y = (d + 2c)/(D + d + 2c).

## Ống thẳng chịu áp trong (§304.1.2)

Với **t &lt; D/6**, chiều dày thiết kế không nhỏ hơn giá trị theo eq. (3a) hoặc eq. (3b):

<div class="f">(3a) t = PD / [2(SEW + PY)] &nbsp;&nbsp;&nbsp; (3b) t = P(d + 2c) / {2[SEW − P(1 − Y)]}</div>

Với **t ≥ D/6** hoặc **P/SE &gt; 0,385**, cần xem xét đặc biệt (lý thuyết phá huỷ, mỏi, ứng suất nhiệt).

## Ví dụ tính

| Thông số | Ống liền | Ống ERW |
|---|---|---|
| P, D, S, W, Y, c | 600 psig; 8,625 in; 20.000 psi; 1,0; 0,4; 0,0625 in | như bên |
| E | 1,00 | 0,85 |
| t = PD/[2(SEW + PY)] | 0,128 in | 0,150 in |
| t<sub>m</sub> = t + c | 0,190 in | 0,213 in |
| Danh nghĩa tối thiểu (dung sai −12,5 %) | 0,218 in | 0,243 in |

## Tấm bịt cố định (§304.5.3)

Chiều dày tối thiểu yêu cầu của tấm bịt cố định (các dạng trong Figure 304.5.3-1), eq. (15):

<div class="f">t<sub>m</sub> = d<sub>g</sub> √[3P / (16SEW)] + c</div>

d<sub>g</sub> là **đường kính trong của gioăng** với bích mặt nhô hoặc mặt phẳng, hoặc **đường kính vòng chia gioăng** với bích ring-joint và bích gioăng bị giữ hoàn toàn. c, E, S, W như §304.1.1. Tấm bịt không theo §303 hoặc eq. (15) phải được chứng minh theo §304.7.2.

Ví dụ: P = 600 psig, d<sub>g</sub> = 8,5 in, S = 20.000 psi, E = W = 1, c = 0,0625 in → t<sub>m</sub> = 0,638 + 0,0625 = **0,700 in**.

<div class="verify"><b>Cần kiểm chứng:</b> hình eq. (15) trong bản Markdown bị mất khi chuyển đổi; công thức trên là dạng quen dùng của B31.3, nên đối chiếu với bản PDF khi ôn.</div>

<div class="tip"><b>Tóm tắt:</b> t = PD/[2(SEW + PY)], hợp lệ khi t &lt; D/6; t<sub>m</sub> = t + c; chiều dày ống mua × (1 − dung sai) ≥ t<sub>m</sub>. Tấm bịt: t<sub>m</sub> = d<sub>g</sub>√(3P/16SEW) + c.</div>
:::
::: en
## Nomenclature and equations (ASME B31.3 §304.1.1)

Required thickness of straight pipe: **t<sub>m</sub> = t + c** (eq. 2). The minimum thickness T of the selected pipe, considering the manufacturer's minus tolerance, shall not be less than t<sub>m</sub>.

- **c**: sum of mechanical allowances (thread or groove depth) plus corrosion and erosion allowances; for threads use nominal thread depth (h in ASME B1.20.1); for unspecified machining tolerance add 0.5 mm (0.02 in.).
- **D**: outside diameter; **d**: inside diameter (maximum allowed by the purchase specification).
- **E**: quality factor from Table A-2 (castings) or A-3 (welds). **S**: allowable stress, Table A-1. **W**: weld joint strength reduction factor per §302.3.5(e). **P**: internal design gage pressure.
- **Y**: Table 304.1.1-1, valid for t &lt; D/6. Ferritic steels: 0.4 up to 900 °F (482 °C), 0.5 at 950 °F, 0.7 at 1,000 °F and above. Austenitic: 0.4 up to 1,050 °F, 0.5 at 1,100 °F, 0.7 at 1,150 °F and above. Gray iron 0.0. Other ductile metals 0.4. Interpolation allowed. For t ≥ D/6, Y = (d + 2c)/(D + d + 2c).

## Straight pipe under internal pressure (§304.1.2)

For **t &lt; D/6**, the design thickness shall be not less than eq. (3a) or (3b):

<div class="f">(3a) t = PD / [2(SEW + PY)] &nbsp;&nbsp;&nbsp; (3b) t = P(d + 2c) / {2[SEW − P(1 − Y)]}</div>

For **t ≥ D/6** or **P/SE &gt; 0.385**, special consideration (failure theory, fatigue, thermal stress) is required.

## Worked example

| Item | Seamless | ERW |
|---|---|---|
| P, D, S, W, Y, c | 600 psig; 8.625 in.; 20,000 psi; 1.0; 0.4; 0.0625 in. | same |
| E | 1.00 | 0.85 |
| t | 0.128 in. | 0.150 in. |
| t<sub>m</sub> = t + c | 0.190 in. | 0.213 in. |
| Minimum nominal (−12.5 % tolerance) | 0.218 in. | 0.243 in. |

## Permanent blanks (§304.5.3)

Minimum required thickness of a permanent blank (Figure 304.5.3-1), eq. (15):

<div class="f">t<sub>m</sub> = d<sub>g</sub> √[3P / (16SEW)] + c</div>

d<sub>g</sub> = **gasket inside diameter** for raised or flat face flanges, or **gasket pitch diameter** for ring joint and fully retained gaskets. Blanks not per §303 or eq. (15) are qualified per §304.7.2.

Example: P = 600 psig, d<sub>g</sub> = 8.5 in., S = 20,000 psi, E = W = 1, c = 0.0625 in. → t<sub>m</sub> = 0.638 + 0.0625 = **0.700 in.**

<div class="verify"><b>Check:</b> the eq. (15) image was lost in the Markdown conversion; the form above is the familiar B31.3 equation. Confirm against the PDF when studying.</div>

<div class="tip"><b>Summary:</b> t = PD/[2(SEW + PY)] for t &lt; D/6; t<sub>m</sub> = t + c; nominal × (1 − tolerance) ≥ t<sub>m</sub>. Blank: t<sub>m</sub> = d<sub>g</sub>√(3P/16SEW) + c.</div>
:::
