---
id: M4.3
title_vi: Thử kín bằng áp suất (thuỷ lực, khí nén, thay thế)
title_en: Leak testing (hydrostatic, pneumatic, alternatives)
bok: I · III (B31.3)
status: reviewed
updated: 2026-12-09
refs: ASME B31.3-2024 §345.1, §345.2.1–345.2.7, §345.3.1, §345.4.1–345.4.3 eq. (24), §345.5.1–345.5.5, §345.6–345.9 | API 570 BOK 2027 (Pressure testing)
objectives_vi: Biết loại thử nào là mặc định và khi nào được thay thế | Tính áp suất thử thuỷ lực và khí nén | Nhớ các yêu cầu chung: thời gian giữ, đồng hồ, xử lý nhiệt, hồ sơ | Biết thủ tục thử khí nén và thử nhạy
objectives_en: Know the default test and when alternatives are allowed | Calculate hydrostatic and pneumatic test pressures | Recall general rules: hold time, gauges, heat treatment, records | Know pneumatic and sensitive leak test procedures
terms: thử kín = leak test | thử thuỷ lực = hydrostatic leak test | thử khí nén = pneumatic leak test | thử kết hợp = hydrostatic–pneumatic leak test | thử kín khi khởi động = initial service leak test | thử nhạy = sensitive leak test | thử thay thế = alternative leak test | đồng hồ áp suất = pressure gage | van an toàn = pressure relief device | nứt giòn = brittle fracture
---
::: dd
## Mặc định là thử nước

Trước khi đưa vào vận hành, sau khi đã kiểm tra theo §341, **mọi** hệ thống ống phải thử kín, mặc định là **thử thuỷ lực**. Ngoại lệ:
- Lưu chất **Category D**: chủ đầu tư có thể chọn **thử khi khởi động** bằng chính lưu chất vận hành.
- Thử nước **không khả thi**: dùng **thử khí nén** hoặc **thử kết hợp nước–khí** (nhớ: khí nén tích năng lượng, nguy hiểm hơn).
- Cả nước lẫn khí đều không khả thi (ví dụ nước làm hỏng lớp lót, hoặc có nguy cơ nứt giòn): dùng **thử thay thế** §345.9 (chụp phim/siêu âm 100 % mối hàn, phân tích độ mềm dẻo, thử nhạy).
- Đường xả, thông hơi hở ra trời sau van chặn cuối: **không cần** thử, trừ khi thiết kế yêu cầu.

## Bao nhiêu áp suất?

**Thử nước:**
<div class="f">P<sub>T</sub> = 1,5 × P × (S<sub>T</sub> / S)</div>
S<sub>T</sub>: ứng suất cho phép **ở nhiệt độ thử**, S: **ở nhiệt độ thiết kế**. Khi nhiệt độ thiết kế không cao hơn nhiệt độ thử thì S<sub>T</sub>/S = 1, tức P<sub>T</sub> = 1,5P.

Ví dụ: P = 600 psig, ở 700 °F S = 16.500 psi, ở nhiệt độ thường S<sub>T</sub> = 20.000 psi → P<sub>T</sub> = 1,5 × 600 × 20.000/16.500 = **1.091 psig**.

Nếu áp suất thử làm ứng suất **vượt giới hạn chảy**, hoặc vượt **1,5 lần định mức** của chi tiết yếu nhất, được **hạ** áp suất thử.

**Thử khí nén (bản 2024):** từ **1,1P** tới tối đa **1,33P** (và không quá 90 % mức giới hạn ở trên). Van an toàn đặt **không quá 110 %** áp suất thử (thử dưới 100 psi thì được cao hơn tới 10 psi).

## Làm thế nào cho đúng?

- Giữ áp suất **ít nhất 10 phút**, rồi kiểm tra rò ở mọi mối nối; lúc kiểm tra được hạ xuống **không thấp hơn áp suất thiết kế**.
- Thử **sau khi** đã xử lý nhiệt xong.
- Mối hàn, mối nối phải **để trần**, chưa bọc cách nhiệt (trừ mối đã thử trước, hoặc Category D theo lựa chọn của chủ đầu tư).
- Nước là lưu chất thử; nếu dùng chất lỏng cháy được thì điểm chớp cháy **≥ 120 °F (49 °C)**.
- Đồng hồ: thang đo khoảng **gấp đôi** áp suất thử, **không dưới 1,5 lần, không quá 4 lần**; hiệu chuẩn trong **12 tháng**.
- Có thể thử sơ bộ bằng khí **≤ 25 psi** trước khi thử nước để tìm chỗ rò lớn.
- **Thử khí nén:** tăng dần tới **min(½ P<sub>T</sub>; 25 psi)**, kiểm tra sơ bộ; rồi tăng từng nấc tới P<sub>T</sub>; sau đó **hạ về áp suất thiết kế** để kiểm tra rò.
- Ống ghép thử chung với bình: nếu áp thử của ống cao hơn bình mà không tách được, được thử chung ở áp thử của bình, nếu chủ đầu tư đồng ý và áp thử bình **≥ 77 %** áp thử ống.

<div class="trap"><b>Đề hay hỏi:</b> "Giữ áp thử tối thiểu bao lâu?" → <b>10 phút</b>. "Thang đồng hồ?" → khoảng 2 lần, từ 1,5 tới 4 lần áp thử. "Thử khí nén tối thiểu?" → <b>1,1 lần</b> áp suất thiết kế.</div>

<div class="tip"><b>Ghi nhớ:</b> "Nước 1,5 nhân tỉ số ứng suất; khí 1,1 tới 1,33. Giữ 10 phút. Đồng hồ 1,5–4, chuẩn 12 tháng."</div>
:::
::: cm
## Yêu cầu thử kín (ASME B31.3 §345.1)

Trước vận hành lần đầu và sau khi hoàn tất kiểm tra theo §341, mỗi hệ thống ống phải được thử kín, là **thử thuỷ lực** theo §345.4, trừ:
- (a) Category D: theo lựa chọn của chủ đầu tư, có thể **thử khi khởi động** (§345.7) thay cho thử thuỷ lực;
- (b) khi chủ đầu tư thấy thử thuỷ lực không khả thi: **thử khí nén** (§345.5) hoặc **thử kết hợp** (§345.6), có tính tới nguy hiểm của năng lượng tích trữ trong khí nén;
- (c) khi cả hai không khả thi: **thử thay thế** (§345.9) nếu đồng thời (1) thử thuỷ lực sẽ làm hỏng lớp lót/cách nhiệt trong, nhiễm bẩn quá trình nhạy ẩm, cần sửa giá đỡ đáng kể, hoặc có nguy cơ nứt giòn; và (2) thử khí nén có nguy cơ giải phóng năng lượng quá mức hoặc nứt giòn;
- (d) đường hở ra khí quyển sau van chặn cuối (xả, thông hơi) không cần thử, trừ khi thiết kế yêu cầu.

## Yêu cầu chung (§345.2)

- **Giới hạn áp suất:** nếu áp suất thử gây ứng suất vòng hoặc dọc (theo chiều dày tối thiểu) vượt giới hạn chảy ở nhiệt độ thử, hoặc vượt 1,5 lần định mức chi tiết ở nhiệt độ thử, được hạ áp suất thử về mức không vượt giá trị nhỏ hơn trong hai giới hạn đó. Cần đề phòng giãn nở nhiệt của lưu chất thử. Có thể thử sơ bộ bằng khí ≤ 170 kPa (25 psi) trước thử thuỷ lực.
- **Kiểm tra rò:** giữ áp suất thử **ít nhất 10 phút**, sau đó kiểm tra mọi mối nối; được hạ áp suất nhưng không thấp hơn áp suất thiết kế khi kiểm tra.
- **Xử lý nhiệt:** thử sau khi đã hoàn tất mọi xử lý nhiệt. **Nhiệt độ thấp:** phải xét khả năng nứt giòn khi thử gần nhiệt độ chuyển dẻo–giòn.
- **Đồng hồ:** ít nhất một đồng hồ nhận đủ áp suất thử; đồng hồ kim nên có thang khoảng gấp đôi áp suất thử, không dưới 1,5 lần và không quá 4 lần; đồng hồ số được dùng nếu độ chính xác tương đương; hiệu chuẩn với máy chuẩn quả nặng hoặc đồng hồ chuẩn **trong 12 tháng** trước mỗi lần thử (quá 12 tháng nếu chủ đầu tư đồng ý).
- **Ngoại lệ:** mối nối cơ khí tháo lắp lại sau thử không phải thử lại (trong các trường hợp nêu); mối hàn nối cuối (closure weld) không phải thử nếu được kiểm tra trong quá trình hàn theo §344.7 và đạt 100 % RT hoặc 100 % UT.
- **Ống chịu áp ngoài:** thử bằng áp trong 1,5 lần chênh áp ngoài, không dưới 105 kPa (15 psi).
- **Sửa chữa hoặc bổ sung sau thử:** phải thử lại; sửa nhỏ thì chủ đầu tư có thể miễn nếu có biện pháp bảo đảm.
- **Hồ sơ:** ngày thử, hệ thống thử, lưu chất, áp suất, xác nhận kết quả của examiner. Không cần lưu nếu giữ chứng nhận của Inspector rằng hệ thống đã đạt.
- **Chuẩn bị (§345.3.1):** mọi mối nối, mối hàn (kể cả mối hàn kết cấu vào phần chịu áp) để trần không bọc; ngoại lệ: mối đã thử trước, và Category D theo lựa chọn của chủ đầu tư (nên kéo dài thời gian thử).

## Thử thuỷ lực (§345.4)

- Lưu chất: **nước**, trừ khi có nguy cơ đóng băng hoặc ảnh hưởng xấu; khi đó dùng chất lỏng không độc khác; nếu cháy được, điểm chớp cháy **≥ 49 °C (120 °F)**.
- Áp suất thử tại mọi điểm: **không nhỏ hơn 1,5 lần áp suất thiết kế**; khi nhiệt độ thiết kế cao hơn nhiệt độ thử:

<div class="f">P<sub>T</sub> = 1,5 P S<sub>T</sub> / S &nbsp;&nbsp; (eq. 24)</div>

S<sub>T</sub>, S: ứng suất cho phép ở nhiệt độ thử và nhiệt độ thiết kế của vật liệu ống chủ yếu (Table A-1). Nếu hệ không có ống, dùng chi tiết khác (trừ giá đỡ và bulông); nếu nhiều vật liệu, lấy tỉ số S<sub>T</sub>/S nhỏ nhất.
- **Thử cùng bình (§345.4.3):** áp thử ống ≤ áp thử bình → thử chung ở áp thử ống. Áp thử ống &gt; áp thử bình và không tách được → thử chung ở áp thử bình nếu chủ đầu tư đồng ý và áp thử bình **≥ 77 %** áp thử ống theo eq. (24).

## Thử khí nén (§345.5)

- Phải đặc biệt giảm thiểu nguy cơ nứt giòn; nhiệt độ thử quan trọng.
- **Van an toàn:** đặt không quá **110 %** áp suất thử; với áp suất thử dưới 700 kPa (100 psi) được tới 70 kPa (10 psi) trên áp suất thử, nhưng không quá 1,5 lần định mức chi tiết yếu nhất.
- Khí thử (nếu không phải không khí): **không cháy, không độc**.
- **Áp suất thử:** không nhỏ hơn **1,1 lần** áp suất thiết kế, và không vượt giá trị nhỏ hơn giữa **1,33 lần** áp suất thiết kế và 90 % áp suất giới hạn ở §345.2.1(a).
- **Thủ tục:** tăng dần tới giá trị nhỏ hơn giữa ½ áp suất thử và 170 kPa (25 psi), kiểm tra sơ bộ mọi mối nối; tăng từng nấc tới áp suất thử, giữ mỗi nấc để cân bằng biến dạng; **hạ về áp suất thiết kế** rồi kiểm tra rò.

## Các loại khác

- **Thử kết hợp (§345.6):** đáp ứng §345.5, phần chứa lỏng không vượt giới hạn §345.4.2.
- **Thử khi khởi động (§345.7):** chỉ cho Category D; lưu chất là lưu chất vận hành; tăng từng nấc tới áp suất vận hành; kiểm tra rò ở áp suất vận hành.
- **Thử nhạy (§345.8):** Bubble Test – Direct Pressure (ASME V Art. 10 App. I) hoặc phương pháp có độ nhạy không kém 10<sup>−3</sup> std mL/s; áp suất thử ít nhất bằng giá trị nhỏ hơn giữa 105 kPa (15 psi) và 25 % áp suất thiết kế.
- **Thử thay thế (§345.9):** mối hàn chưa thử áp phải RT hoặc UT 100 %; phân tích độ mềm dẻo; thử nhạy.

<div class="verify"><b>Lưu ý phiên bản:</b> bản B31.3-2024 (đúng bản Effectivity Sheet 2027) đặt giới hạn trên 1,33P cho thử khí nén. Nhiều tài liệu ôn thi cũ chỉ ghi "1,1P"; khi làm đề hãy đọc kỹ câu hỏi theo bản 2024.</div>

<div class="tip"><b>Tóm tắt:</b> thuỷ lực P<sub>T</sub> = 1,5P·S<sub>T</sub>/S; khí nén 1,1P tới 1,33P, van an toàn ≤ 110 %; giữ ≥ 10 phút, kiểm tra ở ≥ P thiết kế; đồng hồ 1,5–4 lần, hiệu chuẩn 12 tháng; thử sau xử lý nhiệt; bình chung khi áp thử bình ≥ 77 %.</div>
:::
::: en
## Required leak test (ASME B31.3 §345.1)

Before initial operation and after the §341 examinations, each piping system shall be leak tested, by **hydrostatic test** per §345.4, except:
- (a) Category D: at the owner's option, an **initial service leak test** (§345.7);
- (b) where hydrostatic testing is impracticable: **pneumatic** (§345.5) or **hydrostatic–pneumatic** (§345.6), recognizing stored-energy hazard;
- (c) where both are impracticable: the **alternative leak test** (§345.9) when both (1) a hydro test would damage linings, contaminate a moisture-sensitive process, need major support changes, or risk brittle fracture, and (2) a pneumatic test would present undue stored-energy hazard or brittle fracture risk;
- (d) lines open to atmosphere downstream of the last shutoff valve need not be tested unless specified.

## General requirements (§345.2)

- **Pressure limit:** if test pressure would stress the pipe above yield at test temperature, or exceed 1.5 × component rating at test temperature, it may be reduced to the lesser limit. Guard against thermal expansion of the test fluid. A preliminary air test at ≤ 25 psi (170 kPa) may precede the hydro test.
- **Leak examination:** hold test pressure **at least 10 min**, then examine all joints; pressure may be reduced to not less than design pressure during examination.
- Test **after** heat treatment; consider **brittle fracture** near the transition temperature.
- **Gauges:** at least one receiving full pressure; dial gauges about twice the test pressure, never less than 1½ nor more than 4 times; digital allowed if equally accurate; calibrated within **12 months** (longer with owner approval).
- Reassembled mechanical joints need no retest in stated cases; a **closure weld** need not be tested if examined in-process per §344.7 and passing 100% RT or 100% UT.
- **External pressure:** test at 1.5 × external differential, not less than 15 psi (105 kPa).
- **Repairs/additions** after the test require retest; the owner may waive for minor work with precautions.
- **Records:** date, system, fluid, pressure, examiner's certification (not retained if the Inspector's certification is kept).
- **Preparation (§345.3.1):** joints and welds left uninsulated and exposed, except previously tested joints and, at owner's option, Category D joints (with longer test time).

## Hydrostatic test (§345.4)

- Fluid: **water** unless freezing or adverse effects; then another nontoxic liquid; if flammable, flash point **≥ 120 °F (49 °C)**.
- Test pressure at every point **≥ 1.5 × design pressure**; where design temperature exceeds test temperature:

<div class="f">P<sub>T</sub> = 1.5 P S<sub>T</sub> / S &nbsp;&nbsp; (eq. 24)</div>

Use the prevalent pipe material; if no pipe, any other component except supports and bolting; with several materials use the minimum S<sub>T</sub>/S.
- **With vessels (§345.4.3):** if piping test pressure ≤ vessel test pressure, test together at piping test pressure; if higher and isolation impracticable, test at vessel pressure with owner approval provided vessel test pressure is **≥ 77 %** of the piping test pressure.

## Pneumatic test (§345.5)

- Minimize brittle failure risk; test temperature matters.
- **Relief device** set at no more than **110 %** of test pressure (for tests below 100 psi, up to 10 psi above), not above 1.5 × rating of the weakest component.
- Gas, if not air, **nonflammable and nontoxic**.
- **Test pressure:** not less than **1.1 ×** design pressure and not more than the lesser of **1.33 ×** design pressure or 90 % of the §345.2.1(a) limit.
- **Procedure:** raise to the lesser of ½ test pressure or 25 psi for a preliminary check; increase in steps to test pressure; **reduce to design pressure** and examine.

## Other tests

- **Hydro–pneumatic (§345.6):** meet §345.5; liquid-filled part within §345.4.2 limits.
- **Initial service (§345.7):** Category D only; service fluid; stepwise to operating pressure; examine at operating pressure.
- **Sensitive (§345.8):** Bubble Test – Direct Pressure (Section V Art. 10 App. I) or a method with sensitivity ≥ 10<sup>−3</sup> std mL/s; test pressure at least the lesser of 15 psi (105 kPa) or 25 % of design pressure.
- **Alternative (§345.9):** untested welds 100% RT or UT, flexibility analysis, sensitive leak test.

<div class="verify"><b>Edition note:</b> B31.3-2024 (the edition on the 2027 Effectivity Sheet) caps pneumatic test pressure at 1.33P; many older study aids show only "1.1P". Answer per the 2024 edition.</div>

<div class="tip"><b>Summary:</b> hydro P<sub>T</sub> = 1.5P·S<sub>T</sub>/S; pneumatic 1.1P to 1.33P, relief ≤ 110 %; hold ≥ 10 min, examine at ≥ design pressure; gauges 1.5–4×, calibrated within 12 months; test after heat treatment; vessel combo when vessel test ≥ 77 %.</div>
:::
