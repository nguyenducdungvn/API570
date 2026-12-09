---
id: M4.4
title_vi: Thử va đập và nhiệt độ thấp
title_en: Impact testing and low-temperature limits
bok: I (B31.3)
status: reviewed
updated: 2026-12-09
refs: ASME B31.3-2024 §323.2.2 (a)–(j), Table 323.2.2-1, Figure 323.2.2-1, Table 323.2.2-2, Table 323.3.5-1, Table A-1 (cột Min. Temp.)
objectives_vi: Đọc cột Min. Temp. của Table A-1 và các đường cong A, B, C, D | Tra nhiệt độ thấp nhất không cần thử va đập theo chiều dày | Biết các trường hợp miễn thử (tỉ số ứng suất ≤ 0,3, mẫu quá mỏng) và quy tắc cho mối hàn | Tra năng lượng Charpy tối thiểu
objectives_en: Read the Min. Temp. column of Table A-1 and curves A–D | Find the lowest exemption temperature versus thickness | Know the exemptions (stress ratio ≤ 0.3, specimen too thin) and weld rules | Look up minimum Charpy energy
terms: thử va đập = impact testing | thử Charpy rãnh chữ V = Charpy V-notch test | nhiệt độ thiết kế thấp nhất = design minimum temperature | nhiệt độ miễn thử thấp nhất = lowest exemption temperature | tỉ số ứng suất = stress ratio | độ giãn ngang = lateral expansion | mẫu cỡ nhỏ = subsize specimen | độ dai = toughness | nứt giòn = brittle fracture
---
::: dd
## Vì sao phải thử va đập?

Thép cacbon khi lạnh sẽ **giòn**, gõ một cái là vỡ như thủy tinh. Thử va đập Charpy kiểm tra xem thép (và mối hàn) có còn **dai** ở nhiệt độ thấp nhất mà ống sẽ gặp hay không.

## Cách tra: ba bước

1. Tìm vật liệu trong **Table A-1**, xem cột **Min. Temp.** Nếu là **con số** thì đó là nhiệt độ thấp nhất được dùng không cần thử. Nếu là **chữ A, B, C hoặc D** thì sang bước 2.
2. Dùng đường cong (Figure 323.2.2-1 hoặc **Table 323.2.2-2**) với **chiều dày danh nghĩa** để có nhiệt độ miễn thử. Ống càng dày, nhiệt độ miễn thử càng cao.
3. So với **nhiệt độ thiết kế thấp nhất**: bằng hoặc ấm hơn thì **không cần thử**.

Một số giá trị đáng nhớ (Table 323.2.2-2):

| Chiều dày | Đường A | Đường B | Đường C | Đường D |
|---|---|---|---|---|
| ≤ 0,394 in (10 mm) | 18 °F | −20 °F | −55 °F | −55 °F |
| 0,500 in | 32 °F | −20 °F | −34 °F | −55 °F |
| 0,750 in | 53 °F | 15 °F | −15 °F | −42 °F |
| 1,000 in | 68 °F | 33 °F | −3 °F | −30 °F |
| 2,000 in | 99 °F | 63 °F | 26 °F | −4 °F |

Ví dụ: ống đường cong B dày 0,75 in, nhiệt độ thiết kế thấp nhất 0 °F. Miễn thử tới 15 °F; 0 °F lạnh hơn 15 °F → **phải thử va đập** (hoặc xét giảm nhiệt độ miễn thử theo tỉ số ứng suất).

## Miễn thử thêm

- Nếu **tỉ số ứng suất ≤ 0,3** (ống chạy ứng suất rất thấp so với cho phép) thì thép được miễn thử khi nhiệt độ thiết kế thấp nhất không lạnh hơn **−155 °F (−104 °C)**.
- Tỉ số ứng suất lớn hơn 0,3 nhưng vẫn dưới 1: được **hạ** nhiệt độ miễn thử theo Figure 323.2.2-2, nhưng không xuống dưới **−55 °F**.
- Mẫu Charpy lớn nhất lấy được **hẹp hơn 2,5 mm (0,098 in)** thì không cần thử.
- **Mối hàn** thép phải thử va đập nếu vật liệu gốc phải thử, hoặc nhiệt độ thiết kế **lạnh hơn −20 °F (−29 °C)** (có ngoại lệ cho mối hàn thép austenit cacbon thấp).

## Đạt bao nhiêu jun?

Thép cacbon và thép hợp kim thấp, mẫu chuẩn, độ bền kéo tối thiểu **≤ 65 ksi**: trung bình 3 mẫu **13 ft-lbf**, một mẫu thấp nhất **10 ft-lbf** (với thép khử ô xy hoàn toàn). Mẫu nhỏ hơn chuẩn thì **nhân với tỉ lệ bề rộng** mẫu so với 10 mm.

<div class="trap"><b>Đề hay hỏi:</b> tra đúng <b>đường cong</b> theo mác thép rồi mới tra chiều dày; nhầm °C với °F; quên rằng ống dày hơn thì miễn thử ở nhiệt độ <b>cao hơn</b>.</div>

<div class="tip"><b>Ghi nhớ:</b> "Table A-1 cho chữ → sang đường cong → so nhiệt độ thiết kế thấp nhất. Mỏng dưới 10 mm: A 18 °F, B −20 °F, C và D −55 °F."</div>
:::
::: cm
## Nguyên tắc (ASME B31.3 §323.2.2)

Vật liệu liệt kê phải được thử theo **Table 323.2.2-1**, trừ các miễn trừ (d)–(j).

- (a) Ứng suất cho phép hoặc định mức ở nhiệt độ lạnh hơn mức tối thiểu trong Table A-1 hoặc Figure 323.2.2-1 không vượt giá trị tại nhiệt độ tối thiểu đó.
- (b) **Tỉ số ứng suất** là giá trị lớn nhất của: ứng suất vòng do áp suất (theo chiều dày tối thiểu trừ dư) chia ứng suất cho phép; áp suất chia định mức áp suất (với chi tiết có định mức); ứng suất tổng hợp chia ứng suất cho phép. Dùng Figure 323.2.2-2 để giảm nhiệt độ miễn thử.
- (c) Chỉ được giảm nhiệt độ miễn thử khi: không phải dịch vụ nhiệt độ cao; ứng suất cục bộ do sốc, uốn nhiệt, giãn nở khác nhau &lt; 10 % ứng suất cho phép; ống được bảo vệ khỏi tải bảo trì.
- (d) **Không cần thử vật liệu gốc** nếu nhiệt độ thiết kế thấp nhất **ấm hơn hoặc bằng** giá trị cột **Min. Temp.** của Table A-1 (trừ thép austenit theo Box A-4(a)).
- (e) Thép cacbon có **chữ** trong cột Min. Temp.: nhiệt độ tối thiểu theo **đường cong** tương ứng của Figure 323.2.2-1 (giá trị dạng bảng: Table 323.2.2-2). Tổ hợp nhiệt độ–chiều dày nằm trên hoặc phía trên đường cong thì được miễn như (d).
- (f) Với thép, **mối hàn** (kể cả mối hàn chế tạo ống, tê) phải thử va đập nếu một trong hai vật liệu gốc phải thử, hoặc nhiệt độ thiết kế thấp nhất **lạnh hơn −29 °C (−20 °F)**, trừ ngoại lệ (mối hàn chế tạo trên thép austenit C ≤ 0,10 % ở trạng thái ủ hoà tan, Box A-3(b), A-4(b)).
- (g) Với thép, không cần thử (kể cả mối hàn) nếu **tỉ số ứng suất ≤ 0,3**, nhiệt độ thiết kế thấp nhất **ấm hơn hoặc bằng −104 °C (−155 °F)** và thoả điều kiện (c).
- (h) Thép cacbon, hợp kim thấp và trung bình chưa thử va đập: nhiệt độ tối thiểu từ Table A-1 hoặc Figure 323.2.2-1 được **giảm theo Figure 323.2.2-2** nhưng **không lạnh hơn −48 °C (−55 °F)**, khi thoả (c).

**Table 323.2.2-1 (trích ý):** gang xám, gang dẻo: không yêu cầu thêm; thép cacbon khác, thép hợp kim thấp và trung bình, thép ferit/martensit/duplex: kim loại mối hàn của mẫu thử quy trình phải thử va đập khi nhiệt độ thiết kế thấp nhất &lt; −18 °C (0 °F), trừ ngoại lệ; thép austenit: thử khi &lt; −29 °C (−20 °F) nếu C &gt; 0,1 % hoặc không ủ hoà tan; **miễn** nếu mẫu Charpy lớn nhất có bề rộng &lt; 2,5 mm (0,098 in); thép austenit miễn nếu nhiệt độ thiết kế thấp nhất ≥ −104 °C (−155 °F) và tỉ số ứng suất ≤ 0,3.

## Nhiệt độ miễn thử thấp nhất (Table 323.2.2-2, trích)

| T (in) | A (°F) | B (°F) | C (°F) | D (°F) |
|---|---|---|---|---|
| 0,250–0,394 | 18 | −20 | −55 | −55 |
| 0,438 | 25 | −20 | −40 | −55 |
| 0,500 | 32 | −20 | −34 | −55 |
| 0,625 | 43 | 2 | −22 | −48 |
| 0,750 | 53 | 15 | −15 | −42 |
| 0,875 | 61 | 25 | −9 | −36 |
| 1,000 | 68 | 33 | −3 | −30 |
| 1,500 | 88 | 51 | 14 | −14 |
| 2,000 | 99 | 63 | 26 | −4 |
| 3,000 | 110 | 77 | 41 | 11 |

T là chiều dày danh nghĩa (theo ghi chú của bảng).

## Năng lượng Charpy tối thiểu (Table 323.3.5-1, thép cacbon và hợp kim thấp)

| SMTS | Số mẫu | Thép khử ô xy hoàn toàn | Thép khác |
|---|---|---|---|
| ≤ 65 ksi (448 MPa) | Trung bình 3 mẫu / 1 mẫu thấp nhất | 13 / 10 ft-lbf (18 / 14 J) | 10 / 7 ft-lbf (14 / 10 J) |
| &gt; 65 tới 75 ksi | Trung bình / thấp nhất | 15 / 12 ft-lbf (20 / 16 J) | 13 / 10 ft-lbf (18 / 14 J) |
| &gt; 75 tới &lt; 95 ksi | Trung bình / thấp nhất | 20 / 15 ft-lbf (27 / 20 J) | – |
| ≥ 95 ksi (656 MPa); thép P-No. 6, 7, 8, 10H, 10I | Độ giãn ngang tối thiểu 3 mẫu | 0,015 in (0,38 mm) | |

Giá trị cho **mẫu chuẩn**; mẫu cỡ nhỏ thì nhân với tỉ lệ bề rộng thực / 10 mm (0,394 in).

<div class="verify"><b>Cần kiểm chứng:</b> nhãn hai cột năng lượng ("khử ô xy hoàn toàn" và "thép khác") bị mất khi chuyển bản Markdown; thứ tự trên theo cách trình bày quen thuộc của bảng. Hãy đối chiếu tiêu đề cột trong bản PDF.</div>

<div class="tip"><b>Tóm tắt:</b> Table A-1 cột Min. Temp. → số thì dùng thẳng, chữ thì tra đường cong theo chiều dày; nhiệt độ thiết kế thấp nhất ≥ giá trị miễn thử thì không thử. Mối hàn thép thử khi vật liệu gốc phải thử hoặc dưới −20 °F. Tỉ số ứng suất ≤ 0,3 và mẫu &lt; 2,5 mm là các miễn trừ.</div>
:::
::: en
## Principles (ASME B31.3 §323.2.2)

Listed materials shall be tested per **Table 323.2.2-1**, except as exempted by (d)–(j).

- (a) Allowable stress or rating below the minimum temperature in Table A-1 or Figure 323.2.2-1 shall not exceed the value at that minimum.
- (b) **Stress ratio** = the maximum of: pressure hoop stress (minimum wall less allowances) / allowable stress; pressure / pressure rating (rated components); combined stress / allowable stress. Used with Figure 323.2.2-2 to reduce the exemption temperature.
- (c) Reduction is allowed only if not in Elevated Temperature Fluid Service, local stresses from shock, thermal bowing or differential expansion are &lt; 10 % of allowable, and piping is safeguarded from maintenance loads.
- (d) **Base metal impact testing is not required** if the design minimum temperature is **warmer than or equal to** the Min. Temp. column of Table A-1 (except austenitic per Box A-4(a)).
- (e) Carbon steels with a **letter** in Min. Temp.: use the **curve** in Figure 323.2.2-1 (tabulated in Table 323.2.2-2); on or above the curve → exempt as in (d).
- (f) For steels, **welds** (including manufacturing welds) require impact testing if either base metal requires it, or the design minimum temperature is **colder than −20 °F (−29 °C)**, with stated exceptions.
- (g) No impact test is required for steels (including welds) if the **stress ratio ≤ 0.3**, the design minimum temperature is **warmer than or equal to −155 °F (−104 °C)**, and (c) applies.
- (h) Carbon, low and intermediate alloy steels not qualified by impact testing: the minimum temperature from Table A-1 or Figure 323.2.2-1 may be **reduced per Figure 323.2.2-2**, but **no colder than −55 °F (−48 °C)**, when (c) applies.

**Table 323.2.2-1 (key points):** gray/malleable/ductile iron: no additional requirements; other carbon, low and intermediate alloy, ferritic, martensitic and duplex steels: procedure qualification weld metal impact tested when design minimum temperature &lt; 0 °F (−18 °C), with exceptions; austenitic: test below −20 °F if C &gt; 0.1 % or not solution annealed; **exempt** when the largest obtainable Charpy specimen is &lt; 2.5 mm (0.098 in.) wide; austenitic exempt at ≥ −155 °F with stress ratio ≤ 0.3.

## Lowest exemption temperatures (Table 323.2.2-2, extract)

| T (in.) | A (°F) | B (°F) | C (°F) | D (°F) |
|---|---|---|---|---|
| 0.250–0.394 | 18 | −20 | −55 | −55 |
| 0.438 | 25 | −20 | −40 | −55 |
| 0.500 | 32 | −20 | −34 | −55 |
| 0.625 | 43 | 2 | −22 | −48 |
| 0.750 | 53 | 15 | −15 | −42 |
| 0.875 | 61 | 25 | −9 | −36 |
| 1.000 | 68 | 33 | −3 | −30 |
| 1.500 | 88 | 51 | 14 | −14 |
| 2.000 | 99 | 63 | 26 | −4 |
| 3.000 | 110 | 77 | 41 | 11 |

## Minimum Charpy energy (Table 323.3.5-1, carbon and low alloy steels)

| SMTS | Specimens | Fully deoxidized | Other |
|---|---|---|---|
| ≤ 65 ksi | Average of 3 / minimum single | 13 / 10 ft-lbf (18 / 14 J) | 10 / 7 ft-lbf (14 / 10 J) |
| &gt; 65 to 75 ksi | Average / minimum | 15 / 12 ft-lbf | 13 / 10 ft-lbf |
| &gt; 75 to &lt; 95 ksi | Average / minimum | 20 / 15 ft-lbf | – |
| ≥ 95 ksi; P-Nos. 6, 7, 8, 10H, 10I | Lateral expansion, minimum of 3 | 0.015 in. (0.38 mm) | |

Values are for **standard specimens**; for subsize, multiply by actual width / 10 mm (0.394 in.).

<div class="verify"><b>Check:</b> the two energy column headings were lost in the Markdown conversion; the order above follows the table's usual layout. Confirm against the PDF.</div>

<div class="tip"><b>Summary:</b> Table A-1 Min. Temp.: a number is used directly; a letter → curve by thickness; design minimum temperature ≥ exemption temperature → no test. Steel welds are tested if the base metal is, or below −20 °F. Stress ratio ≤ 0.3 and specimens &lt; 2.5 mm are exemptions.</div>
:::
