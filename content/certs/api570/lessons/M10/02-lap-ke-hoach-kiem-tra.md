---
id: M10.2
title_vi: Lập kế hoạch kiểm tra, hệ thống ống, mạch ống và CML
title_en: Inspection planning, piping systems, circuits and CMLs
bok: V (RP 574)
status: reviewed
updated: 2026-12-10
refs: API RP 574 5th Ed. 2024 (Addendum 1, 2025), 7.1, 7.2, 7.3, 7.6, 7.7, 7.8, 7.9, Annex C | API 570 §6.3.4, §6.4 | API 571, 578, 583, 584, 970 | ASME PCC-3
objectives_vi: Liệt kê nội dung và người tham gia lập kế hoạch kiểm tra | Biết khi nào ống được coi là không có cơ chế hư hỏng bên trong | Chọn và đặt CML theo cơ chế | Chia hệ thống và mạch ống | Biết khi nào phải cập nhật kế hoạch, vai trò IOW | Kiểm tra chế tạo mới và ống mới đưa vào vận hành
objectives_en: List the contents and contributors of an inspection plan | Know when piping has no credible internal damage mechanism | Select and place CMLs by mechanism | Divide piping into systems and circuits | Know when to update plans and the role of IOWs | Inspect new fabrication and newly commissioned piping
terms: kế hoạch kiểm tra = inspection plan | vị trí theo dõi tình trạng = condition monitoring location (CML) | điểm đo = examination point | mạch ống = piping circuit | hệ thống ống = piping system | cửa sổ vận hành toàn vẹn = integrity operating window (IOW) | tài liệu kiểm soát ăn mòn = corrosion control document (CCD) | phân loại ống = piping service class | quản lý thay đổi = management of change (MOC) | hệ quản lý dữ liệu kiểm tra = inspection data management system (IDMS) | đo dày nền = baseline thickness | nhận dạng vật liệu = positive material identification (PMI)
---
::: dd
## Kế hoạch kiểm tra là gì (7.1, 7.2.1)

- Kế hoạch gồm **việc kiểm tra, phạm vi, lịch** để theo dõi cơ chế hư hỏng đã xác định. **Nội dung tối thiểu do API 570 quy định.** Có thể lưu ở bảng tính, hồ sơ giấy, phần mềm.
- Thường do **người kiểm tra, kỹ sư đường ống, chuyên gia ăn mòn, vận hành** cùng làm. Xét dải nhiệt độ, áp suất, tạp chất ăn mòn, vật liệu, cấu hình, điểm trộn dòng…
- Chọn kỹ thuật NDE theo cơ chế: xem **API 571** và **ASME PCC-3**. IOW: **API 584**.
- Kế hoạch cho ống cần đề cập (ví dụ): **CML** theo cơ chế; **điểm tiếp xúc giá đỡ**; giá đỡ; **CUI**; **điểm phun hoá chất**; **điểm trộn**; **mặt phân cách đất–khí (SAI)**; **nhánh cụt (deadleg)**; **SBP**; ống phụ trợ; ống tiện ích quan trọng; ống chôn; **mối nối ren**; lớp lót; **van quan trọng**; **khe co giãn**. Thêm các ống dễ bị bỏ sót: cụm đo mức (bridle), ống tạm khi dừng máy.
- Kế hoạch dựa trên **đánh giá rủi ro (RBI)** hoặc **chu kỳ cố định** theo API 570.

## Xác định cơ chế hư hỏng (7.2.2, 7.2.3)

- Nếu thấy hư hỏng ở một đoạn, phải kiểm **cả thượng lưu và hạ lưu** và **thiết bị liên quan**; ngược lại thấy hư hỏng ở thiết bị áp lực thì kiểm cả **ống nối với nó**.
- Danh sách cần chú ý: phun hoá chất, điểm trộn, deadleg, CUI, SAI, ăn mòn cục bộ theo dịch vụ, **xói mòn**, **nứt môi trường**, ăn mòn dưới lớp lót và cặn, **mỏi**, **rão**, **gãy giòn**, **đóng băng**, **ăn mòn điểm tiếp xúc**, **ăn mòn điểm sương**.
- Cơ chế đáng tin cậy do **chuyên gia ăn mòn** hoặc **tài liệu kiểm soát ăn mòn (CCD) theo API 970** xác định. **Không xác định đúng cơ chế thì không lập được kế hoạch đúng.**
- Năm yếu tố quyết định ống có cần kiểm bên trong, đo dày hay không: (1) có **chất gây ăn mòn** không (nước, oxy, H2S…); (2) có **kiểm soát quá trình (IOW)**; (3) **quá trình mới**: chưa được coi là "không ăn mòn" cho tới khi **vận hành và kiểm tra chứng minh**; (4) **độ ổn định** quá trình; (5) có **lớp bảo vệ** (hàn đắp, clad, sơn, lót, chịu lửa) nhưng vẫn phải xét **khi lớp bảo vệ hỏng**.
- Ví dụ **không có cơ chế hư hỏng bên trong**: ống **ethylene lạnh sâu**; **LNG sau tháp khử thuỷ ngân và khử nước**; đơn vị dùng hợp kim vì **độ tinh khiết sản phẩm**; ống thay mới **cùng loại** có lịch sử không hư hỏng bên trong (thay vì CUI); **chất làm lạnh sạch**.

## Chọn vị trí kiểm tra (7.2.4)

- Số CML tuỳ **xác suất phát hiện** của kỹ thuật, **mức độ cục bộ** của hư hỏng, **độ dự đoán được** của cơ chế; thêm CML cho ống **khả năng hoặc rủi ro hỏng cao**.
- Hư hỏng **đều** kiểm ở **chỗ nào thuận tiện**; hư hỏng **cục bộ** cần **vùng lớn hơn** hoặc **nhiều kỹ thuật**.
- Kiểm **bên ngoài bằng mắt** định kỳ, chu kỳ **ngắn** so với kiểm bên trong (ví dụ 10 năm); theo **API 570 §6.4**; xem quá trình trước để biết có cần lập kế hoạch **CUI** (API 583).

## Kế hoạch theo chu kỳ và phân loại ống (7.2.5, 7.2.6)

- API 570 đưa **chu kỳ tối đa** cho: bên ngoài, CUI, đo dày, điểm phun, SAI, SBP, ống phụ trợ, mối nối ren.
- Chu kỳ dựa vào tốc độ ăn mòn, tuổi thọ còn lại, **phân loại ống**, luật địa phương, đánh giá chuyên môn. **Phân loại ống thường là yếu tố quyết định.**
- Theo **API 570 §6.3.4**: mọi ống công nghệ **phải** được phân loại theo hậu quả hỏng (trừ ống lập kế hoạch bằng RBI): **Class 1 (hậu quả cao) → Class 3 (thấp)**, thêm **Class 4** cho chất **về cơ bản không cháy, không độc**.
- Ống hậu quả cao, ăn mòn nhanh hoặc cục bộ: **thêm CML, đo dày hơn** → dự báo ngày loại bỏ chính xác hơn.

## Theo dõi ống công nghệ: CML, hệ thống, mạch (7.3)

- **Ăn mòn là cơ chế đơn lẻ gây thay ống nhiều nhất.** Đo dày để tính **tốc độ ăn mòn, tuổi thọ còn lại, ngày kiểm tra tới, ngày loại bỏ**.
- **CML** = vùng được chỉ định để đo định kỳ; đo UT trong các **điểm đo (examination point)**, có thể **lấy trung bình trong một điểm đo**. Đo **lặp lại đúng chỗ** qua thời gian cho tốc độ chính xác hơn.
- **Hệ thống ống** (7.3.2): ghi trên **PFD**, tô màu, đặt tên theo quy ước dễ hiểu, đánh số từ **cấp liệu tới sản phẩm**; kèm ranh giới, IOW, cơ chế, biện pháp kiểm soát ăn mòn.
- **Mạch ống** (7.3.3): chia để quản lý kiểm tra, tính toán, hồ sơ; gom **môi trường và cơ chế giống nhau** để **giảm độ tản mát** tốc độ ăn mòn của các CML. **Ngắt mạch khi đổi vật liệu.**
  - Yếu tố giới hạn mạch: vật liệu; chất và **pha**; vận tốc; thay đổi nhiệt độ, vận tốc, áp, hướng, pha, vật liệu, tiết diện; **phun nước, hoá chất**; tạp chất; **trộn dòng**; điều kiện bên ngoài; vùng **dòng đọng**.
  - Mạch có chung: vật liệu, điều kiện thiết kế, vận hành, bộ cơ chế, **tốc độ ăn mòn dự kiến**, vị trí và hình thái hư hỏng.
  - Với RBI có thể **chia nhỏ theo rủi ro**: vd **đầu đẩy bơm** cùng ăn mòn với đầu hút nhưng **rủi ro cao hơn** (áp cao, rò lớn) → tách mạch.
  - Một mạch có thể gồm **nhiều số line, nhiều cỡ**, cả ống chính và phụ, **deadleg ngắn** (**lớn hơn của < 2D hoặc 8 in.**: xả, thông, tê bịt).
  - Trên bản vẽ isometric ghi: ranh giới, điểm phun/trộn đánh số, **điểm tiếp xúc giá đỡ**, SAI, phạm vi bảo ôn, vị trí CUI/CUF.
- Khi tốc độ ăn mòn khác dự kiến: **trước hết xác nhận lại số đo**; nếu đúng thì hỏi chuyên gia ăn mòn, xem IOW. Không tìm ra lý do thì có thể do **sai số đo của hai lần đo cuối**.
- **Phân tích thống kê** (7.3.4, Annex C): kết quả **có thể gây hiểu nhầm nếu mạch không được định nghĩa tốt**; dữ liệu phải **được xác nhận** (thay ống không ghi lại, số đo bất thường, lệch hiệu chuẩn, nhập sai). RP 574 **không chỉ định phương pháp nào**; phương pháp dùng phải **được ghi lại** và cho kết quả **bảo thủ**. Kết quả mong muốn: phân bố phù hợp, sai số chuẩn, điểm ngoại lai, **cỡ mẫu tối thiểu**, tốc độ (hoặc chiều dày) thống kê kèm độ tin cậy, phát hiện **trộn lẫn ăn mòn cục bộ và đều**, **sự dịch chuyển tốc độ theo thời gian**.
- **Chỗ ăn mòn nhanh** (7.3.5): vận tốc, rối cao: **co, côn thu, điểm trộn, van điều khiển, lỗ tiết lưu** → thêm CML; **vùng không chảy (deadleg)** cũng có thể ăn mòn nhanh. Nếu dự kiến nứt, có thể đặt CML để theo dõi tốc độ nứt.
- **Tiếp cận** (7.3.6): ở **mặt đất** dễ nhất, rồi sàn thao tác, thang; nếu cơ chế đòi hỏi chỗ khó thì lập kế hoạch giàn giáo, xe nâng người.

## Cập nhật kế hoạch, IOW (7.6, 7.7)

- Cập nhật kế hoạch **sau kiểm tra, thử**; khi **vượt IOW**; có hư hỏng cơ học; **đổi quá trình, môi trường**; định kỳ để xét **"trôi dần" quá trình (process creep)**; sửa đổi thiết bị; **kiến thức ngành mới** (sự cố mất chứa tương tự); dữ liệu mới; giới hạn của kỹ thuật cũ; **khuyến nghị từ đánh giá FFS**.
- Duy trì trao đổi giữa Kiểm tra và Vận hành: vd **thấy mảnh van trong lọc hút bơm** → van thượng lưu hỏng, có thể ống cũng hỏng.
- **IOW** cho thông số vật lý, hoá học (nhiệt độ, áp, vận tốc, **pH**, lưu lượng, lượng phun, chất ăn mòn…) có **giới hạn trên và dưới**; vượt thì báo **kiểm tra/kỹ thuật**; chú ý khi **khởi động, dừng, sự cố**. Xem **API 584**.

## Chế tạo mới, xác minh vật liệu, sai lệch (7.8)

- Chế tạo mới theo **B31.3, B31.1** hoặc tương đương. Việc kiểm: **đo dày ban đầu tại CML**, tìm nứt, mặt gioăng bích, van, mối nối, **lệch tâm**, mối hàn, **thử áp**. Mức độ tuỳ **mức nghiêm trọng của dịch vụ và chất lượng tay nghề**, nằm trong **ITP**.
- RT mối hàn theo **tiêu chuẩn chế tạo**; có thể **đo độ cứng** mối hàn, HAZ; PT, MT tìm nứt, khuyết tật bề mặt, cả mặt gioăng.
- **Xác minh vật liệu**: phải có **cách nhận dạng chắc chắn** vật liệu đã lắp, **kể cả que hàn**: bộ thử hoá chất, **XRF**, **OES**; xem **API 578**. **Rủi ro do lắp nhầm vật liệu quyết định mức PMI.**
- **Sai lệch** so với tiêu chuẩn: đánh giá theo an toàn, bền, chống ăn mòn, khả năng dùng; ngoại lệ được chấp nhận phải **ghi lại**.

## Ống mới đưa vào vận hành (7.9)

- Đo dày **nền (baseline) bên ngoài** trước khi đưa vào vận hành hoặc trong thời hạn chủ sở hữu định. Đo tại **CML đã xác định** cho tốc độ ăn mòn **chính xác hơn** so với đo ngẫu nhiên.
- Các bước: thu thập thiết kế (kể cả **PWHT**), **chia hệ thống và mạch**, xác định cơ chế, cập nhật IOW, CCD; kiểm tra đặc biệt (SAI, deadleg, điểm phun, trộn, CUI, điểm tiếp xúc, SBP, điểm đổi vật liệu); lập **IDMS**, isometric, gán CML; kế hoạch từng mạch; lịch.
- Kiểm hiện trường: **rà soát kết quả thử áp và NDE**; xác nhận **cấp bích, gioăng**, **trim van**, **MTR/PMI**, **giá treo lò xo** và giá trị cài đặt, sơn, bảo ôn, **thiết bị bảo vệ quá áp và áp cài đặt**.
- Dữ liệu và báo cáo hiện trường phải **hoàn tất, duyệt, nhập IDMS trong 90 ngày kể từ khi đưa vào vận hành**.

<div class="trap"><b>Bẫy:</b> (1) Quá trình mới mặc định là không ăn mòn: sai, phải chứng minh. (2) Có lớp lót thì bỏ qua kiểm tra: sai, phải xét khi lớp lót hỏng. (3) Tốc độ ăn mòn tăng bất thường: việc đầu tiên là xác nhận số đo, chưa phải đổi kế hoạch. (4) Phân loại ống Class 4 là chất về cơ bản không cháy và không độc, không phải "hậu quả thấp nhất trong các chất nguy hiểm". (5) Hạn nhập dữ liệu ống mới vào IDMS: 90 ngày.</div>
:::

::: cm
## Lập kế hoạch (7.1–7.2)

Kế hoạch gồm việc, phạm vi, lịch; nội dung tối thiểu theo API 570. Do người kiểm tra, kỹ sư ống, chuyên gia ăn mòn, vận hành cùng lập; API 571, PCC-3, 584. Đề cập CML, điểm tiếp xúc, giá đỡ, CUI, phun, trộn, SAI, deadleg, SBP, ống phụ trợ, ống tiện ích quan trọng, ống chôn, ren, lớp lót, van quan trọng, khe co giãn. Dựa trên RBI hoặc chu kỳ cố định. Thấy hư hỏng thì kiểm thượng, hạ lưu và thiết bị liên quan. Cơ chế do chuyên gia ăn mòn hoặc CCD (API 970). Năm yếu tố: chất ăn mòn, IOW, quá trình mới (phải chứng minh), ổn định, lớp bảo vệ. Ví dụ không có cơ chế bên trong: ethylene lạnh sâu, LNG sau khử Hg và nước, hợp kim vì độ tinh khiết, ống thay cùng loại có lịch sử tốt, chất làm lạnh sạch. Số CML tuỳ POD, độ cục bộ, độ dự đoán. Bên ngoài định kỳ theo API 570 §6.4. Chu kỳ tối đa theo API 570 cho bên ngoài, CUI, đo dày, điểm phun, SAI, SBP, ống phụ trợ, ren. Phân loại Class 1–3 theo hậu quả (API 570 §6.3.4), Class 4 không cháy không độc.

## Theo dõi (7.3)

Ăn mòn là nguyên nhân thay ống nhiều nhất. CML, điểm đo, lấy trung bình trong điểm đo. Hệ thống trên PFD; mạch gom cơ chế giống nhau, ngắt khi đổi vật liệu; yếu tố giới hạn mạch; tách theo rủi ro (đầu đẩy bơm). Deadleg ngắn (lớn hơn của < 2D hoặc 8 in.) có thể trong mạch. Tốc độ bất thường: xác nhận số đo trước. Thống kê (Annex C): mạch phải định nghĩa tốt, dữ liệu xác nhận, phương pháp ghi lại, kết quả bảo thủ. Chỗ ăn mòn nhanh: co, côn thu, trộn, van điều khiển, lỗ tiết lưu, deadleg. Tiếp cận.

## Cập nhật, IOW, chế tạo mới, ống mới (7.6–7.9)

Cập nhật sau kiểm tra, vượt IOW, hư hỏng, đổi quá trình, process creep, sửa đổi, kiến thức mới, dữ liệu mới, FFS. IOW có giới hạn trên, dưới; chú ý khởi động, dừng. Chế tạo mới theo B31.3/B31.1; đo dày ban đầu tại CML; RT theo tiêu chuẩn chế tạo; PMI bằng XRF, OES (API 578), mức PMI theo rủi ro. Sai lệch được chấp nhận phải ghi lại. Ống mới: đo dày nền; chia mạch; IDMS; kiểm hiện trường (thử áp, NDE, bích, gioăng, trim van, MTR/PMI, giá treo lò xo, sơn, bảo ôn, van an toàn); nhập IDMS trong 90 ngày.
:::

::: en
## Planning and monitoring

- The plan lists tasks, scope and schedule; API 570 defines minimum contents. Team: inspector, piping engineer, corrosion specialist, operations.
- If damage is found, inspect **upstream, downstream and associated equipment**.
- Damage mechanisms come from a corrosion specialist or the **CCD (API 970)**. A **new process** is not "noncorrosive" until proven by operation and inspection. No credible internal mechanism examples: cryogenic ethylene, LNG after mercury and water removal, purity-alloyed units, in-kind replacements with a clean history, clean refrigerants.
- CML count depends on POD, localization and predictability. Uniform damage: any convenient location.
- API 570 §6.3.4: classes 1 (high consequence) to 3, plus **Class 4** for essentially nonflammable, nontoxic services.
- **Corrosion is the single most frequent cause of pipe replacement.** Circuits group common materials, conditions and mechanisms; **break circuits at material changes**; split high-pressure segments by risk. Short deadlegs (greater of < 2D or 8 in.) may stay in the circuit.
- Unexpected corrosion rate: **validate the reading first**. Statistics (Annex C) need well-defined circuits, validated data, documented and conservative methods.
- Update plans after inspections, IOW deviations, process changes, process creep, new industry knowledge, FFS recommendations. IOWs have upper and lower limits (API 584).
- New fabrication: baseline thickness at CMLs, weld RT per construction code, PMI with XRF/OES (API 578); accepted deviations recorded. New piping data entered in the **IDMS within 90 days** of commissioning.
:::
