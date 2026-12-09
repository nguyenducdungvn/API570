---
id: M1.2
title_vi: Thuật ngữ cốt lõi của API 570
title_en: Key API 570 definitions
bok: IV
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §3.1 (các định nghĩa 3.1.3, 3.1.8, 3.1.9, 3.1.21, 3.1.23, 3.1.28, 3.1.36, 3.1.40–3.1.44, 3.1.58, 3.1.62, 3.1.64, 3.1.65, 3.1.77, 3.1.79, 3.1.85, 3.1.92, 3.1.94, 3.1.97–3.1.100, 3.1.102)
objectives_vi: Phân biệt sửa chữa, sửa chữa lớn, cải tạo và định mức lại | Phân biệt chỉ thị, khuyết tật (flaw/imperfection) và khiếm khuyết bị loại (defect) | Nắm các khái niệm vị trí: CML, điểm đo, điểm phun, điểm trộn, nhánh cụt, SAI | Phân biệt hệ thống, mạch ống, ống chính, ống phụ, ống nhỏ (SBP)
objectives_en: Distinguish repair, major repair, alteration and rerating | Distinguish indication, flaw/imperfection and defect | Know location terms: CML, examination point, injection point, mixing point, deadleg, SAI | Distinguish piping system, circuit, primary, secondary and small-bore piping
terms: cải tạo = alteration | sửa chữa = repair | sửa chữa lớn = major repair | định mức lại = rerating | sửa chữa tạm = temporary repair | chỉ thị = indication | khuyết tật = flaw | bất liên tục = imperfection | khiếm khuyết bị loại = defect | vị trí theo dõi tình trạng = condition monitoring location (CML) | điểm đo = examination point | điểm phun = injection point | điểm trộn = mixing point | nhánh cụt = deadleg | mặt tiếp giáp đất–không khí = soil-to-air interface (SAI) | ống nhỏ = small-bore piping (SBP) | ống phụ trợ máy = auxiliary piping | mạch ống = piping circuit | điểm dừng = hold point | chiều dày cảnh báo = minimum alert thickness
---
::: dd
## Bốn chữ "sửa" dễ nhầm

- **Sửa chữa (repair):** đưa ống về trạng thái chạy an toàn **ở điều kiện thiết kế cũ**. Hàn, cắt, mài trên phần chịu áp mà **không phải cải tạo** thì đều tính là sửa chữa. Có sửa **tạm** và sửa **vĩnh viễn**.
- **Sửa chữa lớn (major repair):** thay một **phần lớn** biên chịu áp. Nếu việc này làm **thay đổi nhiệt độ thiết kế, MAT hoặc MAWP** thì nó trở thành **cải tạo** và phải làm thủ tục định mức lại.
- **Cải tạo (alteration):** thay đổi vật lý có **ảnh hưởng thiết kế** tới khả năng chịu áp, vượt ra ngoài hồ sơ hiện có. **Không** tính là cải tạo: thay thế giống hệt, thay cùng loại, thêm nhánh nhỏ không cần gia cường hay đỡ thêm.
- **Định mức lại (rerating):** đổi **nhiệt độ thiết kế, áp suất thiết kế hoặc MAWP**, tăng hay giảm đều tính. Hạ định mức là một cách để "có thêm" dư ăn mòn.

## Thấy gì trên phim, trên máy?

Ba cấp, từ nhẹ tới nặng:
1. **Chỉ thị (indication):** tín hiệu NDE cho thấy "có cái gì đó". Có thể chẳng liên quan, có thể là khuyết tật.
2. **Flaw / imperfection:** bất liên tục có thật. **Chưa chắc** vượt tiêu chí chấp nhận.
3. **Defect:** vượt tiêu chí chấp nhận, **bị loại**.

## Chỗ để đo và chỗ "hay hỏng"

- **CML:** vùng được chỉ định trên ống để kiểm tra định kỳ. Có thể chỉ là một chấm đường kính 2 in (50 mm), hoặc một mặt cắt có điểm đo ở **cả bốn góc phần tư**. CML bao gồm cái trước đây gọi là **TML**.
- **Điểm đo (examination point):** vị trí cụ thể bên trong một CML. Chữ "test point" **không dùng nữa**, vì "test" trong API 570 là thử áp hoặc thử cơ tính.
- **Điểm phun (injection point):** chỗ bơm nước, hơi, hoá chất, phụ gia với lưu lượng **nhỏ** so với dòng chính. Ví dụ chất ức chế ăn mòn, chất trung hoà, xút, nước rửa.
- **Điểm trộn (mixing point):** chỗ **hai hay nhiều dòng công nghệ** gặp nhau. Chỗ hai dòng công nghệ gặp nhau **không** gọi là điểm phun.
- **Nhánh cụt (deadleg):** đoạn ống gần như **không có dòng chảy**.
- **SAI:** vùng ống chui lên khỏi đất, thường tính từ **12 in (305 mm) dưới** tới **6 in (150 mm) trên** mặt đất.

## Ống nào là ống nào?

- **Hệ thống ống (piping system):** các ống nối với nhau, cùng (hoặc gần cùng) môi chất và điều kiện vận hành.
- **Mạch ống (circuit):** một phần của hệ thống, cùng mức ăn mòn, cùng cơ chế hư hỏng, cùng điều kiện thiết kế và vật liệu, nên dự kiến hư hỏng **giống nhau**.
- **Ống chính (primary):** khoá lại thì ảnh hưởng lớn tới vận hành, hoặc không khoá được.
- **Ống phụ (secondary):** nằm sau van chặn, khoá lại **không** ảnh hưởng đáng kể. Thường là ống nhỏ.
- **SBP:** ống **≤ NPS 2**.
- **Ống phụ trợ máy (auxiliary piping):** ống thiết bị đo và máy móc, thường là ống nhỏ, khoá được nhưng bình thường để mở. Ví dụ đường xả, thông hơi, dầu chèn, đường phân tích.

<div class="trap"><b>Đề hay hỏi:</b> "Thay một đoạn ống giống hệt có phải cải tạo không?" → <b>Không</b>. "Sửa chữa làm đổi MAWP?" → thành <b>cải tạo</b>, phải định mức lại. "Hai dòng công nghệ gặp nhau gọi là gì?" → <b>điểm trộn</b>, không phải điểm phun.</div>

<div class="tip"><b>Ghi nhớ:</b> "Sửa giữ thiết kế, cải tạo đổi thiết kế, định mức lại đổi con số. Chỉ thị → flaw → defect: càng về sau càng nặng."</div>
:::
::: cm
## Nhóm sửa chữa và thay đổi thiết kế

| Thuật ngữ | Ý chính (diễn giải §3.1) |
|---|---|
| **Repair** (3.1.92) | Công việc để đưa đường ống về điều kiện vận hành an toàn ở điều kiện thiết kế. Mọi thao tác hàn, cắt, mài trên phần chịu áp không được coi là alteration thì là repair. Có thể tạm hoặc vĩnh viễn. |
| **Major repair** (3.1.58) | Công việc không phải alteration nhưng tháo và thay một phần lớn biên chịu áp. Nếu làm thay đổi nhiệt độ thiết kế, MAT hoặc MAWP thì phải coi là alteration và đáp ứng yêu cầu rerating. |
| **Alteration** (3.1.3) | Thay đổi vật lý của bộ phận có ảnh hưởng thiết kế tới khả năng chịu áp, vượt phạm vi hồ sơ hiện có. Không phải alteration: thay thế tương đương hoặc giống hệt, thay cùng loại, thêm nhánh nhỏ không cần gia cường hoặc đỡ thêm. |
| **Rerating** (3.1.94) | Thay đổi nhiệt độ thiết kế, áp suất thiết kế hoặc MAWP; có thể tăng, giảm hoặc kết hợp. Hạ định mức là cách tăng dư ăn mòn. |
| **Temporary repair** (3.1.102) | Sửa chữa để khôi phục đủ toàn vẹn cho vận hành an toàn tới khi sửa vĩnh viễn. Phụ kiện bơm làm kín rò ty van (LDAR) không coi là temporary repair. |
| **Hold point** (3.1.38) | Điểm trong quá trình sửa chữa hoặc cải tạo mà công việc không được tiếp tục tới khi đã kiểm tra hoặc NDE theo yêu cầu. |

## Nhóm kết quả kiểm tra

| Thuật ngữ | Ý chính |
|---|---|
| **Indication** (3.1.41) | Phản hồi từ NDE; sau phân tích có thể là không liên quan, là flaw hoặc là defect. |
| **Imperfection** (3.1.40) | Flaw hoặc bất liên tục ghi nhận được, có thể vượt hoặc không vượt tiêu chí chấp nhận. |
| **Flaw** (3.1.36) | Bất liên tục phát hiện bằng NDE, có thể là defect hoặc không tuỳ tiêu chí chấp nhận áp dụng. |
| **Defect** (3.1.23) | Bất liên tục mà bản chất hoặc tác động cộng dồn làm chi tiết không đạt tiêu chí chấp nhận; thuật ngữ mang nghĩa **bị loại**. |

## Nhóm vị trí

| Thuật ngữ | Ý chính |
|---|---|
| **CML** (3.1.9) | Vùng được chỉ định để kiểm tra định kỳ, đánh giá trực tiếp tình trạng ống theo mức nhạy cảm với cơ chế hư hỏng. Có thể là một vùng nhỏ (ví dụ đường kính 2 in/50 mm) hoặc một mặt cắt có điểm đo ở cả bốn góc phần tư. Bao gồm TML trước đây. |
| **Examination point** (3.1.28) | Vị trí cụ thể trong một CML (còn gọi recording point, measurement point). "Test point" không còn dùng. |
| **Injection point** (3.1.43) | Nơi đưa nước, hơi, hoá chất, phụ gia vào dòng công nghệ với lưu lượng tương đối nhỏ so với dòng chính. Không gồm chỗ hai dòng công nghệ nhập nhau. |
| **Mixing point** (3.1.65) | Nơi hai hay nhiều dòng gặp nhau; khác biệt về thành phần, nhiệt độ hoặc thông số khác có thể gây hư hỏng. |
| **Deadleg** (3.1.21) | Bộ phận của hệ thống ống bình thường có ít hoặc không có dòng chảy đáng kể. |
| **SAI** (3.1.99) | Vùng ống chôn một phần hoặc ống chôn gần chỗ nhô khỏi đất, nơi ăn mòn ngoài có thể xảy ra hoặc tăng nhanh; thường từ ít nhất 12 in (305 mm) dưới tới 6 in (150 mm) trên mặt đất. Ống chạy song song và tiếp xúc mặt đất cũng tính. |
| **Contact point** (3.1.11) | Chỗ ống tựa lên giá đỡ hoặc vật khác, dễ bị ăn mòn ngoài, mài mòn do ẩm và cặn đọng. |

## Nhóm phân loại ống

| Thuật ngữ | Ý chính |
|---|---|
| **Piping system** (3.1.79) | Tập hợp ống nối với nhau chịu cùng (hoặc gần cùng) thành phần môi chất và/hoặc điều kiện vận hành; gồm cả bộ phận đỡ ống (lò xo, móc treo, dẫn hướng) nhưng không gồm kết cấu đỡ và móng. |
| **Piping circuit** (3.1.77) | Phần của hệ thống ống có môi trường ăn mòn và cơ chế hư hỏng tương tự, điều kiện thiết kế và vật liệu tương tự, nên dự kiến cùng kiểu và tốc độ hư hỏng. |
| **Primary process piping** (3.1.85) | Ống công nghệ hoạt động bình thường, không khoá được hoặc khoá lại sẽ ảnh hưởng đáng kể tới vận hành. |
| **Secondary process piping** (3.1.97) | Ống sau van chặn, khoá được mà không ảnh hưởng đáng kể; thường là SBP. |
| **SBP** (3.1.98) | Ống hoặc bộ phận ống ≤ NPS 2. |
| **Auxiliary piping** (3.1.8) | Ống thiết bị đo và máy móc, thường là ống phụ cỡ nhỏ, khoá được nhưng bình thường không khoá (xả, thông hơi, dầu chèn, đường phân tích…). |

## Nhóm chiều dày

- **Minimum required thickness (t<sub>min</sub>)** (3.1.64): chiều dày tối thiểu **không có dư ăn mòn**, theo công thức của code thiết kế, xét áp suất trong/ngoài, nhiệt độ, tải cơ học và kết cấu, cả cột áp tĩnh.
- **Structural minimum thickness** (3.1.100): chiều dày tối thiểu không có dư ăn mòn dựa trên tải cơ học **ngoài áp suất** gây ứng suất dọc.
- **Minimum alert thickness / flag thickness** (3.1.62): chiều dày **lớn hơn** chiều dày yêu cầu, dùng làm mốc cảnh báo sớm.

<div class="tip"><b>Tóm tắt:</b> alteration đổi thiết kế; rerating đổi con số định mức; major repair đổi MAWP/nhiệt độ thì thành alteration. Indication → flaw/imperfection → defect (bị loại). Hai dòng công nghệ gặp nhau là mixing point. SBP ≤ NPS 2.</div>
:::
::: en
## Repair and design-change terms

| Term | Key idea (paraphrasing §3.1) |
|---|---|
| **Repair** (3.1.92) | Work needed to restore piping to a condition suitable for safe operation at the design conditions. Any welding, cutting or grinding on a pressure-containing component not considered an alteration is a repair. May be temporary or permanent. |
| **Major repair** (3.1.58) | Non-alteration work that removes and replaces a major part of the pressure boundary. If it changes design temperature, MAT or MAWP, it shall be treated as an alteration and meet rerating requirements. |
| **Alteration** (3.1.3) | A physical change with design implications affecting pressure-containing capability beyond the scope of existing data reports. Not alterations: comparable or duplicate replacements, in-kind replacements, small-bore attachments needing no reinforcement or extra support. |
| **Rerating** (3.1.94) | A change in design temperature, design pressure or MAWP; may be an increase, a decrease or both. Derating is a way to gain corrosion allowance. |
| **Temporary repair** (3.1.102) | Restores enough integrity for safe operation until a permanent repair. LDAR valve-stem sealant injection fittings are not temporary repairs. |
| **Hold point** (3.1.38) | A point beyond which repair or alteration work may not proceed until required inspection or NDE is done. |

## Examination result terms

| Term | Key idea |
|---|---|
| **Indication** (3.1.41) | An NDE response that may prove nonrelevant, a flaw, or a defect on further analysis. |
| **Imperfection** (3.1.40) | A flaw or discontinuity that may or may not exceed acceptance criteria. |
| **Flaw** (3.1.36) | An NDE-detected imperfection that may or may not be a defect depending on the acceptance criteria. |
| **Defect** (3.1.23) | A discontinuity that by nature or accumulated effect fails the acceptance criteria; the term designates **rejectability**. |

## Location terms

| Term | Key idea |
|---|---|
| **CML** (3.1.9) | Designated area for periodic examinations based on damage-mechanism susceptibility; may be a small spot (e.g. 2 in./50 mm) or a plane with points in all four quadrants. Includes the former TML. |
| **Examination point** (3.1.28) | A specific location within a CML (also recording/measurement point). "Test point" is no longer used. |
| **Injection point** (3.1.43) | Where water, steam, chemicals or additives enter a process stream at relatively low rates compared with the parent stream. Excludes the junction of two process streams. |
| **Mixing point** (3.1.65) | Where two or more streams meet; differences in composition, temperature, etc. may cause deterioration. |
| **Deadleg** (3.1.21) | Components that normally have little or no significant flow. |
| **SAI** (3.1.99) | Area where external corrosion may occur or accelerate on partially buried pipe near where it leaves the soil; generally at least 12 in. (305 mm) below to 6 in. (150 mm) above grade. Pipe parallel to and touching the soil is included. |
| **Contact point** (3.1.11) | Where pipe rests on a support or other object, increasing susceptibility to external corrosion, fretting and wear. |

## Piping categories

| Term | Key idea |
|---|---|
| **Piping system** (3.1.79) | Interconnected pipes with the same (or nearly the same) fluid and/or operating conditions; includes pipe-supporting elements but not support structures or foundations. |
| **Piping circuit** (3.1.77) | A subsection with similar corrosivity, damage mechanisms, design conditions and material, so damage type and rate are expected to be the same. |
| **Primary process piping** (3.1.85) | Active process piping that cannot be valved off, or would significantly affect operability if it were. |
| **Secondary process piping** (3.1.97) | Downstream of a block valve; can be valved off without significantly affecting operability; often SBP. |
| **SBP** (3.1.98) | Pipe or components ≤ NPS 2. |
| **Auxiliary piping** (3.1.8) | Instrument and machinery piping, typically small-bore secondary piping that can be, but normally is not, isolated (flush, seal oil, analyzer lines, drains, vents). |

## Thickness terms

- **Minimum required thickness (t<sub>min</sub>)** (3.1.64): minimum thickness **without corrosion allowance** from design-code calculations, considering internal/external pressure, temperature, mechanical and structural loads, including static head.
- **Structural minimum thickness** (3.1.100): minimum thickness without corrosion allowance based on non-pressure mechanical loads producing longitudinal stress.
- **Minimum alert (flag) thickness** (3.1.62): a thickness **greater than** the required thickness, giving early warning.

<div class="tip"><b>Summary:</b> alteration changes design; rerating changes the rated numbers; a major repair that changes MAWP or temperature becomes an alteration. Indication → flaw/imperfection → defect (rejectable). Two process streams meeting = mixing point. SBP ≤ NPS 2.</div>
:::
