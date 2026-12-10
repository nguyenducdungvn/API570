---
id: M11.3
title_vi: Thử tại chỗ, đại tu ở xưởng, thử áp đặt "như nhận", van nồi hơi và hồ sơ PRD (RP 576 6.4.3–6.5, §7)
title_en: In-place testing, shop overhaul, as-received testing, boiler valves and PRD records (RP 576 6.4.3–6.5, Section 7)
bok: V (RP 576)
status: reviewed
updated: 2026-12-10
refs: API RP 576 5th Ed. 2024, 6.4.3, 6.4.4, 6.5, 7.1–7.3, Annex A, Annex B | API 510, API 570, API 653 | API 526, 527, 581, 585, 751 | ASME BPVC Section I PG-71.3.1, Section VIII UG-153, Section XIII 3.6, 3.8, Appendix B-4 | NB-18, NB-23
objectives_vi: Biết khi nào được thử van tại chỗ và hạn chế của phương pháp | Hiểu nguyên lý và rủi ro của thử có lực nâng hỗ trợ (lift assist) | Nắm trình tự an toàn khi tháo PRD khỏi thiết bị đang chạy | Thực hiện thử áp đặt "như nhận" và diễn giải kết quả | Nắm dung sai áp đặt và thử độ kín | Biết đặc thù van an toàn nồi hơi | Biết nội dung và mục đích hồ sơ PRD
objectives_en: Know when in-place testing is acceptable and its limits | Understand lift assist testing and its hazards | Follow safe removal of PRDs from operating equipment | Perform and interpret the as-received pop test | Apply set pressure tolerances and seat tightness tests | Know the special case of boiler safety valves | Know what PRD records contain and why
terms: thử có lực nâng hỗ trợ = lift assist testing | nửa hành trình nâng = half of full lift | thiết bị hạn chế hành trình = restricted lift device | thử áp đặt như nhận = as-received set pressure (pop) test | như tháo ra = as-removed | kẹt đóng = stuck shut | không mở khi có yêu cầu = failure to open | áp rỉ = simmer pressure | khối thử = test block | thẻ thông số = specification card | hồ sơ lịch sử = historical (service) record | báo cáo vận hành = in-service report | phụ kiện mềm = soft goods
---
::: dd
## 6.4.3 Thử van lò xo tác động trực tiếp mà không tháo khỏi thiết bị

- Thường **kinh tế và hiệu quả hơn khi đưa về xưởng**. Kiểm tại chỗ chỉ phù hợp khi dịch vụ **sạch, không gây bẩn** (vd trạm thu gom khí) và kinh nghiệm cho thấy an toàn.
- Thử tại chỗ **không có đủ ưu điểm của khối thử** (Annex A); van **đế kim loại** cho kết quả **không chính xác** nếu **thể tích phía trước không đủ để van mở tới khoảng nửa hành trình**.
- Khi an toàn: đóng van chặn vào/ra, **tháo nắp (bonnet)** để kiểm, thử, sửa nhỏ bởi người có năng lực; **sửa lớn → đưa về xưởng**.
- **Cách thử thay thế** (6.4.3.2): thử áp đặt và rò bằng **khí trơ qua van xả (bleeder)** → **kém hơn** khối thử; nếu thể tích không đủ cho nửa hành trình → dùng **thiết bị hạn chế hành trình** tránh hỏng van do đóng quá nhanh.
- **Thử có lực nâng hỗ trợ (lift assist)** (6.4.3.3): thiết bị tác dụng **lực nâng phụ** lên giá đỡ đĩa và trục, xác định thời điểm mở và lực tại đó.
  - **Áp đặt = lực tại lúc mở ÷ diện tích đế + áp đầu vào.**
  - Hữu ích ở dịch vụ **sạch**; hỏi nhà sản xuất van và nhà cung cấp dịch vụ; chủ sở hữu phải xác nhận **cơ quan quản lý địa phương chấp nhận**.
  - Rủi ro: **không dùng được khi có tổ hợp đĩa nổ/van**; đưa vật lạ vào mặt tựa; xả môi chất ra khí quyển; ống xếp hỏng → xả qua lỗ nắp; thiết bị điện tử phải phù hợp **vùng nguy hiểm cháy nổ**; van có thể **không đóng kín** sau thử; áp vào quá sát áp đặt có thể làm van mở; tiếp xúc môi chất khi tháo nắp chụp.
  - **Cảnh báo:** lift assist chỉ xác định **áp mở**, **không phải hoạt động thường xuyên** để đánh giá toàn vẹn; **không kiểm** ống vào/ra bẩn, **không thay** việc tháo kiểm vật lý, **không xác minh blowdown** và **độ kín ở 90 % áp đặt**.

## 6.4.4 Kiểm tra, đại tu ở xưởng

- **Chung** (6.4.4.1): khi tháo PRD, **kiểm ống vào/ra** có cặn (ghi lại, làm sạch; RT hoặc NDE nếu cần); **che kín đầu ống** sau kiểm, nhưng trước đó xác nhận thiết bị nối không bị ảnh hưởng (vd **chân không**).
- **Tháo khỏi hệ đang chạy** (6.4.4.2): lập kế hoạch để **rút ngắn thời gian**; cẩn thận để **không làm mất giá trị thử "như nhận"**.
  - **An toàn:** vận hành phải ổn định, có giấy phép. Nhiều PRV có **áp đặt cao hơn định mức bích đầu ra** → **đóng van chặn đầu vào trước** rồi mới đóng đầu ra, và **xả áp thân van ngay** sau khi đóng van chặn đầu ra. Nếu không bịt đầu vào thì đầu ra phải **luôn được xả** hoặc bịt mù (van vào và PRV có thể rò làm quá áp đầu ra). Kiểm **ống và van chặn đủ đỡ** trước khi tháo; sau khi lắp lại kiểm ống **không gây tải** lên thân van (méo → rò, đổi áp đặt, kẹt). Chất độc kẹt trong van (vd xút) → PPE, khử nhiễm.
  - **Trình tự tháo PRD khi thiết bị đang chạy** (a–h): **chỉ người có năng lực** đóng van chặn (Section XIII Appendix B-4), có thể cần **bảo vệ quá áp thay thế**; **xả khoảng giữa PRD và van chặn** tới nơi an toàn (xả môi chất kẹt, kiểm van chặn có kín); nếu xả vào **ống góp chung** mà không có van chặn phía sau → lắp **bích mù** (tránh xả ngược khi van khác mở, tránh khí lọt vào khi ống góp chân không, tránh dòng ngược); sửa tại chỗ → có **bích mù hoặc cô lập chắc chắn** trước khi tháo dù chỉ một phần; **che đầu ống, van** khi tháo (lưu ý tác hại chân không khi bịt lỗ thông); đĩa nổ đi kèm đã tháo → theo nhà sản xuất (**không dùng lại**); **tháo hết bích mù** sau khi lắp lại; **mở van chặn và khoá hoặc niêm ở vị trí mở**.
  - Van chặn phải **đủ tiết diện (full port)**. Có **PRV dự phòng lắp sẵn** → **van chặn đầu vào của van dự phòng đóng**, đầu ra khoá mở/niêm hoặc có xả. Dịch vụ ăn mòn mạnh (axit HF chính) → xác minh van chặn mở hoàn toàn (vd **chụp RT**, API 751).
  - Van chặn cô lập được dùng cho PRD **Section VIII**; **không cho phép** cho van hơi **Section I** (trừ PG-71.3.1). **PRV không phải van cô lập chắc chắn** khi thiết bị dừng.
- **Vận chuyển về xưởng** (6.4.4.3): đối xử như **dụng cụ đo**. Van bích **bắt bu lông lên pallet ở tư thế đứng**; bảo vệ ren; **bịt đầu vào/ra, lỗ xả, lỗ thông nắp**; bảo vệ ống pilot; **buộc cần nâng** (dây gắn thẻ để tháo trước khi đưa vào vận hành); **cầm đĩa nổ ở mép**. Vận chuyển sai → **thử "như nhận" sai** → chỉnh chu kỳ sai.
- **Kiểm ống vào/ra** (6.4.4.4): khi van chặn đóng thì khó kiểm trực tiếp; dịch vụ bẩn → **chụp profile hoặc NDE**. Tình trạng ống ở PRD **phản ánh tình trạng ống công nghệ** không nhìn thấy được.
- **Kiểm ban đầu** (6.4.4.5): **kiểm bằng mắt ngay khi tháo** (cặn có thể rơi mất khi chở); lấy mẫu cặn, ghi vị trí. **Chất tự cháy (FeS)**, axit, xút: thận trọng; van axit/xút **trung hoà ngay sau khi thử pop**; HF theo API 751. Đĩa nổ bảo vệ PRV: kiểm đĩa cùng lúc với PRV.
- **Kiểm bằng mắt "như nhận"** (6.4.4.6), sau khi thử pop: mặt bích, ren, **lò xo** (ăn mòn, nứt, đúng dải áp), ống xếp, vị trí vít chỉnh, ống phun vào/ra, mặt ngoài, **chiều dày thân**, vật liệu khớp thẻ, pilot. Có ăn mòn/cặn bất thường → **người kiểm tra của chủ sở hữu tham gia**.

## 6.4.4.7–6.4.4.8 Thử áp đặt "như nhận"

- Thử **trước khi làm sạch** (làm sạch có thể gỡ cặn đã cản van mở → kết quả sai). Dịch vụ axit, xút, độc: dùng **bàn thử dựng tại hiện trường** hoặc bàn thử di động. Kiểm **niêm** trên nắp vít chỉnh áp và vít vòng blowdown. Tăng áp chậm; áp van xả được ghi là **áp đặt "như nhận"**; so với biển tên hoặc hồ sơ đại tu.
- Diễn giải:
  - Mở **ở CDTP** → không cần thử thêm.
  - Mở **cao hơn CDTP** → **thử lần hai**; lần hai mở gần CDTP → có thể do **cặn**; lần hai vẫn ngoài dung sai → đặt sai từ đầu hoặc thay đổi khi vận hành.
  - **Không mở ở 150 % CDTP → coi như kẹt đóng (stuck shut).**
  - Mở **thấp hơn CDTP** → lò xo yếu, đặt sai, mặt tựa hỏng, thay đổi khi vận hành.
  - **Lần thử đầu tiên** là kết quả "như nhận" được ghi và dùng để **xác định chu kỳ**.
  - Dừng thử trước khi đạt áp đặt (vd **"rò quá nên không nâng được"**) → **coi là trượt**.
  - Van **quá bẩn**, thử có thể hỏng đế → chủ sở hữu có thể **bỏ thử "như nhận"** nhưng **rút ngắn chu kỳ**; lần sau vẫn bẩn → rút ngắn tiếp hoặc giảm bẩn; tìm nguồn gây bẩn.
- Các dạng trượt (6.4.4.8): kẹt đóng/không mở/rò quá; mở một phần; mở trên dung sai; rò; mở sớm; kẹt mở. **Chủ sở hữu định nghĩa tiêu chí trượt.** **API 581**: không mở ở **130 %** áp đặt = **không mở khi có yêu cầu**; nhiều nơi dùng **150 %** làm ngưỡng **kẹt đóng** và dừng thử (có nơi dùng thấp hơn vì an toàn). Điều tra **nguyên nhân gốc** → kế hoạch khắc phục (rút chu kỳ, đổi thiết kế, vật liệu, loại PRD).

## 6.4.4.9–6.4.4.15 Tháo, làm sạch, sửa, lắp, đặt áp, thử kín, hồ sơ

- **Tháo rời** (6.4.4.9): nếu đã thử đúng chu kỳ (API 510, 570, 653) và thử "như nhận" đạt → **có thể không cần tháo rời**, trừ khi muốn phục hồi như mới. Van hydrocacbon nhẹ: **làm sạch trước khi tháo** tránh bắt lửa do tia lửa.
- **Làm sạch, kiểm** (6.4.4.10): đánh dấu, tách riêng chi tiết từng van; làm sạch ống phun, lò xo, giá đỡ đĩa, dẫn hướng, đĩa (dung môi, chải, **phun bi thuỷ tinh**, cạo). Kiểm mặt tựa bằng **dưỡng đế**, độ phẳng bằng **vòng rà, mặt phẳng quang học**; lò xo kiểm **độ cứng lò xo (spring rate)**, nứt, ăn mòn; khe hở dẫn hướng – đĩa; ống xếp rò, nứt, mỏng. **Ống xếp bị bẹp** → có thể đã chịu **áp ngược lớn hơn thiết kế** (cặn tắc phía sau hoặc lưu lượng xả lớn hơn thiết kế) → tìm nguyên nhân.
- **Sửa, thay** (6.4.4.11): thay chi tiết mòn quá dung sai; **lò xo, ống xếp hỏng và chi tiết dùng một lần thay luôn**; **mọi phụ kiện mềm (soft goods) thay hết** dù còn tốt; phụ tùng **từ nhà sản xuất van**; mặt tựa đĩa, ống phun **gia công hoặc rà**.
- **Lắp lại** (6.4.4.12): **không bôi dầu mặt tựa**; kiểm khe hở; chỉnh lò xo gần áp đặt; đặt vòng blowdown theo nhà sản xuất và **ghi lại vị trí**.
- **Đặt áp** (6.4.4.13): chỉnh lò xo lần cuối; **không vượt giới hạn chỉnh** của lò xo, cần thì **thay lò xo**. Cho van **bật ít nhất một lần** để xác nhận; có nhà sản xuất khuyên **ba lần**.
  - Dung sai (**Section VIII**, theo **Section XIII 3.6, 3.8**): **±2 psi (±15 kPa) khi ≤ 70 psi (500 kPa)**; **±3 % khi > 70 psi**. Van theo **UG-153(a)(3)**: **0 % tới +10 %**.
  - Áp đặt **dưới 15 psig** (vd van phụ trên bể **API 620**): ±2 psi có thể quá lớn → chủ sở hữu quy định dung sai và độ chính xác đồng hồ.
  - Thử bằng nước: **dòng nước nhỏ liên tục** thường cho biết đạt CDTP (NB-18). **Xả nước và làm khô** trước khi lắp; van phụ thử nước **không để chỗ có thể đóng băng**.
- **Thử độ kín** (6.4.4.14): tăng áp tới **áp rỉ do nhà sản xuất quy định (thường 90 % CDTP)**, quan sát phía xả; mức rò cho phép theo **API 527** (bộ dò rò Figure 43, tương ứng **0,3 ft³ trong 24 h**). Kiểm rò nắp, ống xếp, gioăng, ống phụ. **Hệ kín → thử áp ngược** các mối nối nắp–thân, ống xếp, nắp chụp, ống phun.
- **Hồ sơ** (6.4.4.15): hoàn tất **trước khi đưa van vào vận hành**; Annex B; thuật ngữ biển tên khi sửa: **API 526**.

## 6.5 Van an toàn lò xo trên thiết bị đốt (nồi hơi)

- Thiết kế, lắp theo **luật, quy chuẩn nồi hơi**; RP 576 có thể **không áp dụng hoặc mâu thuẫn**.
- Van có thể **hàn liền** vào nồi hơi → thử định kỳ bằng **nâng áp hơi** tới khi van tác động, dùng **đồng hồ hiệu chuẩn chính xác**, ghi **độ tích áp (accumulation) và blowdown**.
- **Section I** yêu cầu **cơ cấu nâng** để nâng đĩa khi áp làm việc **≥ 75 % áp đặt** (kiểm chi tiết chuyển động tự do); có nơi cấm dùng hoặc buộc dây.
- Van bích có thể tháo thử định kỳ theo cơ quan quản lý, thường **thử bằng hơi**. Một số nơi cho **lift assist** cho van hơi.

## §7 Hồ sơ và báo cáo

- **7.1:** hệ thống hồ sơ, báo cáo **thiết yếu**, càng **đơn giản, rõ ràng** càng tốt. **Hồ sơ là công cụ** thực hiện chương trình; **báo cáo là phương tiện phân phối** công cụ đó cho các bên; báo cáo lưu lại thành hồ sơ lâu dài.
- **7.2:** mỗi PRD có **hồ sơ đầy đủ, lâu dài**: **dữ liệu thông số (kể cả tính toán chọn cỡ)** và **lịch sử kiểm, thử tích luỹ liên tục**.
  - Hồ sơ thông số cung cấp: thiết kế cho vị trí lắp hoặc khi đổi điều kiện vận hành; **kích thước, vật liệu đúng** để giảm lỗi xưởng, sửa nhanh; thông tin để **mua van tương tự, lưu kho phụ tùng**. Cho phép lắp sẵn, thử một van giống hệt để **thay nhanh**, giảm thời gian thiết bị không được bảo vệ.
  - Hồ sơ lịch sử (ngày, kết quả kiểm, thử) cần cho **theo dõi, kiểm soát**: xem chu kỳ dự kiến có đạt; đánh giá van có hợp dịch vụ; phát hiện vấn đề thiết kế, vật liệu, **dùng sai**; là **cơ sở thực tế để đặt chu kỳ an toàn, kinh tế**.
  - Dữ liệu cho RBI nâng cao: lịch sử vận hành, áp, nhiệt, **tần suất yêu cầu xả**, **rò khi vận hành**, dịch vụ **xung, chu kỳ**, lịch sử **chatter, rung**.
- **7.3:** định dạng do **công ty tự chọn**; Annex B là mẫu (thông số, lịch sử, phiếu kiểm–sửa, báo cáo thử, báo cáo vận hành); nên quản lý bằng **cơ sở dữ liệu điện tử**.

<div class="trap"><b>Bẫy:</b> (1) Không mở ở <b>150 % CDTP</b> = kẹt đóng (thực hành của nhiều chủ sở hữu); API 581 coi không mở ở <b>130 %</b> là không mở khi có yêu cầu. (2) Kết quả "như nhận" là <b>lần thử đầu tiên</b>, thử <b>trước khi làm sạch</b>. (3) Dung sai Section VIII: <b>±2 psi tới 70 psi</b>, <b>±3 % trên 70 psi</b>. (4) Thử kín ở <b>90 % CDTP</b> (API 527). (5) Lift assist <b>không</b> xác minh blowdown, độ kín, ống bẩn. (6) Đóng van chặn <b>đầu vào trước</b>, rồi đầu ra, rồi xả thân van. (7) <b>Soft goods luôn thay</b>. (8) Section I cấm van chặn cô lập van an toàn (trừ PG-71.3.1).</div>
:::

::: cm
## Thử tại chỗ (6.4.3)

Thường đưa về xưởng; tại chỗ chỉ ở dịch vụ sạch. Van đế kim loại cần thể tích đủ để mở ~nửa hành trình, nếu không dùng thiết bị hạn chế hành trình; thử khí trơ qua bleeder kém hơn khối thử. Lift assist: áp đặt = lực mở/diện tích đế + áp vào; không dùng với tổ hợp đĩa nổ; rủi ro vật lạ, xả, ống xếp, vùng nguy hiểm, không đóng kín; không thay kiểm vật lý, không xác minh blowdown, độ kín 90 %; cơ quan quản lý phải chấp nhận.

## Xưởng (6.4.4)

Kiểm, che ống vào/ra (lưu ý chân không). An toàn: đóng van chặn vào trước, ra sau, xả thân; đầu ra luôn được xả hoặc bịt; đỡ ống; khử nhiễm. Trình tự a–h: người có năng lực, xả khoảng kẹt, bích mù ống góp chung, cô lập chắc trước khi tháo, che đầu, đĩa nổ không dùng lại, tháo bích mù, mở và niêm van chặn (full port; van dự phòng đóng đầu vào; HF xác minh bằng RT). Section I không van chặn. Vận chuyển đứng, bịt kín, buộc cần nâng, cầm đĩa nổ ở mép. Kiểm ngay khi tháo; FeS, axit, xút (trung hoà sau pop). Kiểm mắt "như nhận" (lò xo, ống xếp, chiều dày thân, vật liệu khớp thẻ).

"Như nhận": thử trước làm sạch; lần đầu được ghi; cao hơn CDTP → thử lại; 150 % CDTP kẹt đóng; thấp hơn → lò xo yếu, đặt sai, đế hỏng; dừng trước áp đặt = trượt; quá bẩn có thể bỏ thử nhưng rút chu kỳ. Trượt: kẹt đóng, mở một phần, mở cao, rò, mở sớm, kẹt mở; API 581 130 %; điều tra nguyên nhân gốc.

Tháo rời không bắt buộc nếu thử đạt đúng chu kỳ; làm sạch trước khi tháo van hydrocacbon nhẹ. Kiểm đế (dưỡng, vòng rà, mặt quang học), spring rate; ống xếp bẹp → áp ngược. Thay lò xo, ống xếp hỏng, chi tiết dùng một lần, mọi soft goods. Không bôi dầu mặt tựa. Bật ≥ 1 lần (có nơi 3). Dung sai ±2 psi ≤ 70 psi, ±3 % > 70 psi; UG-153(a)(3) 0/+10 %; < 15 psig chủ sở hữu định. Thử nước: làm khô; tránh đóng băng van phụ. Thử kín ~90 % CDTP (API 527), hệ kín thử áp ngược. Hồ sơ trước khi đưa vào vận hành (API 526).

## Nồi hơi (6.5), hồ sơ (§7)

Theo quy chuẩn nồi hơi; van hàn liền thử bằng nâng áp hơi; cơ cấu nâng khi ≥ 75 % áp đặt; van bích thử bằng hơi; có nơi cho lift assist. Hồ sơ: đơn giản, rõ; thông số (cả tính chọn cỡ) và lịch sử tích luỹ; dùng để sửa, mua, thay nhanh, đánh giá phù hợp, đặt chu kỳ; dữ liệu RBI (demand, rò, chu kỳ, chatter); định dạng tuỳ công ty, Annex B, CSDL điện tử.
:::

::: en
## In-place testing (6.4.3)

Shop testing is usually more economical and effective; in-place work suits clean, non-fouling service. Metal-seated valves need enough upstream volume to reach about half lift, otherwise use a restricted lift device. Inert gas through a bleeder is inferior to a test block. Lift assist: set pressure = load at opening ÷ seat area + inlet pressure. It cannot be used with a rupture disk/valve combination, carries hazards (debris, releases, bellows failure, electrical classification, valve may not reseat) and does not verify inlet/outlet fouling, blowdown or tightness at 90 % of set; jurisdictions must accept it.

## Shop inspection/overhaul (6.4.4)

Inspect and cover inlet/outlet piping (beware of vacuum). Close the inlet block valve first, then the outlet, and vent the body; keep the outlet vented or blinded. Removal steps: qualified person isolates, vent trapped volume, blind common headers, positive isolation before disassembly, cover openings, never reuse a removed rupture disk, remove blinds after reinstallation, open and seal block valves (full port; spare PRV inlet closed). Section I steam valves may not have isolation block valves. Ship valves upright and sealed, wire lifting levers, handle rupture disks by the edges. Inspect immediately on removal; take care with pyrophoric deposits, acids and caustic.

As-received test: before cleaning; the first test is recorded. Above CDTP, retest; no opening at 150 % of CDTP is treated as stuck shut (API 581 treats failure at 130 % as failure to open). Below CDTP suggests a weak spring, wrong setting or seat damage. A test stopped because the valve leaks too badly is a failure. Very fouled valves may skip the test but get a shorter interval. Owners define failure criteria and investigate root causes.

Disassembly is optional when the valve was tested on schedule and passed. Replace damaged springs and bellows, single-use parts and all soft goods. Never oil seating surfaces. Pop at least once (some say three times). Tolerance for Section VIII valves: ±2 psi up to 70 psi, ±3 % above 70 psi; UG-153(a)(3) valves 0 to +10 %. Seat tightness at the simmer pressure (often 90 % of CDTP) per API 527; backpressure-test valves on closed systems. Complete records before return to service.

## Boiler valves (6.5) and records (Section 7)

Boiler valves follow boiler codes; welded-in valves are tested by raising steam pressure; Section I requires a lifting device usable at 75 % of set pressure. Keep a simple, clear, permanent record for each PRD: specification data including sizing and a continuous history of inspections and tests. Records support repairs, purchasing, quick exchange, suitability review and interval setting; RBI benefits from demand rates, leakage, cyclic service and chatter history. Formats are company choice (Annex B samples), ideally in an electronic database.
:::
