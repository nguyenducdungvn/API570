---
id: M4.1
title_vi: Hệ số chất lượng mối hàn Ej và hệ số đúc Ec
title_en: Weld joint quality factor Ej and casting quality factor Ec
bok: I (B31.3)
status: reviewed
updated: 2026-12-09
refs: ASME B31.3-2024 §302.3.3, Table 302.3.3-1, §302.3.4, Table 302.3.4-1, Table A-2 và A-3 | API 570 BOK 02/2027 & 06/2027 (mục Weld joint quality factors and casting quality factors)
objectives_vi: Tra được hệ số E<sub>j</sub> cơ bản theo loại mối hàn dọc | Biết khi nào được tăng E<sub>j</sub> nhờ chụp phim bổ sung và khi nào không được | Biết E<sub>c</sub> cơ bản của vật đúc và cách tăng E<sub>c</sub> | Dùng đúng E trong công thức chiều dày và áp suất
objectives_en: Look up the basic E<sub>j</sub> for a longitudinal weld type | Know when E<sub>j</sub> may and may not be increased by extra RT | Know the basic E<sub>c</sub> for castings and how to increase it | Use the correct E in thickness and pressure equations
terms: hệ số chất lượng mối hàn = weld joint quality factor (Ej) | hệ số chất lượng đúc = casting quality factor (Ec) | hàn giáp mối lò = furnace butt weld | hàn điện trở = electric resistance weld (ERW) | hàn nóng chảy điện = electric fusion weld (EFW) | hàn giáp mối một phía = single butt weld | hàn giáp mối hai phía = double butt weld | chụp phim xác suất = spot radiography | chụp phim 100 % = 100% radiography | đường hàn xoắn = spiral (helical) seam
---
::: dd
## E là gì và vì sao quan trọng?

Ống hàn có **mối hàn dọc**. Mối hàn có thể có khuyết tật mà ống liền không có, nên code "phạt" bằng một hệ số **E<sub>j</sub> ≤ 1**. Ống liền (seamless) có E = 1,00. Vật **đúc** thì dùng **E<sub>c</sub>**.

E nằm trong công thức chiều dày: **E càng nhỏ, ống càng phải dày**, hoặc áp suất cho phép càng thấp.

## Bảng E<sub>j</sub> cần thuộc (Table 302.3.4-1)

| Loại mối hàn dọc | Chỉ theo tiêu chuẩn vật liệu | + chụp phim xác suất (spot) | + chụp phim 100 % |
|---|---|---|---|
| Hàn giáp mối lò (furnace butt), hàn liên tục | **0,60** | không được tăng | không được tăng |
| Hàn điện trở (ERW) | **0,85** | không được tăng | không được tăng |
| Hàn nóng chảy điện, **một phía** | **0,80** | 0,90 | 1,00 |
| Hàn nóng chảy điện, **hai phía** | **0,85** | 0,90 | 1,00 |
| API 5L, hàn nóng chảy điện, hai phía | **0,95** | – | 1,00 |

**Bẫy lớn nhất:** ERW (0,85) và hàn lò (0,60) **không** được tăng E<sub>j</sub> dù có chụp phim bao nhiêu đi nữa.

Trong đề thi, thường bạn phải tra **Table A-3** (bảng E<sub>j</sub> theo từng mác vật liệu, ví dụ A53 ERW, A671…) rồi mới xét tăng theo Table 302.3.4-1.

## Vật đúc: E<sub>c</sub>

- Gang xám, gang dẻo đúng tiêu chuẩn: **E<sub>c</sub> = 1,00** (vì ứng suất cho phép đã rất dè dặt).
- Phần lớn kim loại khác, đúc tĩnh đã kiểm tra trực quan theo MSS SP-55: **E<sub>c</sub> = 0,80**. Đúc ly tâm đạt các thử nghiệm của tiêu chuẩn: cũng **0,80**.
- Làm thêm kiểm tra bổ sung trên **từng** vật đúc thì tăng được (Table 302.3.3-1): gia công toàn bộ bề mặt → 0,85; MT hoặc PT → 0,85; UT hoặc RT → 0,95; kết hợp đúng cặp → 0,90 hoặc 1,00. **Không bao giờ vượt 1,00.**

<div class="trap"><b>Đề hay hỏi:</b> "Ống A53 ERW, chụp phim 100 % thì E<sub>j</sub> bao nhiêu?" → vẫn <b>0,85</b>. "Ống EFW hàn một phía, thêm chụp phim xác suất?" → <b>0,90</b>.</div>

<div class="tip"><b>Ghi nhớ:</b> "Lò 0,6 – điện trở 0,85: cứng đầu, không tăng. Nóng chảy: một phía 0,8, hai phía 0,85; spot lên 0,9; 100 % lên 1."</div>
:::
::: cm
## Hệ số E<sub>j</sub> (ASME B31.3 §302.3.4)

Các hệ số E<sub>j</sub> trong **Table A-3** là hệ số cơ bản cho mối hàn thẳng hoặc xoắn của bộ phận chịu áp, theo các loại trong **Table 302.3.4-1**. Table 302.3.4-1 cũng cho các hệ số cao hơn có thể thay cho giá trị Table A-3 với một số loại mối hàn **nếu kiểm tra bổ sung ngoài yêu cầu của tiêu chuẩn sản phẩm**.

| No. | Loại mối hàn | Đường hàn | Kiểm tra | E<sub>j</sub> |
|---|---|---|---|---|
| 1 | Hàn giáp mối lò, hàn liên tục | Thẳng | Theo tiêu chuẩn vật liệu | 0,60 [Ghi chú 1] |
| 2 | Hàn điện trở (ERW) | Thẳng hoặc xoắn | Theo tiêu chuẩn vật liệu | 0,85 [Ghi chú 1] |
| 3(a) | Hàn nóng chảy điện, giáp mối một phía (có/không kim loại điền đầy) | Thẳng hoặc xoắn | Theo tiêu chuẩn hoặc code / + spot RT theo §341.5.1 / + 100 % RT theo §344.5.1 và Table 341.3.2-1 | 0,80 / 0,90 / 1,00 |
| 3(b) | Hàn nóng chảy điện, giáp mối hai phía | Thẳng hoặc xoắn | như trên | 0,85 / 0,90 / 1,00 |
| 4 | API 5L, hàn nóng chảy điện, giáp mối hai phía | Thẳng (1–2 đường) hoặc xoắn | Theo tiêu chuẩn / + 100 % RT | 0,95 / 1,00 |

**Ghi chú 1:** không được tăng hệ số bằng kiểm tra bổ sung cho loại 1 và 2.

## Hệ số E<sub>c</sub> (§302.3.3)

- Áp dụng cho bộ phận đúc **không có** định mức áp suất–nhiệt độ theo tiêu chuẩn trong Table 326.1.1-1.
- **Cơ bản:** gang xám và gang dẻo theo tiêu chuẩn: 1,00. Đa số kim loại khác, đúc tĩnh đạt tiêu chuẩn vật liệu và đã kiểm tra trực quan theo MSS SP-55: 0,80. Đúc ly tâm chỉ đạt yêu cầu phân tích hoá, kéo, thuỷ lực, ép dẹt và kiểm tra trực quan: 0,80. Giá trị theo mác vật liệu ở **Table A-2**.
- **Tăng hệ số** (Table 302.3.3-1) khi kiểm tra bổ sung trên từng vật đúc:

| Kiểm tra bổ sung theo ghi chú | E<sub>c</sub> |
|---|---|
| (1) Gia công toàn bộ bề mặt (độ nhám 6,3 μm Ra) | 0,85 |
| (2)(a) hoặc (2)(b): MT hoặc PT | 0,85 |
| (3)(a) hoặc (3)(b): UT hoặc RT | 0,95 |
| (1) và (2) | 0,90 |
| (1) và (3) | 1,00 |
| (2) và (3) | 1,00 |

Kết hợp (2)(a) với (2)(b), hoặc (3)(a) với (3)(b) không cho hệ số cao hơn. **Trong mọi trường hợp E<sub>c</sub> không vượt 1,00.** Tiêu chí chấp nhận ở Table 302.3.3-2.

Với vật đúc, ứng suất cho phép cơ bản phải nhân với E<sub>c</sub>.

<div class="verify"><b>Cần kiểm chứng khi học:</b> BOK 2027 ghi bảng E<sub>c</sub> là "Table A-1A" và bảng E<sub>j</sub> là "Table A-1B" (cách đánh số các bản trước). Bản B31.3-2024 trong thư mục ghi là Table A-2 và Table A-3. Nội dung tương đương; khi thi, tra bảng theo tên trong bộ code được phát.</div>

<div class="tip"><b>Tóm tắt:</b> E<sub>j</sub>: lò 0,60, ERW 0,85 (không tăng được); EFW một phía 0,80, hai phía 0,85 → spot 0,90 → 100 % RT 1,00. E<sub>c</sub>: cơ bản 0,80 (gang 1,00), tăng tới tối đa 1,00.</div>
:::
::: en
## Weld joint quality factor E<sub>j</sub> (ASME B31.3 §302.3.4)

The E<sub>j</sub> values in **Table A-3** are basic factors for straight or spiral welded joints of the types in **Table 302.3.4-1**. That table also gives higher factors that may replace Table A-3 values for certain welds **when examination beyond the product specification is performed**.

| No. | Joint | Seam | Examination | E<sub>j</sub> |
|---|---|---|---|---|
| 1 | Furnace butt weld, continuous weld | Straight | Per listed specification | 0.60 [Note 1] |
| 2 | Electric resistance weld (ERW) | Straight or spiral | Per listed specification | 0.85 [Note 1] |
| 3(a) | Electric fusion weld, single butt | Straight or spiral | Per specification or Code / + spot RT per §341.5.1 / + 100% RT per §344.5.1 and Table 341.3.2-1 | 0.80 / 0.90 / 1.00 |
| 3(b) | Electric fusion weld, double butt | Straight or spiral | as above | 0.85 / 0.90 / 1.00 |
| 4 | API 5L EFW, double butt | Straight (1–2 seams) or spiral | Per specification / + 100% RT | 0.95 / 1.00 |

**Note 1:** the factor may **not** be increased by additional examination for joints 1 and 2.

## Casting quality factor E<sub>c</sub> (§302.3.3)

- Applies to cast components without standard pressure–temperature ratings (Table 326.1.1-1).
- **Basic:** gray and malleable iron 1.00; most other static castings meeting the specification and visually examined per MSS SP-55: 0.80; centrifugal castings meeting only chemistry, tensile, hydrostatic, flattening and visual requirements: 0.80. Listed in **Table A-2**.
- **Increased** (Table 302.3.3-1), with examination of each casting: (1) all surfaces machined 0.85; (2) MT or PT 0.85; (3) UT or RT 0.95; (1)+(2) 0.90; (1)+(3) 1.00; (2)+(3) 1.00. Combining (2)(a)+(2)(b) or (3)(a)+(3)(b) gives no extra credit. **E<sub>c</sub> never exceeds 1.00.**

For castings the basic allowable stress is multiplied by E<sub>c</sub>.

<div class="verify"><b>Check:</b> the 2027 BOK names the tables "A-1A" (E<sub>c</sub>) and "A-1B" (E<sub>j</sub>), the older numbering; B31.3-2024 calls them Table A-2 and Table A-3. Use the names in the code book provided at the exam.</div>

<div class="tip"><b>Summary:</b> E<sub>j</sub>: furnace butt 0.60, ERW 0.85 (cannot be increased); EFW single 0.80, double 0.85 → spot 0.90 → 100% RT 1.00. E<sub>c</sub>: basic 0.80 (gray iron 1.00), increased up to 1.00 maximum.</div>
:::
