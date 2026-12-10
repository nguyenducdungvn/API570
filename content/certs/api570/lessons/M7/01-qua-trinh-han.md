---
id: M7.1
title_vi: Các quá trình hàn và ký hiệu que hàn
title_en: Welding processes and electrode identification
bok: II (RP 577)
status: reviewed
updated: 2026-12-10
refs: API RP 577 3rd Ed. 2020 (bản thi 2027; đã đối chiếu bản 2025), §4.1–4.9, Annex A (A.6–A.10 Electrode Identification) | API 570 BOK 2027 (RP 577: toàn bộ tài liệu)
objectives_vi: Mô tả nguyên lý, ưu và nhược điểm của SMAW, GTAW, GMAW, FCAW, SAW, SW, PAW, EGW | Phân biệt bốn dạng chuyển dịch của GMAW và rủi ro không ngấu của GMAW-S | Đọc ký hiệu que SMAW và dây GMAW/GTAW
objectives_en: Describe the principle, advantages and limitations of SMAW, GTAW, GMAW, FCAW, SAW, SW, PAW and EGW | Distinguish the four GMAW transfer modes and the lack-of-fusion risk of GMAW-S | Read SMAW electrode and GMAW/GTAW wire designations
terms: hàn hồ quang que bọc = shielded metal arc welding (SMAW) | hàn TIG = gas tungsten arc welding (GTAW) | hàn MIG/MAG = gas metal arc welding (GMAW) | hàn dây lõi thuốc = flux-cored arc welding (FCAW) | hàn hồ quang chìm = submerged arc welding (SAW) | hàn đinh tán = stud arc welding (SW) | hàn plasma = plasma arc welding (PAW) | hàn điện khí = electrogas welding (EGW) | nguồn dòng không đổi = constant-current (CC) | nguồn áp không đổi = constant-voltage (CV) | chuyển dịch ngắn mạch = short-circuiting transfer | chuyển dịch phun = spray transfer | thuốc hàn = flux | điện cực không nóng chảy = nonconsumable electrode
---
::: dd
## Tám quá trình, nhớ bằng "điện cực gì, bảo vệ bằng gì"

| Quá trình | Điện cực | Bảo vệ | Nguồn | Hay dùng ở đâu |
|---|---|---|---|---|
| **SMAW** (que hàn) | Que bọc, nóng chảy | Khí và xỉ do **vỏ bọc** sinh ra | **CC**, AC hoặc DC | Phổ biến nhất, hàn tay |
| **GTAW** (TIG) | **Vonfram, không nóng chảy** | Khí trơ | CC, thường **DCEN** | Lớp chân sạch, ống nhỏ |
| **GMAW** (MIG/MAG) | Dây đặc cấp liên tục | Khí cấp từ ngoài | **CV** | Năng suất cao |
| **FCAW** | Dây ống có lõi thuốc | Thuốc trong lõi (± khí ngoài) | DC CV | Năng suất cao, chịu gió hơn GMAW |
| **SAW** | Dây trần | **Lớp thuốc hạt** phủ kín hồ quang | CV hoặc CC | Xưởng, tư thế bằng |
| **SW** (hàn đinh) | Chính cây đinh | Có thể có khí/thuốc | CC, DCEN | Đinh giữ bảo ôn, gạch chịu lửa |
| **PAW** | Vonfram nằm **trong** mỏ hàn | Khí plasma + khí bảo vệ | CC | Hiếm dùng cho thiết bị áp lực |
| **EGW** | Dây đặc hoặc lõi thuốc | Khí ngoài (có thể) + guốc đồng | — | Mối hàn **đứng**, một lượt |

## Ưu và nhược điểm hay hỏi

**SMAW**
- Ưu: thiết bị **đơn giản, rẻ, cơ động**; vào được chỗ hẹp; **ít bị gió ảnh hưởng**; hàn được hầu hết kim loại; thợ cần ít đào tạo hơn.
- Nhược: tốc độ đắp thấp hơn GMAW; **phải gõ xỉ** sau mỗi lượt, ở chỗ dừng và bắt đầu.

**GTAW**
- Ưu: mối hàn **rất sạch**, ít phải làm sạch sau hàn, **kiểm soát ngấu chân rất tốt**, hàn có hoặc không có kim loại điền đầy.
- Nhược: tốc độ đắp thấp; **kém chịu bẩn**; khó che chắn khi có gió; cần **tay nghề cao hơn** SMAW.

**GMAW**
- Ưu: quá trình dùng điện cực nóng chảy duy nhất hàn được hầu hết kim loại đen và màu; đắp nhanh hơn SMAW, GTAW; không có xỉ.
- Nhược: thiết bị phức tạp, đắt, kém cơ động; **sợ gió**; **GMAW-S dễ không ngấu**, nên thường kiểm tra bằng **UT** vì RT khó phát hiện.

**FCAW**
- Ưu: thêm nguyên tố hợp kim qua thuốc; xỉ đỡ và tạo hình mối hàn; năng suất cao; chịu gió hơn GMAW.
- Nhược: thiết bị đắt; loại tự bảo vệ sinh **nhiều khói**; phải làm sạch xỉ; **cần tấm lót** cho lớp chân; loại **tự bảo vệ thường không khuyên dùng** cho mối hàn chịu áp.

**SAW**
- Ưu: tốc độ đắp **rất cao**, chất lượng ổn định.
- Nhược: cần nguồn dòng lớn, chu kỳ tải 100 %; **không nhìn thấy** vũng hàn; thiết bị đắt; chủ yếu **trong xưởng, tư thế bằng**.

**SW**: năng suất cao, mọi tư thế; chủ yếu cho thép cacbon và thép hợp kim thấp, ứng dụng hẹp.

**PAW**: hồ quang hội tụ (trên 20.000 °F), ngấu sâu kiểu lỗ khoá, HAZ hẹp, ít biến dạng; nhưng thiết bị đắt, mỏ to khó vào rãnh hẹp. **Plasma spray** (hồ quang không chuyển) chỉ để **phủ bề mặt**, không hàn chịu lực.

**EGW**: một lượt, đắp rất nhanh, ít biến dạng; nhưng **độ dai thấp**, thiết bị đồ sộ, chỉ cho mối hàn **đứng**.

## Bốn dạng chuyển dịch của GMAW

| Dạng | Đặc điểm | Lưu ý |
|---|---|---|
| **Ngắn mạch (GMAW-S)** | Dòng và dây nhỏ nhất, vũng hàn **đông nhanh** | Hợp tấm mỏng, ngoài tư thế, lớp chân; **dễ không ngấu cạnh và giữa lớp** ở chi tiết dày. Khí điển hình 75 % Ar + 25 % CO₂ |
| **Cầu (globular)** | Giọt to tới 2 lần đường kính dây, dòng dưới 250 A | Rẻ khi dùng CO₂, đắp nhanh nhưng bắn tóe, bề mặt xấu, dễ dính nguội; **kém nhất** |
| **Phun (spray)** | Dòng giọt nhỏ, gần như không bắn tóe | Đắp nhanh; khó dùng cho vật dày **dưới ¼ in.** vì dòng cao |
| **Xung (pulsed)** | Dòng nền thấp + xung vượt ngưỡng phun | Có ưu điểm của phun, hàn **mọi tư thế**, cả tấm mỏng |

RP 577 (§4.4.2.2) mô tả thêm **GMAW-MSC** (ngắn mạch có điều khiển dạng sóng): ít bắn tóe, ngấu tốt, chịu khe hở.

<div class="trap"><b>Bẫy:</b> GMAW-S là lý do ASME IX cấm sát hạch thợ GMAW-S bằng RT. Gặp câu "phương pháp nào tốt nhất để tìm không ngấu của GMAW-S?" → <b>UT</b>.</div>

## Đọc ký hiệu que và dây (Annex A)

**Que SMAW E7018:**
- **E**: que hàn điện.
- **70**: bền kéo tối thiểu **70 ksi**.
- **1**: tư thế: 1 = mọi tư thế, 2 = bằng và ngang, 4 = bằng, ngang, trần, đứng xuống.
- **8**: loại vỏ bọc và dòng điện (8 = hydro thấp bột sắt, AC hoặc DCEP).

Que **hydro thấp** có chữ số cuối **5, 6 hoặc 8** (E7015, E7016, E7018). Hậu tố **H4, H8** chỉ hydro khuếch tán tối đa (mL/100 g).

**Dây ER70S-6:** **ER** = dùng được làm điện cực hoặc que đắp; **70** = 70 ksi; **S** = dây đặc; **6** = thành phần hoá.

<div class="sim" data-sim="rp577-calc"></div>

<div class="tip"><b>Tóm tắt:</b> SMAW rẻ, cơ động, chịu gió; GTAW sạch, chậm, cần tay nghề; GMAW nhanh, sợ gió, GMAW-S dễ không ngấu (dùng UT); FCAW chịu gió, cần lót chân; SAW rất nhanh nhưng chỉ xưởng và tư thế bằng. E7018: 70 ksi, mọi tư thế, hydro thấp.</div>

<div class="tip"><b>Phiên bản:</b> đã đối chiếu với API RP 577 3rd Ed. 2020 (bản thi 2027); số mục, bảng và con số trong bài khớp bản này.</div>
:::

::: cm
## Tổng quan (§4)

Các quá trình thường dùng trong chế tạo và sửa chữa thiết bị lọc hoá dầu: SMAW, GTAW, GMAW, FCAW, SAW, SW, PAW, EGW. Mỗi quá trình có ưu điểm, giới hạn và loại khuyết tật đặc trưng.

| Quá trình | Đặc điểm chính (RP 577 §4) | Ưu điểm | Giới hạn |
|---|---|---|---|
| SMAW | Hồ quang giữa que bọc và vũng hàn; bảo vệ do vỏ bọc phân huỷ; ưu tiên nguồn CC; hàn tay | Thiết bị đơn giản, rẻ, cơ động; chỗ hẹp; ít nhạy với gió; đa kim loại; đào tạo ít hơn | Tốc độ đắp thấp hơn GMAW; phải làm sạch xỉ mỗi lượt |
| GTAW | Điện cực vonfram không nóng chảy; khí bảo vệ; CC, thường DCEN | Mối hàn tinh khiết; ít làm sạch; kiểm soát ngấu chân tốt; có/không kim loại điền đầy | Đắp chậm; kém chịu nhiễm bẩn; khó che chắn khi có gió; cần tay nghề cao hơn SMAW |
| GMAW | Dây cấp liên tục, khí ngoài, nguồn CV; ngắn mạch, cầu, phun, xung | Hàn hầu hết kim loại; đắp nhanh hơn SMAW/GTAW; không xỉ | Thiết bị phức tạp; phải chắn gió; GMAW-S dễ không ngấu → thường dùng UT |
| FCAW | Dây ống lõi thuốc, có/không khí ngoài, DC CV | Hợp kim hoá qua thuốc; xỉ tạo hình; năng suất cao; chịu gió hơn GMAW | Thiết bị đắt; khói nhiều (tự bảo vệ); làm sạch xỉ; cần lót chân; tự bảo vệ không khuyên dùng cho mối hàn chịu áp |
| SAW | Hồ quang dưới lớp thuốc hạt; CV hoặc CC | Tốc độ đắp rất cao; chất lượng ổn định | Cần nguồn chu kỳ tải 100 %; không nhìn thấy mối hàn; đắt; chủ yếu trong xưởng, tư thế bằng |
| SW | Hồ quang giữa đinh và chi tiết, ép lại; DCEN, CC | Năng suất cao; mọi tư thế | Chủ yếu thép cacbon, hợp kim thấp; ứng dụng hẹp |
| PAW | Vonfram trong mỏ; hồ quang chuyển (PTA) hoặc không chuyển (plasma spray chỉ để phủ) | Chịu lệch; nhanh; ngấu sâu; ít biến dạng; HAZ hẹp | Thiết bị đắt; mỏ lớn; cần kiểm soát tốt |
| EGW | Dây đặc hoặc lõi thuốc; guốc đồng/gốm giữ kim loại lỏng | Một lượt; đắp rất nhanh; ít biến dạng | Độ dai thấp; thiết bị đồ sộ; lắp đặt lâu; chỉ mối nối đứng |

## Chuyển dịch kim loại GMAW

Yếu tố quyết định: cường độ và loại dòng, đường kính dây, thành phần dây, chiều dài nhô dây, khí bảo vệ.
- Ngắn mạch (GMAW-S): dòng và dây nhỏ nhất, vũng hàn đông nhanh; hợp tấm mỏng, ngoài tư thế, lớp chân; nguy cơ không ngấu cạnh và giữa lớp với chi tiết dày hoặc ống nhánh.
- Cầu: dòng dưới 250 A, giọt tới 2 lần đường kính dây; bắn tóe, bề mặt xấu, dính nguội.
- Phun: giọt nhỏ, ít bắn tóe; khó với vật dày dưới 0,250 in. (6 mm).
- Xung: 30–400 xung/s; mọi tư thế và tấm mỏng.

## Ký hiệu điện cực (Annex A)

SMAW EXXYZ: XX = bền kéo tối thiểu (ksi); Y = tư thế (1 mọi tư thế; 2 bằng và ngang; 4 bằng, ngang, trần, đứng xuống); Z (cùng Y) = loại vỏ bọc và dòng điện. Que hydro thấp: chữ số cuối 5, 6, 8. GMAW/GTAW ERXXS-X: ER = điện cực hoặc que; XX = bền kéo; S = dây đặc (C = có lõi kim loại).

<div class="sim" data-sim="rp577-calc"></div>

<div class="tip"><b>Phiên bản:</b> đã đối chiếu với API RP 577 3rd Ed. 2020 (bản thi 2027); số mục, bảng và con số trong bài khớp bản này.</div>
:::

::: en
## Processes (§4)

| Process | Key features | Advantages | Limitations |
|---|---|---|---|
| SMAW | Covered electrode; shielding from coating; CC preferred; manual | Simple, cheap, portable; limited access; less sensitive to wind; most metals; less training | Lower deposition than GMAW; slag removal every pass |
| GTAW | Nonconsumable tungsten; inert gas; CC, usually DCEN | High purity; little cleaning; excellent root control; with or without filler | Low deposition; low tolerance for contaminants; drafts; more skill than SMAW |
| GMAW | Continuous wire; external gas; CV; short-circuit, globular, spray, pulsed | Most metals; higher deposition; no slag | Complex equipment; drafts; GMAW-S prone to lack of fusion, so UT is generally used |
| FCAW | Tubular flux-cored wire; DC CV | Alloying via flux; slag shapes bead; high productivity; more wind tolerant than GMAW | Costly; fumes (self-shielded); slag removal; backing for root; self-shielded not recommended for pressure welds |
| SAW | Arc under granular flux | Very high deposition; repeatable quality | 100 % duty cycle supply; weld not visible; costly; shop and flat position |
| SW | Stud to work, then pressed; DCEN, CC | High productivity; all positions | Mainly carbon and low-alloy steel; specialized |
| PAW | Tungsten inside torch; PTA or plasma spray (coatings only) | Tolerant; fast; keyhole penetration; narrow HAZ | Expensive; large torch; needs control |
| EGW | Copper/ceramic shoes; vertical joints | Single pass; high deposition; low distortion | Low toughness; massive equipment; vertical only |

## Electrode identification

E7018: E = electrode; 70 = 70 ksi minimum tensile; 1 = all positions; 8 = low-hydrogen iron-powder coating, AC or DCEP. Low-hydrogen electrodes end in 5, 6 or 8. ER70S-6: electrode or rod, 70 ksi, solid wire, composition 6.

<div class="sim" data-sim="rp577-calc"></div>

<div class="tip"><b>Summary:</b> SMAW portable and wind tolerant; GTAW clean but slow; GMAW-S prone to lack of fusion (UT); SAW shop/flat only.</div>

<div class="tip"><b>Edition:</b> checked against API RP 577 3rd Ed. 2020 (the 2027 exam edition); clause numbers, tables and values match.</div>
:::
