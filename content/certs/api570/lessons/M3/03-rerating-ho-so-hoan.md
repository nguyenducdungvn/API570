---
id: M3.3
title_vi: Rerating, hồ sơ, khuyến nghị sửa chữa và hoãn kiểm tra
title_en: Rerating, records, repair recommendations and deferrals
bok: IV · V (API 570 §7.9–7.14, §8.3)
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §7.9.1–7.9.7, §7.10, §7.11, §7.12, §7.13.1–7.13.3, §7.14, §8.3 | API 574 | API 579-1/ASME FFS-1 | API 585
objectives_vi: Liệt kê các điều kiện bắt buộc để rerating và khi nào được miễn thử kín | Nêu bốn loại thông tin trong hồ sơ ống và nội dung báo cáo kiểm tra | Biết yêu cầu của hệ thống theo dõi khuyến nghị sửa chữa | Phân biệt hoãn đơn giản (10 % hoặc 6 tháng) và hoãn theo quy trình đánh giá rủi ro
objectives_en: List mandatory rerating conditions and when leak testing is waived | State the four types of piping record information and inspection report contents | Know recommendation tracking requirements | Distinguish simplified deferral (10 % or 6 months) from risk-assessed deferral
terms: rerating = rerating | áp suất làm việc cho phép tối đa = MAWP | thử kín = leak test | hồ sơ chế tạo = fabrication records | lịch sử kiểm tra = inspection history | hệ thống quản lý dữ liệu kiểm tra = IDMS | bản vẽ không gian kiểm tra = inspection isometric (ISO) | khuyến nghị sửa chữa = repair recommendation | hoãn = deferral | hoãn đơn giản = simplified deferral | sự cố suýt xảy ra = near-miss
---
::: dd
## Rerating: đổi MAWP hoặc nhiệt độ

Muốn nâng (hay đổi) áp suất hay nhiệt độ định mức của một hệ ống, phải thoả **tất cả**:

1. **Tính toán** do **piping engineer hoặc inspector** làm.
2. Theo code chế tạo ban đầu, hoặc bản mới nhất của code áp dụng, hoặc tiêu chuẩn ngành được duyệt (ví dụ API 579-1/ASME FFS-1).
3. **Hồ sơ kiểm tra hiện tại** cho thấy ống phù hợp điều kiện mới và còn **dư ăn mòn** thích hợp.
4. **Thử kín** cho điều kiện mới, **trừ khi**:
   - hồ sơ cho thấy đã từng thử ở áp suất **≥** áp suất thử của điều kiện mới; hoặc
   - chỉ **tăng nhiệt độ** mà **không làm đổi ứng suất cho phép**; hoặc
   - đã xác nhận bằng **NDE thay thế**, sau khi tham vấn inspector và piping engineer.
5. Có **van an toàn (PRD)** cần thiết, đặt đúng áp suất, đủ công suất.
6. Inspector hoặc piping engineer **chấp nhận** việc rerating.
7. **Mọi chi tiết** (van, mặt bích, bu lông, gioăng, đệm kín, khớp giãn nở) đủ cho tổ hợp áp suất–nhiệt độ mới.
8. **Độ mềm dẻo** đủ cho thay đổi nhiệt độ.
9. Hạ **nhiệt độ vận hành thấp nhất** thì có **kết quả thử va đập** chứng minh (nếu code yêu cầu).

Rerating phải được **ghi hồ sơ** và cập nhật hồ sơ kỹ thuật.

## Hồ sơ ống

Lưu **suốt đời** hệ ống. Có **bốn loại thông tin**:
1. **Chế tạo, xây lắp, thiết kế** (báo cáo dữ liệu, chứng chỉ vật liệu, bản đồ mối hàn, WPS/PQR, tính toán, NDE, nhiệt luyện, tính PRD, bản vẽ).
2. **Lịch sử kiểm tra**: báo cáo phải có **ngày kiểm tra**, **ngày kiểm tra kế tiếp**, **tên hoặc chữ ký tắt** người làm, **mã thiết bị**, **mô tả** việc đã làm và **kết quả**.
3. **Sửa chữa, cải tạo, đánh giá kỹ thuật** (kể cả báo cáo cho phép tiếp tục chạy khi còn tồn tại, sửa tạm; hồ sơ rerating).
4. **FFS** theo API 579-1.

Báo cáo kiểm tra phải được duyệt và đưa vào **IDMS** trong vòng **90 ngày** sau khi kiểm tra xong (hoặc sau khi khởi động lại).

**Bản vẽ ISO kiểm tra** dùng để chỉ vị trí **CML** và chỗ cần bảo dưỡng; **không cần đúng tỉ lệ**.

## Khuyến nghị sửa chữa

Phải có **hệ thống quản lý** theo dõi: việc cần làm, **hạn hoàn thành**, mã hệ ống, danh sách **sửa tạm**, FFS, biện pháp giám sát, ngày ra khuyến nghị, ngày dự kiến sửa. Sửa đổi hay xoá khuyến nghị: **inspector hoặc trưởng bộ phận kiểm tra** xem xét, ghi **lý do, ngày, người duyệt**.

Ống hỏng do ăn mòn, nứt, hư cơ học phải **ghi lại và báo** chủ sở hữu, điều tra nguyên nhân (xem **API 585**). Sự cố **suýt xảy ra** cũng nên báo.

## Hoãn kiểm tra

Quá hạn mà **không có hoãn hợp lệ** là **không được phép**. Hoãn là **ngoại lệ**, phải **ghi hồ sơ**.

**Hoãn đơn giản** (chủ sở hữu duyệt), cần **tất cả**:
- hạn này **chưa từng** bị hoãn;
- hạn mới không kéo dài chu kỳ quá **10 % hoặc 6 tháng**, lấy số **nhỏ hơn**;
- đã xem điều kiện vận hành, lịch sử, ủng hộ hoãn một lần;
- **inspector** của chủ sở hữu và **đại diện quản lý vận hành** đồng ý;
- hồ sơ cập nhật **trước** hạn cũ.

Ví dụ: chu kỳ 5 năm. 10 % = 6 tháng; 6 tháng → hoãn tối đa **6 tháng**. Chu kỳ 3 năm: 10 % = 3,6 tháng < 6 → tối đa **3,6 tháng**.

**Hoãn khác**: theo quy trình có **đánh giá rủi ro** (hoặc cập nhật RBI), xét IOW, sửa kế hoạch kiểm tra, có sự đồng ý của nhân sự liên quan, cập nhật hồ sơ trước hạn cũ.

<div class="trap"><b>Đề hay hỏi:</b> tăng nhiệt độ mà không đổi ứng suất cho phép thì không cần thử kín; hoãn đơn giản lấy số nhỏ hơn giữa 10 % và 6 tháng, và chỉ khi chưa từng hoãn; báo cáo đưa vào IDMS trong 90 ngày; ISO không cần đúng tỉ lệ.</div>

<div class="tip"><b>Ghi nhớ:</b> "Rerating: tính, hồ sơ tốt, thử kín (trừ 3 ngoại lệ), PRD, mọi chi tiết, mềm dẻo, thử va đập nếu hạ nhiệt độ. Hoãn đơn giản: lần đầu, ≤ 10 % hoặc 6 tháng."</div>
:::
::: cm
## Rerating (§8.3)

Rerating bằng thay đổi định mức nhiệt độ hoặc MAWP chỉ được làm khi **tất cả** các điều sau được đáp ứng:
- (a) **piping engineer hoặc inspector** thực hiện tính toán;
- (b) rerating theo code chế tạo ban đầu, hoặc tính theo bản mới nhất của code áp dụng, hoặc tiêu chuẩn ngành được tổ chức xây dựng tiêu chuẩn phê duyệt (ví dụ API 579-1/ASME FFS-1);
- (c) hồ sơ kiểm tra hiện tại xác nhận hệ ống phù hợp với điều kiện mới và có **dư ăn mòn** thích hợp;
- (d) hệ ống được **thử kín** theo code ban đầu hoặc bản mới nhất cho điều kiện mới, **trừ khi**: hồ sơ cho thấy đã thử kín ở áp suất **≥ áp suất thử** cho điều kiện mới; hoặc rerating là **tăng nhiệt độ định mức không ảnh hưởng ứng suất kéo cho phép**; hoặc tính toàn vẹn được xác nhận bằng **kỹ thuật không phá huỷ** thay thử, sau khi tham vấn inspector và piping engineer;
- (e) kiểm tra hệ ống có **PRD** cần thiết, đặt ở áp suất phù hợp và đủ **công suất** ở áp suất đặt;
- (f) inspector hoặc piping engineer **chấp nhận** rerating;
- (g) **mọi chi tiết** (van, mặt bích, bu lông, gioăng, đệm kín, khớp giãn nở) đủ cho tổ hợp áp suất–nhiệt độ mới;
- (h) **độ mềm dẻo** đủ cho thay đổi nhiệt độ thiết kế;
- (i) hạ **nhiệt độ vận hành tối thiểu** phải được chứng minh bằng **kết quả thử va đập** nếu code áp dụng yêu cầu.

Rerating phải được **ghi hồ sơ** và cập nhật hồ sơ kỹ thuật.

## Hồ sơ (§7.9)

- §7.9.1: chủ sở hữu–vận hành **lưu hồ sơ** hệ ống và PRD **suốt đời sử dụng**, cập nhật thường xuyên. Xem API 574.
- §7.9.2: **bốn loại** thông tin:
  - (a) chế tạo, xây lắp, thiết kế: báo cáo dữ liệu nhà sản xuất, chứng chỉ vật liệu, bản đồ mối hàn, WPS/PQR, dữ liệu thiết kế, tính toán, NDE, nhiệt luyện, tính toán PRD, bản vẽ;
  - (b) lịch sử kiểm tra: báo cáo phải ghi **ngày** kiểm tra, **ngày kiểm tra kế tiếp**, **tên hoặc chữ ký tắt** người kiểm tra, **số hiệu thiết bị**, **mô tả** việc kiểm tra và **kết quả**;
  - (c) sửa chữa, cải tạo, đánh giá kỹ thuật: biểu mẫu sửa chữa, báo cáo cho phép tiếp tục vận hành khi còn khiếm khuyết, sửa tạm hoặc khuyến nghị; hồ sơ rerating (tính toán, điều kiện thiết kế mới);
  - (d) hồ sơ FFS theo API 579-1/ASME FFS-1.
- §7.9.3: hồ sơ vận hành, bảo dưỡng (điều kiện vận hành, sự cố quá trình, thay đổi dịch vụ, hư hỏng cơ học do bảo dưỡng) nên sẵn cho inspector.
- §7.9.4: nên dùng **IDMS** để lưu và phân tích chiều dày, tính tốc độ ăn mòn LT/ST, ngày loại bỏ, t<sub>min</sub>, lập kế hoạch, theo dõi khuyến nghị và sửa tạm.
- §7.9.5: hồ sơ **mạch ống** có CML nên ghi: vật liệu, đường kính, áp suất và nhiệt độ vận hành, thiết kế, định mức mặt bích, lưu chất, phân cấp ống (nếu không dùng RBI), cách nhiệt, sấy kèm, PWHT, mạch đặc biệt (deadleg, điểm phun…), tốc độ ăn mòn và tuổi thọ còn lại của điểm giới hạn, chu kỳ tối đa kiểm tra ngoài và đo chiều dày, kiểu ăn mòn cục bộ, đặc điểm dễ ăn mòn nhanh khi có sự cố.
- §7.9.6: **ISO kiểm tra** chủ yếu để xác định vị trí **CML** và chỗ cần bảo dưỡng; nên có cho mọi ống trong cụm và ống trên giá ống Class 1; Class 2 trên giá có thể dùng bản vẽ dạng lưới; **không cần đúng tỉ lệ** hay ghi kích thước trừ khi cần để định vị CML.
- §7.9.7: kết quả kiểm tra được inspector, kỹ sư hoặc người được uỷ quyền của chủ sở hữu duyệt, và nên đưa vào IDMS trong **90 ngày** sau khi kiểm tra xong hoặc thiết bị khởi động lại.

## Khuyến nghị, báo cáo hư hỏng (§7.10–7.12)

- §7.10.1: bắt buộc có **hệ thống quản lý** xác định, theo dõi, xem xét định kỳ khuyến nghị sửa chữa, thay thế (kể cả không phù hợp), gồm: hành động khắc phục; **hạn**; mã hệ ống; danh sách **sửa tạm**; tài liệu FFS hoặc giảm định mức; biện pháp giám sát, giảm thiểu; ngày ra khuyến nghị; ngày dự kiến sửa.
- §7.10.2: khuyến nghị được thay đổi hay xoá sau khi **inspector hoặc trưởng bộ phận kiểm tra** (tuỳ chọn thêm piping engineer) xem xét; hồ sơ ghi **lý do, ngày, tên người** xem xét.
- §7.11: kết quả kiểm tra ngoài phải ghi lại; nên kết hợp **danh mục kiểm tra và mô tả**; ghi vị trí kiểm tra CUI.
- §7.12: hư hỏng do ăn mòn, nứt, hư cơ học phải được **ghi và báo** chủ sở hữu và **điều tra** nguyên nhân; sự cố **suýt xảy ra** cũng nên báo và điều tra (xem **API 585**).

## Hoãn (§7.13, §7.14)

- §7.13.1: kiểm tra, thử, kiểm tra NDE cho ống và PRD không làm kịp hạn có thể **hoãn** trong thời gian xác định. Vận hành quá hạn **không có hoãn hợp lệ** là **không được phép**. Hoãn là **ngoại lệ**, phải **ghi hồ sơ**; đã được hoãn thì chạy tới hạn mới không bị coi là quá hạn.
- §7.13.2 **Hoãn đơn giản** (chủ sở hữu phê duyệt) khi **tất cả**: hạn hiện tại **chưa từng bị hoãn**; hạn mới không tăng chu kỳ hoặc hạn quá **10 % hoặc 6 tháng, lấy giá trị nhỏ hơn**; xem xét điều kiện vận hành và lịch sử ủng hộ hoãn ngắn một lần; có sự đồng ý của **inspector** của chủ sở hữu và **đại diện quản lý vận hành**; hồ sơ cập nhật **trước** khi vận hành quá hạn cũ.
- §7.13.3 **Hoãn** khác: theo quy trình có tối thiểu: **đánh giá rủi ro** (hoặc cập nhật RBI) so với ngưỡng rủi ro chấp nhận (có thể xét FFS, hậu quả, cơ chế hư hỏng, tuổi thọ còn lại, phát hiện trước, hiệu quả kiểm tra trước, thay đổi chu kỳ trước, các lần hoãn trước, thiết bị cùng dịch vụ); xét cần **IOW** hay giới hạn vận hành; xem lại **kế hoạch kiểm tra**; sự đồng ý của nhân sự phù hợp (inspector, quản lý vận hành); cập nhật hồ sơ trước hạn cũ.
- §7.14: hoãn **khuyến nghị sửa chữa** là ngoại lệ; phải ghi lý do, hạn mới và phê duyệt, tối thiểu của **inspector và trưởng bộ phận kiểm tra**; nên có đại diện quản lý khi phải chấp nhận rủi ro cao hơn bình thường.

<div class="tip"><b>Tóm tắt:</b> rerating cần 9 điều kiện (a)–(i); thử kín được miễn khi đã thử ≥ mức mới, khi chỉ tăng nhiệt độ không đổi ứng suất cho phép, hoặc thay bằng NDE. Hồ sơ 4 loại, báo cáo vào IDMS trong 90 ngày. Hoãn đơn giản: lần đầu, ≤ min(10 %, 6 tháng), inspector + quản lý vận hành đồng ý.</div>
:::
::: en
## Rerating (§8.3)

All of the following are required: (a) calculations by the **piping engineer or inspector**; (b) per the original code, the latest edition of the applicable code, or an approved industry standard (e.g. API 579-1/ASME FFS-1); (c) current inspection records verify suitability and adequate **corrosion allowance**; (d) **leak test** for the new conditions **unless** records show a previous test at ≥ the new test pressure, the rerate is a **temperature increase that does not affect allowable tensile stress**, or integrity is confirmed by **NDE** after consulting the inspector and piping engineer; (e) required **PRDs** present, properly set, with adequate capacity; (f) rerating acceptable to the inspector or piping engineer; (g) **all components** (valves, flanges, bolts, gaskets, packing, expansion joints) adequate; (h) **flexibility** adequate; (i) a lower minimum operating temperature justified by **impact test** results if required. Reratings are documented and records updated.

## Records (§7.9)

- Records are kept for the **service life**. Four types: (a) fabrication, construction and design; (b) inspection history, with reports showing **date**, **next scheduled date**, **name or initials** of the inspector, **equipment identifier**, **description** and **results**; (c) repair, alteration and engineering evaluation (including continued-service justifications and rerating documentation); (d) FFS documentation per API 579-1/ASME FFS-1.
- An **IDMS** should be used. Circuit records list materials, sizes, conditions, flange rating, fluid, class, insulation/tracing/PWHT, special circuits, corrosion rate and remaining life, maximum intervals, localized corrosion modes.
- **Inspection ISOs** locate **CMLs** and recommended maintenance; they **need not be to scale**.
- Approved results should be posted into the IDMS within **90 days** of inspection completion or start-up.

## Recommendations and failures (§7.10–7.12)

A **management system** to track repair recommendations is required (action, **due date**, identifier, **temporary repairs**, FFS, monitoring, dates). Changes or deletions are reviewed by the **inspector or inspection supervisor**, recording **reason, date and reviewer**. Failures from corrosion, cracking or mechanical damage are **recorded, reported and investigated**; near-misses should be too (**API 585**).

## Deferrals (§7.13, §7.14)

- Operating beyond a due date **without a valid deferral is not permitted**; deferrals are exceptions and must be documented.
- **Simplified deferral** (owner-operator approval) requires all of: **not previously deferred**; extension **≤ 10 % of the interval or 6 months, whichever is less**; review supporting a one-time deferral; consent of the owner-operator's **inspector** and **operations management**; records updated **before** the original due date.
- Other deferrals need a documented **risk assessment** (or RBI update), IOW review, inspection plan review, approvals and records before the original due date.
- Deferral of **repair recommendations**: documented justification and approval by at least the **inspector and inspection supervisor**.

<div class="tip"><b>Summary:</b> rerating needs (a)–(i); leak test waived for prior test ≥ new pressure, temperature-only rerate without allowable stress change, or NDE substitute. Four record types; IDMS within 90 days. Simplified deferral: first time, ≤ min(10 %, 6 months), inspector + operations consent.</div>
:::
