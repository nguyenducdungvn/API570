---
id: M8.6
title_vi: SE-797 đo chiều dày bằng siêu âm tiếp xúc
title_en: SE-797 ultrasonic thickness measurement
bok: III (NDE)
status: reviewed
updated: 2026-12-10
refs: ASME BPVC Section V-2023, Article 23, SE-797/SE-797M (giống ASTM E797/E797M-21), mục 1–11 và phụ lục X1, X2 | API 570 BOK 2027 III.A.G (SE-797, "quy trình cụ thể ở mục 7") | ASME V Article 5 (đo dày theo SE-797) | API RP 574 (chương M10)
objectives_vi: Hiểu nguyên lý đo dày xung phản hồi tiếp xúc | Phân biệt các loại máy và đầu dò | Biết cách hiệu chuẩn bằng hai khối chuẩn | Hiệu chỉnh số đọc khi đo vật nóng và nhận diện các nguồn sai số
objectives_en: Understand contact pulse-echo thickness measurement | Distinguish instrument and search unit types | Calibrate with two reference blocks | Correct readings at elevated temperature and recognize error sources
terms: đo dày siêu âm = ultrasonic thickness (UT) measurement | xung phản hồi = pulse-echo | đầu dò đơn tinh thể = single-element search unit | đầu dò kép = dual-element search unit | đường trễ = delay line | khối chuẩn = reference block (calibration standard) | vận tốc âm = sound velocity | chất tiếp âm = couplant | hiển thị A-scan = A-scan display | đọc số trực tiếp = direct thickness readout | đa phản hồi = multiple echoes | lớp phủ = coating
---
::: dd
## Phạm vi (mục 1, 5)

- SE-797 là **thực hành đo chiều dày bằng siêu âm xung phản hồi, tiếp xúc, thủ công**, ở nhiệt độ vật **không quá 93 °C (200 °F)**. Đo **từ một phía**, không cần tới mặt sau.
- Dùng cho vật liệu mà sóng truyền với **vận tốc không đổi** và cho **phản hồi mặt sau** rõ.
- Chủ yếu cho chi tiết **phẳng, hai mặt song song**; với mặt **không song song hoặc đồng tâm** (ống) thì **hạn chế**.
- Đơn vị SI và inch-pound dùng **riêng rẽ**, không trộn.
- Ứng dụng: đo sản phẩm, chi tiết gia công chính xác và **đo mỏng thành do ăn mòn, xói** trong thiết bị công nghệ.

## Nguyên lý (mục 4)

- **T = V·t / 2**: chiều dày = vận tốc âm × **một nửa** thời gian đi về.
- Vận tốc phụ thuộc tính chất vật liệu, coi là **hằng số** cho một nhóm vật liệu; lấy từ **ASTM E494 Table X3.1**, sổ tay NDT, hoặc **đo thực nghiệm**.
- Cần **một hoặc nhiều khối chuẩn** có vận tốc đã biết hoặc **cùng vật liệu**, chiều dày đo chính xác, trong dải cần đo; nên là **số tròn**; **một khối gần chiều dày lớn nhất, một khối gần nhỏ nhất**.

## Điều thoả thuận trong hợp đồng (mục 6)

- **Chứng nhận nhân viên** (nếu hợp đồng yêu cầu): theo **ANSI/ASNT CP-189, SNT-TC-1A, NAS-410, ISO 9712** hoặc tương đương. **Tổ chức NDT** theo **ASTM E543**. **Quy trình, kỹ thuật** và **chuẩn bị bề mặt** do hợp đồng quy định.

## Thiết bị (mục 7: phần BOK nhấn mạnh)

**Ba nhóm máy (7.1):**

| Nhóm | Đặc điểm |
|---|---|
| (1) Máy dò khuyết tật **có A-scan** | đọc khoảng cách giữa xung đầu (đã chỉnh 0) và phản hồi mặt sau đầu tiên, hoặc giữa các phản hồi mặt sau liên tiếp |
| (2) Máy dò khuyết tật **có A-scan và đọc số** | vừa đọc số vừa có A-scan để **kiểm tra tính hợp lệ** (thấy khuyết tật bên trong, biến đổi biên độ) |
| (3) Máy **chỉ đọc số** | đổi thời gian thành số trực tiếp cho dải, vật liệu nhất định |

- Cần **tuyến tính trục thời gian**; kiểm độ tuyến tính ngang A-scan theo **ASTM E317**.
- **Đầu dò (7.2):** tiếp xúc thẳng, **có đường trễ**, **kép** đều dùng được với máy dò khuyết tật. Đo vật mỏng: đầu dò **tắt dần mạnh, tần số cao**; **dưới khoảng 0,6 mm (0,025 in.)** thường cần **đường trễ ≥ 10 MHz**. Vật nóng: đầu dò **chuyên dụng**. Đầu dò kép **phi tuyến** ở vật mỏng, cần hiệu chỉnh.
- **Khối chuẩn (7.3):** khối bậc thang ở phụ lục X1: khối **4 bậc 0,250–0,500–0,750–1,000 in.** và khối **5 bậc 0,100–0,500 in.**, dung sai **±0,001 in.**; mặt "T" nhám **Ra ≤ 32 µin.**

## Hiệu chuẩn (mục 8, bốn trường hợp)

- **Case I, đầu dò đơn tiếp xúc trực tiếp:** đường chuyển đổi đi qua gốc; có thể phải trừ thời gian **tấm chống mòn**; dùng **ít nhất hai khối** bao dải đo; chỉnh trên khối đã biết rồi kiểm trên khối mỏng hơn.
- **Case II, đầu dò có đường trễ:** máy phải bù thời gian qua đường trễ (**delay**). Dùng **ít nhất hai khối** (gần lớn nhất và gần nhỏ nhất); so **hiệu số** hai số đọc với hiệu số thật, chỉnh **dải/vận tốc** cho tới khi bằng, rồi chỉnh **delay** một lần. Cách khác: chỉnh **delay trên khối mỏng**, **range trên khối dày**, lặp lại.
- **Case III, đầu dò kép:** như Case II khi **trên 3 mm (0,125 in.)**; **dưới 3 mm** sai số do đường chữ V tăng khi mỏng dần; đo dải hẹp quanh 3 mm thì hiệu chuẩn bằng khối mỏng; dải rộng thì hiệu chuẩn ở đầu dày và giữa dải rồi lập hiệu chỉnh thực nghiệm cho đầu mỏng. Ống: đặt đường âm **dọc trục** cho kết quả tốt nhất.
- **Case IV, tiết diện dày:** hiệu chuẩn như Case I trên khối khoảng **10 mm (0,4 in.) hoặc 25 mm (1 in.)**, rồi **trễ màn hình**. Ví dụ vật 50–60 mm, khối 10 mm: đưa **phản hồi thứ năm** (50 mm) về 0, phản hồi thứ sáu ở mép phải; số đọc **cộng thêm phần đã trễ** (đọc 4 mm → **54 mm**).

## Nguy cơ sai số (mục 9)

- Đầu dò kép hợp **bề mặt nhám**: chỉ dùng phản hồi **đầu tiên** (đáy hố rỗ), **quét cục bộ** tìm chiều dày nhỏ nhất.
- **Vật liệu:** hiệu chuẩn trên vật liệu có **vận tốc, suy giảm** giống nhất; cùng hợp kim cũng có thể khác; nên xác nhận bằng **đo kích thước trực tiếp**.
- **Tốc độ quét tối đa** ghi trong quy trình.
- **Hình học:** chính xác nhất khi hai mặt **song song hoặc đồng tâm**; mặt không song song cho số đọc của **phần mỏng nhất** trong chùm âm; độ lệch song song tối đa **φ ≤ sin⁻¹(K·V/(fc·D))**, K = **1,22** (biên độ 0) hoặc **0,87** (−20 dB). Đường kính nhỏ cần quy trình, mẫu thử riêng.
- **Nhiệt độ cao:** đo được tới khoảng **540 °C (1 000 °F)** với máy, đầu dò, chất tiếp âm chuyên dụng. Thép nóng đọc **dày hơn** khoảng **1 % mỗi 55 °C (100 °F)**. Ví dụ hiệu chuẩn ở 20 °C, đo ở 460 °C → **giảm 8 %**. Vật liệu khác phải xác định thực nghiệm.
- **Đoàn sóng phản hồi:** máy đọc số lấy **nửa chu kỳ đầu** vượt ngưỡng; biên độ khác khối chuẩn → sai **một nửa chu kỳ**; khắc phục bằng khối có **suy giảm tương đương** hoặc **tự động điều khuếch đại**.
- **A-scan được khuyến nghị** khi mặt **nhám, rỗ, ăn mòn**. Máy chỉ đọc số dễ **chỉnh sai, đọc sai** ở **vật mỏng, mặt ăn mòn, chiều dày thay đổi nhanh**.
- **Chính xác hơn** khi hiệu chuẩn trên **vùng đã biết chiều dày của chính vật đo** (đo bằng thước đo chứng nhận) thay vì khối chuẩn.
- Ngoài ra (hiểu biết thực hành): **sơn, lớp phủ** làm số **lớn hơn**; vật rất mỏng có thể đọc **nhân đôi**; **tách lớp** cho số **nhỏ hơn**.

## Quy trình và báo cáo (mục 10, 11)

- Quy trình xét: phạm vi áp dụng, độ chính xác, hướng dẫn hãng; vật liệu, hình học; định nghĩa; nhân viên, thiết bị, chứng nhận quy trình, bậc; điều kiện đo, **chuẩn bị bề mặt, chất tiếp âm**, **hiệu chuẩn và dung sai**, thông số quét; báo cáo.
- Báo cáo ghi **lúc đo**: loại máy; **khối chuẩn** (kích thước, vật liệu); **kích thước, tần số, loại đầu dò**; cách quét; hình học mẫu; cổng; **chiều dày lớn nhất, nhỏ nhất**, **vị trí đo**; **người đo và bậc**.

<div class="sim" data-sim="asmev-calc"></div>

<div class="tip"><b>Ví dụ:</b> hiệu chuẩn ở 70 °F, đo ống ở 470 °F, máy đọc 0,412 in. Chênh 400 °F → cao khoảng 4 %. Chiều dày thật ≈ 0,412 × (1 − 0,04) ≈ 0,396 in.</div>

<div class="trap"><b>Bẫy:</b> (1) Giới hạn thường <b>200 °F (93 °C)</b>; máy chuyên dụng tới <b>1 000 °F</b>. (2) T = V·t/<b>2</b>. (3) Hai khối: gần <b>lớn nhất</b> và gần <b>nhỏ nhất</b>. (4) Thép nóng đọc <b>dày hơn</b> ~<b>1 %/100 °F</b> → phải <b>trừ</b>. (5) Đầu dò kép sai số ở dưới <b>3 mm (0,125 in.)</b>. (6) Dưới <b>0,025 in.</b> dùng đường trễ <b>≥ 10 MHz</b>. (7) Mặt <b>rỗ, ăn mòn</b> → dùng <b>A-scan</b>. (8) Chứng nhận nhân viên chỉ khi <b>hợp đồng</b> yêu cầu.</div>
:::

::: cm
## Phạm vi và nguyên lý

SE-797 (giống ASTM E797/E797M-21) hướng dẫn đo chiều dày bằng siêu âm xung phản hồi tiếp xúc thủ công ở nhiệt độ không quá 93 °C (200 °F), cho vật liệu có vận tốc không đổi và phản hồi mặt sau; chủ yếu cho mặt phẳng song song, hạn chế với mặt không song song hoặc đồng tâm. T = V·t/2; vận tốc lấy từ E494, sổ tay NDT hoặc đo thực nghiệm; khối chuẩn gần chiều dày lớn nhất và nhỏ nhất. Nhân viên, tổ chức, quy trình, chuẩn bị bề mặt theo hợp đồng (CP-189, SNT-TC-1A, NAS-410, ISO 9712; E543).

## Thiết bị (mục 7)

Ba nhóm máy: máy dò khuyết tật có A-scan; có A-scan và đọc số; chỉ đọc số. Trục thời gian tuyến tính (kiểm theo E317). Đầu dò tiếp xúc, đường trễ, kép; dưới 0,6 mm cần đường trễ ≥ 10 MHz; đầu dò kép phi tuyến ở vật mỏng. Khối bậc thang 4 bậc 0,25–1,0 in. và 5 bậc 0,1–0,5 in., dung sai ±0,001 in.

## Hiệu chuẩn (mục 8)

Case I tiếp xúc trực tiếp: ít nhất hai khối bao dải. Case II đường trễ: so hiệu số hai số đọc, chỉnh dải rồi delay. Case III đầu dò kép: như Case II trên 3 mm; dưới 3 mm phi tuyến, hiệu chuẩn bằng khối mỏng hoặc lập hiệu chỉnh. Case IV tiết diện dày: trễ màn hình theo bội số phản hồi khối 10 hoặc 25 mm, cộng phần đã trễ.

## Nguy cơ sai số (mục 9) và báo cáo

Đầu dò kép cho bề mặt nhám, quét tìm chiều dày nhỏ nhất; vật liệu chuẩn giống vật đo; tốc độ quét trong quy trình; mặt không song song đọc phần mỏng nhất, φ ≤ sin⁻¹(K·V/(fc·D)); đo tới 540 °C bằng thiết bị đặc biệt, thép nóng đọc dày hơn khoảng 1 % mỗi 55 °C; lệch nửa chu kỳ do biên độ; A-scan khuyến nghị cho mặt rỗ, ăn mòn; hiệu chuẩn trên vùng đã biết chiều dày của chính vật đo cho độ chính xác cao hơn. Báo cáo: máy, khối chuẩn, đầu dò, cách quét, hình học, cổng, chiều dày lớn nhất và nhỏ nhất, vị trí, người đo và bậc.

<div class="sim" data-sim="asmev-calc"></div>
:::

::: en
## SE-797 key points (Section V-2023, identical to ASTM E797/E797M-21)

- Manual contact pulse-echo thickness measurement at temperatures **not exceeding 93 °C (200 °F)**; constant velocity and a resolvable back-wall echo are required; primarily for flat, parallel surfaces.
- **T = V·t/2**; velocity from E494, the NDT Handbook or measurement; reference blocks of known velocity or the same material, **one near the maximum and one near the minimum** thickness.
- Personnel, agency, procedure and surface preparation per contractual agreement.
- Section 7 apparatus: flaw detector with A-scan; flaw detector with A-scan and numeric readout; direct thickness readout. Delay-line units of 10 MHz or higher below about 0.6 mm (0.025 in.); dual units are nonlinear on thin sections. Step blocks per Appendix X1 (tolerance ±0.001 in.).
- Section 8 standardization: Case I direct contact, Case II delay line, Case III dual (nonlinear below 3 mm / 0.125 in.), Case IV thick sections with delayed sweep (e.g. fifth echo of a 10 mm block at zero; add the delayed value).
- Section 9 hazards: material velocity and attenuation; scanning speed; non-parallel surfaces read the thinnest part (φ ≤ sin⁻¹(K·V/(fc·D)), K = 1.22 or 0.87); special equipment up to about 540 °C (1000 °F), hot steel reads high by about **1 % per 55 °C (100 °F)**; half-cycle errors; A-scan recommended on rough or corroded surfaces; calibrating on known areas of the actual part gives greater accuracy.
- Report: instrument, blocks, search unit size, frequency and type, scanning method, geometry, gate, maximum and minimum thickness, locations, personnel and level.

<div class="sim" data-sim="asmev-calc"></div>
:::
