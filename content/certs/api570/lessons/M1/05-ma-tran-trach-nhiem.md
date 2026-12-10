---
id: M1.5
title_vi: (Bổ sung) Ai quyết định gì? Ma trận trách nhiệm xuyên suốt API 570
title_en: (Supplement) Who decides what? Responsibility matrix across API 570
bok: IV
status: reviewed
updated: 2026-12-10
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §4.3.1–4.3.3.5, §5.5.1, §5.5.4, §5.7.6, §5.12.1, §7.1.2, §7.9.7, §8.1.2–8.1.4, §8.2.2–8.2.3, §8.3 | Bài bổ sung 10/12/2026 sau khi phân tích phiếu điểm thi thật (mảng Roles and Responsibilities)
objectives_vi: Trả lời nhanh câu hỏi "ai được phép/ai phải" cho từng việc trong API 570 | Phân biệt quyền của inspector, piping engineer, owner-operator, examiner, tổ chức sửa chữa | Nhận ra bẫy "inspector hay engineer" trong đề
objectives_en: Answer "who may / who shall" questions for each API 570 activity | Separate the authority of inspector, piping engineer, owner-operator, examiner and repair organization | Spot the "inspector or engineer" trap in exam questions
terms: phê duyệt = approve | ủy quyền, cho phép bắt đầu = authorize | điểm dừng kiểm tra = hold point | chuyên gia ăn mòn = corrosion specialist | trưởng bộ phận kiểm tra = inspection supervisor | kiểm tra viên NDE = examiner
---
::: dd
<div class="tip"><b>Bài bổ sung (10/12/2026).</b> Thêm sau khi phân tích phiếu điểm thi thật: mảng <b>Roles and Responsibilities</b> hay tụt điểm vì đề hỏi kiểu "ai được làm việc này". Bài này gom mọi câu "ai" rải rác trong API 570 vào một bảng để học thuộc.</div>

## Mẹo nhớ một câu

**Inspector cho phép và nghiệm thu, engineer thiết kế và tính, owner-operator chịu trách nhiệm chung và chọn người, examiner chỉ đo và báo.**

## Inspector được làm gì?

- **Cho phép bắt đầu** mọi việc sửa chữa và cải tạo (authorize), trước khi làm. Với việc sửa nhỏ, lặp lại, inspector có thể cho phép chung một lần nếu tin năng lực tổ chức sửa chữa.
- **Đặt điểm dừng kiểm tra** (hold point) và **nghiệm thu** ở các điểm dừng và sau khi sửa xong.
- **Đo chiều dày** (hoặc để examiner đo theo chỉ đạo của mình).
- **Đánh giá và chấp nhận** mọi kết quả NDE, kể cả khi người khác làm NDE.
- Cùng **chuyên gia ăn mòn** chọn tốc độ ăn mòn dài hạn hay ngắn hạn phù hợp nhất.
- **Phê duyệt sửa đổi kế hoạch kiểm tra** (cùng hoặc thay bằng piping engineer).
- **Tính toán định mức lại** (rerating) được: việc tính là của engineer **hoặc** inspector.

## Piping engineer được làm gì?

- **Phê duyệt trước** mọi việc **cải tạo** (alteration). Không có engineer đồng ý thì inspector không được cho phép cải tạo.
- **Thiết kế và phê duyệt** ống bọc hàn tạm, hộp bao tạm (sửa tạm).
- Cho phép **ngoại lệ về gia nhiệt và PWHT** cho sửa tạm.
- Được **hỏi ý kiến trước** khi hàn sửa vết nứt phát sinh trong vận hành (rung, chu kỳ nhiệt, giãn nở, nứt do môi trường), để tìm và xử lý nguyên nhân.
- Quyết định vết nứt dọc có được bọc ống tạm hay không (chỉ khi engineer kết luận nứt không lan ra ngoài ống bọc).

## Owner-operator (chủ sở hữu) làm gì?

- Chịu **trách nhiệm chung** cho chương trình kiểm tra, sửa chữa, định mức lại.
- **Phê duyệt hàn khi đang vận hành** (on-stream welding).
- **Chọn người**: chỉ định kiểm tra viên UT góc nghiêng được duyệt hoặc có chứng chỉ ngành; đảm bảo người đo chiều dày được đào tạo.
- Đánh giá cần **chương trình xác minh vật liệu** (API 578) hay không; cùng inspector và chuyên gia ăn mòn lập lịch thay chi tiết sai vật liệu.
- **Chỉ định trưởng bộ phận kiểm tra** (inspection supervisor, chief inspector).

## Examiner (người làm NDE)

- Làm NDE **theo yêu cầu công việc**, phải được đào tạo và có chứng chỉ phương pháp.
- **Không cần** chứng chỉ API 570, **không cần** là nhân viên của owner-operator.
- Hồ sơ chứng chỉ do **công ty chủ quản** của examiner giữ, inspector được xem.

## Tổ chức sửa chữa

- Dùng thợ hàn và quy trình hàn đạt chuẩn theo **ASME B31.3** (hoặc code chế tạo ban đầu).
- Giữ hồ sơ WPS và chứng chỉ thợ, đưa inspector xem **trước khi bắt đầu hàn**.

## Bẫy hay gặp trong đề

| Câu hỏi | Đáp án đúng | Đáp án bẫy |
|---|---|---|
| Ai cho phép bắt đầu sửa chữa? | Inspector | Piping engineer |
| Ai phê duyệt trước khi cho phép cải tạo? | Piping engineer | Inspector |
| Ai phê duyệt hàn khi đang vận hành? | Owner-operator | Inspector |
| Ai thiết kế ống bọc sửa tạm? | Piping engineer | Tổ chức sửa chữa |
| Ai chấp nhận kết quả NDE? | Inspector | Examiner |
| Ai tính rerating? | Engineer hoặc inspector | Chỉ engineer |
| Examiner có cần chứng chỉ API 570? | Không | Có |
:::
::: cm
<div class="tip"><b>Bài bổ sung (10/12/2026).</b> Soạn thêm sau khi phân tích phiếu điểm thi thật cho thấy mảng <b>Roles and Responsibilities</b> giảm điểm. Bài tổng hợp các quy định về thẩm quyền rải rác trong API 570.</div>

## Inspector được ủy quyền (§4.3.3, §5.5.4, §7.1.2, §8.1.2–8.1.3)

- Mọi công việc sửa chữa và cải tạo do tổ chức sửa chữa (§4.3.2) thực hiện và **phải được inspector cho phép trước khi bắt đầu** (§8.1.2). Inspector có thể cho phép chung trước cho các sửa chữa hạn chế, thường lệ nếu thỏa mãn về năng lực của tổ chức sửa chữa.
- Inspector chỉ định các **điểm dừng kiểm tra** và **phê duyệt** công việc tại các điểm dừng và sau khi hoàn thành (§8.1.3).
- Phương pháp thiết kế, thi công, vật liệu, quy trình hàn, kiểm tra và thử nghiệm được **inspector hoặc piping engineer** phê duyệt tùy trường hợp (§8.1.3).
- Đo chiều dày do inspector hoặc examiner theo chỉ đạo của inspector thực hiện (§5.5.4).
- Người làm NDE không cần là inspector, nhưng **mọi kết quả kiểm tra phải được inspector đánh giá và chấp nhận** (§4.3.3).
- Inspector, phối hợp với **chuyên gia ăn mòn**, chọn tốc độ ăn mòn phản ánh đúng nhất quá trình hiện tại (§7.1.2).
- Sửa đổi kế hoạch kiểm tra do **inspector và/hoặc piping engineer** phê duyệt (§5.5.1).
- Tính toán định mức lại do **piping engineer hoặc inspector** thực hiện (§8.3 a).

## Piping engineer (§8.1.2–8.1.4, §8.2.3)

- Không được cho phép cải tạo nếu chưa có **tham vấn và phê duyệt** của piping engineer.
- Hàn sửa vết nứt phát sinh trong vận hành **không nên** tiến hành khi chưa tham vấn piping engineer để xác định và khắc phục nguyên nhân.
- Ống bọc hàn tạm và hộp bao tạm do piping engineer **thiết kế** và **phê duyệt**; vết nứt dọc chỉ được xử lý bằng ống bọc khi engineer xác định nứt không lan ra ngoài.
- Ngoại lệ về gia nhiệt và PWHT cho sửa chữa tạm do piping engineer phê duyệt.

## Owner-operator (§4.3.1, §4.3.3.4, §5.7.6, §5.12.1, §8.1.3)

- Chịu trách nhiệm chung về thực hiện API 570.
- **Phê duyệt hàn khi đang vận hành** (§8.1.3).
- Chỉ định kiểm tra viên UT góc nghiêng được owner-operator duyệt hoặc có chứng chỉ ngành khi cần (§5.7.6); đảm bảo người đo chiều dày được đào tạo và đạt yêu cầu (§5.5.4).
- Đánh giá nhu cầu chương trình xác minh vật liệu theo API 578; cùng inspector và chuyên gia ăn mòn lập lịch thay thế chi tiết không đạt (§5.12.1).
- Chỉ định vai trò **trưởng bộ phận kiểm tra** (inspection supervisor; còn gọi chief inspector, inspection authority) dẫn dắt chương trình toàn vẹn cơ khí (§4.3.3.4).

## Examiner và nhân sự khác (§4.3.3.3, §4.3.3.5)

- Examiner thực hiện NDE theo yêu cầu công việc; không bắt buộc chứng chỉ theo Annex A và không bắt buộc là nhân viên owner-operator; phải được đào tạo, có chứng chỉ ngành hoặc của owner-operator (ví dụ SNT-TC-1A, CP-189, AWS CWI, API QUTE/QUSE).
- Công ty chủ quản của examiner lưu hồ sơ chứng chỉ, sẵn sàng cho inspector xem.
- Nhân sự vận hành, bảo trì, kỹ thuật có trách nhiệm **báo kịp thời** cho inspector và/hoặc engineer các vấn đề ảnh hưởng toàn vẹn đường ống.

## Tổ chức sửa chữa (§8.2.2)

- Dùng thợ hàn và quy trình hàn đạt chuẩn theo ASME B31.3 hoặc code chế tạo; lưu hồ sơ WPS và WPQ, sẵn sàng cho inspector **trước khi bắt đầu hàn**.

## Hồ sơ (§7.9.7)

- Báo cáo kết quả kiểm tra được inspector, kỹ sư hoặc người được chỉ định của owner-operator phê duyệt; nên đưa vào hệ thống quản lý dữ liệu kiểm tra (IDMS) trong **90 ngày** kể từ khi hoàn thành kiểm tra hoặc khởi động lại thiết bị.
:::
::: en
<div class="tip"><b>Supplement (10 Dec 2026).</b> Added after the analysis of real score reports showed drops in <b>Roles and Responsibilities</b>. It collects the "who may / who shall" rules spread through API 570.</div>

## Authorized piping inspector

- Authorizes all repair and alteration work before it starts (§8.1.2); may give prior general authorization for limited or routine repairs if satisfied with the repair organization's competency.
- Designates hold points and approves the work at those points and after completion (§8.1.3).
- Design, execution, materials, welding procedures, examination and testing are approved by the inspector or the piping engineer, as appropriate (§8.1.3).
- Thickness measurements are taken by the inspector or by an examiner at the inspector's direction (§5.5.4); all examination results are evaluated and accepted by the inspector (§4.3.3).
- With a corrosion specialist, selects the corrosion rate that best reflects the current process (§7.1.2).
- Revisions to the inspection plan are approved by the inspector and/or piping engineer (§5.5.1). Rerating calculations are made by the piping engineer or the inspector (§8.3 a).

## Piping engineer

- Alterations may not be authorized without prior consultation with, and approval by, the piping engineer (§8.1.2).
- Should be consulted before weld repair of in-service cracks (§8.1.3).
- Designs and approves temporary sleeves and enclosures; decides whether longitudinal cracks may be covered (§8.1.4.1); approves preheat/PWHT exceptions for temporary repairs (§8.2.3).

## Owner-operator

- Overall responsibility; approves on-stream welding (§8.1.3); specifies qualified UT angle beam examiners (§5.7.6); ensures thickness-measurement personnel are trained (§5.5.4); assesses the need for an API 578 material verification program (§5.12.1); designates the inspection supervisor (§4.3.3.4).

## Examiner, others, repair organization, records

- Examiners perform NDE to job requirements, need not hold Annex A certification nor be owner-operator employees; their employer keeps certification records available to the inspector (§4.3.3.3). Other personnel notify the inspector and/or engineer of integrity issues (§4.3.3.5).
- Repair organizations use welders and procedures qualified to ASME B31.3 or the construction code and make records available to the inspector before welding starts (§8.2.2).
- Inspection reports are approved by the responsible inspector, engineer or qualified designee and should be posted to the IDMS within 90 days (§7.9.7).
:::
