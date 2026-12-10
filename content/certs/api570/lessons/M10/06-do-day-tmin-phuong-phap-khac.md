---
id: M10.6
title_vi: Đo chiều dày, chiều dày tối thiểu yêu cầu (tmin) và các phương pháp kiểm khác
title_en: Thickness measurement, minimum required thickness and other inspection methods
bok: V (RP 574)
status: reviewed
updated: 2026-12-10
refs: API RP 574 5th Ed. 2024 (Addendum 1, 2025), 10.4, 10.5, 10.6, 10.7, Annex D (Table D.1, D.2a–D.2d) | API 570 | ASME B31.3 §304.1.2 | ASME B16.34 | API 579-1/ASME FFS-1 | API 578, 586, 593, 751, 941 | ASTM D2563, D2583
objectives_vi: Phân biệt các loại chiều dày và máy đo UT | Hiểu chế độ IP và nhiều tiếng vọng, hiện tượng doubling, ảnh hưởng nhiệt độ | Dùng RT profile đúng | Tính tmin = lớn hơn của chiều dày chịu áp và chiều dày kết cấu, tra Table D.2a | Biết tmin van và bích theo B16.34 | Biết hạn chế của thử búa và lỗ báo (tell-tale) | Kiểm ống FRP
objectives_en: Distinguish thickness terms and UT instruments | Understand IP and multiple-echo modes, doubling and temperature effects | Use profile RT properly | Compute tmin as the greater of pressure design and structural thickness using Table D.2a | Know valve and flanged fitting tmin per B16.34 | Know the limits of hammer testing and tell-tale holes | Inspect FRP piping
terms: chiều dày danh định = nominal thickness | chiều dày còn lại nhỏ nhất = minimum remaining wall thickness | chiều dày tối thiểu yêu cầu = minimum required thickness (tmin) | chiều dày thiết kế chịu áp = pressure design thickness | chiều dày kết cấu tối thiểu = structural minimum thickness | chiều dày cảnh báo = minimum alert thickness | đầu dò hai biến tử = dual-element transducer | chế độ xung đầu = IP timing mode | chế độ nhiều tiếng vọng = multiple echo mode | hiện tượng nhân đôi = doubling | dò tín hiệu = walking the signal | chất tiếp âm nhiệt độ cao = high-temperature couplant | chụp profile = profile radiography | sao mẫu kim tương hiện trường = field metallographic replication (FMR) | lỗ báo = tell-tale hole | thử búa = hammer testing
---
::: dd
## Đo dày bằng UT (10.4.1)

- Ba yếu tố thiết kế: **hình dạng, vật liệu, chiều dày**; chỉ **chiều dày thay đổi theo thời gian** do ăn mòn. Đo dày tại **CML** là cách đánh giá tình trạng **phổ biến nhất**.
- Chọn dụng cụ tuỳ: hình dạng, vật liệu, **nhiệt độ khi đo**, hư hỏng dự kiến, **lớp phủ trong/ngoài**, tiếp cận, nguồn lực.
- "Siêu âm" = tần số **trên 20 kHz**. RT phổ biến nhất là **chụp profile**; **chụp mật độ (density)** tìm ăn mòn cục bộ, rỗ mặt trong.
- Các loại chiều dày:
  - **Danh định**: theo thiết kế, thường **dư** do dung sai chế tạo.
  - **Còn lại nhỏ nhất**: số đo ở chỗ **mỏng nhất**.
  - **Tối thiểu yêu cầu**: **không gồm dư ăn mòn**, tính theo tiêu chuẩn thiết kế, ứng suất cho phép, xét áp, nhiệt, tải cơ, kết cấu.
  - **Trung bình**: nhiều số đo trong một vùng nhỏ (vd **điểm đo đường kính 2 in.**) lấy trung bình cho CML.
- Phương pháp cũ: **khoan sâu (lỗ báo)**, nút ăn mòn, lỗ thử: **đã được thay bằng UT**.
- Ba loại máy UT số: **chỉ hiện số**, **A-scan kèm số**, **máy dò khuyết tật**. Ưu điểm: gọn nhẹ (an toàn khi leo, đu dây), tính năng tăng độ chính xác (sơn, nhiệt độ cao, bề mặt ăn mòn), **kết nối phần mềm**.
- Máy đơn giản nhưng **đào tạo, kinh nghiệm cần nhiều**: chứng nhận theo **ASNT SNT-TC-1A** hoặc tương đương; đào tạo lý thuyết, đo nhiệt độ cao, đánh giá ăn mòn, **dị thường giữa thành**, **doubling**.
- **Máy chỉ hiện số** (10.4.1.2.2): xung–vọng, đầu dò **hai biến tử**; dải thường **0,040–20,000 in.**; đo thời gian từ **xung đầu (IP) tới tiếng vọng đầu**. **Hay bị dùng sai** → cân nhắc kỹ.
- **A-scan kèm số** (10.4.1.2.3): **thấy dạng sóng** để xác nhận đúng tín hiệu, rất quan trọng với **doubling** và phân biệt **tách lớp (lamination) với ăn mòn**:
  - Tín hiệu **tách lớp**: **dựng thẳng** từ đường nền **trước** tiếng vọng đáy.
  - Tín hiệu **ăn mòn**: tách khỏi đường nền ở vị trí tiếng vọng đáy rồi **"bò" dần về phía IP** khi quét tới chỗ mỏng nhất (**walking the signal**).
  - **Chế độ IP**: đo từ IP tới tiếng vọng đầu. **Chế độ nhiều tiếng vọng (echo–echo)**: đo giữa hai tiếng vọng đáy liên tiếp → **loại bỏ chiều dày lớp sơn**.
  - **Đánh giá ăn mòn phải dùng chế độ IP**: mặt đáy nhám, rỗ thường chỉ cho **một** tiếng vọng; chế độ nhiều tiếng vọng sẽ hiện **"0.000"**.
  - Có sơn ở chỗ đo **và** mặt phản xạ bị ăn mòn → **bóc sơn** để đo đúng.
  - Đầu dò thường **0,250–0,500 in.**, **2,0–5,0 MHz**, **hai biến tử**.
- **Máy dò khuyết tật** (10.4.1.2.4): thêm **UT góc** (nêm **45°, 60°, 70°**) tìm nứt, xỉ, không ngấu, không thấu; định cỡ nứt nâng cao (nhiễu xạ đầu vết nứt, L-wave góc lớn, đầu dò **30-70-70**, bimodal) cần **thi chứng minh năng lực**; TOFD, phased array; **HTHA** theo **API 586**. Máy đo dày hiện đại thường **chính xác hơn** máy dò khuyết tật khi đo dày.
- **Yếu tố ảnh hưởng độ chính xác** (10.4.1.2.5):
  - **Chiều dày = vận tốc × thời gian đi về / 2**; **sai vận tốc** làm số đo lớn hoặc nhỏ hơn.
  - **Tách lớp** phản xạ như mặt đáy → đọc **mỏng hơn**.
  - Mặt trong **rất nhám, rỗ không đều** → tiếng vọng đáy **thấp hoặc mất** → **tăng gain** để đánh giá tới khi xác định được chiều dày nhỏ nhất.
  - **Doubling** khi đo vật **mỏng, thường dưới 0,100 in. (2,5 mm)**: đọc **dày gấp đôi** vì tiếng vọng đáy bị nhiễu IP che, máy đo tiếng vọng thứ hai, ba. Ở chế độ echo–echo, cổng có thể bắt **tiếng vọng sóng ngang chuyển đổi mode** (Figure 29).
  - **Xác định chiều dày đo được nhỏ nhất của đầu dò**: đo bộ **lá căn** từ **0,100 in.**, giảm **0,010 in.** mỗi lần tới khi số đo **≥ 2 lần** thực tế; lấy chiều dày bắt đầu doubling **× 1,5** = chiều dày nhỏ nhất đo được của đầu dò đó.
- **Đánh giá ăn mòn** (10.4.1.3): đầu dò **hai biến tử** tốt nhất (biến tử nghiêng, **hội tụ giả**, phát hiện gần bề mặt tốt). Thường **2–5 MHz**, **0,25–0,5 in.**; vật **dày > 6 in.**, vật đúc, hạt thô (hợp kim cao, niken cao) có thể cần **1 MHz** và đầu dò lớn hơn.
  - **Quét** thay vì đo điểm: dễ thấy chỉ thị **nhỏ hơn một nửa đường kính đầu dò**. Tốc độ quét **không nhanh hơn tốc độ làm tươi A-scan**, thường **≤ 6 in./s (152 mm/s)**; **chồng mỗi đường quét ≥ 10 % đường kính đầu dò**.
- **Đo ở nhiệt độ cao** (10.4.1.4):
  - **Đầu dò là bộ phận quan trọng nhất**; một số chịu tới **1000 °F (538 °C) trong thời gian rất ngắn**; đường trễ đặc biệt và đầu dò **làm mát bằng nước** tới **1100 °F (593 °C)**.
  - **Chu kỳ làm việc**: để đầu dò **nguội giữa các lần đo**, quy tắc: **cầm được bằng tay trần thoải mái**.
  - **Chất tiếp âm** quan trọng thứ hai: âm học tốt, bền hoá học, không phân huỷ, **bám mặt đứng ≥ 10 giây**, sôi cao, không cháy, không độc.
  - Vật nóng hơn môi trường → **vận tốc giảm** → số đo **tăng khoảng 1 % mỗi 100 °F (1 %/55 °C)**. Máy có **bù nhiệt tự động** (nhập nhiệt độ đo bằng pyrometer) → quy trình phải nói rõ cách thu dữ liệu khi nóng và **IDMS có bù lần nữa không** (tránh bù hai lần). PPE chống bức xạ nhiệt.

## RT, compa, sàng lọc (10.4.2–10.4.4)

- **RT gamma**: đo thành ống chính xác, xem bên trong; mục đích chính **tìm mất kim loại** và **chất lượng mối hàn**.
- Ưu điểm RT: **giữ nguyên bảo ôn**; nhiệt độ ống **ít ảnh hưởng** (miễn che cassette); xem **nhánh nhỏ, khớp nối ren, hàn**; **phim là hồ sơ lâu dài**; thấy **cánh van rơi**; dễ di chuyển; **nguồn đồng vị không phải nguồn đánh lửa**; thấy rỗ, ăn mòn không đều; **vùng lớn**.
- Tia đi qua thành ống theo tiếp tuyến phải xuyên khoảng **4 lần chiều dày**; ảnh thành ống **phóng to một chút** → cần **hiệu chỉnh**; cặn trong ống tách biệt với thành. **CR (chụp số)** thay phim, giảm thời gian chụp.
- Nguồn thường **iridi, coban**; nhân sự **đào tạo, chứng nhận** theo API 570, ASME V và luật địa phương.
- Độ chính xác phụ thuộc kỹ thuật viên → nên có **thông lệ viết**; chụp thử chỗ đo được UT để biết giới hạn chính xác; đặt **mẫu chuẩn biết chiều dày** cùng mặt phẳng để xác định **hệ số phóng đại**; đo compa nhiều lần trên phim.
- Cảnh báo **vận hành**: RT có thể làm **sai đồng hồ mức dùng đồng vị**, **cảm biến ngọn lửa** lò.
- RT profile rất có ích cho **nhánh nhỏ (xả, đồng hồ)** dễ CUI vì khó làm kín bảo ôn.
- **Compa** (10.4.3): khi mở ống, đo **sau bích**; compa chân đặc biệt cho thân van, nắp van.
- **Sàng lọc** (10.4.4): GWT, sóng Lamb, RT mật độ cho kết quả **định tính** (% mất thể tích). **Được coi là đáp ứng yêu cầu đo dày** chỉ khi **bổ sung cho** kế hoạch có **kỹ thuật định lượng định kỳ** (lập nền, xác nhận kết quả sàng lọc).

## Chiều dày tối thiểu yêu cầu (10.5)

- Xét ứng suất do **áp, tải duy trì, tải bất thường** (API 570, **B31.3**, **API 579-1**). Hai loại: **chịu áp** và **kết cấu**; giá trị **lớn hơn** của tình huống tải quyết định = **tmin**. Về khái niệm, tmin là chiều dày mà **tuổi thọ còn lại bằng 0**.
- Ba cách, độ **bảo thủ giảm dần**: (a) **danh định trừ dư ăn mòn thiết kế** (bảo thủ nhất); (b) **lớn hơn** của chiều dày chịu áp và kết cấu; (c) **FFS** (API 579-1). Tuổi thọ giảm thì phân tích **chi tiết hơn**, giá trị **ít bảo thủ hơn** → tuổi thọ tính được **dài hơn**.
- **Chiều dày cảnh báo (alert)**: **lớn hơn tmin**, nhập vào IDMS; báo hiệu **cần đánh giá tuổi thọ** (kết cấu chi tiết, FFS, lập kế hoạch sửa) và xét **chỗ khác** có thể bị; **không** có nghĩa phải loại bỏ khi một CML chạm ngưỡng.
- **Chiều dày chịu áp** (10.5.1.2): API 570 cho phép **công thức Barlow**: **t = PD / (2SE)** (D là **OD**, S ứng suất cho phép ở nhiệt độ thiết kế, E hệ số chất lượng mối hàn dọc). Gần bằng công thức B31.3 **t = PD / [2(SEW + PY)]**, trừ áp cao thành dày. Khi **t ≥ D/6** hoặc **P/SE > 0,385** cần **xem xét đặc biệt**. Ứng suất cho phép B31.3 **đã có hệ số an toàn**.
- **Chiều dày kết cấu** (10.5.1.3): áp thấp, vừa thì t chịu áp **rất mỏng** → không đủ chống **võng, oằn, bẹp ở giá đỡ**. Người dùng định **chiều dày tuyệt đối tối thiểu** cho từng cỡ, tuỳ **cỡ, nhịp, vật liệu, nhiệt độ**; **không cho mỏng hơn** dù Barlow, B31.3 cho phép. **Chủ sở hữu phải quy định** cách xác định. Bảng ví dụ ở **Annex D** (chi tiết **API 593**).
  - Bảng có: **thép cacbon 400 °F và 750 °F**; **1-1/4Cr-1/2Mo 750 °F và 1100 °F**; **inox austenit 400 °F và 1000 °F**. Nhiệt độ chỉ dùng cho **giảm ứng suất cho phép**, **không** xét ứng suất giãn nở nhiệt.
  - Cần xét thêm khi: **ống ren**; **> 24 in.**; vượt nhiệt độ bảng; **hợp kim khác**; nhịp **lớn hơn Table D.1 hoặc 20 ft (6 m)**; **tải ngoài lớn** (lót chịu lửa, ống đỡ ống khác, cẩu, người đứng); **rung**; **bảo ôn dày, nặng hơn**.
  - Giả thiết Annex D: dầm **5 nhịp tựa đơn**; **cặp bích và van không đỡ ở giữa nhịp + 250 lb** (bỏ 250 lb với **NPS ≤ 2**; bỏ trọng lượng van với **Class ≥ 900**); nhịp tối đa Table D.1 (NPS 2: 10 ft; NPS 4: 14 ft; NPS 8: 19 ft; **NPS 10–24: 20 ft**); **chỉ tới NPS 24**; **không dùng cho giá đỡ lò xo**; ống **đầy nước**, bảo ôn canxi silicat theo API 593; thép cacbon dựa trên **SA-106 B**, inox **SA-312 316**, Cr-Mo **SA-335 P11** (áp dụng cho P-No. 4, 5A, 5B); không nội suy giữa các bảng.
- **Các bước tmin tại CML** (10.5.1.4): (1) tính chiều dày chịu áp; (2) tra chiều dày kết cấu (bảng của chủ sở hữu hoặc tính); (3) **chọn giá trị lớn hơn**. Ống thường **thay, sửa khi chạm tmin** trừ khi FFS cho thêm tuổi thọ.
  - **Ví dụ 1**: Class 150, NPS 2, A106 B, 100 psig ở 100 °F; D = 2,375 in., S = 20 000 psi, E = 1, W = 1, Y = 0,4 → t = 100 × 2,375 / [2(20 000 + 40)] = **0,006 in.**; Table D.2a → **0,050 in.**; **tmin = 0,050 in.** Nếu ống nằm trên nền phẳng thì 0,006 in. vẫn giữ được áp (hệ số an toàn **3 với bền kéo, 1,5 với chảy**) nhưng **không đủ bền kết cấu** khi vượt nhịp.
  - **Ví dụ 2**: Class 300, NPS 14, A106 B, 600 psig ở 100 °F; D = 14 in. → t = 600 × 14 / [2(20 000 + 240)] = **0,208 in.**; Table D.2a → **0,155 in.**; **tmin = 0,208 in.**
- **Van và bích phụ kiện** (10.5.2): ứng suất khó tính (áp, tải cơ, nhiệt, **lực đóng**, tập trung ứng suất) → thân **dày hơn ống** nhiều.
  - **ASME B16.34**: thành van tối thiểu = **1,5 lần** (Class **4500: 1,35 lần**) chiều dày trụ đơn giản tính với ứng suất **7000 psi (48,26 MPa)** và áp bằng **số class**, cho Class 150–2500. Giá trị Table 3 của B16.34 **dày hơn khoảng 0,1 in.** so với tính. Van **API 600** có thêm dư ăn mòn, xói mòn.
  - Công thức áp dụng cho van, bích với ứng suất B31.3: **t = 1,5 × PD / (2SE)**. Thường **quá mỏng** cho tải kết cấu → đặt tmin theo **nhu cầu kết cấu**. **Không áp dụng cho phụ kiện hàn**; phụ kiện hàn dùng công thức ống có hiệu chỉnh hình dạng.

<div class="sim" data-sim="rp574-calc"></div>

## Phương pháp kiểm khác (10.6)

- **Hư hỏng cơ học** (móp, khoét, nứt): mắt; MT, PT; RT, UT góc, tẩm thực, lấy mẫu; ET, ACFM, UT cho khuyết tật hở bề mặt.
- **Thay đổi luyện kim tại chỗ** (10.6.2):
  - **FMR (sao mẫu kim tương hiện trường)**: chỉ cho thông tin **bề mặt** chỗ lấy mẫu; nhận ra **rão** (rỗ khí, nứt vi mô), **thấm cacbon**, **cầu hoá** (thép cacbon, hợp kim thấp sau thời gian dài **> 850 °F** hoặc ngắn **> 1300 °F** khi **cháy**), **graphit hoá** (thép cacbon, C-1/2Mo dài hạn **800–1100 °F**).
  - **Đo độ cứng**: thấm cacbon, **mactenxit** (tạo hình, hàn), cầu hoá (mềm), mềm hoặc cứng do **cháy, tôi**, **lão hoá biến dạng**.
  - **ET**: thấm cacbon, oxy hoá, mactenxit. **Đo mức nhạy hoá điện hoá** cho inox austenit. **TOFD, PAUT, FMC/TFM** tìm **HTHA giai đoạn sớm** (API 941).
- **PMI** (10.6.3): chủ sở hữu lập **chương trình xác minh vật liệu**, tập trung **hợp kim**; kiểm **que hàn, tấm chèn, chi tiết** dùng trong sửa chữa, cải tạo ống hợp kim; **XRF, OES**; **API 578**. Ở **HF** chú ý **thép cacbon nguyên tố dư (RE) cao** (API 751).
- **Lấy mẫu kim loại** (10.6.4): **mẫu múc/mẫu thuyền** (một phần chiều dày) hoặc toàn chiều dày; người quyết định phải hiểu đánh giá và **sửa** chỗ lấy; đánh giá bằng **FFS**, sửa nếu ảnh hưởng toàn vẹn (**PCC-2 Article 304**).
- **Thử búa** (10.6.5): **phương pháp lỗi thời**, khó chuẩn hoá, **ngoài phạm vi thực hành khuyến nghị hiện đại**; búa trên ống đang chạy **đã gây rò** (bong vảy, thủng thành mỏng) → đa số nơi **cấm**. Vẫn hợp lệ cho: **độ chặt bu lông neo, bu lông bích** (gõ đai ốc xem dịch chuyển); tìm **chi tiết lỏng, gãy**; kiểm ống **đã xả hết chất lỏng** hay **nhiều cặn** (tiếng **"bịch" đục** thay vì tiếng ngân).
- **Lỗ báo (tell-tale)** (10.6.6): lỗ nhỏ (vd **1/8 in.**) khoan theo mẫu và độ sâu định sẵn để **rò nhỏ có kiểm soát** khi hết dư ăn mòn. **Đa số đã bỏ**; **không thay thế** được kiểm tra hiện đại. Đã thất bại khi: ăn mòn cục bộ; rò nhỏ **dưới bảo ôn** gây ăn mòn ngoài nặng; lỗ **bị sơn, gỉ bịt**. Rò nhỏ cũng **không chấp nhận** ở áp cao, **H2S, HF**, trên **nhiệt độ tự bốc cháy**. Ống có lỗ báo có thể cần **tmin bảo thủ hơn**. **Định trước cách ứng phó** khi lỗ báo rò (đóng **chốt côn**, kẹp tạm).

## Ống phi kim (10.7)

- Thường cho chất **không độc, không cháy**; chu kỳ tốt nhất theo **rủi ro**. Người kiểm hiểu vật liệu FRP, nhựa, cốt, khuyết tật lớp, chế tạo.
- **Kiểm lần đầu trong 2 năm vận hành đầu**; sau đó kéo dài hoặc rút ngắn theo kết quả.
- Khi xây dựng: **mắt và thử áp** là chính; **ASTM D2563** (khuyết tật nhìn thấy); RT, dụng cụ kiểm dán thay cho **gõ đồng xu**. Mối loe–cắm, côn–côn: **khe đúng**, keo thừa bên trong; mối đối đầu và quấn: khe, bảo vệ mép cắt, keo điền, chiều dày, bề rộng, trình tự lớp, độ côn.
- **Thử áp tới 1,5 lần áp thiết kế** lộ khuyết tật lớn nhưng **không đảm bảo toàn vẹn kết cấu**: mối nối **bong tới 85 %** vẫn qua thử áp. **AE trong khi thử** tăng độ nhạy, ngăn thử gây hư hỏng.
- Đang vận hành: **UT, RT, AE, độ cứng (Barcol, ASTM D2583)**, ảnh nhiệt, **vi sóng** (Table 5).

<div class="trap"><b>Bẫy:</b> (1) Đánh giá ăn mòn dùng chế độ IP, không dùng echo–echo. (2) Doubling làm số đo <b>dày</b> hơn thực tế; tách lớp làm số đo <b>mỏng</b> hơn. (3) Nóng lên 100 °F số đo tăng khoảng 1 %. (4) tmin là giá trị <b>lớn hơn</b> của chịu áp và kết cấu. (5) Barlow dùng <b>OD</b>. (6) B16.34: 1,5 × trụ đơn giản ở 7000 psi. (7) Thử búa vẫn hợp lệ để kiểm độ chặt bu lông.</div>
:::

::: cm
## Đo dày (10.4)

Đo dày tại CML là cách đánh giá phổ biến nhất. Định nghĩa: danh định, còn lại nhỏ nhất, tối thiểu yêu cầu (không gồm dư ăn mòn), trung bình (điểm đo 2 in.). Máy: chỉ số (0,040–20 in., hay dùng sai), A-scan kèm số (tách lớp dựng thẳng trước tiếng vọng đáy; ăn mòn "walking"), máy dò khuyết tật (45°, 60°, 70°; API 586 cho HTHA). Chế độ IP cho ăn mòn; echo–echo bỏ lớp sơn nhưng hiện 0.000 khi chỉ có một tiếng vọng. Sai vận tốc, tách lớp (mỏng hơn), mặt nhám (tăng gain), doubling (< 0,100 in., dày hơn); chiều dày nhỏ nhất đo được = 1,5 × chiều dày bắt đầu doubling. Đầu dò hai biến tử 2–5 MHz, 0,25–0,5 in.; quét ≤ 6 in./s, chồng ≥ 10 %. Nhiệt độ cao: đầu dò tới 1000 °F ngắn, làm mát nước tới 1100 °F; nguội tới cầm được tay trần; tiếp âm bám ≥ 10 s; +1 %/100 °F; tránh bù hai lần với IDMS. RT: ưu điểm (bảo ôn giữ nguyên, phim lâu dài, cánh van rơi, không đánh lửa…), xuyên ~4 lần chiều dày, hệ số phóng đại, CR, ảnh hưởng đồng hồ mức đồng vị và cảm biến ngọn lửa. Compa sau bích. Sàng lọc định tính chỉ đáp ứng khi có định lượng định kỳ.

## tmin (10.5)

Ba cách bảo thủ giảm dần: danh định trừ CA; lớn hơn của chịu áp và kết cấu; FFS. Alert thickness > tmin, báo hiệu đánh giá. Barlow t = PD/2SE (OD); B31.3 t = PD/[2(SEW + PY)]; t ≥ D/6 hoặc P/SE > 0,385 xem xét đặc biệt. Kết cấu: chủ sở hữu quy định; Annex D (CS 400/750 °F, 1-1/4Cr 750/1100 °F, austenit 400/1000 °F; 5 nhịp; bích và van giữa nhịp + 250 lb; NPS ≤ 24; nhịp Table D.1, tối đa 20 ft; không cho giá lò xo). Ví dụ: NPS 2 Class 150 100 psig → 0,006 / 0,050 → 0,050 in.; NPS 14 Class 300 600 psig → 0,208 / 0,155 → 0,208 in. Van, bích: B16.34 1,5 × (1,35 cho Class 4500) trụ ở 7000 psi; Table 3 dày hơn ~0,1 in.; t = 1,5 PD/2SE; không cho phụ kiện hàn.

## Khác (10.6–10.7)

FMR (rão, thấm cacbon, cầu hoá > 850 °F dài / > 1300 °F cháy, graphit hoá 800–1100 °F), độ cứng, ET, nhạy hoá, TOFD/PAUT/FMC cho HTHA (API 941). PMI (XRF, OES, API 578; HF và RE, API 751). Lấy mẫu (FFS, PCC-2 Art. 304). Thử búa lỗi thời, chỉ hợp lệ cho bu lông, chi tiết lỏng, kiểm xả hết, cặn. Lỗ báo 1/8 in., đã bỏ, cần kế hoạch ứng phó. FRP: kiểm lần đầu trong 2 năm; ASTM D2563; thử 1,5 lần không đảm bảo (85 % bong vẫn qua); AE; UT, RT, AE, Barcol (D2583), ảnh nhiệt, vi sóng.
:::

::: en
## Thickness and minimum required thickness

- Thickness at CMLs is the most common condition assessment. Minimum required thickness excludes corrosion allowance.
- UT gauges: numeric-only (often misapplied), A-scan with readout (laminations rise before the back wall; corrosion "walks"), flaw detectors. **Use IP mode for corrosion**; multiple-echo mode removes coating thickness but reads 0.000 with a single echo.
- Errors: wrong velocity, laminations (thinner), rough ID (raise gain), **doubling below ~0.100 in. reads thicker**; minimum measurable thickness = 1.5 × the thickness where doubling begins.
- Dual-element probes, 2–5 MHz, 0.25–0.5 in.; scan ≤ 6 in./s with ≥ 10 % overlap. Hot work: probes to 1000 °F briefly, water-cooled to 1100 °F; cool until hand-holdable; readings rise ~**1 % per 100 °F**; avoid double temperature compensation in the IDMS.
- Profile RT: insulation stays on, permanent record, sees dropped gates, not an ignition source; beam passes ~4× wall; use a known-thickness block for magnification; warn operators about nuclear level gauges and flame detectors.
- Screening methods satisfy thickness requirements only alongside periodic quantitative methods.
- tmin options (most to least conservative): nominal minus CA; greater of pressure design and structural; FFS. Alert thickness > tmin triggers an assessment. Barlow **t = PD/2SE** (OD); B31.3 t = PD/[2(SEW + PY)]; special consideration if t ≥ D/6 or P/SE > 0.385. Structural minimums are owner-specified; Annex D tables (five-span, flange pair and valve at midspan + 250 lb, NPS ≤ 24, span ≤ 20 ft, not for spring supports). Examples: NPS 2 Class 150 → 0.006 vs 0.050 → **0.050 in.**; NPS 14 Class 300, 600 psig → 0.208 vs 0.155 → **0.208 in.**
- Valves/flanged fittings: B16.34 wall = 1.5× (1.35× Class 4500) a cylinder at 7000 psi; t = 1.5 PD/2SE; not for welded fittings.
- Other: FMR, hardness, ET, HTHA by TOFD/PAUT/FMC; PMI per API 578; hammer testing is outdated (still valid for bolt tightness, loose parts, drainage); tell-tale holes are obsolete. FRP: first inspection within 2 years; pressure tests to 1.5× design do not prove integrity (85 % disbonded joints have passed).
:::
