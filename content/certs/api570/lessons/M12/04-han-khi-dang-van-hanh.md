---
id: M12.4
title_vi: Hàn lên đường ống và thiết bị thép cacbon đang vận hành (Art. 210)
title_en: In-service welding onto carbon steel pressure components or pipelines (Article 210)
bok: V (PCC-2)
status: reviewed
updated: 2026-12-10
refs: ASME PCC-2–2022, Article 210 (210-1 tới 210-6, Table 210-4.2.1-1, Mandatory Appendix 210-1) | API RP 2201 | API 570 §8.1.8 (khoan nóng) | API Std 1104 | ASME BPVC Section IX QW-409.1, QW-432 | AWS B4.0 | ASTM E3, E384
objectives_vi: Nắm hai mối lo chính khi hàn đang vận hành: cháy thủng và nứt hydro, cùng cách cân bằng | Biết giới hạn của Art. 210 (chỉ thép cacbon, đánh giá môi chất, áp, lưu lượng, PWHT) | Phân biệt ba loại mối hàn đang vận hành | Biết biến số thiết yếu riêng (tốc độ nguội, đương lượng cacbon, nhiệt đầu vào...) và thử chứng nhận (macro, độ cứng, nick-break, uốn) | Kiểm tra sau hàn và thời gian chờ
objectives_en: Understand burn-through and hydrogen cracking and how to balance them | Know the limits of Article 210 | Distinguish the three in-service weld types | Know the in-service essential variables and qualification tests | Examine welds and apply the waiting time
terms: hàn khi đang vận hành = in-service welding | cháy thủng = burn-through (blowout) | nứt hydro = hydrogen cracking | khả năng làm nguội = cooling potential | đương lượng cacbon = carbon equivalent (CE) | mối hàn góc khi vận hành = in-service fillet weld | mối hàn gắn nhánh khi vận hành = in-service attachment weld | đắp kim loại khi vận hành = in-service weld metal buildup | nhiệt đầu vào = heat input | nung khử hydro sau hàn = postweld bakeout | thử bẻ gãy có khía = nick-break test | thử uốn mặt = face bend | vùng HAZ hạt thô = coarse-grained HAZ | khoan nóng = hot tapping
---
::: dd
## Hàn khi đang vận hành là gì (210-1)

- Hàn lên thiết bị, ống **vẫn đang vận hành**: môi chất **có hoặc không** có áp, **có hoặc không** chảy, nhưng **ảnh hưởng tới tốc độ nguội** của mối hàn. Dùng cùng **Part 2** hoặc bộ luật khác.
- **Mối lo 1: cháy thủng (burn-through, blowout).** Kim loại chưa nóng chảy dưới vũng hàn **không giữ nổi áp**, môi chất phụt ra.
  - Hàn được lên thành mỏng (ví dụ **≤ 4,8 mm (0,188 in.)**) nếu có biện pháp: **kiểm soát nhiệt đầu vào, độ ngấu**, dùng **que nhỏ** (ví dụ **2,4 mm (0,094 in.)**) khi thành **< 6,4 mm (0,250 in.)**.
  - Lên kế hoạch an toàn, ứng phó cháy thủng theo quy định công ty, **API RP 2201**.
- **Mối lo 2: nứt hydro.** Cần đủ **3 điều kiện cùng lúc**: **ứng suất kéo**, **hydro** trong mối hàn, **tổ chức tế vi dễ nứt** (độ cứng cao). **Bỏ hoặc giảm một điều kiện dưới ngưỡng thì không nứt.**
  - Ứng suất kéo: **luôn có** (co ngót khi nguội).
  - Hydro: không bỏ được nhưng giảm bằng **quá trình hydro thấp**, ví dụ SMAW que **EXX18, EXX15**.
  - Tổ chức dễ nứt: do **đương lượng cacbon** và **tốc độ nguội**. Hàn khi vận hành **nguội nhanh** vì môi chất rút nhiệt → nguy cơ cao.
  - Cách giảm: quy trình **nhiệt đầu vào đủ cao**, **trình tự đắp riêng** (lớp ủ), hoặc **thay đổi điều kiện vận hành**. Gia nhiệt sơ bộ **khó** vì môi chất làm nguội, nhất là thành mỏng.
- **Cân bằng:** thành mỏng cần **giảm nhiệt** chống cháy thủng nhưng nhiệt thấp lại **dễ nứt hydro**. Khi nhiệt tối đa chống cháy thủng **thấp hơn** nhiệt tối thiểu chống nứt → biện pháp khác, ví dụ **trình tự lớp ủ**.

## Giới hạn (210-2)

- Chỉ cho **hàn**; các khâu khác của cải tạo (ví dụ **khoan nóng** sau khi hàn) theo bộ luật khác, ví dụ **API RP 2201**.
- **Chỉ thép cacbon.** **Không** áp dụng cho **thép không gỉ, thép hợp kim (Cr-Mo), kim loại màu**.
- **Môi chất:** chủ sở hữu **phải đánh giá** ảnh hưởng (cháy, nổ, tăng ăn mòn, giòn); chỉ hàn khi **không có rủi ro đáng kể** về suy giảm luyện kim hay phản ứng hoá học do kim loại nóng.
- **Áp vận hành:** giảm áp **có thể không cần về mặt hàn** nhưng có thể cần cho **an toàn thợ hàn** nếu cháy thủng.
- **Lưu lượng:** **tăng** lưu lượng → tăng nguy cơ **nứt hydro**; **giảm** lưu lượng → tăng nguy cơ **cháy thủng**. Xử lý **trước khi hàn**.
- **PWHT** khi đang vận hành **khó**; nếu bắt buộc, chủ sở hữu giải quyết mọi lo ngại; không an toàn được → **chọn cách sửa khác**.

## Thiết kế: ba loại mối hàn (210-3)

| Loại | Dùng để | Thiết kế |
|---|---|---|
| **Fillet weld** (mối hàn góc) | gắn vật liệu thêm để **gia cường** (ống bọc toàn chu vi, miếng vá) hoặc phụ kiện khoan nóng | theo bộ luật |
| **Attachment weld** (gắn nhánh) | **cải tạo**, thường **mối hàn rãnh** | đủ gia cường theo bộ luật thì thôi, không đủ thì **thêm gia cường** |
| **Weld metal buildup** (đắp kim loại) | đắp lên vùng **mỏng** do ăn mòn, xói | theo bộ luật |

## Chứng nhận quy trình (210-4.1)

- Kỹ sư hàn hoặc thanh tra hàn **có thể chấp thuận** WPS theo bộ luật xây dựng mới; nhưng WPS **phải xét cháy thủng và nứt hydro**. Khi yêu cầu → chứng nhận theo **Phụ lục bắt buộc 210-1** và thử ở **210-4.2**.
- **Cảnh báo:** vật liệu **CE cao** (ví dụ **> 0,45**) hoặc **nguội nhanh** → biện pháp đặc biệt (lớp ủ, gia nhiệt).
- **Biến số thiết yếu riêng** (cộng với biến số của bộ luật):
  - **Loại mối hàn:** 3 loại chứng nhận **riêng**.
  - **Khả năng làm nguội (cooling potential):** ví dụ **thời gian nguội 800 → 500 °C** hoặc tốc độ nguội ở **540 °C (1 000 °F)**. Thực tế **cao hơn** lúc chứng nhận → **chứng nhận lại**. Chiều dày thành **không** là biến số thiết yếu nhưng liên quan trực tiếp tới khả năng làm nguội.
  - **Đương lượng cacbon:** **CE = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15** (% khối lượng), tính riêng cho ống đang vận hành và vật liệu thứ hai (ống bọc, nhánh). Chứng nhận trên CE cao → dùng được cho CE thấp hơn (cùng khả năng làm nguội). Chứng nhận trên CE thấp → dùng cho CE cao hơn **chỉ khi** khả năng làm nguội thực tế **thấp hơn** và không tăng nguy cơ nứt.
  - **Quá trình hàn** đổi → chứng nhận lại. **Vật liệu hàn:** tăng **hydro khuếch tán** hoặc đổi loại que (**QW-432**) → chứng nhận lại.
  - **Nhiệt đầu vào** (tính theo **QW-409.1**): đổi dải → chứng nhận lại; **tăng** vượt dải → đánh giá **cháy thủng**; **giảm** dưới dải → chứng nhận lại để đánh giá **nứt hydro**.
  - **Dòng hàn** đổi dải; **giảm nhiệt độ hoặc thời gian** nung sau hàn, gia nhiệt sơ bộ; **đổi** nung khử hydro; **đổi vị trí hoặc trình tự đường hàn** bề mặt → đều chứng nhận lại.

## Thử chứng nhận (210-4.2)

- Cháy thủng: đánh giá bằng **thí nghiệm hoặc mô phỏng máy tính**. Nứt hydro: bằng **thử phá huỷ và không phá huỷ**.
- **Số mẫu (Table 210-4.2.1-1):** cho mỗi loại và mỗi dải chiều dày (≤ hoặc > **12,7 mm (0,500 in.)**): **4 nick-break, 4 uốn mặt (hoặc uốn cạnh cho đắp), 2 kim tương (macro), 2 độ cứng** (bảng có vài ô khác, cần kiểm chứng). Mẫu cắt **bằng cơ khí, không dùng nhiệt**.
- **Macro:** **ngấu hoàn toàn**, **không nứt**, cháy chân **≤ min(0,8 mm (1/32 in.), 10 % chiều dày thành)**, chân hàn góc **≥ kích thước trong WPS**.
- **Độ cứng:** **≥ 5 vết Vickers, tải 10 kg** ở **HAZ hạt thô** tại **chân mối hàn** (vết cách đường nóng chảy 0,2 mm, cách nhau 0,6 mm).
- **Nick-break:** ngấu hoàn toàn; **một rỗ khí ≤ 1,6 mm (1/16 in.)**, tổng diện tích rỗ **≤ 2 %** mặt gãy; xỉ sâu **≤ 0,8 mm**, dài **≤ min(3,2 mm, ½ chiều dày)**, các xỉ cách nhau **≥ 12,7 mm**; "mắt cá" (fisheye) **không** là lý do loại.
- **Uốn mặt/cạnh:** uốn hình chữ **U**; **không nứt hay khuyết tật > min(3,2 mm (1/8 in.), ½ chiều dày)**; vết nứt **từ mép mẫu < 6,4 mm (1/4 in.)** không loại trừ khi có khuyết tật rõ.
- Vị trí mẫu: **chia đều quanh chu vi**; mối hàn nhánh lấy cả ở **"háng" (crotch)** và **"yên" (saddle)**.
- **Phụ lục 210-1:** mẫu chứng nhận phải **dễ nứt hơn** ngoài hiện trường: dùng **thép CE cao hơn** và/hoặc **làm nguội mạnh hơn**; thường dùng **nước chảy** bên trong (làm nguội nhanh nhất, có thể **quá khắt khe** tới mức không chứng nhận được). Hàn mối dọc ống bọc **trước** mối góc. Duy trì làm nguội tới khi cả cụm **cân bằng nhiệt**. Đắp kim loại: thường **gia công bớt thành** để mô phỏng ăn mòn, đánh giá cháy thủng trước khi làm ngoài hiện trường.
- **Thợ hàn (210-4.3):** chứng minh hàn **không tạo tổ chức dễ nứt và không cháy thủng**: hàn thành công một mối thực tế hoặc thi theo Phụ lục 210-1.

## Kiểm tra và thử (210-5, 210-6)

- NDE **sau khi hàn xong**, phương pháp theo bộ luật nhưng **phải phát hiện được nứt hydro**. Sửa khuyết tật do vận hành → dùng **chính phương pháp đã phát hiện** để xác nhận đã loại bỏ. Nhiệt độ vận hành cao → **quy trình NDE đặc biệt**.
- **Thời gian chờ:** khi lo nứt hydro, kiểm **24 h tới 72 h** sau khi hàn xong. (So sánh: Art. 206 ống bọc nêu 24 h, 48 h cho hàn khi vận hành nguy cơ hydro cao.)
- **Thử:** theo bộ luật. Thử thủy lực phụ kiện **khoan nóng** → xét nhiệt độ ống để **nước thử không hoá hơi**.

<div class="sim" data-sim="pcc2-calc"></div>

<div class="trap"><b>Bẫy:</b> (1) Hai mối lo: <b>cháy thủng</b> và <b>nứt hydro</b>. (2) Nứt hydro cần đủ <b>3 điều kiện</b>: ứng suất kéo, hydro, tổ chức dễ nứt. (3) Que <b>2,4 mm</b> khi thành <b>< 6,4 mm</b>. (4) Art. 210 <b>chỉ thép cacbon</b>. (5) <b>Tăng lưu lượng</b> → nứt hydro; <b>giảm lưu lượng</b> → cháy thủng. (6) CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15; cảnh báo khi <b>> 0,45</b>. (7) Chiều dày thành <b>không</b> là biến số thiết yếu, khả năng làm nguội thì <b>có</b>. (8) Giảm nhiệt đầu vào dưới dải → <b>chứng nhận lại</b> (nứt); tăng → đánh giá <b>cháy thủng</b>. (9) Độ cứng: ≥ <b>5 vết HV10</b> ở HAZ hạt thô. (10) Kiểm <b>24–72 h</b> sau hàn.</div>
:::

::: cm
## Article 210

Hàn lên thiết bị, ống đang vận hành (môi chất ảnh hưởng tốc độ nguội). Hai mối lo: cháy thủng (thành ≤ 4,8 mm hàn được nếu kiểm soát nhiệt; que 2,4 mm khi < 6,4 mm; ứng phó theo API RP 2201) và nứt hydro (cần đủ ứng suất kéo, hydro, tổ chức dễ nứt; giảm hydro bằng que EXX18/EXX15; nguội nhanh do môi chất; dùng nhiệt đầu vào đủ, trình tự lớp ủ; gia nhiệt khó). Phải cân bằng hai nguy cơ.

Giới hạn: chỉ thép cacbon; khoan nóng theo API RP 2201; chủ sở hữu đánh giá môi chất (cháy, nổ, ăn mòn, giòn); giảm áp vì an toàn thợ; tăng lưu lượng tăng nứt, giảm lưu lượng tăng cháy thủng; PWHT khó, không an toàn thì sửa cách khác.

Ba loại mối hàn chứng nhận riêng: góc (ống bọc, miếng vá, phụ kiện khoan nóng), gắn nhánh (rãnh; không đủ gia cường thì thêm), đắp kim loại. Biến số thiết yếu riêng: khả năng làm nguội (t8/5 hoặc tốc độ ở 540 °C; tăng thì chứng nhận lại), CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15, quá trình, hydro khuếch tán/loại que (QW-432), dải nhiệt đầu vào (QW-409.1; tăng đánh giá cháy thủng, giảm chứng nhận lại), dòng hàn, gia nhiệt/nung sau hàn, khử hydro, vị trí và trình tự đường hàn. Thử: macro (ngấu, không nứt, cháy chân ≤ min(0,8 mm; 10 % t)), độ cứng ≥ 5 vết HV10 ở HAZ hạt thô, nick-break (rỗ ≤ 1,6 mm, tổng ≤ 2 %), uốn (khuyết tật ≤ min(3,2 mm; t/2)). Mẫu chứng nhận phải khắt khe hơn thực tế (CE cao, nước chảy). Thợ hàn chứng minh được. NDE phát hiện được nứt hydro, sau 24–72 h; thử thủy lực khoan nóng chú ý hoá hơi.
:::

::: en
## Article 210: In-service welding

Covers welding onto carbon steel components whose contents affect weld cooling. Two concerns: burn-through (thin walls such as 4.8 mm can be welded with controlled heat input; use small electrodes such as 2.4 mm below 6.4 mm wall; plan contingencies per API RP 2201) and hydrogen cracking, which needs tensile stress, hydrogen and a susceptible microstructure together. Low-hydrogen processes (EXX18, EXX15), adequate heat input and temper bead sequences reduce the risk; preheat is hard to apply. The two risks must be balanced.

Limits: carbon steel only (no stainless, Cr-Mo or nonferrous); hot tapping itself per API RP 2201; the owner evaluates contents; pressure reduction mainly protects the welder; higher flow raises hydrogen cracking risk and lower flow raises burn-through risk; PWHT is difficult, otherwise choose another repair.

Fillet, attachment and buildup welds are qualified separately. In-service essential variables: cooling potential, carbon equivalent CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15, process, diffusible hydrogen or electrode type, heat input range (increase: evaluate burn-through; decrease: requalify), current range, preheat and bakeout, bead placement and sequence. Tests: macro (fusion, no cracks, undercut not over the lesser of 0.8 mm or 10 % of wall), at least five HV10 indents in the coarse-grained HAZ, nick-break (single pore ≤ 1.6 mm, total porosity ≤ 2 %), face or side bends. Qualification coupons should be more crack-prone than the field (higher CE, water cooling). Examine after welding with methods able to find hydrogen cracks, 24 to 72 h after welding.
:::
