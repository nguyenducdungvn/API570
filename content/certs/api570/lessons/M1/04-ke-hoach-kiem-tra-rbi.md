---
id: M1.4
title_vi: Kế hoạch kiểm tra và RBI
title_en: Inspection plans and RBI
bok: IV
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §5.1.1–5.1.3, §5.2.1–5.2.3, §5.3.1–5.3.2, §6.3.2 | API RP 574 (lập hệ thống, mạch ống và kế hoạch) | API RP 580, API RP 581 (RBI)
objectives_vi: Giải thích cách chia hệ thống và mạch ống | Biết ai lập kế hoạch kiểm tra, khi nào phải hỏi chuyên gia ăn mòn | Kể các yếu tố quyết định lịch kiểm tra và nội dung một kế hoạch | Nắm yêu cầu tối thiểu, tài liệu và tần suất cập nhật RBI
objectives_en: Explain systemization and circuitization | Know who develops the inspection plan and when a corrosion specialist must be consulted | List the factors for scheduling examinations and the contents of a plan | Know RBI minimum requirements, documentation and update frequency
terms: kế hoạch kiểm tra = inspection plan | chia hệ thống = systemization | chia mạch = circuitization | sơ đồ công nghệ = process flow diagram (PFD) | sơ đồ P&ID = piping and instrumentation diagram (P&ID) | cơ chế hư hỏng khả dĩ = credible damage mechanism | xác suất hư hỏng = probability of failure | hậu quả hư hỏng = consequence of failure | nhiệt độ chuyển dẻo–giòn = ductile-to-brittle transition temperature | xem lại hồ sơ = records review
---
::: dd
## Chia nhỏ trước, lập kế hoạch sau

Một phân xưởng có hàng nghìn mét ống. Muốn kiểm tra cho đúng, trước hết **chia theo kiểu hư hỏng**:
- **Hệ thống (system):** nhóm mạch cùng mục đích công nghệ, vẽ ở mức **PFD**. Ví dụ hệ thống hồi lưu đỉnh tháp.
- **Mạch (circuit):** chia nhỏ hơn ở mức **P&ID**, gom các đoạn ống **cùng vật liệu, cùng cơ chế hư hỏng, tốc độ hư hỏng gần giống nhau**.

Chia đúng thì mới chọn đúng phương pháp NDE cho đúng chỗ.

## Ai lập kế hoạch, cần hỏi ai?

**Mọi** hệ thống/mạch ống và **PRD** đi kèm trong phạm vi API 570 **phải** có kế hoạch kiểm tra. Kế hoạch do **inspector và/hoặc kỹ sư** lập. **Phải hỏi chuyên gia ăn mòn** để xác định các cơ chế hư hỏng khả dĩ và vị trí, ví dụ: ăn mòn cục bộ, nứt, ăn mòn dưới lớp chống cháy (CUF), hư hỏng luyện kim, ống chạy **trên 750 °F (400 °C)**, ống chạy **dưới nhiệt độ chuyển dẻo–giòn**.

Chọn phương pháp NDE dựa vào **khả năng phát hiện đúng cơ chế hư hỏng** đó.

## Lịch kiểm tra dựa vào gì?

Chín yếu tố: cơ chế hư hỏng; tốc độ hư hỏng; mức chịu đựng hư hỏng của thiết bị; khả năng phát hiện của NDE; chu kỳ tối đa trong code; mức độ (phạm vi) kiểm tra; lịch sử vận hành gần đây kể cả vượt IOW; hồ sơ MOC; đánh giá RBI hoặc phân cấp ống.

## Kế hoạch gồm những gì?

Loại kiểm tra (trong, ngoài, khi đang chạy, không xâm nhập); **ngày kiểm tra tới** cho từng loại; phương pháp và kỹ thuật NDE; phạm vi và vị trí CML; yêu cầu làm sạch bề mặt; yêu cầu thử áp nếu cần; sửa chữa đã biết; loại hư hỏng dự kiến hoặc đã gặp; vị trí hư hỏng dự kiến; yêu cầu tiếp cận và chuẩn bị. Kế hoạch **không bắt buộc** nằm trong một tài liệu, nhưng phải tra được dễ dàng.

## RBI: kiểm tra theo rủi ro

Rủi ro = **xác suất hỏng × hậu quả hỏng**.
- Xác suất: cơ chế hư hỏng, tình trạng hiện tại, **hiệu quả của các lần kiểm tra trước**.
- Hậu quả: môi chất, thương tích, môi trường, hư hại thiết bị, thời gian dừng máy.

Nếu dùng RBI thì phải theo yêu cầu tối thiểu của **API 580**; API 581 là bộ phương pháp tính. Kết quả RBI giúp chọn phương pháp NDE, phạm vi, chu kỳ, việc thử áp, và biện pháp giảm rủi ro.

**Cập nhật RBI** khi: sau **mỗi lần kiểm tra**; khi đổi công nghệ hoặc đổi bộ phận/giá đỡ có thể ảnh hưởng hư hỏng; khi có **hỏng hoặc phát hiện bất ngờ**. Và phải được **kỹ sư và inspector rà soát, phê duyệt tối đa 10 năm một lần**.

## Trước khi đi kiểm tra

- **An toàn:** cách ly, đặt bích mù, xả sạch dầu và khí độc, khí cháy trước khi mở ống.
- **Xem hồ sơ:** inspector **phải** nắm lịch sử ống: kết quả kiểm tra cũ, sửa chữa cũ, kế hoạch hiện tại, kinh nghiệm ống tương tự, lịch sử vận hành gần đây.

<div class="trap"><b>Đề hay hỏi:</b> "RBI phải được rà soát tối đa bao lâu?" → <b>10 năm</b>. "Ai lập kế hoạch kiểm tra?" → <b>inspector và/hoặc kỹ sư</b>, có tham vấn chuyên gia ăn mòn. "Mạch ống xác định ở mức sơ đồ nào?" → <b>P&ID</b>.</div>

<div class="tip"><b>Ghi nhớ:</b> "Hệ thống theo PFD, mạch theo P&ID. Rủi ro = xác suất × hậu quả. RBI: sau mỗi lần kiểm tra cập nhật, 10 năm phải duyệt lại."</div>
:::
::: cm
## Chia hệ thống và mạch ống (§5.1.1)

Để lập kế hoạch kiểm tra (phạm vi, tần suất, kỹ thuật, vị trí), đường ống nên được chia thành **hệ thống** và **mạch**. Hệ thống (còn gọi corrosion system/loop) là tập hợp mạch có chung mục đích công nghệ, thường xác định ở mức **PFD**; mạch thường xác định ở mức **P&ID**. Đặc điểm chung của một hệ thống: mục đích công nghệ, sơ đồ điều khiển, thành phần dòng, điều kiện vận hành thiết kế, cùng bộ IOW. Chia mạch là chia tiếp thành các đoạn/bộ phận có chung cơ chế hư hỏng, cùng vật liệu, tốc độ và dạng hư hỏng tương tự. Xem RP 574.

## Lập kế hoạch kiểm tra (§5.1.2)

Kế hoạch kiểm tra **phải** được lập cho mọi hệ thống/mạch ống và PRD đi kèm trong phạm vi code, do **inspector và/hoặc kỹ sư** lập. **Phải** tham vấn **chuyên gia ăn mòn** để xác định cơ chế hư hỏng khả dĩ và vị trí, ví dụ ăn mòn cục bộ, nứt, CUF, hư hỏng luyện kim, ống vận hành trên **750 °F (400 °C)**, ống vận hành dưới nhiệt độ chuyển dẻo–giòn. Phương pháp và phạm vi NDE **phải** dựa trên khả năng phát hiện cơ chế hư hỏng.

Lịch kiểm tra **phải** xét: (a) cơ chế hư hỏng (API 571); (b) tốc độ tiến triển; (c) mức chịu đựng của thiết bị với dạng hư hỏng; (d) khả năng của NDE; (e) chu kỳ tối đa trong code/tiêu chuẩn; (f) phạm vi kiểm tra; (g) lịch sử vận hành gần đây, kể cả vượt IOW; (h) hồ sơ MOC; (i) đánh giá RBI hoặc phân cấp ống. Kế hoạch **phải** được xem lại và sửa khi xuất hiện yếu tố có thể ảnh hưởng cơ chế hoặc tốc độ hư hỏng.

## Nội dung kế hoạch (§5.1.3)

Kế hoạch **phải** gồm các nhiệm vụ và lịch kiểm tra cần thiết để theo dõi cơ chế hư hỏng. Kế hoạch **nên**: (a) xác định loại kiểm tra (trong, ngoài, on-stream, không xâm nhập); (b) ngày kiểm tra tới cho từng loại; (c) phương pháp và kỹ thuật NDE; (d) phạm vi, vị trí kiểm tra tại CML; (e) yêu cầu làm sạch bề mặt; (f) yêu cầu thử áp (loại, áp suất, nhiệt độ, thời gian); (g) sửa chữa đã biết hoặc đã lên kế hoạch; (h) loại hư hỏng dự kiến hoặc đã gặp; (i) vị trí hư hỏng dự kiến; (j) yêu cầu tiếp cận và chuẩn bị. Có thể bắt đầu từ kế hoạch mẫu; kế hoạch có thể không nằm trong một tài liệu nhưng phải tra cứu được dễ dàng.

## RBI (§5.2, §6.3.2)

RBI có thể dùng để xác định chu kỳ hoặc ngày đến hạn, loại và phạm vi kiểm tra. RBI xác định rủi ro bằng cách kết hợp **xác suất** và **hậu quả** hư hỏng. Khi owner-operator chọn RBI, đánh giá **phải** gồm các yêu cầu tối thiểu của **API 580**; API 581 là phương pháp bán định lượng nhất quán với API 580.

- **Xác suất:** cơ chế hư hỏng khả dĩ, tình trạng hiện tại, hiệu quả các lần kiểm tra trước.
- **Hậu quả:** môi chất, thương tích, hư hại môi trường, hư hại hệ thống ống, thời gian dừng.
- IOW là phần bổ trợ quan trọng cho RBI.

**Tài liệu (§5.2.2):** mọi đánh giá RBI phải được ghi chép đầy đủ theo API 580. Kết quả giúp xác định: phương pháp và kỹ thuật NDE phù hợp; phạm vi NDE; chu kỳ hoặc ngày đến hạn kiểm tra trong, ngoài, on-stream; nhu cầu thử áp sau hư hỏng hoặc sau sửa chữa/cải tạo; biện pháp phòng ngừa, giảm thiểu.

**Tần suất (§5.2.3):** khi RBI dùng để đặt chu kỳ, đánh giá **phải** được cập nhật sau **mỗi lần kiểm tra** thiết bị; mỗi khi thay đổi công nghệ, bộ phận ống hoặc giá đỡ có thể ảnh hưởng đáng kể tới cơ chế hoặc tốc độ hư hỏng; mỗi khi có hỏng hóc hoặc phát hiện bất ngờ. Đánh giá RBI **phải** được kỹ sư và inspector rà soát, cập nhật khi cần và phê duyệt với chu kỳ **không quá 10 năm**.

## Chuẩn bị kiểm tra (§5.3)

Phải có biện pháp an toàn để loại trừ tiếp xúc với lưu chất nguy hại, nguồn năng lượng và mối nguy vật lý. Cách ly, lắp bích mù và kiểm tra độ kín nên là phần của thực hành an toàn với mối nối bích; đoạn ống mở ra nên được cách ly khỏi mọi nguồn lỏng, khí độc hại và được xả sạch. Trước khi kiểm tra, inspector **phải** nắm lịch sử của hệ thống ống: kết quả kiểm tra, sửa chữa trước, kế hoạch hiện tại, kinh nghiệm dịch vụ tương tự và lịch sử vận hành gần đây.

<div class="tip"><b>Tóm tắt:</b> hệ thống ~ PFD, mạch ~ P&ID. Kế hoạch: bắt buộc cho mọi mạch và PRD, do inspector/kỹ sư lập, phải tham vấn chuyên gia ăn mòn. RBI theo API 580, cập nhật sau mỗi lần kiểm tra, duyệt lại ≤ 10 năm.</div>
:::
::: en
## Systemization and circuitization (§5.1.1)

To build inspection plans (scope, frequency, techniques, locations), piping should be divided into **systems** and **circuits**. A system (corrosion system/loop) is a set of circuits sharing a process intent, typically defined at **PFD** level; circuits are typically defined at **P&ID** level. Systems share process intent, control scheme, stream composition, design operating conditions, and IOWs. Circuits group sections with common damage mechanisms, the same material, and similar damage rates and modes. See RP 574.

## Developing the plan (§5.1.2)

An inspection plan **shall** be established for all piping systems/circuits and associated PRDs within scope, developed by the **inspector and/or engineer**. A **corrosion specialist shall be consulted** to identify credible damage mechanisms and locations, e.g. localized corrosion, cracking, CUF, metallurgical damage, service above **750 °F (400 °C)**, service below the ductile-to-brittle transition temperature. NDE method and extent **shall** be based on the ability to detect the damage mechanism.

Examinations **shall** be scheduled considering: (a) damage mechanisms (API 571); (b) rate of progression; (c) equipment tolerance to the damage; (d) NDE capability; (e) code maximum intervals; (f) extent of examination; (g) recent operating history including IOW exceedances; (h) MOC records; (i) RBI or piping classification. Plans **shall** be reviewed and amended when variables affecting damage are identified.

## Plan contents (§5.1.3)

The plan **shall** contain the tasks and schedule to monitor identified damage mechanisms. It **should**: (a) define inspection types (internal, external, on-stream, nonintrusive); (b) give the next date for each type; (c) describe methods and NDE techniques; (d) extent and locations at CMLs; (e) surface cleaning needs; (f) pressure test requirements (type, pressure, temperature, duration); (g) known or planned repairs; (h) damage types anticipated or experienced; (i) expected damage locations; (j) special access and preparation. Generic plans may be a starting point; the plan need not be one document but must be readily accessible.

## RBI (§5.2, §6.3.2)

RBI may set intervals or due dates and the type and extent of inspection. Risk combines **probability** and **consequence** of failure. An RBI assessment **shall** include the minimum requirements of **API 580**; API 581 gives semi-quantitative methods consistent with API 580.

- **Probability:** credible damage mechanisms, current condition, effectiveness of past inspections.
- **Consequence:** process fluid, injuries, environmental damage, piping damage, downtime.
- IOWs are an important adjunct to RBI.

**Documentation (§5.2.2):** thoroughly documented per API 580. Results define NDE methods; extent; intervals/due dates for internal, external and on-stream inspection; need for pressure testing after damage or repairs; and mitigation steps.

**Frequency (§5.2.3):** when RBI sets intervals, the assessment **shall** be updated after **each inspection**; whenever process, component or support changes could significantly affect damage; and after any unanticipated failure or finding. It **shall** be reviewed, updated as necessary and approved by the engineer and inspector at intervals **not exceeding 10 years**.

## Preparation (§5.3)

Safety precautions shall eliminate exposure to hazardous fluids, energy sources and physical hazards. Isolation, blinding and tightness testing should be part of flanged-joint safety practice; piping to be opened should be isolated and purged. Before inspecting, inspectors **shall** familiarize themselves with the piping's history: prior inspections and repairs, current plan, similar-service experience and recent operating history.

<div class="tip"><b>Summary:</b> systems ~ PFD, circuits ~ P&ID. Plans are mandatory for every circuit and PRD, developed by inspector/engineer, with a corrosion specialist consulted. RBI per API 580, updated after each inspection, reviewed at ≤ 10 years.</div>
:::
