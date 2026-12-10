---
id: M10.7
title_vi: Đánh giá kết quả, nâng hạ định mức, sửa chữa, thử áp, hồ sơ và thống kê mạch
title_en: Evaluating results, rerating, repair, pressure testing, records and circuit statistics
bok: V (RP 574)
status: reviewed
updated: 2026-12-10
refs: API RP 574 5th Ed. 2024 (Addendum 1, 2025), Section 11, 12, 13, 14, Annex A, Annex C | API 570 §5.11 | API 577, 579-1/ASME FFS-1 (Part 9), 582 | ASME PCC-2 Article 304, 500, 501 | ASME B31.3 | ASME BPVC Section IX | OSHA 29 CFR 1910.119
objectives_vi: Các bước đánh giá kết quả và hành động tiếp theo | Khi nào dùng FFS | Mục đích và lưu ý khi nâng hạ định mức | Vai trò người kiểm tra khi sửa chữa, cải tạo | Phân biệt các loại thử áp và an toàn khi thử | Nội dung hồ sơ, bản vẽ, báo cáo | Ứng dụng thống kê mạch (Annex C)
objectives_en: Evaluate results and pick follow-up actions | Know when to use FFS | Understand rerating | Know the inspector's role in repairs and alterations | Distinguish pressure test types and their safety | Know records, sketches and reports | Apply circuit statistics (Annex C)
terms: hạ định mức = rerating (derate) | đánh giá phù hợp để sử dụng = fitness-for-service (FFS) | điểm dừng kiểm tra = hold point | kế hoạch kiểm tra và thử = inspection test plan (ITP) | thử thuỷ lực = hydrostatic test | thử khí = pneumatic test | thử thuỷ–khí = hydropneumatic test | thử kín = tightness test | thử rò khi vận hành = in-service leak test | thử rò nhạy = sensitive leak test | hồ sơ cố định = permanent records | hồ sơ liên tục = progressive records (continuous file) | bản vẽ isometric = isometric sketch | đồ thị xác suất = probability plot | phân bố chuẩn = normal distribution | phân bố log chuẩn = log-normal distribution | ngoại lai = outlier
---
::: dd
## Đánh giá kết quả (11)

- Mục đích: biết **tình trạng hiện tại**, cùng lần trước tính **tốc độ hư hỏng** → **tuổi thọ còn lại**, hành động khắc phục, điều chỉnh kế hoạch hoặc RBI.
- Bước: kiểm **báo cáo đủ và đúng** theo kế hoạch; xem **chỉ thị NDE** có đúng và **định cỡ đúng** không; quyết định **phù hợp vận hành** trong khoảng thời gian chủ sở hữu định.
- Hành động tiếp theo (11.2):
  - Tuổi thọ **dài hơn** tới lần kiểm, lần dừng tiếp → **đưa báo cáo vào hệ thống**.
  - Tuổi thọ **ngắn hơn** lần dừng hoặc lần kiểm tới → **khuyến nghị sửa**, **hạ định mức** hoặc cả hai (sửa tạm, dừng có kế hoạch hoặc đột xuất, kiểm thêm, giảm rủi ro). Ví dụ: **hàn đắp các rỗ sâu** và **hạ định mức** cho các rỗ còn lại.
  - Chiều dày thực **dưới tmin** → **sửa, hạ định mức** hoặc cả hai.
  - Thiết bị **đang dừng** có khuyết tật → sửa, hạ định mức trước khi đưa lại vào vận hành.
- **FFS** (11.3): hư hỏng do **ăn mòn**: sàng lọc sơ bộ (vd so **mất dày với dư ăn mòn thiết kế**), rồi **API 579-1/ASME FFS-1**. Hư hỏng **không do ăn mòn**: **dùng API 579-1**. Có giới hạn chấp nhận rồi xác định **tốc độ hư hỏng** → **tuổi thọ còn lại**. Có nơi yêu cầu **chương trình FFS được phê duyệt** trước khi dùng API 579-1.

## Nâng hạ định mức (12.1)

- **Hạ định mức** là cách chấp nhận được để xử lý một số hư hỏng: giảm **MAWP và/hoặc nhiệt độ** → **giảm chiều dày yêu cầu** → **tăng dư ăn mòn** → tăng tuổi thọ còn lại và **kéo dài chu kỳ kiểm tra**.
- Xét áp vận hành **kể cả sự cố, nhiều kịch bản**. Phải xem lại **van an toàn**: áp cài đặt, **cỡ lỗ** có hợp điều kiện mới không.

## Sửa chữa và cải tạo (12.1.2, 12.2)

- Tuân **API 570** và/hoặc **ASME PCC-2**. Người kiểm tra tham gia **lập kế hoạch, thực hiện, lập hồ sơ**; có thể hỏi kỹ sư ống, chuyên gia ăn mòn.
- Khi lập kế hoạch, người kiểm tra: cung cấp **dữ liệu hiện trường** (đường kính, chiều dày đo, vật liệu); lập, xem **phạm vi công việc** và **tính toán thiết kế** (kèm yêu cầu như **PWHT**). Thay đổi nhiệt độ, áp thiết kế → phải thoả **yêu cầu nâng hạ định mức**. **Mọi việc hàn, cắt, mài trên chi tiết chịu áp không được coi là cải tạo thì là sửa chữa.**
  - Lập **ITP** với **điểm dừng NDE**, yêu cầu thử, đánh giá.
  - Xem **WPS/PQR** (ASME **IX**, **API 577**, **API 582**); **chứng chỉ thợ hàn** (IX, 577); **MTR**; **quy trình NDE và chứng chỉ người làm NDE**.
- Khi thực hiện: NDE **đúng điểm dừng**; kết quả đạt tiêu chuẩn; **nhiệt luyện** đúng; **đo độ cứng, thử áp** đã làm và đạt.
- Hồ sơ: phạm vi, tính toán, kết quả NDE và thử, **biểu đồ nhiệt luyện**, MTR, WPS, WPQ.
- Nguyên tắc (12.2.1): xem các tiêu chuẩn chi phối; sửa phải **kiểm, thử** xác nhận; nơi luật không quy định thì chủ sở hữu có cách **hoàn thành và lập hồ sơ** sửa chữa; ghi khuyết tật và quy trình vào **hồ sơ cố định**. Phương pháp sửa: **ASME PCC-2**.
- **Sửa vùng chịu áp** (12.2.2):
  - **Mất kim loại do ăn mòn** là khuyết tật **hay phải sửa nhất**; cách sửa tuỳ mức ăn mòn và **thời gian có vật tư**.
  - **Rỗ rải rác sâu hơn dư ăn mòn**: đánh giá theo **API 579-1** hoặc sửa.
  - **Nứt**: nứt nông mà **mài bỏ không vượt dư ăn mòn** hoặc phần dư chiều dày trên tmin; nứt **sâu hơn dư ăn mòn** thì **kỹ sư đánh giá** (cũng như sửa không theo **API 579-1 Part 9**).
  - Vật tư lâu → **sửa tạm** tới khi có hàng hoặc tới đợt dừng.
  - **Tìm nguyên nhân** để chữa tận gốc.
- **Kiểm sửa chữa** (12.2.3): hướng dẫn **API 577**.
  - Nứt: có thể **khoét hồ quang từ đầu này tới đầu kia** (cẩn thận: nhiệt có thể làm **nứt dài ra**); nứt xuyên thì khoét **từ hai phía**; **bỏ hết vết nứt trước khi hàn** (xác nhận bằng **MT, PT**); nhiều vết nứt trên một tấm thì cân nhắc **thay cả tấm**; **kiểm sau lớp hàn đầu** xem vết nứt có xuất hiện lại không.
  - Nếu sau khi bỏ khuyết tật kim loại còn **đủ bền và chống ăn mòn** → **không cần hàn**, chỉ **vát côn, làm trơn mép hốc**.
  - Sửa nhỏ: **kiểm bằng mắt** thường là đủ; sửa lớn: NDE theo kế hoạch hoặc tiêu chuẩn chế tạo, có thể **RT hoặc UT góc**.
  - **Miếng vá chèn (insert patch)**: hiệu suất mối hàn **≥ hiệu suất mối nối ống ban đầu**.
  - Sửa **lớp lót kim loại** cần hàn: **mắt + PT hoặc MT** sau khi làm sạch xỉ.
  - Sau sửa, cải tạo **có thể phải thử áp** (API 570); hoặc **NDE được chủ sở hữu chấp thuận** thay thử áp; xem **API 570** và/hoặc **PCC-2 Article 500**.

## Thử áp (13)

- Thử áp ống đang dùng có thể là **thử rò**; nếu áp đủ cao còn lộ **lỗi thiết kế, chế tạo lớn**. Theo **API 570**.
- Hay thử áp cho: **ống chôn, không tiếp cận được**; ống **nước, tiện ích không nguy hiểm**; **ống dầu dài** nơi rò không nguy hiểm; **cụm phân phối (manifold) phức tạp**; **ống nhỏ, tubing**; **mọi hệ sau làm sạch hoá chất**; khi luật yêu cầu. Thử bình thì thường thử **ống chính nối vào** cùng lúc.
- Thử với chất vận hành cho **Category D** giới hạn ở áp thiết kế **150 psi (1034 kPa)** (giới hạn Category D của B31.3).
- **Các loại** (PCC-2 **Article 501**): **thuỷ lực**, **khí**, **thuỷ–khí**, **thử kín (tightness)**, **thử rò khi vận hành**.
  - Thuỷ lực, khí, thuỷ–khí: xác nhận **toàn vẹn tổng thể**. Thuỷ lực phổ biến hơn vì **an toàn**; **thử khí nguy hiểm hơn nhiều** do **năng lượng tích trữ lớn** → xét mọi phương án khác trước. Áp thử theo **tiêu chuẩn chế tạo gốc**; áp thử khí **thường thấp hơn** thuỷ lực.
  - **Thử kín**: trước khi cho chất vào; cho hệ **đã thử áp**, **mối hàn khép kín**, hệ **được miễn** thử áp; thường dùng **không khí, khí trơ**; ưu tiên **thử rò nhạy theo B31.3**; áp **không quá 35 % áp thiết kế**.
  - **Thử rò khi vận hành**: lúc **khởi động**, khi không cần xác nhận kết cấu và **chấp nhận được hậu quả** nếu rò; dùng **chất vận hành**.
  - Luôn **kiểm bằng mắt** tìm rò; không quan sát được thì **theo dõi sụt áp** nếu chủ sở hữu chấp thuận.
- **Thực hiện** (13.3): chuẩn bị theo **API 570 §5.11**; PCC-2 Art. 501.
  - Thử lỏng: **xả hết khí** qua lỗ thông ở **mọi điểm cao**; khí bị nén làm vỡ **dữ dội hơn**.
  - **Không quá áp** bộ phận có **áp thiết kế thấp hơn** (vd **khe co giãn**).
  - **Đồng hồ hiệu chuẩn**, đúng dải, theo dõi kỹ; khi hết khí **áp tăng rất nhanh**, có thể gây **sốc**.
  - Nguồn áp thường là **bơm**; nếu không đủ cột áp có thể **bơm nitơ chai vào đỉnh** sau khi đầy nước (đưa chất nén được vào nhưng ít). Có thể quá áp thì lắp **thiết bị xả áp**.
  - Chất thử: **nước** (có thể thêm chất ức chế, **chống đông**, chất làm ướt); **chất lỏng sản phẩm** nếu không độc, không dễ cháy; **hơi**; **khí** (không khí, CO2, N2, He, khí trơ) (B31.3 hạn chế hơi và khí).
  - Nước **không hợp** cho: **ống axit, hệ lạnh sâu, hệ sấy khí**. **Nước muối không ức chế** ăn mòn hợp kim màu, **SCC inox austenit**, ăn mòn thép ferit, rỗ trim van. **Nước tự nhiên có vi khuẩn** → **MIC** nếu để lâu; inox austenit **đã hỏng sau 2–5 tuần**.
  - Trời lạnh: **chống đông** (không hại cống), làm ấm bằng hơi; xét **nhiệt độ chuyển tiếp** để tránh **gãy giòn**.
  - **Thử hơi**: áp **không quá áp vận hành**; ưu điểm làm nóng ống, **bật thuốc hàn (flux)** ra khỏi mối hàn mà thử nước có thể bỏ qua; nhược: **ngưng tụ**, khó thấy rò hơi áp cao, **bỏng**, chất nén được. B31.3 cho thử rò với chất vận hành cho **Category D** (không cháy, không độc, **≤ 366 °F (186 °C)**); ống khác dùng hơi thì theo **quy tắc thử khí B31.3**.
  - **Thử khí** với **nước xà phòng, chất tạo bọt, máy dò âm** đôi khi cho phép với **ống nhỏ**; ưu tiên **khí trơ**; **không dùng khí nén** nơi có thể có **chất dễ cháy**. Thử khí phát hiện **rò mà thử nước không thấy**; **N2, He thẩm thấu tốt hơn không khí** → dùng khi rất quan trọng. Khí trơ gây **ngạt** ở mọi giai đoạn. Theo đúng **B31.3**, loại bỏ điều kiện **gãy giòn**.
- **Lưu ý** (13.4): giữ áp đỉnh trong thời gian quy định; áp thay đổi do **nhiệt độ** hoặc **rò**; **sau khi giảm áp** mới kiểm kỹ bề mặt tìm rò, **biến dạng**. Áp, thời gian, quy trình theo tiêu chuẩn chế tạo **xét chiều dày hiện có**. Thử nước xong phải **xả hết**; không xả hết thì **xử lý nước** (chất ức chế chống MIC). Inox **300**: chú ý **Cl SCC**, kiểm soát **clorua** trong nước. Thử khí: dùng **máy dò rò UT, nước xà phòng** (quét lên mối hàn, mối nối, tìm bọt).
- **An toàn** (13.5): **năng lượng tích trữ khi thử khí lớn hơn nhiều** thử thuỷ lực; **rào khu vực**; giữ **khoảng cách an toàn** tới khi xả áp (PCC-2 Art. 501 có cách tính theo năng lượng); thử khí thường cần **phân tích rủi ro và phê duyệt cấp cao hơn**. Ống lớn và **giá đỡ có thể không chịu được trọng lượng nước** → kỹ sư xác nhận; nếu không thì xét **thử khí**. **Bích mù** đủ dày; nếu phát sinh nhu cầu thử sau kiểm tra, sửa chữa thì **đánh giá lại bích mù cách ly**. **Hạn chế số người** trong khu vực.

## Hồ sơ và báo cáo (14)

- Giữ hồ sơ đầy đủ là trách nhiệm của người kiểm tra và yêu cầu pháp luật (**OSHA 29 CFR 1910.119**). Dùng **IDMS** để đánh giá và định ngày kiểm tới.
- Hồ sơ nên có: **ngày lắp đặt ban đầu**; vật liệu; **đo dày ban đầu (baseline)**; vị trí, ngày các lần đo sau; **chiều dày loại bỏ tính được**; sửa chữa, thay thế; **sửa tạm**; thay đổi vận hành (đổi dịch vụ); **FFS**; **RBI**.
- Ba loại thông tin: (1) **dữ liệu cơ bản** (**hồ sơ cố định** theo API 570: bản vẽ chế tạo, báo cáo dữ liệu, thiết kế, thử vật liệu); (2) **ghi chép hiện trường**; (3) **"hồ sơ liên tục"** (**hồ sơ tiến triển** theo API 570: lịch sử vận hành, kết quả kiểm trước, bảng tốc độ ăn mòn, sửa chữa).
- **Bản vẽ isometric** (14.2.1): nhận dạng hệ, mạch (vị trí, cỡ, vật liệu, dòng, điều kiện); điểm mở để kiểm bằng mắt, chỗ cần thay; **phiếu dữ liệu hiện trường** (vị trí đo dày, ăn mòn, đoạn cần thay); hỗ trợ lần sau; ghi **sửa tạm (kẹp, quấn)**. Có thể thêm schedule, **vị trí giá đỡ**, **SAI**, số **P&ID**.
- **Hệ mã số** (14.2.2): nhận dạng duy nhất **đơn vị, hệ thống, mạch, CML**.
- **Xem lại hồ sơ** (14.2.4): **ngay sau** kiểm tra để định ngày kiểm tới; lập danh sách chỗ **gần chiều dày loại bỏ**, chỗ **tốc độ ăn mòn cao**, chỗ cần điều tra thêm → lịch kiểm khi chạy và khi dừng; danh sách sửa, thay gửi **bảo trì đủ sớm** để mua, chế tạo vật tư.
- **Cập nhật** (14.2.5): trong thời gian hợp lý, nhiều nơi quy định **trong vài tuần**. **Audit hồ sơ** (14.2.6) định kỳ so với tiêu chuẩn, sổ tay QA, quy trình.
- **Báo cáo** (14.3) cho: kiểm bên trong, khi vận hành, đo dày, NDE, bên ngoài, **ống rung**, kiểm bổ sung (**điểm tiếp xúc, chân giả**), CUI, **sự kiện lân cận** (**rò lớn gần đó**, **phun nước áp cao** thiết bị trên cao, **lũ, bão**, **cháy** nhất là kết cấu trên cao). Báo cáo đề nghị sửa: **vị trí (kèm isometric)**, mô tả, **lý do phải sửa**, dữ liệu (tốc độ ăn mòn, chiều dày, tuổi thọ còn lại), tham chiếu báo cáo NDE, kế hoạch sửa, **ngày phải hoàn thành**.
- **Annex A**: checklist kiểm bên ngoài (rò, lệch, rung, giá đỡ, ăn mòn ngoài, bảo ôn…).

## Thống kê mạch (Annex C)

- Kết hợp **thống kê mô tả** và **đồ thị** (đồ thị xác suất) cho kết quả hữu ích nhất; người **có năng lực** do chủ sở hữu chỉ định đánh giá.
- Phân bố hai tham số thường dùng: **chuẩn, log chuẩn, Weibull**. Điểm **lệch xa đường khớp** có thể là **ăn mòn cục bộ** hoặc dữ liệu bất thường.
- Phải hiểu cơ chế: dữ liệu có thể **trông chuẩn** chỉ vì **CML đặt sai chỗ**, bỏ sót vùng hư hỏng nặng.
- Ứng dụng:
  1. **Tách tốc độ dài hạn và ngắn hạn**: dịch **tham số vị trí** (trung bình) = tốc độ thay đổi; đổi **tham số hình dạng** (độ lệch chuẩn) = mức **cục bộ** thay đổi. So khoảng **1 năm với 5 năm** dễ **gây hiểu nhầm**; nếu sai số đo chi phối thì độ tản theo **căn bậc hai thời gian**.
  2. **Sàng lọc đều và cục bộ**: dịch vụ **đều** thường theo **phân bố chuẩn**; dịch vụ **cục bộ mạnh** (**amoni bisunfua, axit naphthenic**) khớp **log chuẩn** với tham số hình dạng **rộng**.
  3. **Tốc độ đại diện** cho mạch: dịch vụ đều có thể dùng **trung bình**; dịch vụ cục bộ cần **xác suất cao hơn**; muốn thêm an toàn dùng **khoảng tin cậy trên**.
  4. **Kiểm tra thiết kế mạch**: khớp kém → **nhóm lại** (vd **co, lưng co** tốc độ cao hơn thì vẽ riêng). Cách không vẽ: **hệ số biến thiên (covariance) > 10 %** gợi ý có **quần thể con**.
  5. **Ngoại lai**: **không loại bỏ** trừ khi **xác định được nguyên nhân**; xem kỹ để loại trừ ăn mòn cục bộ.
  6. Ước tính chiều dày ở **mức xuất hiện thấp**, hoặc **xác suất chạm tmin**.

<div class="trap"><b>Bẫy:</b> (1) Hạ định mức làm <b>tăng</b> dư ăn mòn, không giảm. (2) Hàn, cắt, mài trên chi tiết chịu áp không phải cải tạo thì là sửa chữa. (3) Thử kín không quá 35 % áp thiết kế. (4) Inox austenit hỏng do nước thử để lại sau 2–5 tuần. (5) Thử hơi không quá áp vận hành. (6) Ngoại lai không được bỏ khi chưa rõ nguyên nhân. (7) Ăn mòn cục bộ khớp log chuẩn, không phải chuẩn.</div>
:::

::: cm
## Kết quả, FFS, hạ định mức (11, 12.1)

Đánh giá: báo cáo đủ, chỉ thị định cỡ đúng, phù hợp vận hành. Hành động: tuổi thọ đủ → lưu; không đủ hoặc dưới tmin → sửa, hạ định mức (vd hàn đắp rỗ sâu và hạ định mức); thiết bị đang dừng → sửa trước khi chạy. FFS: ăn mòn (sàng lọc so CA rồi API 579-1), không ăn mòn (API 579-1); có nơi cần chương trình FFS được duyệt. Hạ định mức giảm MAWP/nhiệt độ, giảm tmin, tăng CA, xem lại van an toàn.

## Sửa chữa (12.1.2, 12.2)

API 570, PCC-2. Người kiểm tra: dữ liệu, phạm vi, tính toán, ITP và điểm dừng, WPS/PQR (IX, 577, 582), WPQ, MTR, NDE; theo dõi NDE, nhiệt luyện, độ cứng, thử áp; hồ sơ. Hàn, cắt, mài không phải cải tạo là sửa chữa. Ăn mòn là khuyết tật hay sửa nhất; rỗ sâu hơn CA → API 579-1 hoặc sửa; nứt sâu hơn CA → kỹ sư đánh giá (Part 9). Sửa tạm khi chờ vật tư; tìm nguyên nhân. Kiểm sửa: khoét hồ quang cẩn thận, hai phía nếu xuyên, MT/PT xác nhận đã hết nứt, kiểm sau lớp đầu; đủ bền thì chỉ vát côn; miếng vá chèn hiệu suất ≥ mối nối gốc; lót kim loại PT/MT; thử áp hoặc NDE thay thế (PCC-2 Art. 500).

## Thử áp (13)

Theo API 570; ống chôn, tiện ích, ống dài, manifold, ống nhỏ, sau làm sạch hoá chất, theo luật. Category D thử với chất vận hành ≤ 150 psi. PCC-2 Art. 501: thuỷ lực, khí, thuỷ–khí, thử kín (≤ 35 % áp thiết kế, thử rò nhạy B31.3), thử rò khi vận hành. Xả khí ở điểm cao; không quá áp khe co giãn; đồng hồ hiệu chuẩn; N2 bổ sung; van xả áp. Chất thử và hạn chế (axit, lạnh sâu, sấy khí; nước muối; MIC 2–5 tuần với inox; chống đông; gãy giòn). Hơi ≤ áp vận hành, bật flux; Category D ≤ 366 °F. Thử khí: khí trơ, không dùng khí nén nơi có chất cháy, N2/He thẩm thấu, ngạt, B31.3. Xả nước, xử lý nước, clorua với inox 300; xà phòng, máy dò UT. An toàn: năng lượng tích trữ, rào, khoảng cách (PCC-2 Art. 501), phê duyệt; giá đỡ chịu nước; bích mù đủ dày; hạn chế người.

## Hồ sơ (14), Annex A, C

OSHA 1910.119; IDMS; nội dung hồ sơ (ngày lắp, vật liệu, baseline, các lần đo, chiều dày loại bỏ, sửa, sửa tạm, đổi dịch vụ, FFS, RBI); dữ liệu cơ bản, ghi chép hiện trường, hồ sơ liên tục. Isometric; mã số; xem lại ngay sau kiểm; cập nhật trong vài tuần; audit; báo cáo (kể cả sự kiện lân cận) và nội dung báo cáo đề nghị sửa. Annex C: chuẩn, log chuẩn, Weibull; dài hạn và ngắn hạn; đều (chuẩn) và cục bộ (log chuẩn rộng); tốc độ đại diện; nhóm lại (covariance > 10 %); không bỏ ngoại lai khi chưa rõ nguyên nhân.
:::

::: en
## Results, repair, testing, records

- Follow-up: remaining life beyond next inspection → file it; shorter, or thickness below tmin → repair, rerate or both (e.g., weld-build deep pits and derate for the rest); out-of-service equipment is fixed before return.
- FFS: corrosion damage screened against design CA then API 579-1; non-corrosion damage uses API 579-1. Some jurisdictions require an approved FFS program.
- **Rerating** lowers MAWP/temperature, lowers required thickness and **increases corrosion allowance**; review relief valve set pressure and orifice.
- Repairs per API 570 and PCC-2; the inspector supplies field data, reviews scope and calculations, sets NDE hold points, reviews WPS/PQR, welder qualifications, MTRs, NDE procedures. Any welding, cutting or grinding on a pressure component that is not an alteration is a repair. Scattered pits deeper than CA → API 579-1 or repair; cracks deeper than CA → engineer. Remove cracks fully (verify with MT/PT), check after the first pass; insert patches need joint efficiency ≥ the original.
- Pressure tests (PCC-2 Article 501): hydrostatic, pneumatic, hydropneumatic, **tightness (≤ 35 % of design pressure)**, in-service leak. Category D service tests limited to 150 psi. Vent all air; protect low-rated components; calibrated gauges. Water unsuitable for acid, cryogenic, air-dryer systems; austenitic SS failed after **2–5 weeks** of residual water (MIC). Steam tests not above operating pressure. Pneumatic: inert gas, no compressed air where flammables may be present, asphyxiation hazard, far greater stored energy, barricades and safe distance.
- Records (OSHA 1910.119): installation date, materials, baseline, later readings, retirement thickness, repairs (incl. temporary), service changes, FFS, RBI; basic data, field notes, continuous file. Update within weeks; audit regularly. Reports include neighboring events (nearby leaks, hydro-jetting, floods, fires).
- Annex C: normal, log-normal, Weibull; uniform services tend to normal, localized (NH4HS, naphthenic acid) to wide log-normal; covariance > 10 % suggests subpopulations; never discard outliers without a cause.
:::
