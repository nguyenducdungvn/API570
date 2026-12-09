---
id: M3.2
title_vi: Hàn sửa chữa, hot tap, PWHT và thử áp sau sửa
title_en: Repair welding, hot tapping, PWHT and post-repair testing
bok: II · IV (API 570 §8.2)
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §8.2.1–8.2.8, Table 3 | API 2201 | API 577 | ASME PCC-2 Art. 5.1 | WRC 412
objectives_vi: Biết yêu cầu về quy trình hàn, thợ hàn, hồ sơ và hot tap | Nêu điều kiện PWHT cục bộ | Phân biệt hai phương án thay PWHT (gia nhiệt và đắp có kiểm soát) | Biết khi nào phải thử áp sau sửa và điều kiện cho mối hàn khép kín không thử áp
objectives_en: Know requirements for procedures, welders, records and hot tapping | State conditions for local PWHT | Distinguish the two alternatives to PWHT (preheat and controlled deposition) | Know when pressure testing follows repair and the conditions for untested closure welds
terms: hàn trên ống đang vận hành = in-service (hot) welding | khoan nóng = hot tapping | xử lý nhiệt cục bộ = local PWHT | đắp có kiểm soát = controlled-deposition welding | hàn hạt ram = temper-bead welding | nhiệt độ giữa lớp = interpass temperature | hydro khuếch tán = diffusible hydrogen | sấy khử hydro = hydrogen bake-out | mối hàn khép kín = final closure weld | cặp nhiệt = thermocouple
---
::: dd
## Hàn và hot tap

- Hàn sửa, hàn cải tạo theo **nguyên tắc B31.3** (hoặc code chế tạo ban đầu).
- Hàn trên ống **đang vận hành** theo **API 2201**. Với **hot tap**, inspector dùng tối thiểu **"Suggested Hot Tap Checklist"** của API 2201.
- Tổ chức sửa chữa dùng thợ hàn và quy trình hàn **đã chứng nhận** theo B31.3 (hoặc code ban đầu), lưu hồ sơ WPS và chứng chỉ thợ, và đưa cho inspector xem **trước khi hàn**.

## Gia nhiệt và PWHT

- Gia nhiệt theo code và WPS. Gia nhiệt **không thay được** biện pháp chống **nứt do môi trường**.
- Ống ban đầu phải PWHT thì sửa chữa có hàn chịu áp thường cũng phải PWHT.
- **PWHT cục bộ** thay cho PWHT cả vòng 360° được phép nếu:
  - piping engineer xem xét và lập quy trình;
  - gia nhiệt **300 °F (150 °C)** trở lên trong khi hàn;
  - nhiệt độ PWHT được giữ trong khoảng **ít nhất 2 lần chiều dày** tính từ mối hàn, đo bằng **ít nhất 2 cặp nhiệt**;
  - gia nhiệt có kiểm soát cả các nhánh, chi tiết gắn trong vùng;
  - PWHT này để **đúng code**, không phải để chống nứt do môi trường.

## Hai cách thay PWHT

Piping engineer phải xem xét luyện kim trước (lý do PWHT ban đầu, nứt ăn mòn ứng suất, ăn mòn hydro nhiệt độ cao, dão…).

| | Phương pháp gia nhiệt | Đắp có kiểm soát |
|---|---|---|
| Thử dai va đập | **Không** cần | **Cần** (khi code yêu cầu) |
| Vật liệu | **P-No. 1** nhóm 1, 2, 3; **P-No. 3** nhóm 1, 2 (trừ thép Mn-Mo) | **P-No. 1, 3, 4** |
| Quá trình hàn | SMAW, GMAW, GTAW, FCAW | SMAW, GMAW, FCAW, GTAW |
| Nhiệt độ | Gia nhiệt **≥ 300 °F**, giữa lớp **≤ 600 °F** | Theo PQR |
| Vùng gia nhiệt | Mỗi bên **4 in hoặc 4 lần chiều dày** (lấy lớn hơn) | Như vậy |
| Đặc biệt | Ví dụ: hàn kín, đắp chỗ mỏng, hàn tai đỡ | Que hydro **H8** trở xuống, khí bảo vệ điểm sương ≤ −60 °F, kỹ thuật hạt ram; SMAW: giữ **500 ± 50 °F trong 2 giờ** (bỏ được nếu dùng que H4); mài phẳng lớp hạt ram cuối |

## Thiết kế, vật liệu, NDE

- Mối hàn giáp mối phải **ngấu hoàn toàn**.
- **Miếng vá hàn góc** do piping engineer thiết kế, có góc **bo tròn**.
- Vật liệu sửa: **hàn được**, đúng code, **tương thích** vật liệu gốc. Lưu ý nguy cơ **nứt giòn** ở thép A105, A106, A234 WPB dù được miễn thử dai tới −20 °F (thử thuỷ lực, tự làm lạnh, xả áp khí hoá lỏng).
- NDE nghiệm thu theo code và quy định của chủ sở hữu; theo API 577; phương pháp theo ASME Section V.

## Thử áp sau sửa

- Thử áp theo §5.11 **nếu thực tế làm được và inspector thấy cần**. **Cải tạo** và **sửa chữa lớn** thường phải thử.
- Không thử được thì dùng **NDE thay thế**, sau khi tham vấn **inspector và piping engineer**.
- Ống bọc cách nhiệt: không cần bóc hết cách nhiệt, có thể **giữ áp lâu hơn** và theo dõi đồng hồ nếu rủi ro rò chấp nhận được.

**Mối hàn khép kín không thử áp** (nối đoạn mới vào hệ cũ), phải thoả **tất cả**:
1. Đoạn mới đã thử áp và kiểm tra theo code (hoặc NDE nếu không thử được).
2. Mối khép kín: hai chi tiết **cùng đường kính, cùng chiều dày**, thẳng trục (không vát xiên), vật liệu tương đương. Được dùng **mặt bích trượt** tới **Class 150 và 500 °F**; **hàn lồng** cho **NPS ≤ 2**, tới **500 °F**, khe hở **1/16 in**, ít nhất **2 lớp**.
3. Mối giáp mối khép kín: **RT 100 %** hoặc **UT góc**.
4. **MT hoặc PT** mối hoàn chỉnh (giáp mối và hàn góc).

Dùng UT góc cho mối khép kín không thử áp thì người làm UT phải được **chứng nhận trong ngành** theo chỉ định của chủ sở hữu.

<div class="trap"><b>Đề hay hỏi:</b> phương pháp gia nhiệt (300 °F, giữa lớp 600 °F, không cần thử dai, chỉ P-No. 1 và 3) khác đắp có kiểm soát (cần thử dai, P-No. 1, 3, 4, que H8); PWHT cục bộ giữ nhiệt độ trong 2 lần chiều dày và ít nhất 2 cặp nhiệt; mặt bích trượt cho mối khép kín chỉ tới Class 150 và 500 °F.</div>

<div class="tip"><b>Ghi nhớ:</b> "Gia nhiệt thay PWHT: 300 lên, 600 xuống, 4 in hoặc 4t, P1 và P3. Đắp kiểm soát: có thử dai, P1-P3-P4, H8, 500 °F 2 giờ. Khép kín không thử: RT/UT + MT/PT."</div>
:::
::: cm
## Tổng quát, quy trình và hồ sơ (§8.2.1, §8.2.2)

- Mọi hàn sửa chữa, cải tạo theo **nguyên tắc ASME B31.3** hoặc code chế tạo ban đầu.
- Hàn trên chi tiết **đang vận hành** theo **API 2201**. Inspector dùng tối thiểu **"Suggested Hot Tap Checklist"** của API 2201 khi hot tap. Xem API 577.
- Tổ chức sửa chữa dùng **thợ hàn và quy trình hàn đã chứng nhận** theo B31.3 hoặc code ban đầu, **lưu hồ sơ** WPS và chứng chỉ thợ, sẵn sàng cho inspector **trước khi bắt đầu hàn**.

## Gia nhiệt và PWHT (§8.2.3)

- §8.2.3.2: nhiệt độ gia nhiệt theo code và WPS đã chứng nhận; ngoại lệ cho sửa tạm do piping engineer phê duyệt. **Ghi chú:** gia nhiệt đơn thuần không được coi là phương án thay cho phòng ngừa **nứt do môi trường**. Ống làm bằng thép ban đầu cần PWHT thường được PWHT khi sửa, cải tạo có hàn chịu áp.
- §8.2.3.3: PWHT theo B31.3 hoặc code ban đầu; xem §8.2.4 cho phương án thay. Ngoại lệ cho sửa tạm do piping engineer phê duyệt, theo ASME PCC-2. **PWHT cục bộ** thay cho vành 360° trên sửa chữa cục bộ, mọi vật liệu, nếu:
  - piping engineer xem xét ứng dụng và lập quy trình;
  - xét chiều dày, gradient nhiệt, tính chất vật liệu, thay đổi do PWHT, nhu cầu ngấu hoàn toàn, kiểm tra bề mặt và thể tích sau PWHT, biến dạng do nung cục bộ vùng bị ràng buộc;
  - duy trì gia nhiệt **150 °C (300 °F)** trở lên khi hàn;
  - nhiệt độ PWHT giữ trong khoảng **không nhỏ hơn 2 lần chiều dày** kim loại gốc tính từ mối hàn, theo dõi bằng **tối thiểu 2 cặp nhiệt**;
  - gia nhiệt có kiểm soát cho nhánh và chi tiết gắn trong vùng PWHT;
  - PWHT thực hiện để **tuân thủ code**, không để chống nứt do môi trường.

## Phương án thay PWHT (§8.2.4)

- §8.2.4.1: PWHT toàn phần có thể có hại. Trước khi dùng phương án thay, **piping engineer** phải đảm bảo phù hợp qua **đánh giá luyện kim**: lý do PWHT ban đầu, nhạy nứt ăn mòn ứng suất, ứng suất tại mối hàn, nhạy HTHA, dão… Được dùng **hệ số mối hàn ban đầu** nếu còn hợp lệ.
- §8.2.4.2 **Phương pháp gia nhiệt (không cần thử dai)**:
  - vật liệu: **P-No. 1 Gr. 1, 2, 3** và **P-No. 3 Gr. 1, 2** (trừ thép Mn-Mo trong Gr. 2);
  - quá trình: **SMAW, GMAW, GTAW, FCAW**;
  - quy trình và thợ chứng nhận theo code ban đầu, nhưng **bỏ PWHT** mẫu thử chứng nhận;
  - gia nhiệt tối thiểu **150 °C (300 °F)** khi hàn, kiểm tra trên **100 mm (4 in) hoặc 4 lần chiều dày** (lấy lớn hơn) mỗi bên rãnh; nhiệt độ **giữa lớp tối đa 315 °C (600 °F)**; mối hàn không ngấu hết chiều dày thì vùng là 4 in hoặc **4 lần chiều sâu mối hàn sửa**;
  - cần tham vấn piping engineer về nứt do môi trường và độ dai;
  - ví dụ áp dụng: **hàn kín**, **đắp kim loại chỗ mỏng**, **hàn tai đỡ**.
- §8.2.4.3 **Phương pháp đắp có kiểm soát (cần thử dai)**:
  - thử dai (như B31.3 §323) khi code ban đầu hoặc code áp dụng yêu cầu thử va đập;
  - vật liệu: **P-No. 1, P-No. 3, P-No. 4**;
  - quá trình: SMAW, GMAW, FCAW, GTAW;
  - WPS chứng nhận riêng cho từng ứng dụng; chiều dày mẫu theo **Table 3**; vật liệu mẫu cùng mác, cấp, trạng thái nhiệt luyện; mác cũ không còn thì không được bền thấp hơn hay **C > 0,35 %**;
  - PQR đủ thử để xác định độ dai mối hàn và HAZ ở trạng thái hàn tại MDMT; nếu cần giới hạn độ cứng (NACE SP0472, MR0103) thì thêm thử độ cứng;
  - WPS thêm: biến số thiết yếu bổ sung QW-250; năng lượng đường hàn mỗi lớp ≤ PQR; gia nhiệt ≥ PQR; giữa lớp ≤ PQR; vùng gia nhiệt 4 in hoặc 4t; que, dây có ký hiệu hydro khuếch tán **H8 trở xuống**; khí bảo vệ điểm sương **≤ −50 °C (−60 °F)**; bề mặt khô, sạch; kỹ thuật **đắp có kiểm soát, hạt ram hoặc nửa hạt**; với SMAW, không để nguội dưới nhiệt độ gia nhiệt, rồi nâng lên **260 ± 30 °C (500 ± 50 °F) tối thiểu 2 giờ** (bỏ được với que **H4**); sau khi nguội, **mài phẳng** lớp gia cường hạt ram cuối.
  - Tham khảo **WRC 412**.

**Table 3:** rãnh thử sâu t chứng nhận rãnh sửa sâu < t; mẫu dày T < 2 in chứng nhận kim loại gốc < T; T ≥ 2 in chứng nhận từ 2 in tới không giới hạn.

## Thiết kế, vật liệu, NDE (§8.2.5–8.2.7)

- Mối giáp mối **ngấu hoàn toàn**. Mối nối và chi tiết thay thiết kế theo nguyên tắc code. Thiết kế bao tạm do piping engineer phê duyệt.
- **Miếng vá hàn góc** do piping engineer thiết kế (hiệu suất mối hàn, ăn mòn khe), đặt ngoài ống theo §8.1.4.1, và hoặc có độ bền tương đương lỗ mở được gia cường, hoặc hấp thụ biến dạng màng (không vượt ứng suất màng, không vượt ứng suất mối hàn góc, **góc bo tròn**).
- Nhiệt độ thiết kế của các chi tiết có thể khác nhau; xét nhiệt độ lưu chất, môi trường, môi chất nung/làm mát, cách nhiệt.
- §8.2.6: vật liệu **hàn được**, đúng code, tương thích vật liệu gốc (xác minh vật liệu §5.12). Cảnh báo **nứt giòn** ở vật liệu A105, A106, A234 WPB được miễn thử dai tới −20 °F, nhất là khi thử thuỷ lực, vận hành tới −20 °F, **tự làm lạnh**, xả áp khí hydrocacbon nhẹ.
- §8.2.7: nghiệm thu gồm NDE theo code và quy định chủ sở hữu; theo API 577; kiểm tra bề mặt, thể tích theo ASME BPVC Section V.

## Thử áp (§8.2.8)

- Sau khi hàn, thử áp theo §5.11 **nếu thực tế và inspector thấy cần**. **Thường bắt buộc** sau **cải tạo và sửa chữa lớn** (xem PCC-2 Art. 5.1). Không cần hoặc không thực tế thì dùng **NDE thay**, chỉ sau khi tham vấn **inspector và piping engineer**.
- Ống cách nhiệt có sẵn: không cần bóc cách nhiệt mọi mối hàn; **giữ áp lâu hơn** và theo dõi đồng hồ được thay khi rủi ro rò dưới cách nhiệt chấp nhận được.
- **Mối hàn khép kín** không thử áp được, phải thoả **tất cả**:
  1. đoạn ống mới, thay thế được thử áp và kiểm tra theo code, hoặc nếu không thực tế thì NDE theo inspector chỉ định;
  2. mối khép kín giữa ống, chi tiết **cùng đường kính và chiều dày**, **thẳng trục** (không cắt vát), vật liệu tương đương; được dùng **mặt bích trượt** tới **Class 150 và 260 °C (500 °F)**; **phụ kiện hàn lồng** cỡ **NPS 2 trở xuống**, tới **500 °F**, dùng miếng đệm tạo khe tối thiểu **1,6 mm (1/16 in)**, tối thiểu **hai lớp hàn**;
  3. mối giáp mối khép kín: **RT 100 %** hoặc **UT góc** với tiêu chí chấp nhận phù hợp;
  4. **MT hoặc PT** mối hàn hoàn chỉnh, cả giáp mối và hàn góc.
- Dùng UT góc: chủ sở hữu chỉ định **người làm UT góc được chứng nhận trong ngành** cho mối khép kín không thử áp và cho mối sửa do piping engineer hoặc inspector chỉ ra.

<div class="tip"><b>Tóm tắt:</b> API 2201 cho hàn khi đang chạy và hot tap. PWHT cục bộ: quy trình của piping engineer, gia nhiệt ≥ 300 °F, giữ nhiệt trong 2t, ≥ 2 cặp nhiệt. Thay PWHT: gia nhiệt (P1/P3, 300/600 °F, không thử dai) hoặc đắp có kiểm soát (P1/P3/P4, thử dai, H8, 500 °F × 2 h). Thử áp sau cải tạo, sửa lớn; mối khép kín không thử: RT/UT + MT/PT.</div>
:::
::: en
## General, procedures and records (§8.2.1, §8.2.2)

Repair and alteration welding follows the **principles of ASME B31.3** or the original code. Welding on in-service components follows **API 2201**; the inspector uses at least the API 2201 **"Suggested Hot Tap Checklist"**. Welders and procedures are **qualified** per B31.3 or the original code; records are available to the inspector **before welding starts**.

## Preheat and PWHT (§8.2.3)

- Preheat per code and qualified WPS; preheat alone is not an alternative to **environmental cracking** prevention. Steels originally requiring PWHT are normally PWHT'd after pressure-retaining repair welds.
- **Local PWHT** in lieu of 360° banding is allowed when: the piping engineer reviews and develops a procedure; preheat **300 °F (150 °C)** or higher is maintained while welding; PWHT temperature is held for at least **two times the base metal thickness** from the weld, monitored by **at least two thermocouples**; branches and attachments in the zone get controlled heat; PWHT is for **code compliance**, not environmental cracking resistance.

## Alternatives to PWHT (§8.2.4)

- A **metallurgical review** by the piping engineer is required first.
- **Preheating method** (no notch toughness testing): **P-No. 1 Gr. 1, 2, 3** and **P-No. 3 Gr. 1, 2** (excluding Mn-Mo); SMAW, GMAW, GTAW, FCAW; PQR coupon PWHT omitted; preheat **≥ 300 °F**, checked **4 in. or 4t** (greater) each side; **interpass ≤ 600 °F**. Examples: seal welds, weld build-up of thin areas, support clips.
- **Controlled-deposition method** (notch toughness testing when impact tests are required): **P-Nos. 1, 3 and 4**; SMAW, GMAW, FCAW, GTAW; WPS qualified per application (Table 3); QW-250 supplementary essential variables; heat input ≤ PQR, preheat ≥ PQR, interpass ≤ PQR; fillers **H8 or lower**; shielding gas dew point **≤ −60 °F**; controlled-deposition, temper-bead or half-bead technique; for SMAW hold **500 ± 50 °F for 2 h** (omit with **H4** fillers); grind the final temper-bead layer flush. See WRC 412.

## Design, materials, NDE (§8.2.5–8.2.7)

Full-penetration butt welds; fillet-welded patches designed by the piping engineer with **rounded corners**; materials of known weldable quality and compatible with the original; beware **brittle fracture** of A105, A106 and A234 WPB exempted to −20 °F (hydrotest, autorefrigeration, LHC depressuring). NDE per code, owner specification and API 577; methods per ASME Section V.

## Pressure testing (§8.2.8)

- Test per §5.11 **if practical and deemed necessary by the inspector**; **normally required after alterations and major repairs**. NDE may substitute only after consulting the **inspector and piping engineer**. Insulated lines: longer hold with gauge observation may replace insulation stripping.
- Untested **final closure welds** require all of: new section tested or NDE'd; closure between equal diameter and thickness, axially aligned, equivalent materials; **slip-on flanges up to Class 150 and 500 °F**; **socket welds NPS 2 and smaller up to 500 °F**, 1/16 in. gap, minimum two passes; butt closure **100 % RT or angle beam UT**; **MT or PT** of the completed weld. Angle beam UT by **industry-qualified examiners**.

<div class="tip"><b>Summary:</b> API 2201 for hot work and hot taps. Local PWHT: engineer's procedure, ≥ 300 °F preheat, 2t hold zone, ≥ 2 thermocouples. Alternatives: preheat method (P1/P3, 300/600 °F, no toughness test) or controlled deposition (P1/P3/P4, toughness test, H8, 500 °F × 2 h). Pressure test after alterations and major repairs; untested closure welds need RT/UT plus MT/PT.</div>
:::
