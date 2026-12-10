---
id: M9.5
title_vi: Bảng tổng hợp 15 cơ chế và bài tập nhận diện
title_en: Summary of the 15 mechanisms and identification exercises
bok: V (RP 571)
status: reviewed
updated: 2026-12-10
refs: API RP 571 3rd Ed. 2020, Section 2 và các mục 3.3, 3.8, 3.9, 3.14, 3.15, 3.17, 3.22, 3.27, 3.31, 3.37, 3.43, 3.45, 3.57, 3.58, 3.61 | API 570 BOK 2027
objectives_vi: Ôn nhanh 15 cơ chế bằng một bảng | Luyện nhận diện cơ chế từ mô tả hiện trường | Gắn mỗi cơ chế với phương pháp kiểm tra phù hợp nhất
objectives_en: Review the 15 mechanisms in one table | Practice identifying a mechanism from a field description | Link each mechanism to the most suitable inspection method
terms: cơ chế hư hỏng = damage mechanism | mỏng đều = general thinning | cục bộ = localized | nứt = cracking | yếu tố then chốt = critical factor | kiểm tra phù hợp = suitable inspection
---
::: dd
## Bảng ôn 15 cơ chế

| Mục | Cơ chế | Vật liệu chính | Điều kiện then chốt | Dạng hỏng | Kiểm tra chính |
|---|---|---|---|---|---|
| 3.3 | Amine SCC | thép cacbon | amin nghèo, mối hàn chưa PWHT | nứt cạnh mối hàn | WFMT, ACFM, UT góc |
| 3.8 | Khí quyển | thép cacbon | ẩm, biển, < 250 °F | mỏng, gỉ | VT, UT |
| 3.9 | Nước nồi hơi, nước ngưng | thép cacbon | O2, CO2, FAC ~300 °F | rỗ, rãnh, mỏng | hoá nước, UT, RT |
| 3.14 | Ăn mòn do xút | thép cacbon | xút cô đặc chỗ nóng | khoét rãnh | UT, RT |
| 3.15 | Caustic SCC | thép cacbon, inox 300 | xút + nhiệt + chưa PWHT | nứt mạng nhện | WFMT, UT góc |
| 3.17 | Chloride SCC | **inox 300** | clorua, > 140 °F | nứt nhiều nhánh | PT, ECT |
| 3.22 | CUI | thép cacbon, inox | nước dưới bảo ôn, 10–350 °F | mỏng, rỗ; inox nứt | bóc bảo ôn, RT, VT |
| 3.27 | Xói mòn | thép cacbon, đồng | vận tốc, hạt | rãnh có hướng | UT lưới, RT |
| 3.31 | Galvanic | kim loại hoạt động hơn | hai kim loại + điện ly | mất kim loại cạnh chỗ nối | VT, UT |
| 3.37 | HCl | mọi vật liệu | pH < 4,5, điểm sương đỉnh tháp | mỏng, dưới cặn | UT quét, RT, pH |
| 3.43 | Mỏi cơ học | mọi hợp kim | rung, chu kỳ, tập trung ứng suất | nứt, vết bãi biển | VT rung, MT, PT, UT góc |
| 3.45 | MIC | hầu hết (trừ titan) | nước đọng, dòng chậm | rỗ dưới nốt gỉ | VT, AUT, RT, hoá nước |
| 3.57 | Đất | thép cacbon, gang | ẩm, muối, mặt phân cách đất–khí | mỏng ngoài, rỗ | pig, CIPS, đào VT |
| 3.58 | Nước chua axit | thép cacbon | H2S, pH 4,5–7 | mỏng đều | UT quét, RT |
| 3.61 | Lưu hoá | thép cacbon (Si thấp) | S, > 500 °F, không H2 | mỏng đều, cặn sunfua | UT từng ống, PMI |

## Cách nhận diện nhanh

1. **Nứt hay mất kim loại?** Nứt → nghĩ SCC (amin, xút, clorua) hoặc mỏi. Mất kim loại → các cơ chế còn lại.
2. **Vật liệu?** Inox 300 nứt → **clorua** (hoặc xút). Thép cacbon nứt cạnh mối hàn chưa PWHT → **amin hoặc xút**. Thép cacbon không bao giờ bị Cl SCC.
3. **Nhiệt độ?** Trên 500 °F với lưu huỳnh → **lưu hoá**. 10–350 °F có bảo ôn → **CUI**. Dưới 250 °F không bảo ôn → **khí quyển**.
4. **Môi trường nước?** Đỉnh tháp chưng cất → **HCl**; đỉnh FCC/coker nhiều H2S → **nước chua**; nước đọng, nốt gỉ, mùi hôi → **MIC**; nồi hơi, nước ngưng → **3.9**.
5. **Hình dạng?** Rãnh có hướng ở co, tê → **xói mòn**. Mất kim loại ngay cạnh chỗ nối hai kim loại → **galvanic**. Vết bãi biển → **mỏi**.

## Bài tập

**Bài 1.** Ống nhánh xả DN20 hàn lồng trên đường đẩy của bơm ly tâm bị nứt vòng tại chân mối hàn. Không có giá đỡ, van xả treo tự do. Cơ chế? Cách sửa lâu dài?

<details><summary>Lời giải</summary>

**Mỏi cơ học do rung (3.43).** Sửa: đỡ hoặc **gân tăng cứng** nhánh để không dao động riêng, bỏ nhánh không cần, hàn lại đúng kỹ thuật. Đổi vật liệu **không** giải quyết.
</details>

**Bài 2.** Đường ống inox 316L bảo ôn, nhiệt độ vận hành 220 °F, ở gần tháp giải nhiệt. Bóc bảo ôn thấy nhiều vết nứt nhỏ mạng nhện, bề mặt không thấy gỉ. Cơ chế? Phòng ngừa?

<details><summary>Lời giải</summary>

**Cl SCC mặt ngoài do CUI** (3.17 và 3.22): inox 300 trong dải **140–350 °F**, nước có clorua (gió từ tháp giải nhiệt). Phòng: **sơn phủ trước khi bảo ôn**, bảo ôn **ít clorua**, quấn **lá nhôm**, bảo dưỡng vỏ bọc. Kiểm bằng **PT** sau khi bóc.
</details>

**Bài 3.** Ống thép cacbon dầu thô 600 °F ở phân xưởng chưng cất. Đo UT thấy một đoạn ống mỏng hơn hẳn ống bên cạnh, có bậc chênh tại mối hàn nối. Cơ chế? Việc cần làm?

<details><summary>Lời giải</summary>

**Lưu hoá (3.61)** ở ống **thép cacbon Si thấp**. Việc: **đo dày từng ống và từng phụ kiện** trong hệ, xác minh vật liệu (API 578), xem xét nâng lên **9Cr-1Mo**, so nhiệt độ thực với thiết kế.
</details>

**Bài 4.** Bình tách đỉnh tháp chưng cất khí quyển: nước ở chân bình có pH 4,0. Ống đỉnh tháp thép cacbon mỏng nhanh ở chỗ giọt nước đầu tiên ngưng. Cơ chế? Biện pháp quá trình?

<details><summary>Lời giải</summary>

**Ăn mòn HCl (3.37)**, điểm sương. Biện pháp: khử muối tốt (mục tiêu ≤ 20 ppm clorua ở nước đỉnh), **rửa nước**, phun xút sau khử muối, phun **amin trung hoà và amin tạo màng** trước điểm sương; theo dõi pH chân bình. Kiểm: UT quét, RT ở phụ kiện. Không nâng lên inox 300 (không chịu HCl).
</details>

**Bài 5.** Ống thép cacbon chôn, đoạn trồi lên khỏi mặt đất bị mỏng nặng ngay tại mặt đất, phần sâu dưới đất ít hỏng. Cơ chế? Kiểm tra thế nào?

<details><summary>Lời giải</summary>

**Ăn mòn đất (3.57)**, nặng nhất ở **mặt phân cách đất–không khí**. Kiểm: đào và **VT** (đào xuống khoảng 12 in.), UT; khảo sát lớp phủ, khảo sát điện thế cự ly gần nếu có bảo vệ catốt. Phòng: sơn phủ + bảo vệ catốt.
</details>

**Bài 6.** Mối hàn thép cacbon trong tháp tái sinh **amin nghèo MEA**, không PWHT, vận hành 200 °F. Cách mối hàn khoảng 3 mm thấy vết nứt song song mối hàn. Cơ chế? Phương pháp tìm? Biện pháp?

<details><summary>Lời giải</summary>

**Amine SCC (3.3)**. Tìm: **WFMT** hoặc ACFM sau khi làm sạch bề mặt; UT góc để định cỡ; PT không nên dùng đơn độc. Biện pháp: **PWHT 1175 ± 25 °F** cho mối hàn kể cả mối hàn sửa và mối hàn gá; rửa nước trước khi hàn hoặc steam out.
</details>

<div class="sim" data-sim="rp571-calc"></div>

<div class="verify"><b>Cần kiểm chứng:</b> bảng tổng hợp rút gọn từ RP 571-2020; khi thi luôn tra lại mục gốc.</div>
:::

::: cm
## Tổng hợp

Bảng ôn ở bản dân dã liệt kê vật liệu, điều kiện then chốt, dạng hỏng và phương pháp kiểm tra chính của 15 cơ chế thuộc phạm vi thi API 570. Quy trình nhận diện khuyến nghị:

1. Phân loại hư hỏng: nứt (SCC, mỏi) hay mất kim loại (đều, cục bộ).
2. Xét vật liệu: inox 300 nứt gợi ý Cl SCC hoặc caustic SCC; thép cacbon nứt cạnh mối hàn chưa PWHT gợi ý amine hoặc caustic SCC.
3. Xét nhiệt độ: lưu hoá từ trên 450–500 °F; CUI 10–350 °F (thép), 140–350 °F (inox 300); khí quyển dưới 250 °F; Cl SCC thường trên 140 °F.
4. Xét môi trường: đỉnh tháp chưng cất (HCl), đỉnh FCC, coker (nước chua axit), nước đọng (MIC), nồi hơi (3.9), xút (3.14, 3.15), amin (3.3), đất (3.57).
5. Xét hình thái và vị trí: rãnh có hướng ở chỗ đổi hướng dòng (xói mòn), mất kim loại cạnh chỗ nối kim loại khác nhau (galvanic), vết bãi biển (mỏi).

Sáu bài tập ở bản dân dã có lời giải; dùng công cụ gợi ý cơ chế bên dưới để luyện.

<div class="sim" data-sim="rp571-calc"></div>
:::

::: en
## Quick identification

1. Cracking or metal loss? Cracking points to SCC (amine, caustic, chloride) or fatigue.
2. Material: cracked 300 series SS suggests chloride (or caustic) SCC; carbon steel cracked beside non-PWHT welds suggests amine or caustic SCC; carbon steel never suffers Cl SCC.
3. Temperature: sulfidation above 450–500 °F; CUI 10–350 °F (carbon steel) or 140–350 °F (300 SS); atmospheric below 250 °F.
4. Environment: crude tower overheads (HCl), FCC and coker gas plant overheads (acidic sour water), stagnant water (MIC), boilers (3.9), caustic (3.14, 3.15), amine (3.3), soil (3.57).
5. Morphology: directional grooves at changes of direction (erosion), metal loss next to a dissimilar-metal joint (galvanic), beach marks (fatigue).

The Vietnamese tab holds six worked exercises; use the mechanism finder below to practice.

<div class="sim" data-sim="rp571-calc"></div>
:::
