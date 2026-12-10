---
id: M11.4
title_vi: Chương trình xác minh vật liệu (MVP): khi nào cần, phạm vi, PMI hồi tố và bảo dưỡng (RP 578 §1–5)
title_en: Material verification program: where needed, scope, retroactive PMI and maintenance (RP 578 Sections 1–5)
bok: V (RP 578)
status: reviewed
updated: 2026-12-10
refs: API RP 578 4th Ed. 2023, §1, §3, §4.1–4.8, §5.1–5.7 | API 571, 580, 751, 939-C, 560 | ASME BPVC Section II
objectives_vi: Định nghĩa MVP, PMI, MTR, lô kiểm, mẫu đại diện, PMI hồi tố | Kể các tình huống cần MVP (thép cacbon thay thép hợp kim thấp, hợp kim thay thép cacbon, thay inox, nguyên tố dư HF, silic thấp, gioăng, neo chịu lửa, bu lông) | Biết yêu cầu MVP viết thành văn bản, phạm vi tới 100 % | Biết vì sao MTR không thay PMI | Ưu tiên PMI hồi tố | Áp dụng MVP trong bảo dưỡng, que hàn, mối hàn
objectives_en: Define MVP, PMI, MTR, inspection lot, representative sample and retro-PMI | List situations needing an MVP | Know the written MVP and extent up to 100 % | Know why an MTR is not a substitute for PMI | Prioritize retro-PMI | Apply the MVP to maintenance, welding consumables and welds
terms: chương trình xác minh vật liệu = material verification program (MVP) | nhận dạng vật liệu chắc chắn = positive material identification (PMI) | PMI hồi tố = retroactive PMI (retro-PMI) | chứng chỉ vật liệu nhà máy = mill test report (MTR) | mẻ nấu = heat | lô kiểm = inspection lot | cỡ lô = lot size | mẫu đại diện = representative sample | mức độ kiểm = extent of examination | vật liệu hợp kim = alloy material | sai khác vật liệu = material nonconformance | nhà phân phối có kho = stocking distributor | nút hàn mẫu = weld button | hàn không que bù = autogenous weld | pha loãng = dilution | nguyên tố dư = residual elements (RE)
---
::: dd
## §1 Mục đích, phạm vi

- RP 578 giúp **chủ sở hữu/vận hành** xây dựng và thực hiện **MVP** như một phần chương trình **toàn vẹn tài sản**. MVP dùng **PMI** và các cách thử, biện pháp hành chính khác để xác minh **thành phần danh định** của thiết bị, chi tiết, **mối hàn** khớp với vật liệu đã chọn/chỉ định.
- Mục tiêu: **giảm khả năng xả chất nguy hiểm** do vật liệu chế tạo **không đúng**.
- Áp dụng cho hợp kim **sắt và không sắt** trong **chế tạo, lắp đặt, bảo dưỡng, kiểm tra** thiết bị **mới và hiện có**; vật liệu mua **trực tiếp hoặc gián tiếp** (nhà phân phối, chế tạo, nhà thầu). Dành cho lọc dầu, hoá dầu; ngành khác tuỳ chủ sở hữu.

## §3 Định nghĩa chính

- **Vật liệu hợp kim**: kim loại (kể cả **vật liệu hàn**) có nguyên tố hợp kim (**Cr, Ni, Mo**...) cố ý thêm vào. **Thép cacbon không được coi là hợp kim** trong RP 578.
- **Mức độ kiểm (extent of examination)**: **% số chi tiết** được kiểm trong một lô kiểm.
- **Mẻ nấu (heat)**: mẻ kim loại nấu cùng lúc, truy được nguồn gốc. **Lô kiểm**: nhóm chi tiết **cùng loại, cùng nguồn**; **không gồm chi tiết của hơn một mẻ nấu**. **Cỡ lô**: số chi tiết có trong lô khi chọn mẫu.
- **Sai khác vật liệu**: kết quả PMI hoặc chứng chỉ **không khớp** vật liệu chỉ định.
- **MTR** (còn gọi chứng chỉ thử vật liệu, certificate of test...): tài liệu đảm bảo chất lượng xác nhận vật liệu đạt **tính chất cơ lý, hoá học, kích thước**; có ngày sản xuất, thử.
- **PMI**: đánh giá, thử vật lý để xác nhận vật liệu **phù hợp với chỉ định của chủ sở hữu**; cho thông tin **định tính hoặc định lượng** đủ xác minh thành phần.
- **QA**: mọi hoạt động **có kế hoạch, hệ thống, phòng ngừa**; **QC**: hoạt động **vật lý** kiểm sự phù hợp theo kế hoạch QA.
- **Mẫu đại diện**: một hoặc nhiều chi tiết chọn **ngẫu nhiên** từ lô. **PMI hồi tố**: PMI trên vật liệu, thiết bị **đã có**. **Vật liệu chuẩn tham chiếu**: mẫu có phân tích phòng thí nghiệm để chứng minh độ chính xác máy. **Nút hàn (weld button)**: mẫu kim loại hàn đắp lên kim loại cơ bản phù hợp để PMI vật liệu hàn.
- Viết tắt: **LIBS, OES, XRF, LOD**.

## §4 Ví dụ nơi cần MVP

- **4.1 Thép cacbon thay vào hệ thép hợp kim thấp**: trong lịch sử, đây là nhóm sai khác có **hậu quả nghiêm trọng nhiều nhất** (1-1/4Cr-1/2Mo, 2-1/4Cr-1Mo, 5Cr-1/2Mo, 9Cr-1Mo). Thép cacbon **trông giống hệt** nhưng hành xử khác hẳn.
- **4.2 Hợp kim thay cho thép cacbon**: hợp kim **dễ tôi cứng** thay thép cacbon đã gây hỏng, mất chứa (**nứt do ứng suất**) ở **H2S ướt, HF, H2SO4**. Mức xác minh theo rủi ro.
- **4.3 Thay thế trong hệ hợp kim cao**: inox thay **Alloy 400** ở HF alkyl hoá; inox **không ổn định hoá** thay loại **ổn định hoá** ở nhiệt độ cao; **304 thay 316** khi **Mo** cần cho chống ăn mòn; austenit thay **duplex**.
- **4.4 Nguyên tố dư trong thép cacbon ở HF alkyl hoá**: **Cr, Ni, Cu** dư làm tăng tốc độ ăn mòn (**API 751**); chú ý khả năng PMI đo được hàm lượng rất nhỏ.
- **4.5 Lưu hoá**: thép cacbon **Si < 0,10 %** ăn mòn nhanh hơn thép **Si > 0,10 %** trong lưu hoá **không có hydro** (API 571, **API 939-C**). Có thể dùng PMI kiểm Si, **hoặc đo dày mọi chi tiết thép cacbon** trong mạch để tìm chỗ Si thấp ăn mòn nhanh hơn.
- **4.6 Gioăng**: gioăng không hợp dịch vụ hỏng sớm; thử có thể phức tạp do cấu tạo.
- **4.7 Neo chịu lửa**: xác minh đúng vật liệu; vật liệu và nhiệt độ thiết kế tối đa trong **API 560**.
- **4.8 Bu lông**: bu lông đặc biệt, ví dụ **B7M** (chống nứt do ứng suất) → xác minh bằng chứng chỉ, **ký hiệu**, giấy nhận hàng, **đo độ cứng**; bu lông hợp kim cao (bu lông **đầu nổi thiết bị trao đổi nhiệt**, bu lông bên trong).

## §5 Chương trình xác minh vật liệu

- **5.1:** chủ sở hữu **phải lập MVP bằng văn bản**, nêu mức độ và loại PMI cho **xây mới, hồi tố, bảo dưỡng, sửa chữa, cải tạo**. Hệ **rủi ro cao** → kiểm trong quá trình và cuối cùng **tới 100 %** thay vì lấy mẫu ngẫu nhiên (dùng cho rủi ro thấp). Xem xét kiểm **tại điểm lắp đặt** sau khi chế tạo xong.
- **5.2 Chi tiết đưa vào MVP** (a–o): ống, phụ kiện (tê, co, côn, nắp, bích mù, nút), ống lò (trơn), ống có cánh, bích, rèn, tấm, **van (công nghệ, điều khiển, an toàn)**, **mối hàn**, thiết bị đo, **lớp đắp, lót, phủ**, **bu lông**, khe co giãn và ống xếp, **gioăng**, thiết bị quay.
- **5.3 MTR không thay thế PMI** vì **trong lịch sử không phải lúc nào cũng chính xác**; nhưng MTR là phần quan trọng của chương trình QA.
- **5.4 Vai trò, trách nhiệm**: định rõ, viết thành văn bản (mua hàng, kỹ thuật, kho, vận hành, độ tin cậy, bảo dưỡng, kiểm tra). Chủ sở hữu quy định (a–h): **mức độ kiểm**, **phương pháp chấp nhận được**, vị trí kiểm, **tiêu chí chấp nhận**, **thời điểm** kiểm, **xử lý sai khác**, **năng lực người làm PMI**, **cách ghi nhận/đánh dấu** chi tiết đạt.
- **5.5 Xây mới:** chủ sở hữu **xem xét và duyệt quy trình thử** của nhà chế tạo, nhà cung cấp, bên thứ ba **trước khi chế tạo**; PMI vào thời điểm giúp xác nhận đúng vật liệu; vật liệu từ **nhà phân phối có kho → mức PMI cao hơn** (nhiều bên cầm nắm, dễ lẫn).
- **5.6 PMI hồi tố** (tài sản đang vận hành chưa có MVP đầy đủ):
  - Yếu tố ưu tiên chung: **khả năng đã bị thay sai** (hiệu quả MVP lúc đó), **hậu quả** (cháy lan, độc, gần cộng đồng, nhiệt độ, áp, kiểu hỏng, cỡ rò), **lý do chỉ định vật liệu** (chống ăn mòn hay độ tinh khiết sản phẩm), **dữ liệu lịch sử** sai khác. Có thể dùng phân tích rủi ro **định tính hoặc định lượng (API 580)**; tận dụng **đợt dừng máy**.
  - Yếu tố riêng của nhà máy: thực hành xây lắp, bảo dưỡng; **lý do dùng hợp kim**: nếu chỉ để **giữ dầu bôi trơn sạch** hay **tránh đổi màu sản phẩm** (mọi loại inox đều được) → **có thể không cần PMI hồi tố**.
  - Chi tiết **dễ bị thay sai** (a–k): **đường hâm nóng, đường bypass** của bơm, van một chiều; **ống nhánh nhỏ (NPS 2 trở xuống)**; van, cụm van, nắp van; **chi tiết tháo lắp** (đĩa nổ, bích mù số 8, bích mù, nút, gioăng RTJ); **giếng nhiệt (thermowell)**; **bu lông**; ống trong **hệ trọn gói**; chi tiết **không có ký hiệu**; hệ hay phải bảo dưỡng; **mối hàn**; **chi tiết ren**.
  - Yếu tố quyết định **mức độ PMI**: hồ sơ kiểm và MVP cũ, **số lần cải tạo**, kiểm soát vật liệu khi xây và bảo dưỡng, chất lượng MVP khi chế tạo, **kiểu hỏng và hậu quả**, khả năng ăn mòn.
- **5.7 MVP trong bảo dưỡng:**
  - Nguyên tắc như xây mới **phải** áp dụng cho bảo dưỡng; chủ sở hữu **phải có quy trình MVP bằng văn bản** cho sửa chữa trong bảo dưỡng, dừng máy.
  - **Kho:** áp dụng MVP khi **nhận hàng vào kho** (hoặc tại nhà cung cấp trước khi giao); đánh dấu vật liệu đã PMI. Nhận dạng ở kho là **biện pháp QA**, **không thay** PMI có chứng nhận của nhà cung cấp đối với thiết bị chế tạo khi đã chỉ định.
  - **Vật liệu hàn:** PMI **lớp phủ mặt (cap)** **không đảm bảo** lớp **chân và lớp giữa** đúng. Cách làm: hàn **nút mẫu (button)** cho **mỗi mẻ dây trần, mỗi lô que bọc, que lõi thuốc** rồi PMI; nút đủ lớn. Một số que có **hợp kim nằm trong thuốc bọc**, chỉ đạt sau khi hàn. **Dây trần** không cần nút nếu phương pháp xác định được thành phần dây trước khi hàn.
  - **Mối hàn dọc ống và phụ kiện hợp kim**: khi nghi ngờ hoặc có trong kế hoạch PMI → PMI **kim loại hàn** ngoài kim loại cơ bản (thường chỉ lớp cap).
  - **Hàn không que bù (autogenous)**: chỉ cần PMI **kim loại cơ bản**; nếu **sửa chữa khi chế tạo** thì thử cả kim loại cơ bản và kim loại hàn sửa (vd 316: Ni, Cr, Mo).
  - **Mối hàn khác loại, lớp đắp**: tính tới **pha loãng**; chủ sở hữu quy định **thành phần tối thiểu** của kim loại đắp.
  - **Hoạt động bảo dưỡng cần MVP** (a–e): **tháo tạm ống nối (spool), bích mù** (đã có sự cố lắp **spool cùng cỡ sai vị trí** → gắn thẻ khi tháo hoặc PMI trước khi lắp lại); **thay núm ren nhỏ, nút** ở lỗ xả, thông hơi (sửa tạm bằng vật liệu sai phải ghi lại, báo cáo); **thay van hàn** (nhà cung cấp có thể thay **van hợp kim thấp cho van thép cacbon** → thợ dùng **sai quy trình hàn** → nứt); **thiết bị trao đổi nhiệt tháo đồng loạt** khi dừng máy (chi tiết phải về đúng thiết bị); **chi tiết bên trong tháp** (khay, van khay, bu lông) → PMI tại điểm lắp.

<div class="trap"><b>Bẫy:</b> (1) Thép cacbon <b>không</b> được coi là hợp kim trong RP 578. (2) Nhóm sai khác hậu quả nghiêm trọng nhất trong lịch sử: <b>thép cacbon lắp vào hệ thép hợp kim thấp</b>. (3) <b>MTR không thay PMI</b>. (4) Một lô kiểm không chứa chi tiết của hơn <b>một mẻ nấu</b>. (5) Nhà phân phối có kho → <b>PMI nhiều hơn</b>. (6) PMI lớp cap không chứng minh lớp chân; dùng <b>nút hàn</b> cho mỗi mẻ/lô que. (7) Si &lt; <b>0,10 %</b> → lưu hoá nhanh hơn. (8) Hợp kim dùng chỉ để giữ sạch sản phẩm có thể <b>không cần</b> PMI hồi tố.</div>
:::

::: cm
## §1, §3

MVP: chương trình viết thành văn bản dùng PMI và biện pháp khác xác minh thành phần danh định của thiết bị, chi tiết, mối hàn; giảm rò chất nguy hiểm. Áp dụng hợp kim sắt và không sắt, mới và hiện có, mua trực tiếp và gián tiếp. Hợp kim: có Cr, Ni, Mo cố ý thêm, gồm vật liệu hàn; thép cacbon không tính. Lô kiểm cùng loại, cùng nguồn, một mẻ nấu; mẫu đại diện ngẫu nhiên; mức độ kiểm = % chi tiết; PMI định tính hoặc định lượng; retro-PMI cho thiết bị hiện có; nút hàn.

## §4

Thép cacbon vào hệ thép hợp kim thấp (hậu quả nặng nhất); hợp kim dễ tôi thay thép cacbon (H2S ướt, HF, H2SO4); thay trong hệ hợp kim cao (inox thay Alloy 400 ở HF, không ổn định hoá thay ổn định hoá, 304 thay 316, austenit thay duplex); nguyên tố dư Cr, Ni, Cu ở HF (API 751); Si < 0,10 % lưu hoá (API 939-C; hoặc đo dày mọi chi tiết); gioăng; neo chịu lửa (API 560); bu lông B7M (ký hiệu, độ cứng), bu lông hợp kim cao.

## §5

MVP văn bản (bắt buộc); rủi ro cao tới 100 %; kiểm tại điểm lắp. Chi tiết a–o (ống, phụ kiện, ống lò, bích, rèn, tấm, van, mối hàn, thiết bị đo, lớp đắp/lót/phủ, bu lông, khe co giãn, gioăng, thiết bị quay). MTR không thay PMI. Trách nhiệm và tám nội dung chủ sở hữu quy định. Xây mới: duyệt quy trình trước chế tạo; nhà phân phối có kho → PMI nhiều hơn. Retro-PMI: khả năng, hậu quả, lý do chọn vật liệu, lịch sử; API 580; tận dụng dừng máy; hợp kim vì độ sạch có thể bỏ qua; chi tiết dễ sai (bypass bơm, NPS ≤ 2, van, chi tiết tháo lắp, thermowell, bu lông, hệ trọn gói, không ký hiệu, mối hàn, ren); mức độ theo hồ sơ, số cải tạo, kiểm soát, hậu quả, ăn mòn. Bảo dưỡng: quy trình văn bản bắt buộc; kho (QA, không thay PMI nhà cung cấp); nút hàn mỗi mẻ/lô; mối hàn dọc PMI kim loại hàn (cap); autogenous chỉ kim loại cơ bản; mối khác loại xét pha loãng; spool, núm ren, van hàn, thiết bị trao đổi nhiệt, chi tiết tháp.
:::

::: en
## Purpose and terms (Sections 1, 3)

An MVP is a documented practice using PMI and other testing and administrative methods to verify that the nominal composition of components and welds matches the specified materials, reducing releases from nonconforming materials. It covers ferrous and nonferrous alloys, new and existing assets, bought directly or through others. Alloy material includes welding filler with intentionally added Cr, Ni, Mo; carbon steel is not an alloy here. An inspection lot is of one type, one source and one heat; samples are chosen at random; extent of examination is the percentage of items examined; retro-PMI applies to existing equipment.

## Where an MVP may be needed (Section 4)

Carbon steel in low-alloy systems (historically the most serious nonconformances); hardenable alloys substituted for carbon steel in wet H2S, HF or sulfuric acid; substitutions within high-alloy systems (stainless for Alloy 400 in HF, unstabilized for stabilized grades, 304 for 316, austenitic for duplex); residual Cr, Ni, Cu in carbon steel in HF service (API 751); low-silicon (< 0.10 % Si) carbon steel in sulfidation (API 939-C), or thickness surveys of all components; gaskets; refractory anchors (API 560); bolting such as B7M (markings, certificates, hardness).

## Programs (Section 5)

The owner shall have a written MVP covering new construction, retro-PMI and maintenance; high-risk systems may warrant up to 100 % examination. Components include pipe, fittings, heater tubes, flanges, forgings, plate, valves, welds, instruments, overlays and cladding, bolting, expansion joints, gaskets and rotating equipment. MTRs are not a substitute for PMI. Define responsibilities, extent, methods, locations, acceptance criteria, timing, nonconformance handling, personnel qualification and marking. Review suppliers' procedures before fabrication; examine more items from stocking distributors. Prioritize retro-PMI by likelihood, consequence, reason for the alloy and history (qualitative or quantitative, API 580); alloys used only for product purity may not need it. High-likelihood items include pump bypass and warm-up lines, NPS 2 and smaller, valves, removable items, thermowells, bolting, packaged piping, unmarked items, welds and threaded parts. In maintenance, a written procedure is required; warehouse receiving checks are QA, not a substitute for specified supplier PMI. Weld buttons per heat or lot of filler; cap-only PMI does not prove the root; autogenous welds need base metal only; consider dilution for dissimilar welds. Control spool removal, small threaded nipples, welded-in valves (low-alloy valves substituted for carbon steel can lead to wrong procedures and cracking), exchanger parts and tower internals.
:::
