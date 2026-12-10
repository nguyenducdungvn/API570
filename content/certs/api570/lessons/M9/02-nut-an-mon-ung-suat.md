---
id: M9.2
title_vi: Nứt ăn mòn ứng suất và ăn mòn do xút
title_en: Stress corrosion cracking and caustic corrosion
bok: V (RP 571)
status: reviewed
updated: 2026-12-10
refs: API RP 571 3rd Ed. 2020, 3.3 Amine SCC, 3.14 Caustic Corrosion, 3.15 Caustic SCC, 3.17 Chloride SCC | API 570 BOK 2027 (RP 571 chỉ thi Section 2 và 15 cơ chế)
objectives_vi: Nhận ra ba loại SCC thi trong đề 570 (amine, xút, clorua) và điều kiện gây ra | Biết vật liệu nào nhạy, vật liệu nào miễn nhiễm | Chọn biện pháp phòng ngừa (PWHT, vật liệu) và phương pháp kiểm tra | Phân biệt ăn mòn do xút (mất kim loại) với nứt do xút
objectives_en: Recognize amine, caustic and chloride SCC and their conditions | Know susceptible and resistant materials | Choose prevention (PWHT, materials) and inspection methods | Distinguish caustic corrosion (metal loss) from caustic SCC
terms: nứt ăn mòn ứng suất = stress corrosion cracking (SCC) | nứt ăn mòn ứng suất môi trường kiềm = alkaline stress corrosion cracking (ASCC) | amin nghèo = lean amine | amin giàu = rich amine | xút = caustic (NaOH, KOH) | khoét rãnh do xút = caustic gouging | ứng suất dư = residual stress | giảm ứng suất = stress relief | xuyên hạt = transgranular | theo biên hạt = intergranular | nứt mạng nhện = spider web / craze cracking | thổi hơi làm sạch = steam out
---
::: dd
## Ba thứ cùng lúc mới có SCC

**Vật liệu nhạy** + **ứng suất kéo** (thường là **ứng suất dư** của mối hàn chưa PWHT hoặc chỗ uốn nguội) + **môi trường** đặc thù. Bỏ một thứ là hết nứt. Vì vậy cách chữa phổ biến nhất là **PWHT để giảm ứng suất dư** hoặc **đổi vật liệu**.

## So sánh nhanh

| | Amine SCC (3.3) | Caustic SCC (3.15) | Chloride SCC (3.17) |
|---|---|---|---|
| Vật liệu nhạy | **thép cacbon**, thép hợp kim thấp | thép cacbon, hợp kim thấp, **inox 300** (duplex khá hơn) | **inox 300** (Ni 8–12 % nhạy nhất), một số hợp kim niken |
| Vật liệu không bị | inox, hợp kim chống ăn mòn | **hợp kim niken** bền hơn nhiều | **thép cacbon, hợp kim thấp, inox 400 không bị** |
| Môi trường | dung dịch **amin + nước** (MEA, DEA nguy nhất; cả MDEA). **Amin nghèo** nguy hơn amin giàu | xút NaOH, KOH; tăng theo **nồng độ và nhiệt độ**; chỉ **50–100 ppm** cũng nứt nếu có cơ chế cô đặc | ion **clorua vô cơ** trong nước; **không có ngưỡng dưới** vì clorua cô đặc được |
| Nhiệt độ | càng nóng càng nguy; MEA nứt cả ở **nhiệt độ thường** | càng nóng càng nhanh; nứt xuyên thành trong **vài giờ** khi quá nhiệt | thường **trên 140 °F (60 °C)**; ngoài dưới bảo ôn đáng lo nhất **140–400 °F** |
| Vị trí | cạnh mối hàn chưa PWHT, cách đường chảy khoảng **0,1 in.** trở ra (ngoài HAZ), song song mối hàn | cạnh mối hàn chưa PWHT, dạng **mạng nhện** | mặt trong hoặc **ngoài dưới bảo ôn ướt**; bề mặt thường **không thấy ăn mòn** |
| Hình thái vết nứt | **theo biên hạt**, chứa oxit, có nhánh | theo biên hạt, có nhánh, chứa oxit; inox thì thường xuyên hạt | **xuyên hạt**, **nhiều nhánh** |
| Phòng ngừa | PWHT **1175 ± 25 °F (635 ± 15 °C)** theo API 945/NACE SP0472, cả mối hàn sửa và mối hàn gá | PWHT **tối thiểu 1150 °F (620 °C), giữ ≥ 1 h** | chọn vật liệu chịu được; nước thử áp **ít clorua** và làm khô nhanh; sơn phủ inox trước khi bảo ôn |

## Những ý hay ra đề

- **Amin**: amin **nguyên chất không gây nứt**; cần có nước. Ở amin giàu, H2S tạo màng FeS **làm chậm** nứt. **Nồng độ amin không ảnh hưởng đáng kể**.
- **Steam out** thiết bị chưa PWHT (sau amin hoặc xút) có thể gây nứt → **rửa nước trước**, nếu phải thổi hơi thì dùng **hơi áp thấp, thời gian ngắn**.
- Nứt amin ở mặt trong có thể nằm **đối diện mối hàn gá bên ngoài** (vì ứng suất dư).
- **Xút + sunfua** làm tăng khả năng nứt cả ở vùng nhiệt độ thấp vốn "an toàn".
- **Bám theo ống gia nhiệt (heat tracing)** sai cách là nguồn nứt và ăn mòn do xút.
- **Inox 300 không hơn thép cacbon** về chống nứt do xút.
- Clorua: Ni **trên 35 %** rất bền, **trên 45 %** gần như miễn nhiễm. Mối hàn inox có **ferit** nên bền hơn kim loại cơ bản. **pH dưới 2** thì ăn mòn đều chiếm ưu thế, ít SCC.
- Nhãn PVC co nhiệt, keo dán có nhiều halogen **không được** dán lên inox.
- Hydrotest inox: **nước ít clorua**, xả và **làm khô ngay**.

## Ăn mòn do xút (3.14): mất kim loại, không phải nứt

- Xút **cô đặc** tại chỗ nóng (sôi bọt, bay hơi, cặn muối) → **khoét rãnh** cục bộ (caustic gouging). Hay gặp ở **nồi hơi**, thiết bị sinh hơi, chỗ **phun xút vào dầu thô** không hoà trộn tốt.
- Xút đậm đặc **trên khoảng 170 °F (75 °C)** gây ăn mòn đều thép cacbon.
- Cặn có thể **lấp chỗ rỗ**; phải **dùng dụng cụ nhọn chọc thử**.
- Ống đứng: rãnh **vòng** ở mực nước; ống ngang: rãnh **ở đỉnh** hoặc hai rãnh dọc hai bên.
- Chống: thiết kế phun xút hoà trộn tốt, đủ nước; **Alloy 400** và hợp kim niken bền hơn thép.
- Kiểm tra: UT đo dày, UT quét, AUT; góc nghiêng hoặc TOFD cho cục bộ; RT; **điểm phun xút** theo API 570 và RP 574; chỗ tiếp xúc **ống gia nhiệt**.

## Kiểm tra SCC

| Phương pháp | Đánh giá |
|---|---|
| **WFMT**, **ACFM**, **ECT** | hiệu quả cho vết nứt hở bề mặt; cần **làm sạch bề mặt** đúng (phun hạt, nước áp cao) |
| UT góc (SWUT, PAUT) | phát hiện và **đo kích thước** vết nứt; thường dùng cho **ống** |
| PT | dùng được nhưng **không nên là cách duy nhất**: vết nứt chứa oxit, khít |
| RT | **kém** với vết nứt mảnh, khít |
| AET | định vị và theo dõi vết nứt phát triển |
| Clorua: VT, PT, ECT | VT chỉ thấy giai đoạn muộn; PT cần làm sạch kỹ; UT khó vì nứt nhiều nhánh |

<div class="trap"><b>Bẫy:</b> (1) "Thép cacbon bị Cl SCC": sai. (2) "Amin giàu nguy hơn amin nghèo": sai. (3) "Inox 300 chống nứt do xút tốt hơn thép cacbon": sai. (4) "RT là cách tốt để tìm SCC": sai.</div>

<div class="verify"><b>Cần kiểm chứng:</b> RP 571 bản 3 (2020) đúng là bản đề 2027 dùng; số mục 3.3, 3.14, 3.15, 3.17 khớp BOK. Biểu đồ Figure 3-15-1 (vùng nhiệt độ, nồng độ xút) nên xem trực tiếp trong sách.</div>
:::

::: cm
## Amine SCC (3.3)

**Mô tả:** nứt thép dưới tác dụng đồng thời của ứng suất kéo và dung dịch alkanolamin trong nước dùng hấp thụ H2S, CO2; là một dạng ASCC; thường ở hoặc cạnh mối hàn thép cacbon chưa PWHT hoặc chi tiết biến dạng nguội nhiều.
**Vật liệu:** thép cacbon và hợp kim thấp.
**Yếu tố:** mức ứng suất kéo, loại amin (MEA, DEA nhạy hơn; MDEA, DIPA vẫn có), nhiệt độ (MEA có thể nứt ở nhiệt độ thường). Amin nghèo nguy hơn; amin nguyên chất không gây nứt; ở amin giàu màng FeS cản nứt. Steam out và mang theo amin ngắn hạn cũng gây nứt, nên PWHT được khuyến nghị bất kể nhiệt độ vận hành. Nồng độ amin không ảnh hưởng đáng kể.
**Thiết bị:** mọi đường ống, thiết bị thép cacbon chưa PWHT trong amin (tháp hấp thụ, tháp tái sinh, bộ lọc, trao đổi nhiệt) và nơi bị cuốn theo amin.
**Hình thái:** khởi đầu mặt trong tại mối hàn, thường ở vùng ứng suất dư cao ngoài HAZ (cách khoảng 0,1 in. trở lên), song song mối hàn, có thể nhiều vết song song; ở cổ ống đặt trên thân vết nứt toả tia; cũng có ở mặt trong đối diện mối hàn gá ngoài. Kim tương: theo biên hạt, chứa oxit, có nhánh.
**Phòng ngừa:** PWHT 1175 ± 25 °F (635 ± 15 °C) theo API 945 và NACE SP0472, áp dụng cả mối hàn sửa và mối hàn gá; dùng inox đặc hoặc phủ; rửa nước kỹ trước hàn, nhiệt luyện, steam out.
**Kiểm tra:** WFMT, ACFM, ECT (cần chuẩn bị bề mặt); UT góc (SWUT, PAUT) để phát hiện và định cỡ, thường dùng cho ống; PT không nên dùng đơn độc; RT kém; AET theo dõi.

## Caustic corrosion (3.14)

**Mô tả:** ăn mòn cục bộ do xút hoặc muối của nó cô đặc dưới điều kiện bay hơi, truyền nhiệt cao (caustic gouging).
**Vật liệu:** chủ yếu thép cacbon, hợp kim thấp, inox 400; inox 300 thường bền tới khi mất thụ động.
**Yếu tố:** phải có xút (xử lý nước cấp nồi hơi, trung hoà axit, khử lưu huỳnh, rò từ thiết bị); xút đậm đặc trên khoảng 170 °F gây ăn mòn đều thép cacbon; ăn mòn cục bộ cần cơ chế cô đặc (DNB, bay hơi, đọng muối); clorua, hypoclorit tăng tính ăn mòn; ống gia nhiệt có thể góp phần.
**Hình thái:** mất kim loại cục bộ dạng rãnh hoặc vùng mỏng dưới cặn; cặn che chỗ hỏng, cần chọc thử; rãnh vòng ở mực nước của ống đứng; rãnh đỉnh hoặc rãnh dọc ở ống ngang.
**Phòng ngừa:** thiết kế đúng, giảm xút tự do, đủ nước; hệ phun xút hoà trộn và pha loãng tốt; Alloy 400 và một số hợp kim niken bền hơn.
**Kiểm tra:** UT thẳng, UT quét, AUT; UT góc hoặc TOFD cho cục bộ; RT; cảm biến đo dày cố định; chú ý chỗ tiếp xúc ống gia nhiệt và điểm phun xút (API 570, RP 574); ống soi khi không vào trong được.

## Caustic SCC (3.15)

**Mô tả:** vết nứt khởi đầu bề mặt trong thiết bị chứa xút ở nhiệt độ cao, chủ yếu cạnh mối hàn chưa PWHT; dạng ASCC.
**Vật liệu:** thép cacbon, hợp kim thấp, inox 300 nhạy; duplex khá hơn; hợp kim niken bền hơn.
**Yếu tố:** nồng độ xút, nhiệt độ kim loại, mức ứng suất (Figure 3-15-1). Có cơ chế cô đặc thì 50–100 ppm đã đủ. Ứng suất dư mối hàn hoặc biến dạng nguội là nguyên nhân chính. PWHT có hiệu quả. Tốc độ lan tăng mạnh theo nhiệt độ, có thể xuyên thành trong vài giờ. Chú ý thiết kế ống gia nhiệt và steam out. Tạp chất, nhất là sunfua, tăng nguy cơ cả ở vùng "A" nhiệt độ thấp.
**Hình thái:** song song mối hàn trong kim loại cơ bản cạnh mối hàn, cũng có ở kim loại hàn và HAZ; dạng mạng nhện; kim tương theo biên hạt, có nhánh, chứa oxit; với inox 300 thường xuyên hạt, có lớp magnetit đen trên mặt vết nứt.
**Phòng ngừa:** PWHT tối thiểu 1150 °F (620 °C), giữ tối thiểu 1 h cho thép cacbon; inox 300 không hơn thép cacbon; hợp kim niken cho nhiệt độ và nồng độ cao; tránh steam out thiết bị chưa PWHT (nếu cần: rửa nước trước, hơi áp thấp, thời gian ngắn); xả hết dung dịch soda ash dùng chống PTA SCC trước khi gia nhiệt.
**Kiểm tra:** WFMT, ACFM, ECT; UT góc (SWUT, PAUT) phát hiện, định cỡ và theo dõi; PT, MT (PT kém với vết nứt khít); RT kém; AET; nứt nặng có thể thấy bằng mắt.

## Chloride SCC (3.17)

**Mô tả:** nứt khởi đầu bề mặt ở inox 300 và một số hợp kim niken dưới tác dụng ứng suất kéo, nhiệt độ và môi trường clorua trong nước.
**Vật liệu:** mọi inox 300 rất nhạy (mối hàn có ferit bền hơn); duplex bền hơn nhưng không miễn; hợp kim niken rất bền nhưng không miễn.
**Yếu tố:** hàm lượng clorua, nhiệt độ, pH, ứng suất, oxy, thành phần hợp kim. Không có ngưỡng clorua dưới thực tế do cô đặc (truyền nhiệt, khô ướt luân phiên). Thường trên 140 °F (60 °C). pH thấp tăng nguy cơ nhưng dưới 2 thì ăn mòn đều chiếm ưu thế. Nhạy nhất khi Ni 8–12 %; trên 35 % rất bền; trên 45 % gần miễn nhiễm.
**Thiết bị:** inox 300 chưa giảm ứng suất trong mọi phân xưởng; bình ngưng làm mát bằng nước; đường xả trong phân xưởng xử lý hydro; ống xếp giãn nở, ống dẫn tín hiệu; ngoài dưới bảo ôn ướt (140–400 °F); đường xả nồi hơi; phân xưởng nguyên liệu sinh học.
**Hình thái:** nứt bề mặt mặt trong hoặc ngoài dưới bảo ôn; không thấy dấu ăn mòn; nhiều nhánh, mạng nhện; kim tương xuyên hạt (inox nhạy hoá có thể theo biên hạt); mặt gãy có vẻ giòn.
**Phòng ngừa:** vật liệu chịu được (thép cacbon, hợp kim thấp, inox 400 không bị); nước thử áp ít clorua và làm khô nhanh; sơn phủ trước khi bảo ôn; tránh nhãn, keo nhiều halogen; tránh vùng đọng; tránh thiết kế trao đổi nhiệt có chênh nhiệt lớn gây ngưng cục bộ; tránh nước tan muối chống đóng băng.
**Kiểm tra:** xác định nứt ở mặt nào; VT cho giai đoạn muộn; PT (cần chuẩn bị bề mặt kỹ); ECT; UT góc từ thành đối diện (khó vì nhiều nhánh); RT thường không đủ nhạy.

<div class="verify"><b>Cần kiểm chứng:</b> đối chiếu Figure 3-15-1 trong RP 571-2020.</div>
:::

::: en
## Three SCC mechanisms on the 570 exam

| | Amine SCC (3.3) | Caustic SCC (3.15) | Chloride SCC (3.17) |
|---|---|---|---|
| Susceptible | carbon and low-alloy steel | carbon steel, low-alloy, 300 series SS | 300 series SS (8–12 % Ni worst), some Ni alloys |
| Not susceptible / resistant | stainless and CRAs | Ni alloys more resistant | **carbon steel, low-alloy, 400 series SS immune** |
| Environment | aqueous amine; lean worse than rich; MEA, DEA worst | NaOH/KOH; 50–100 ppm enough with concentration | inorganic chloride in water; no practical lower limit |
| Temperature | higher is worse; MEA even at ambient | higher is faster; through-wall in hours | usually > 140 °F; external under insulation 140–400 °F |
| Morphology | intergranular, oxide-filled, parallel to weld, ~0.1 in. from fusion line | spider web, intergranular, oxide-filled | transgranular, highly branched, no visible corrosion |
| Prevention | PWHT **1175 ± 25 °F** (API 945, NACE SP0472) | PWHT **≥ 1150 °F, 1 h min** | resistant materials, low-chloride hydrotest water, coat SS before insulating |

**Caustic corrosion (3.14):** localized gouging where caustic concentrates (boilers, steam generators, caustic injection into crude); concentrated caustic above ~170 °F corrodes carbon steel generally; deposits can hide damage; Alloy 400 resists. Inspect with UT, angle beam or TOFD, RT, and at heat tracing contacts and injection points.

**Inspection of SCC:** WFMT, ACFM and ECT with proper surface preparation; angle beam UT (SWUT, PAUT) to detect and size; PT should not be the only method (tight, oxide-filled cracks); RT is poor for tight cracks; AET to monitor.

<div class="verify"><b>To verify:</b> check Figure 3-15-1 in RP 571-2020.</div>
:::
