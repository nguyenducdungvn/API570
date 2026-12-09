---
id: M3.1
title_vi: Sửa chữa và cải tạo đường ống
title_en: Repairs and alterations of piping
bok: IV · V (API 570 §8.1)
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §8.1.1, §8.1.2, §8.1.3, §8.1.4.1, §8.1.4.2, §8.1.5 | ASME PCC-2 | API 577
objectives_vi: Biết nguyên tắc "theo tinh thần B31.3" khi sửa ống đang vận hành | Phân biệt ai uỷ quyền, ai phê duyệt sửa chữa và cải tạo | Nêu điều kiện cho sửa tạm bằng hàn (ống bọc, miếng vá hàn góc) và sửa vĩnh viễn (miếng vá chèn) | Biết các yêu cầu với sửa không hàn và kẹp bơm keo
objectives_en: Apply the "principles of B31.3" approach to in-service repairs | Distinguish authorization and approval for repairs and alterations | State conditions for temporary welded repairs (sleeves, fillet-welded patches) and permanent repairs (insert patches) | Know requirements for nonwelded repairs and leak sealing
terms: sửa chữa = repair | cải tạo = alteration | uỷ quyền = authorization | phê duyệt = approval | điểm dừng kiểm tra = hold point | sửa tạm thời = temporary repair | sửa vĩnh viễn = permanent repair | ống bọc tách đôi = full encirclement split sleeve | hộp bao = box-type enclosure | miếng vá hàn góc = fillet-welded patch | miếng vá chèn = insert (flush) patch | kẹp bu lông = bolted clamp | bơm keo làm kín = leak sealing (pumping)
---
::: dd
## Nguyên tắc chung

Ống đang chạy thì không thể làm "y như mới" theo B31.3 (vật liệu, thử áp, nhiệt luyện có khi không làm được). Vì vậy API 570 nói: theo **nguyên tắc (principles) của B31.3** hoặc code chế tạo ban đầu, **trong chừng mực thực tế**. Chỗ nào B31.3 không theo được thì làm theo **API 570**. Mọi sửa chữa có hàn phải theo **API 577**. Sửa mà làm đổi nhiệt độ hay áp suất thiết kế thì phải làm thêm thủ tục **rerating**.

## Ai cho phép, ai duyệt?

- **Uỷ quyền (authorization):** mọi việc sửa chữa và cải tạo do **tổ chức sửa chữa** đủ điều kiện làm, và phải được **người kiểm tra (inspector) uỷ quyền trước khi bắt đầu**.
  - Với **cải tạo**: inspector chỉ uỷ quyền **sau khi đã hỏi và được kỹ sư đường ống (piping engineer) chấp thuận**.
  - Inspector định ra các **điểm dừng kiểm tra (hold point)**.
  - Với việc sửa nhỏ, lặp lại thường xuyên: inspector có thể uỷ quyền **chung từ trước**, nếu tin vào năng lực tổ chức sửa chữa.
- **Phê duyệt (approval):** phương pháp thiết kế, thi công, vật liệu, quy trình hàn, kiểm tra và thử do **inspector hoặc piping engineer** duyệt. Hàn khi ống **đang vận hành** cần **chủ sở hữu–vận hành** chấp thuận.
- **Vết nứt** sinh ra trong vận hành: chưa được hàn sửa khi chưa hỏi piping engineer để tìm và khắc phục nguyên nhân (rung, chu kỳ nhiệt, giãn nở, nứt do môi trường).
- Inspector **duyệt** công việc ở các điểm dừng và **khi đã xong**.

## Sửa tạm bằng hàn

- **Ống bọc tách đôi hàn kín vòng** hoặc **hộp bao** do **piping engineer thiết kế và duyệt**. Vết nứt **dọc** không được sửa kiểu này trừ khi piping engineer xác định nứt không lan ra khỏi ống bọc.
- **Miếng vá hàn góc** hoặc khớp nối tách đôi: dùng cho chỗ hư **cục bộ** (rỗ, lỗ kim), khi **SMYS của ống không quá 40.000 psi** và **phân tích FFS** cho phép. Vật liệu giống vật liệu gốc (trừ khi piping engineer cho khác).
  - **Không** đặt miếng vá hàn góc **chồng lên** miếng vá hàn góc cũ.
  - Hai miếng vá cạnh nhau: khoảng cách giữa hai chân mối hàn góc **d ≥ 4√(Rt)** (R: bán kính trong, t: chiều dày yêu cầu tối thiểu của miếng vá).
- **Rò nhỏ hoặc mỏng dưới t<sub>min</sub>**: được hàn hộp bao khi ống đang chạy, nếu inspector thấy chỗ hàn còn đủ dày và vật liệu chịu được nhiệt hàn (cẩn thận với dịch vụ **xút**). Rò ở **ống Class 1** hoặc rủi ro cao: piping engineer phải xem trước có làm khi đang chạy được không.
- Sửa tạm nên được thay bằng sửa vĩnh viễn ở **dịp bảo dưỡng kế tiếp**; để lâu hơn phải có piping engineer **duyệt và ghi hồ sơ**.

Ví dụ: ống R = 4 in, t = 0,25 in → d ≥ 4 × √(4 × 0,25) = 4 × 1 = **4 in**.

## Sửa vĩnh viễn

- Mài, khoét **rãnh hàn bỏ hết khuyết tật** rồi đắp đầy kim loại hàn.
- **Đắp hàn** phục hồi chỗ ăn mòn; làm sạch trước khi hàn, NDE sau khi hàn.
- Ngừng được ống thì **cắt bỏ một đoạn** và thay chi tiết đúng code.
- **Miếng vá chèn (bằng mặt):** mối hàn rãnh **ngấu hoàn toàn**; ống **Class 1 và Class 2**: mối hàn **RT hoặc UT 100 %**; miếng vá hình gì cũng được nhưng **góc bo tròn tối thiểu 1 in (25 mm)**.

## Sửa không hàn khi đang chạy

- Kẹp bu lông, quấn composite, quấn kim loại–epoxy… cho chỗ mỏng cục bộ hoặc khuyết tật vòng. Thiết kế phải tính **lực đẩy dọc trục** và **lực bóp** lên ống.
- Đến kỳ dừng máy: **tháo** thiết bị làm kín tạm (quấn dây, kẹp…) và phục hồi ống. Để lâu hơn phải có piping engineer duyệt và ghi hồ sơ.
- Đầu bơm làm kín **ty van** để giảm phát thải (LDAR) **không** coi là sửa tạm.
- **Bơm keo** làm kín: inspector hoặc piping engineer nên xem xét tính tương thích keo, áp suất bơm lên kẹp, keo trôi vào đồng hồ, van an toàn, máy; nguy cơ ăn mòn hoặc nứt bu lông; số lần bơm lại.

<div class="trap"><b>Đề hay hỏi:</b> cải tạo cần piping engineer chấp thuận trước khi inspector uỷ quyền; miếng vá hàn góc chỉ khi SMYS ≤ 40 ksi và có FFS; không vá chồng; miếng vá chèn bo góc ≥ 1 in và RT/UT 100 % cho Class 1 và 2; hàn khi đang chạy cần chủ sở hữu chấp thuận.</div>

<div class="tip"><b>Ghi nhớ:</b> "Inspector uỷ quyền, cải tạo phải hỏi kỹ sư. Vá góc: ≤ 40 ksi, có FFS, không chồng, cách 4√(Rt). Vá chèn: ngấu hết, góc 1 in, Class 1–2 soi 100 %."</div>
:::
::: cm
## Tổng quát (§8.1.1)

- Theo **nguyên tắc** của ASME B31.3 hoặc code chế tạo ban đầu, **trong chừng mực thực tế**, cho sửa chữa trong vận hành. Khi B31.3 không theo được do đặc thù xây mới (mác vật liệu mới, yêu cầu kiểm tra, xử lý nhiệt, thử áp), piping engineer hoặc inspector làm theo API 570 thay vì tuân thủ cứng B31.3. Cụm "principles of ASME B31.3" được dùng thay cho "in accordance with ASME B31.3".
- Nguyên tắc và thực hành của **API 577** áp dụng cho mọi sửa chữa, cải tạo có hàn.
- Sửa chữa làm thay đổi nhiệt độ hoặc áp suất thiết kế thì phải thoả cả yêu cầu **rerating** (§8.3).

## Uỷ quyền (§8.1.2)

- Mọi công việc sửa chữa và cải tạo do **tổ chức sửa chữa** (§4.3.2) thực hiện và được **inspector uỷ quyền trước khi bắt đầu**.
- Uỷ quyền cho **cải tạo** không được cấp nếu chưa **tham vấn và được piping engineer chấp thuận**.
- Inspector chỉ định các **điểm dừng kiểm tra** cần thiết.
- Inspector có thể **uỷ quyền chung trước** cho sửa chữa giới hạn hoặc thường xuyên, khi tin vào năng lực tổ chức sửa chữa.

## Phê duyệt (§8.1.3)

- Mọi phương pháp thiết kế, thi công, vật liệu, quy trình hàn, kiểm tra và thử được **inspector hoặc piping engineer** phê duyệt, tuỳ trường hợp. **Hàn khi đang vận hành** cần **chủ sở hữu–vận hành** phê duyệt.
- Hàn sửa **vết nứt sinh ra trong vận hành** không nên tiến hành khi chưa tham vấn piping engineer để xác định và khắc phục nguyên nhân (rung, chu kỳ nhiệt, giãn nở nhiệt, nứt do môi trường).
- Inspector phê duyệt công việc tại các điểm dừng và khi đã hoàn thành đạt yêu cầu API 570.

## Sửa tạm bằng hàn (§8.1.4.1)

- **Ống bọc tách đôi hàn toàn vòng** hoặc **hộp bao** do **piping engineer thiết kế** đặt lên vùng hư hỏng, ăn mòn (xem ASME PCC-2). **Vết nứt dọc** không sửa cách này trừ khi piping engineer xác định nứt không lan ra từ dưới ống bọc. Thiết kế bao tạm phải được piping engineer phê duyệt.
- Vùng hư hỏng **cục bộ** (rỗ, lỗ kim), **SMYS ≤ 40.000 psi (275.800 kPa)** và **phân tích FFS** chấp nhận: sửa tạm bằng **hàn góc** khớp nối tách đôi hoặc **miếng vá** thiết kế đúng. Vật liệu sửa giống vật liệu gốc trừ khi piping engineer chấp thuận. **Không** đặt miếng vá hàn góc **lên trên** miếng vá hàn góc có sẵn. Miếng vá kề nhau: khoảng cách tối thiểu giữa chân mối hàn góc:

<div class="f">d = 4√(R·t)</div>

d: khoảng cách tối thiểu giữa chân hai mối hàn góc (in); R: bán kính trong (in); t: chiều dày yêu cầu tối thiểu của miếng vá (in).

- **Rò nhỏ và mỏng dưới t<sub>min</sub>**: bao thiết kế đúng có thể hàn lên khi ống đang vận hành, nếu inspector thấy chỗ hàn và vùng ảnh hưởng nhiệt còn đủ dày và chi tiết chịu được hàn mà không hư thêm (ví dụ dịch vụ **xút**). Rò trong **dịch vụ Class 1** hoặc **xếp hạng rủi ro cao** phải được piping engineer xem trước để quyết định có làm an toàn khi đang chạy.
- Sửa tạm **nên** được tháo, thay bằng sửa vĩnh viễn ở **cơ hội bảo dưỡng kế tiếp**; để lâu hơn chỉ khi piping engineer **phê duyệt và ghi hồ sơ**.

## Sửa vĩnh viễn (§8.1.4.2)

- Khoét **rãnh hàn** loại bỏ hoàn toàn khuyết tật, rồi điền đầy kim loại hàn theo §8.2.
- Vùng ăn mòn có thể **phục hồi bằng kim loại hàn** theo §8.2; loại bỏ bề mặt không đều và bẩn trước khi hàn; NDE phù hợp sau khi hàn.
- Nếu ngừng được: **cắt bỏ đoạn trụ** khuyết tật và thay chi tiết đúng code.
- **Miếng vá chèn (bằng mặt)** được dùng nếu: mối hàn rãnh **ngấu hoàn toàn**; với **ống Class 1 và Class 2**, mối hàn **RT hoặc UT 100 %** theo quy trình NDE inspector duyệt; miếng vá hình bất kỳ nhưng **góc bo tròn bán kính tối thiểu 1 in (25 mm)**.

## Sửa không hàn khi đang chạy (§8.1.5)

- Sửa tạm chỗ mỏng cục bộ hoặc khuyết tật dạng đường vòng bằng bao thiết kế đúng (kẹp bu lông, quấn composite phi kim, quấn kim loại–epoxy…). Thiết kế phải kiểm soát **lực đẩy dọc trục** nếu chi tiết bị bao không (hoặc có thể không) đủ chịu, và xét **lực bóp** lên chi tiết.
- Ở kỳ **dừng máy**, thiết bị làm kín tạm (quấn dây, kẹp cơ khí, kể cả trên van) phải được **tháo** và phục hồi tính toàn vẹn. Inspector và/hoặc piping engineer tham gia chọn phương pháp. Để lâu hơn chỉ khi piping engineer phê duyệt và ghi hồ sơ.
- Đầu bơm trên van để làm kín **ty van** chống phát thải (**LDAR**) **không** coi là sửa tạm; tháo hay thay van do chủ sở hữu quyết định.
- Quy trình **bơm chất làm kín** nên được inspector hoặc piping engineer xem xét: tương thích chất làm kín với vật liệu; áp suất bơm lên kẹp (nhất là khi bơm lại) và lực bóp; nguy cơ chất làm kín ảnh hưởng lưu lượng kế, PRD, máy phía sau; rò sau đó ở ren bu lông gây ăn mòn hoặc **nứt ăn mòn ứng suất bu lông**; số lần bơm lại.

<div class="verify"><b>Cần kiểm chứng:</b> công thức d = 4√(Rt) bị mất ký hiệu căn khi chuyển bản Markdown; bài ghi theo dạng công thức quen thuộc của API 570. Đối chiếu bản PDF §8.1.4.1.</div>

<div class="tip"><b>Tóm tắt:</b> inspector uỷ quyền trước khi làm (cải tạo cần piping engineer chấp thuận), định điểm dừng, duyệt khi xong. Sửa tạm: ống bọc, hộp bao do piping engineer thiết kế; vá góc khi SMYS ≤ 40 ksi + FFS, không chồng, cách 4√(Rt). Vĩnh viễn: khoét rãnh, đắp hàn, thay đoạn, vá chèn ngấu hết, góc ≥ 1 in, Class 1–2 RT/UT 100 %.</div>
:::
::: en
## General (§8.1.1)

- Follow the **principles** of ASME B31.3 or the original construction code **to the extent practical** for in-service repairs. Where B31.3 cannot be followed because of new-construction coverage, the piping engineer or inspector is guided by API 570; hence "principles of ASME B31.3" rather than "in accordance with".
- **API 577** principles and practices apply to all welded repairs and modifications.
- A repair that changes design temperature or pressure must also meet **rerating** requirements.

## Authorization (§8.1.2) and approval (§8.1.3)

- All repair and alteration work is done by a **repair organization** (§4.3.2) and **authorized by the inspector before it starts**. **Alteration** authorization requires prior **consultation with and approval by the piping engineer**. The inspector designates **hold points** and may give **prior general authorization** for limited or routine repairs.
- Methods, materials, welding procedures, examination and testing are approved by the **inspector or piping engineer**, as appropriate. **On-stream welding** requires **owner-operator** approval.
- Welding repair of **in-service cracks** should not be attempted without consulting the piping engineer to identify and correct the cause.
- The inspector approves the work at hold points and on satisfactory completion.

## Temporary welded repairs (§8.1.4.1)

- **Full encirclement welded split sleeve** or **box-type enclosure** designed and approved by the piping engineer; **longitudinal cracks** not repaired this way unless the piping engineer determines they will not propagate from under the sleeve.
- Localized damage (pitting, pinholes), **SMYS ≤ 40,000 psi** and acceptable **FFS**: fillet-welded split coupling or **plate patch**; material matching base metal unless approved. **No** fillet-welded patch over an existing one. Adjacent patches: minimum toe-to-toe distance **d = 4√(Rt)** (R inside radius, t minimum required patch thickness).
- Minor leaks and thinning below t<sub>min</sub>: enclosures may be welded on-stream if adequate thickness remains and welding will not cause further damage (e.g. **caustic** service). Leaks in **Class 1** or high-risk service: piping engineer review first.
- Temporary repairs should be replaced at the **next maintenance opportunity**; longer only if approved and documented by the piping engineer.

## Permanent repairs (§8.1.4.2)

Groove out and weld; weld build-up of corroded areas with NDE after welding; replace a cylindrical section; **insert (flush) patches** with **full-penetration groove welds**, **100 % RT or UT for Class 1 and Class 2**, and **rounded corners of 1 in. (25 mm) minimum radius**.

## Nonwelded on-stream repairs (§8.1.5)

Bolted clamps, composite wraps, metallic/epoxy wraps; design includes **axial thrust** control and **crushing** effects. Leak sealing devices are removed at turnaround unless the piping engineer approves and documents a longer period. Valve stem **LDAR** injection fittings are not temporary repairs. Leak sealing ("pumping") procedures should be reviewed by the inspector or piping engineer: sealant compatibility, pumping pressure and crushing, effects on meters/PRDs/machinery, bolt corrosion or SCC, number of repumps.

<div class="verify"><b>Check:</b> the radical sign in d = 4√(Rt) was lost in the Markdown conversion; confirm against §8.1.4.1 in the PDF.</div>

<div class="tip"><b>Summary:</b> inspector authorizes before work (alterations need piping engineer approval), sets hold points, approves at completion. Temporary: engineered sleeves/enclosures; fillet patches only for SMYS ≤ 40 ksi with FFS, never stacked, 4√(Rt) apart. Permanent: groove and weld, build-up, replace, insert patch with full penetration, 1 in. corners, 100 % RT/UT for Class 1–2.</div>
:::
