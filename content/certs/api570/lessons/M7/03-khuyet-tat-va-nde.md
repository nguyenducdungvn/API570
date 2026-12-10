---
id: M7.3
title_vi: Khuyết tật hàn và các phương pháp NDE
title_en: Weld discontinuities and NDE methods
bok: II · III (RP 577)
status: reviewed
updated: 2026-12-10
refs: API RP 577 3rd Ed. 2020 (bản thi 2027; đã đối chiếu bản 2025), §8.1–8.11, Tables 2–7, Figures 35–46 | ASME V Articles 2, 4, 6, 7, 9, 10 (xem chương M8)
objectives_vi: Gọi tên và định vị các khuyết tật hàn thường gặp | Chọn phương pháp NDE phù hợp cho từng khuyết tật và loại mối nối | Nhớ các con số của VT, PT, MT, RT, UT, đo độ cứng và thử kín theo RP 577 | Nhận dạng khuyết tật trên phim
objectives_en: Name and locate common weld discontinuities | Select suitable NDE methods by discontinuity and joint type | Recall RP 577 figures for VT, PT, MT, RT, UT, hardness and leak testing | Recognize discontinuities on radiographs
terms: rỗ khí = porosity | ngậm xỉ = slag inclusion | không ngấu = incomplete fusion | không thấu = incomplete joint penetration | cháy cạnh = undercut | thiếu đầy = underfill | chảy tràn = overlap | tách lớp = lamination | xé lớp = lamellar tear | vật chỉ thị chất lượng ảnh = image quality indicator (IQI) | lỗ cốt yếu = essential hole | độ đen phim = film density | tán xạ ngược = backscatter | đường cong hiệu chỉnh biên độ theo khoảng cách = distance amplitude correction (DAC) | đo theo thời gian bay nhiễu xạ = time of flight diffraction (TOFD) | siêu âm mảng pha = phased array
---
::: dd
## Khuyết tật nằm ở đâu (Table 2)

Vùng: **WMZ** kim loại mối hàn, **HAZ** vùng ảnh hưởng nhiệt, **BMZ** kim loại cơ bản, **WI** đường chảy.

- **Rỗ khí** (rải rác, chùm, ống, thẳng hàng, kéo dài): WMZ.
- **Ngậm xỉ, ngậm vonfram**: WMZ, WI.
- **Không ngấu**: giữa các lớp, giữa mối hàn và mép vát.
- **Không thấu**: chân mối hàn rãnh.
- **Cháy cạnh**: sát chân mối hàn trong kim loại cơ bản.
- **Thiếu đầy**: mặt hoặc chân mối hàn rãnh thấp hơn bề mặt.
- **Chảy tràn (overlap)**: kim loại hàn tràn lên bề mặt mà không chảy với nó, ở chân mối hàn.
- **Tách lớp**: kim loại cơ bản, thường ở **giữa chiều dày**.
- **Xé lớp (lamellar tear)**: kim loại cơ bản, do ứng suất co ngót theo chiều dày.
- **Nứt**: dọc, ngang, **miệng hố hồ quang**, cổ mối hàn góc, chân, dưới đường hàn (underbead) và HAZ.

## Phương pháp nào thấy gì (Table 5)

| Khuyết tật | RT | UT | PT | MT | VT |
|---|---|---|---|---|---|
| Rỗ khí | **A** | O | A (bề mặt) | O | A (bề mặt) |
| Ngậm xỉ | **A** | O | A | O | A |
| **Không ngấu** | O | **A** | U | O | O |
| Không thấu | **A** | **A** | U | O | O |
| Cháy cạnh | A | O | A | O | **A** |
| Chảy tràn | U | O | A | A | O |
| **Nứt** | O | **A** | A | A | A |
| **Tách lớp** | U | **A** | A (mép) | A (mép) | A (mép) |

A = áp dụng tốt, O = hạn chế, U = thường không dùng được.

<div class="trap"><b>Nhớ nhanh:</b> RT giỏi khuyết tật <b>có thể tích</b> (rỗ, xỉ). UT giỏi khuyết tật <b>phẳng</b> (nứt, không ngấu, tách lớp). RT rất nhạy với <b>hướng</b> của vết nứt khít.</div>

## VT: kiểm tra bằng mắt

- Nhìn trực tiếp khi mắt cách bề mặt **6 đến 24 in. (150–600 mm)**, góc **không nhỏ hơn 30°**.
- Ánh sáng tối thiểu **100 foot-candle (1000 lux)** (ASME V Art. 9); dùng máy đo ánh sáng.
- Nhân viên kiểm tra thị lực **Jaeger J-1 hằng năm**.
- Nhìn gián tiếp (kính soi, camera…) được nếu độ phân giải ít nhất bằng nhìn trực tiếp.
- Dụng cụ: thước cam cầu (góc vát, nhô mối hàn, độ sâu cháy cạnh, lệch mép), dưỡng mối hàn góc, dưỡng **hi-lo** (lệch mép trong), bút chỉ nhiệt hoặc nhiệt kế (gia nhiệt, giữa lớp).

## MT: từ tính

- Chỉ cho **vật liệu sắt từ**; thấy khuyết tật **bề mặt và sát bề mặt**.
- Từ hoá, rắc bột; bột tụ ở chỗ từ trường bị gián đoạn. **Huỳnh quang ướt (WFMT)** nhạy hơn, xem dưới đèn UV trong chỗ tối.
- Yêu cầu Art. 7: **hai lần kiểm tra vuông góc nhau**; phương pháp **liên tục**; có giới hạn nhiệt độ bề mặt; khử từ khi cần.
- **Dưỡng hình bánh (pie gauge)**: 8 miếng thép cacbon thấp hàn vảy, mặt mạ đồng hướng lên, để kiểm tra hướng từ thông.
- Từ dư trong mối hàn dở có thể **làm lệch hồ quang**.

## PT: thẩm thấu

- Thấy khuyết tật **hở ra bề mặt** trên mọi vật liệu không xốp, rất hay dùng cho **inox austenit** (không MT được).
- Nguyên lý: **mao dẫn** kéo chất thấm vào; **mao dẫn ngược** khi phủ chất hiện.
- Hệ thông thường giới hạn **125 °F (52 °C)**.
- Hai kỹ thuật: **màu tương phản** (đỏ trên nền trắng) và **huỳnh quang**. Ba hệ: **tẩy bằng dung môi**, **rửa nước**, **tạo nhũ sau**.

## ET và ACFM

- **ET**: dùng hạn chế cho mối hàn; kiểm tra nhanh khuyết tật bề mặt, phân loại vật liệu, đo lớp phủ không dẫn điện. Nhạy nhất khi dòng xoáy **vuông góc** với khuyết tật. ASME V Art. 8.
- **ACFM**: không tiếp xúc, phát hiện và **đo kích thước** vết nứt bề mặt qua lớp phủ, dùng được tới **900 °F (480 °C)**, không cần mẫu chuẩn có rãnh nhân tạo.

## RT: chụp ảnh phóng xạ

- Người **giải đoán phim** tối thiểu **ASNT Level II**.
- **IQI** dùng để chứng minh **độ nhạy** của kỹ thuật, **không** để đo kích thước khuyết tật. Chọn theo **vật liệu tương tự** và **chiều dày kim loại cơ bản cộng phần nhô mối hàn**; **không tính tấm lót hoặc vòng lót**.
- IQI lỗ: chiều dày khoảng **2 % hoặc 4 %** chiều dày vật; số hiệu = chiều dày theo phần nghìn inch (No. 15 = 0,015 in.).
- **Nguồn**: **Ir-192** cho thép **0,25–3 in.**; **Co-60** cho **1,5–7 in.**; còn có Se-75 và máy X quang.
- Phim phủ chồng tối thiểu **1 in.** giữa các lần chụp chu vi, phủ **¾ in.** mỗi bên mối hàn.
- **Độ đen** qua IQI: **1,8–4,0 với tia X**, **2,0–4,0 với tia gamma**. Độ đen 2,0 cho qua 1 % ánh sáng.
- **Chữ "B"** chì (cao ½ in., dày 1/16 in.) dán sau cát-xét: hiện **hình B sáng** trên nền tối → có **tán xạ ngược quá mức**, loại phim. Không thấy chữ B là **bình thường**.
- **Kỹ thuật**: ưu tiên **một thành – một ảnh**. **Hai thành – một ảnh**: ít nhất **3 lần chụp cách nhau 120°**. **Hai thành – hai ảnh**: cho ống **NPS 3 trở xuống** (OD ≤ 3,5 in.); chụp lệch tia thành hình elip, hoặc chồng hai thành lên nhau (khi cần phủ toàn bộ: ít nhất 3 lần cách 60° hoặc 120°).
- RT mối hàn góc **không khuyên dùng**.
- Tráng phim tay điển hình **5–8 phút ở 68 °F (20 °C)**.

**Nhận dạng trên phim (Hình 35–46):**

| Hình ảnh | Khuyết tật |
|---|---|
| Dải **tối**, mép thẳng song song, ở **giữa** mối hàn | Không thấu (LOP) |
| Đốm tối không đều, hơi dài, rải rác | Xỉ giữa các lớp |
| Đường tối thẳng, song song, ở mép vát | Không ngấu cạnh |
| Đường tối song song, **uốn lượn**, bề rộng không đều | Xỉ dài ("đường ray") |
| Vùng **sáng** ở giữa, dải hoặc giọt tròn | Ngấu quá (giọt chảy xệ) |
| Đốm **sáng** (độ đen thấp) không đều | Ngậm vonfram (GTAW) |
| Đường tối mảnh, ngoằn ngoèo **cắt ngang** mối hàn | Nứt ngang |
| Độ đen thay đổi đột ngột ngang mối hàn + đường tối thẳng | Lệch mép kèm không thấu |

## UT: siêu âm

- Tần số trên 20.000 Hz. **Đầu dò thẳng** đo chiều dày, tìm tách lớp; **đầu dò góc** (sóng ngang) kiểm tra mối hàn.
- Màn hình: **A-scan** (biên độ theo thời gian), **B-scan** (mặt cắt), **C-scan** (nhìn từ trên), **D-scan** (mặt cắt vuông góc với B), **S-scan** (quạt, mảng pha 8–128 phần tử). **TOFD** dùng sóng **nhiễu xạ** để đo chiều cao khuyết tật, đầu phát và đầu thu hai bên mối hàn.
- **Hiệu chuẩn**: kiểm tra hệ thống **trước và sau** khi kiểm tra, khi đổi đầu dò, cáp, người kiểm tra, và theo chu kỳ (ví dụ **4 giờ**). Mẫu chuẩn chênh nhiệt độ với vật không quá **25 °F (14 °C)**. Hệ thống hỏng thì **kiểm tra lại mọi vùng** từ lần hiệu chuẩn đạt gần nhất.
- Mẫu chuẩn **cùng vật liệu, cùng nhiệt luyện, cùng bề mặt** với vật kiểm tra.
- **DAC**: biên độ phản xạ chuẩn ở nhiều độ sâu; đánh giá chỉ thị theo % DAC.
- Quét chồng **ít nhất 10 %** kích thước biến tử; độ nhạy quét **ít nhất gấp đôi (+6 dB)** mức chuẩn. Quét cho khuyết tật **song song** và **ngang** mối hàn.
- Đo chiều dài nhanh: **giảm 6 dB** (biên độ giảm một nửa).
- Kiểm tra tự động (AUT): quét raster xung dội, quét vùng, **TOFD**, **mảng pha**.

## Đo độ cứng và thử kín

- Độ cứng ở kim loại mối hàn, HAZ và kim loại cơ bản để xác nhận hàn và PWHT đạt. Máy cầm tay **phân tán hơn** máy phòng thí nghiệm, không thay thế được.
- Theo API RP 582: đo HAZ cách đường chảy khoảng **0,2 mm**; bề mặt đánh bóng **≤ 16 μin.**, tẩm thực để thấy vùng; **5 vết đo trong khoảng 1 in²** là một lần thử.
- Thử áp: giữ đủ lâu để quan sát, thường **ít nhất 30 phút**. Thử khí nén cần phê duyệt và an toàn đặc biệt. **Thử kín (LT) không thay thế** thử thuỷ lực hay khí nén.

<div class="sim" data-sim="rp577-calc"></div>

<div class="tip"><b>Tóm tắt:</b> VT 6–24 in., ≥ 30°, 100 fc, J-1 hằng năm. PT ≤ 125 °F. MT chỉ sắt từ, 2 hướng vuông góc. RT: IQI theo T + nhô (không tính lót), Ir-192 0,25–3 in., Co-60 1,5–7 in., độ đen 1,8/2,0–4,0, chữ B sáng = loại. UT: kiểm tra hệ thống mỗi 4 h, ±25 °F, chồng 10 %, +6 dB, giảm 6 dB để đo dài.</div>

<div class="tip"><b>Phiên bản:</b> đã đối chiếu với API RP 577 3rd Ed. 2020 (bản thi 2027); số mục, bảng và con số trong bài khớp bản này.</div>
:::

::: cm
## Khuyết tật (Table 2, theo AWS B1.10)

Rỗ khí (WMZ); ngậm xỉ, vonfram (WMZ/WI); không ngấu (WMZ/WI); không thấu (chân mối hàn rãnh); cháy cạnh (WI/HAZ, sát chân); thiếu đầy (WMZ); chảy tràn (chân mối hàn); tách lớp, bóc lớp (BMZ, giữa chiều dày); đường nối, gấp (BMZ, theo hướng cán); xé lớp (BMZ); nứt dọc, ngang, miệng hố, cổ, chân, mặt, dưới đường hàn và HAZ; lõm, lồi, nhô quá, bắn tóe, vết mồi hồ quang.

## Khả năng phát hiện (Table 5)

RT: A với rỗ khí, xỉ, không thấu, cháy cạnh; O với không ngấu, nứt; U với chảy tràn, tách lớp. UT: A với không ngấu, không thấu, nứt, tách lớp. PT, VT: khuyết tật hở bề mặt. MT: bề mặt và sát bề mặt, chỉ vật liệu sắt từ. LT: chỉ kết cấu kín được.

## Các yêu cầu chính

| Phương pháp | Điểm cần nhớ |
|---|---|
| VT (ASME V Art. 9) | Trực tiếp: mắt cách 6–24 in. (150–600 mm), góc ≥ 30°; chiếu sáng tối thiểu 100 fc (1000 lux); thị lực J-1 hằng năm; quy trình viết; nhìn gián tiếp với độ phân giải tương đương |
| MT (Art. 7) | Sắt từ; bột khô/ướt, huỳnh quang ướt; phương pháp liên tục; hai lần kiểm tra vuông góc; dưỡng bánh 8 phần; khử từ |
| PT (Art. 6) | Hở bề mặt; mao dẫn; hệ chuẩn ≤ 125 °F (52 °C); màu tương phản hoặc huỳnh quang; tẩy dung môi, rửa nước, tạo nhũ sau |
| ET (Art. 8), TECA | Hạn chế cho mối hàn; nhạy nhất khi dòng xoáy vuông góc khuyết tật |
| ACFM | Không tiếp xúc; qua lớp phủ; tới 900 °F (480 °C); đo được kích thước |
| RT (Art. 2) | Giải đoán tối thiểu ASNT Level II; IQI chọn theo vật liệu và chiều dày cơ bản + nhô (không tính lót); IQI lỗ 2 % hoặc 4 %; Ir-192 0,25–3 in., Co-60 1,5–7 in.; độ đen 1,8–4,0 (X), 2,0–4,0 (gamma); chữ B ½ in. × 1/16 in.; SWE/SWV ưu tiên; DWE/SWV ≥ 3 lần cách 120°; DWE/DWV cho NPS ≤ 3; phim chồng 1 in., phủ ¾ in. mỗi bên |
| UT (Art. 4) | Mẫu chuẩn cùng vật liệu, nhiệt luyện, bề mặt; kiểm tra hệ thống trước, sau, khi đổi thiết bị/người, mỗi 4 h; chênh nhiệt độ ≤ 25 °F (14 °C); quét chồng ≥ 10 %; độ nhạy quét ≥ +6 dB; DAC; đo dài bằng giảm 6 dB |
| Độ cứng | Hàn sản phẩm và sửa chữa; API RP 582, NACE SP0472; HAZ cách đường chảy ~0,2 mm; 5 vết trong ~1 in² |
| Thử áp và LT (Art. 10) | Giữ thường ≥ 30 phút; LT không thay thế thử thuỷ lực/khí nén |

## Bảng IQI ASTM E94 (Table 7)

| Chiều dày (in.) | IQI số | Lỗ cốt yếu (in.) |
|---|---|---|
| 0 – 0,250 | 12 | 0,025 |
| > 0,250 – 0,375 | 15 | 0,030 |
| > 0,375 – 0,500 | 17 | 0,035 |
| > 0,500 – 0,750 | 20 | 0,040 |
| > 0,750 – 1,000 | 25 | 0,050 |
| > 1,000 – 2,000 | 30 | 0,060 |

<div class="sim" data-sim="rp577-calc"></div>

<div class="tip"><b>Phiên bản:</b> đã đối chiếu với API RP 577 3rd Ed. 2020 (bản thi 2027); số mục, bảng và con số trong bài khớp bản này.</div>
:::

::: en
## Discontinuities and capability

Table 2 locates discontinuities (porosity, inclusions, incomplete fusion and penetration, undercut, underfill, overlap, laminations, lamellar tears, cracks). Table 5: RT is best for volumetric flaws (porosity, slag); UT for planar flaws (cracks, lack of fusion, laminations); PT and VT for surface-breaking; MT for surface and near-surface in ferromagnetic materials only.

## Key figures

- VT: eye 6–24 in. from the surface, angle ≥ 30°, 100 fc (1000 lux), annual J-1 vision test.
- MT: ferromagnetic only; two perpendicular examinations; pie gauge; demagnetize when needed.
- PT: surface-breaking; standard systems ≤ 125 °F (52 °C); color contrast or fluorescent; solvent removable, water washable, post-emulsifiable.
- ACFM: noncontacting, through coatings, up to 900 °F.
- RT: interpreter at least ASNT Level II; IQI by material and thickness including reinforcement but not backing; Ir-192 0.25–3 in.; Co-60 1.5–7 in.; density 1.8–4.0 (X-ray), 2.0–4.0 (gamma); a light "B" means excessive backscatter; DWE/SWV at least three exposures 120° apart; DWE/DWV for NPS 3 and smaller.
- UT: calibration checks before, after, on changes and every 4 h; block within 25 °F; 10 % overlap; scan at +6 dB; 6 dB drop length sizing; TOFD and phased array.
- Hardness: five impressions in about 1 in²; portable testers are not substitutes for bench testers.
- Pressure tests typically held at least 30 min; LT is not a substitute for hydro or pneumatic testing.

<div class="sim" data-sim="rp577-calc"></div>

<div class="tip"><b>Edition:</b> checked against API RP 577 3rd Ed. 2020 (the 2027 exam edition); clause numbers, tables and values match.</div>
:::
