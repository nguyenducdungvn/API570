---
id: M8.6
title_vi: SE-797 đo chiều dày bằng siêu âm tiếp xúc
title_en: SE-797 ultrasonic thickness measurement
bok: III (NDE)
status: draft
updated: 2026-12-10
refs: ASME BPVC Section V Article 23, SE-797/SE-797M (ASTM E797) — văn bản SE-797 không có trong bản ASME V-2025 của thư mục; Article 4 có câu "đo dày theo SE-797" (bản 2025) | API 570 BOK 2027 (SE-797, quy trình ở mục 7) | API RP 574 (xem chương M10)
objectives_vi: Hiểu nguyên lý đo dày xung phản hồi tiếp xúc | Phân biệt các loại máy và đầu dò | Biết cách hiệu chuẩn bằng hai khối chuẩn | Hiệu chỉnh số đọc khi đo vật nóng và nhận diện các nguồn sai số
objectives_en: Understand contact pulse-echo thickness measurement | Distinguish instrument and search unit types | Calibrate with two reference blocks | Correct readings at elevated temperature and recognize error sources
terms: đo dày siêu âm = ultrasonic thickness (UT) measurement | xung phản hồi = pulse-echo | đầu dò đơn tinh thể = single-element search unit | đầu dò kép = dual-element search unit | đường trễ = delay line | khối chuẩn = reference block (calibration standard) | vận tốc âm = sound velocity | chất tiếp âm = couplant | hiển thị A-scan = A-scan display | đọc số trực tiếp = direct thickness readout | đa phản hồi = multiple echoes | lớp phủ = coating
---
::: dd
## Nguyên lý

Đầu dò phát xung siêu âm vào vật, sóng dội lại từ **mặt sau**. Máy đo **thời gian đi và về** rồi tính: **chiều dày = vận tốc × thời gian / 2**. Muốn đúng thì **vận tốc phải biết và không đổi** trong vật liệu, và phải có **phản hồi mặt sau** rõ.

SE-797 áp dụng cho đo **tiếp xúc** ở nhiệt độ không quá khoảng **200 °F (93 °C)**; nóng hơn phải dùng máy và đầu dò chuyên dụng.

## Máy và đầu dò

| Loại máy | Đặc điểm |
|---|---|
| Máy dò khuyết tật có **màn A-scan** | thấy được tín hiệu, biết dội từ đâu; người đo phải lành nghề |
| Máy dò khuyết tật có A-scan **và** đọc số | vừa thấy tín hiệu vừa đọc số |
| Máy **chỉ đọc số** | nhanh, gọn; **không thấy tín hiệu**, dễ đọc nhầm (nhân đôi, dội từ tách lớp) |

Đầu dò: **đơn tinh thể** (tiếp xúc trực tiếp hoặc có **đường trễ**) và **kép** (một tinh thể phát, một thu). Đầu dò kép hợp với bề mặt **ăn mòn, rỗ**, thành mỏng, nhưng có **sai số đường chữ V** ở chiều dày mỏng.

## Hiệu chuẩn (khối chuẩn)

- Dùng **một hoặc nhiều khối chuẩn** có **vận tốc đã biết** hoặc **cùng vật liệu** với vật đo.
- Nên có **một khối gần chiều dày lớn nhất** và **một khối gần chiều dày nhỏ nhất** của dải cần đo. Chỉnh máy để đọc đúng cả hai.
- Nhiệt độ khối chuẩn nên gần nhiệt độ vật đo.

## Quy trình (mục 7, các "trường hợp")

Tuỳ loại đầu dò và máy, SE-797 mô tả cách chỉnh: đầu dò đơn tiếp xúc trực tiếp, đầu dò đơn có đường trễ, đầu dò kép, và đo vật **mỏng** bằng khoảng cách giữa **các phản hồi liên tiếp**. Ý chung:
1. Chọn đầu dò, tần số phù hợp chiều dày và bề mặt.
2. Hiệu chuẩn bằng khối dày và khối mỏng (chỉnh **trễ, điểm 0** và **dải, vận tốc**).
3. Kiểm lại hiệu chuẩn định kỳ và khi đổi đầu dò, cáp, nhiệt độ.
4. Đo, ghi số; tốc độ quét tối đa ghi trong quy trình.

## Sai số thường gặp

- **Nhiệt độ cao**: thép nóng cho số đọc **cao hơn thật** khoảng **1 % cho mỗi 100 °F** chênh với nhiệt độ hiệu chuẩn. Đo được tới khoảng **1000 °F** với thiết bị chuyên dụng. Phải **hiệu chỉnh**.
- **Lớp phủ, sơn**: máy đọc cả lớp sơn (vận tốc khác) → số **lớn hơn**. Dùng kỹ thuật **phản hồi tới phản hồi** hoặc cạo sơn.
- **Nhân đôi**: ở thành rất mỏng, máy có thể đọc phản hồi **thứ hai** → số **gấp đôi**.
- **Mặt sau rỗ, ăn mòn, không song song**: phản hồi yếu, méo; chỉnh đầu dò, dùng đầu dò kép.
- **Độ cong** ống nhỏ: tiếp xúc kém; dùng đầu dò nhỏ, đặt đầu dò kép đúng hướng.
- **Tách lớp, ngậm** trong thành: dội sớm, số **nhỏ hơn**, dễ tưởng là mỏng do ăn mòn.
- Vận tốc vật liệu khác khối chuẩn: sai **tỉ lệ thuận** với chênh lệch vận tốc.

<div class="sim" data-sim="asmev-calc"></div>

<div class="tip"><b>Ví dụ:</b> hiệu chuẩn ở 70 °F, đo ống ở 470 °F, máy đọc 0,412 in. Chênh 400 °F → cao khoảng 4 %. Chiều dày thật ≈ 0,412 × (1 − 0,04) ≈ 0,396 in.</div>

<div class="verify"><b>Cần kiểm chứng:</b> văn bản SE-797 không có trong bản ASME V-2025 của thư mục (bản PDF chỉ tới SA-609). Các con số 1000 °F, 1 %/100 °F và quy tắc hai khối chuẩn lấy từ tài liệu học MSTS 510 phần 7 có trích SE-797; giới hạn 200 °F lấy theo hiểu biết chung về ASTM E797; cách đánh số mục và các "trường hợp" ở mục 7 phải đối chiếu với SE-797 trong ASME V-2023.</div>
:::

::: cm
## Phạm vi và nguyên lý

SE-797 (ASTM E797) là thực hành đo chiều dày bằng siêu âm xung phản hồi tiếp xúc thủ công, áp dụng cho vật liệu mà sóng siêu âm truyền với vận tốc không đổi và cho phản hồi mặt sau, ở nhiệt độ không quá khoảng 200 °F (93 °C). Chiều dày T = V·t/2 với V là vận tốc sóng dọc và t là thời gian đi về.

## Thiết bị

- Ba nhóm máy: máy dò khuyết tật có hiển thị A-scan; máy dò khuyết tật có A-scan kèm đọc số; máy đọc số trực tiếp.
- Đầu dò: đơn tinh thể tiếp xúc trực tiếp, đơn tinh thể có đường trễ, đầu dò kép.
- Khối chuẩn: một hoặc nhiều khối có vận tốc đã biết hoặc cùng vật liệu; một khối gần chiều dày lớn nhất và một khối gần chiều dày nhỏ nhất của dải quan tâm.

## Quy trình (mục 7)

Quy trình mô tả cách hiệu chuẩn và đo cho từng tổ hợp máy và đầu dò: đầu dò đơn tiếp xúc trực tiếp, đầu dò đơn có đường trễ, đầu dò kép, và vật liệu mỏng đo bằng khoảng cách giữa các phản hồi liên tiếp. Nguyên tắc: chỉnh điểm 0 hoặc trễ trên khối mỏng và dải hoặc vận tốc trên khối dày, lặp lại tới khi cả hai đọc đúng; tốc độ quét tối đa ghi trong quy trình.

## Yếu tố ảnh hưởng

- Nhiệt độ cao: số đọc trên thép nóng cao hơn thực khoảng 1 % mỗi 100 °F; đo được tới khoảng 1000 °F với thiết bị đặc biệt; cần hiệu chỉnh hoặc hiệu chuẩn trên khối ở nhiệt độ tương đương.
- Lớp phủ: làm tăng số đọc trừ khi dùng kỹ thuật phản hồi tới phản hồi.
- Độ nhám, độ cong, mặt sau ăn mòn hoặc không song song làm yếu và méo phản hồi.
- Máy chỉ đọc số có thể đọc nhân đôi ở vật mỏng hoặc đọc phản hồi từ tách lớp; nên xác nhận bằng A-scan khi nghi ngờ.
- Đầu dò kép có sai số đường chữ V ở chiều dày nhỏ; hiệu chuẩn bằng khối gần chiều dày nhỏ nhất.

<div class="sim" data-sim="asmev-calc"></div>

<div class="verify"><b>Cần kiểm chứng:</b> văn bản SE-797 không có trong thư mục; đối chiếu số mục và nội dung mục 7 với ASME V-2023.</div>
:::

::: en
## SE-797 key points

- Manual contact pulse-echo thickness measurement; **T = V·t/2**; constant velocity and a back-wall echo are required; temperatures up to about **200 °F (93 °C)** for normal equipment.
- Instruments: flaw detector with A-scan; flaw detector with A-scan and digital readout; direct-reading thickness meter. Search units: single-element (contact or delay line) and dual-element.
- Calibrate on reference blocks of known velocity or the same material: **one near the maximum** and **one near the minimum** thickness of interest.
- Hot steel reads **high by about 1 % per 100 °F**; special instruments reach about **1000 °F**.
- Error sources: coatings, roughness, curvature, back-wall corrosion, doubling on thin sections, laminations, velocity differences, dual-element V-path error.
- Example: calibrated at 70 °F, reading 0.412 in. at 470 °F → about 0.396 in.

<div class="sim" data-sim="asmev-calc"></div>

<div class="verify"><b>To verify:</b> the SE-797 text is not in the folder; check section numbering and the section 7 cases against Section V-2023.</div>
:::
