---
id: M10.3
title_vi: Hư hỏng theo vị trí: điểm phun, điểm trộn, deadleg, SAI, giá đỡ, ống chôn
title_en: Location-specific damage: injection and mix points, deadlegs, SAI, supports, buried piping
bok: V (RP 574)
status: reviewed
updated: 2026-12-10
refs: API RP 574 5th Ed. 2024 (Addendum 1, 2025), 7.4.1 to 7.4.8, Table 2 | API 570 §5.5, §9 | NACE SP0114, SP0169, SP0274 | ASTM G57 | API 932-B, 939-C, 941
objectives_vi: Nhận diện điểm phun, điểm trộn và cách kiểm | Dùng Table 2 sàng lọc mỏi nhiệt ở điểm trộn | Kiểm deadleg, SAI, điểm tiếp xúc giá đỡ, chân giả | Nhận biết nguy cơ inox tubing trong môi trường clorua | Chọn phương pháp kiểm ống chôn và tính điện trở suất đất bốn cọc
objectives_en: Identify injection and mix points and how to inspect them | Use Table 2 to screen mix-point thermal fatigue | Inspect deadlegs, SAIs, support contact points and dummy legs | Recognize chloride risk to stainless tubing | Select buried-piping methods and compute four-pin soil resistivity
terms: điểm phun = injection point | ống phun = quill | điểm trộn = process mixing point | ống bọc nhiệt = thermal sleeve | nhánh cụt = deadleg | mặt phân cách đất–khí = soil-to-air interface (SAI) | ăn mòn điểm tiếp xúc = contact point corrosion | khảo sát điện thế cự ly gần = close-interval potential survey | khảo sát lỗ thủng lớp phủ = holiday survey | điện trở suất đất = soil resistivity | phương pháp bốn cọc Wenner = Wenner four-pin method | pig thông minh = intelligent pig (ILI) | sóng dẫn hướng = guided wave | chất đánh dấu = tracer
---
::: dd
## Điểm phun (7.4.1.1)

- API 570 yêu cầu **theo dõi thêm** điểm phun vì đã gây nhiều sự cố; nhiều điểm phun lắp như "đồ phụ nhỏ" nên bị coi nhẹ.
- Chất phun: hoá chất (**ức chế ăn mòn, chống bám cặn, khử oxy**); **nước** hoà tan muối; thành phần ăn mòn pha loãng. Phun qua nhánh nhỏ trực tiếp hoặc qua **ống phun (quill)**, **vòi phun**.
- Ví dụ trong lọc dầu: polysunfua amoni vào khí chua; hơi/nước ngưng vào khói, ống xúc tác; **nước rửa** dòng ra xử lý bằng hydro (muối **NH4HS, NH4Cl**, API 932-B); nước rửa khử muối; **xút vào dầu thô**; xút ở reformer; **PERC** vào reformer; methanol; **amoniac, amin trung hoà** vào đỉnh tháp dầu thô; **H2 lạnh** làm nguội; amin tạo màng.
- Ăn mòn tại điểm phun có thể **cao hơn một bậc (×10)** so với dòng chính, **cục bộ** là chủ yếu → phải **quét vùng (scanning)**.
- Sau lắp đặt, rà soát: hệ thống đã ghi lại và kiểm phần cứng; có đo đạc xác nhận hiệu quả; có **kế hoạch kiểm tra theo API 570**.
- Khi thiết kế và **audit định kỳ**: mục tiêu, dải lưu lượng và điều kiện, **chất phun đi đâu**, cả hệ thống, cơ chế và vật liệu, **MOC**, đào tạo; **ống phun nhô vào dòng được kiểm bằng mắt** (bám cặn, lỏng mối nối), **PT** chỗ dễ mỏi; **thử dạng tia** vòi phun; kiểm **cơ cấu chống bung** của ống phun rút được. Xem **NACE SP0114**.

## Điểm trộn (7.4.1.2–7.4.1.6)

- Nơi hai dòng **khác thành phần, nhiệt độ** gặp nhau → ăn mòn nhanh hoặc **mỏi nhiệt**.
- Ví dụ: dòng **chứa clorua từ reformer** trộn dòng hydrocacbon ướt; dòng lạnh nhiều lưu huỳnh gặp dòng nóng (lưu hoá khi nhiệt độ hỗn hợp tăng); trộn **H2** khác nhiệt độ; trộn dòng từ **bình tách nóng và lạnh** của xử lý bằng hydro.
- Kiểm: **lưới đo dày dày đặc, quét UT, RT profile** cho ăn mòn; **UT góc, PT** cho **mỏi nhiệt**. Có thể áp dụng yêu cầu của điểm phun. Điểm trộn dùng công nghệ trộn hoàn toàn đã chứng minh có thể không cần kiểm đặc biệt.
- **Table 2 (sàng lọc mỏi nhiệt ở điểm trộn)**: nếu **chênh nhiệt độ** giữa hai dòng **vượt** giá trị bảng thì **có thể cần ống bọc nhiệt (thermal sleeve)**.

| Ống chính | Ống phụ | Ferit (°F) | Austenit (°F) |
|---|---|---|---|
| Khí | Khí | 450 | 300 |
| Lỏng | Lỏng | 450 | 300 |
| Lỏng | Khí | 450 | 300 |
| **Khí** | **Lỏng** | **275** | **125** |

  - Table 2 **không** xét **ăn mòn** ở điểm trộn (có thể xảy ra ở chênh nhiệt nhỏ hơn). Chủ sở hữu nên lập **tiêu chí riêng**.
- Trộn hoàn toàn có thể **chỉ đạt sau 100 lần đường kính ống trở lên** → kế hoạch phải xét vùng trộn chưa hết. Dòng **không hoà tan** có thể giữ hai pha hoặc tạo **pha thứ ba** (vd **muối amin**).
- Chế độ dòng tuỳ vận tốc, tỷ lệ và tỷ trọng pha, cỡ và hướng ống; ống ngang khác ống đứng.
- Trộn tốt hơn khi **tăng vận tốc dòng phun** (quill, vòi). Tiếp xúc tốt khi tăng diện tích giữa các pha (vòi phun). Dòng hai pha: dòng **vành khuyên, bọt, sủi** làm ướt thành tốt; dòng **phân tầng, gợn sóng** cản làm ướt.
- Lượng nước phun phải tính để **còn đủ nước chưa bay hơi**.

## Nhánh cụt – deadleg (7.4.2)

- Tốc độ ăn mòn trong deadleg **có thể khác nhiều** ống đang chảy. Đo dày **cả đầu đọng và chỗ nối với ống đang chảy**.
- Ở **đỉnh tháp, xử lý bằng hydro** có **muối amoni**: ăn mòn ở vùng kim loại đạt **nhiệt độ kết muối hoặc điểm sương**. Ống nóng: **điểm cao** của deadleg bị ăn mòn do **dòng đối lưu**. Cần **quét UT, RT profile** phủ rộng.
- Nên **tháo bỏ deadleg không còn dùng**. Nước đọng trong deadleg có thể **đóng băng** làm vỡ ống.

## Mặt phân cách đất–khí – SAI (7.4.3)

- Ống chôn một phần hoặc ra vào đất, bê tông; chỗ ống **vô tình tiếp xúc đất lâu dài** (đất dịch chuyển) cũng coi là SAI.
- Ăn mòn thường từ **12 in. (30 cm) dưới** tới **6 in. (15 cm) trên** mặt đất.
- Kiểm: hư lớp phủ, ống trần, **đo sâu rỗ**; nếu ăn mòn nặng thì đo dày và **đào** để xem lan rộng không. Đo dày làm **lộ kim loại**, phải **phục hồi lớp phủ**.
- Nếu ống có **bảo vệ catốt đạt** (theo dõi theo API 570) thì **chỉ đào khi có dấu hiệu hư lớp phủ**. Tuy vậy ăn mòn **có thể có dưới băng quấn trông còn tốt** → cân nhắc **đào sâu 12 in. (300 mm)** và bóc băng, hoặc dùng NDE thay thế.
- Ống **không phủ** ở mặt đất: cân nhắc **đào 6–12 in. (150–300 mm)**; hoặc **sóng dẫn hướng** để sàng lọc.
- Mặt **bê tông–khí, nhựa đường–khí** ống không có CP: xem **chất trám** có hỏng cho nước vào không; nếu có và ống **trên 10 năm tuổi** có thể phải kiểm dưới bề mặt trước khi trám lại.

## Ăn mòn cục bộ theo dịch vụ (7.4.4)

- Ví dụ: sau điểm phun, trộn và trước bình tách (dòng ra lò phản ứng xử lý bằng hydro); **ăn mòn điểm sương** ở dòng ngưng tụ; axit, xút **cuốn theo** vào ống không hợp kim (xút vào ống **chưa PWHT**); chỗ axit, nước ngưng tụ hoặc sôi; **axit naphthenic**; **HTHA** (API 941); muối amoni (API 932-B); dòng hai pha rối trong hệ axit, **rãnh hydro**; dòng lưu huỳnh cao ở nhiệt độ vừa–cao.
- **Thép cacbon lẫn mác** trong **dầu nóng ≥ 500 °F (260 °C)** và **lưu huỳnh > 0,5 % khối lượng**: ống **không khử silic** (ASTM **A53, API 5L**) ăn mòn **nhanh hơn** ống khử silic (**A106**) (API 939-C).
- Ăn mòn dưới cặn (bùn, dung dịch kết tinh, chất tạo cốc); **clorua cuốn theo ở reformer**; **mối hàn bị ăn mòn chọn lọc**; **điểm nóng** dưới **sấy hơi** (nước chua, xút ăn mòn mạnh hơn khi nóng, dòng thấp); hơi bị **"cắt dây" (wire cutting)**, **graphit hoá**; lưu hoá ở chỗ dòng thấp: **co**, **đỉnh ống ngang**, chỗ **sấy hai, ba lớp**.
- **Ống tạm (spool lắp tạm)** chưa tháo trước khởi động: phải **cách ly chắc** (hai van chặn, bích mù) hoặc đủ vật liệu và thiết kế; nếu để lâu thì **khoá, treo thẻ (LOTO)**.

## Điểm tiếp xúc, giá đỡ (7.4.5, 7.4.6)

- **Ăn mòn điểm tiếp xúc** = **ăn mòn kẽ** do cặn chứa chất ăn mòn, nước, oxy. Nặng hơn ở khí hậu **ẩm, biển**, và khi tiếp xúc là **"mặt" thay vì "điểm"**.
- Bên ngoài tại giá đỡ: lớp phủ hỏng giữ nước, bụi; nhiệt từ ống nóng làm tăng; sấy hơi, **xả bẫy hơi**, gần **tháp giải nhiệt**, cây cối; ăn mòn kẽ dưới **đế, tấm đệm, nửa đế không hàn kín**; thử hệ **phun nước chữa cháy (deluge)**.
- **Chân giả bằng ống**: bịt **nắp hàn kín**, **lỗ thoát ≥ 1/4 in. (6 mm) ở điểm thấp nhất**; chân giả **nằm ngang** khoan lỗ thoát **ở cả hai đầu** và **dốc nhẹ ra xa ống**.
- **Bên trong tại giá đỡ**: giá đỡ **làm mát** ống nóng → **ngưng tụ** bên trong → ăn mòn.
- Cơ chế khác: **mài mòn rung (fretting)**, quá tải, hỏng sơn do giãn nở; **galvanic** (giá thép cacbon hàn vào ống inox → **giá thép bị ăn mòn nhanh hơn**); **CUI tại chỗ giá đỡ xuyên bảo ôn**; **nứt môi trường bên trong** khi **hàn giá đỡ** lên ống thép trong **amin, xút** (có hay không PWHT) do ứng suất dư; **ECSCC** inox austenit khi giá đỡ giữ nước có clorua; **móng, bệ bê tông** xuống cấp, lún; **rung, dịch chuyển, lệch** (kể cả **hành trình còn lại của giá treo lò xo**).

## Inox tubing trong clorua (7.4.7)

- Inox 18Cr-8Ni (**304, 316**) bị **rỗ và Cl SCC** khi có đủ: **clorua** (ngoài: bảo ôn, **vỏ bọc PVC**, khí quyển, mưa biển, deluge, rửa sàn; trong: dòng công nghệ, **nước thử thuỷ lực**; cô đặc do bay hơi), **nước**, **nhiệt độ trên khoảng 140 °F (60 °C)** (có ngoại lệ thấp hơn ở pH thấp, ứng suất dư cao), **ứng suất** (chế tạo, **uốn ống, siết đầu nối nén**).
- Hỏng do Cl SCC, rỗ **quá khó đoán để quản lý bằng kiểm tra** → hỏi chuyên gia vật liệu chọn hợp kim: **Alloy 825** (nhiều ứng dụng lọc dầu nhiệt độ cao), **C-276** (nước chua, **HF nóng có chất oxy hoá**), **20Cb3** (**axit sunfuric**).

## Ống chôn (7.4.8)

- Ống công nghệ chôn (không thuộc **DOT**) khác vì **đất ăn mòn**. Tham khảo **NACE SP0169, SP0274, API 570 §9**. Kiểm **SAI** **không** được coi là kiểm ống chôn.
- **Quan sát trên mặt đất**: đất ẩm, rỉ sản phẩm, đổi địa hình, **đất đổi màu**, **nhựa đường mềm**, vũng nước, **bọt khí**, mùi. Có thể dùng **drone** (camera, hồng ngoại, cảm biến methane) theo luật bay địa phương.
- **Khảo sát điện thế cự ly gần**: tìm pin ăn mòn, anot galvanic, **dòng lạc**, lỗi lớp phủ, tiếp xúc ngầm, chỗ điện thế thấp; đo điện thế ống–đất **ngay trên ống** cách nhau **2,5; 5; 10 hoặc 20 ft (0,8; 1,5; 3; 6 m)**.
- **Khảo sát lỗ thủng lớp phủ (holiday)** (vd **DCVG**): (1) ống **mới phủ, mới lắp**; (2) thường hơn: đánh giá lớp phủ đã dùng lâu. Tần suất thường dựa trên dấu hiệu **biện pháp khác không hiệu quả** (CP giảm dần, rò tại lỗi lớp phủ).
- **Điện trở suất đất**: **càng thấp càng ăn mòn**. Ba cách: **Wenner bốn cọc**, **thanh đo (soil bar, cầu AC)**, **hộp đất (soil box)**.
  - Wenner theo **ASTM G57**: **ρ (Ω·cm) = 191,5 × d × R**, với **d (ft)** khoảng cách giữa các cọc cách đều, **R** = sụt áp giữa **hai cọc trong** chia dòng giữa **hai cọc ngoài**.
  - Điều kiện: không có kết cấu ngầm trong vùng đo; cọc **thẳng hàng, cách đều**; **độ sâu cọc < 4 % khoảng cách**; máy loại trừ dòng lạ AC/DC. **Không dùng được** khi có ống song song, giao nhau.
  - Soil bar: mở lỗ bằng thanh chọc, **không thêm nước**, ấn thanh sau khi cắm. Soil box: tránh nhiễm bẩn, **không thêm bớt nước**, **nén mẫu bằng mật độ ban đầu**. Bar và box dùng **hệ số nhân** in trên dụng cụ.
- **Theo dõi bảo vệ catốt**: đo điện thế ống–đất định kỳ bởi người có kinh nghiệm; **bộ chỉnh lưu dòng cưỡng bức** kiểm thường xuyên hơn (NACE SP0169).
- Phương pháp khác: **pig thông minh (ILI)** (MFL, UT, quang, laser, ET; có loại tự hành chỉ cần **một điểm vào**; hạn chế với ống **≤ 4 in.**); **camera**; **sóng dẫn hướng** (tầm phụ thuộc lớp phủ, độ nhám, bám bê tông, đất, phụ kiện); **đào** (vài inch đất cuối **đào tay**, chống vách hố theo OSHA; lớp phủ hỏng thì bóc để xem kim loại); **thử rò**: **suy giảm áp** (nhiều mức áp bù nhiệt độ), **thể tích vào/ra** (không phát hiện được khi **không có dòng**), **thể tích một điểm** (ống chia độ), **chất đánh dấu (tracer)** trong khí đất (vừa phát hiện vừa định vị), **phát xạ âm**; **từ và điện từ khoảng cách lớn** để sàng lọc không đào (cần kiểm tiếp để định độ sâu; phải **xác nhận, hiệu chuẩn** trước khi dùng).

<div class="sim" data-sim="rp574-calc"></div>

<div class="trap"><b>Bẫy:</b> (1) Table 2: dòng chính là <b>khí</b>, dòng phụ là <b>lỏng</b> có ngưỡng thấp nhất (275/125 °F). (2) SAI: ăn mòn từ 12 in. dưới tới 6 in. trên, không ngược lại. (3) Có CP đạt thì vẫn phải đào nếu thấy hư lớp phủ. (4) Wenner: R lấy sụt áp ở hai cọc <b>trong</b>, dòng ở hai cọc <b>ngoài</b>; d tính bằng <b>feet</b>. (5) Giá thép hàn vào ống inox: <b>giá thép</b> bị ăn mòn galvanic.</div>
:::

::: cm
## Điểm phun, điểm trộn (7.4.1)

Điểm phun cần theo dõi thêm (API 570); ăn mòn có thể cao gấp mười dòng chính, cục bộ, cần quét vùng. Rà soát sau lắp đặt và audit định kỳ (MOC, đào tạo, kiểm quill bằng mắt, PT chỗ mỏi, thử dạng tia, cơ cấu chống bung; NACE SP0114). Điểm trộn: ăn mòn hoặc mỏi nhiệt; quét UT, lưới, RT profile; UT góc, PT cho mỏi nhiệt. Table 2: chênh nhiệt vượt 450/300 °F (khí–khí, lỏng–lỏng, lỏng chính–khí phụ) hoặc 275/125 °F (khí chính–lỏng phụ) cho ferit/austenit thì có thể cần thermal sleeve; không xét ăn mòn. Trộn hoàn toàn có thể sau ≥ 100 D. Làm ướt thành: vành khuyên, bọt, sủi tốt; phân tầng, sóng kém.

## Deadleg, SAI, ăn mòn theo dịch vụ (7.4.2–7.4.4)

Deadleg: đo cả đầu đọng và chỗ nối; muối amoni, điểm sương; đối lưu ở điểm cao ống nóng; nên tháo bỏ; đóng băng. SAI: 12 in. dưới đến 6 in. trên; CP đạt thì chỉ đào khi hư lớp phủ; cân nhắc đào 12 in. bóc băng; ống không phủ đào 6–12 in. hoặc GWT; bê tông–khí, nhựa đường–khí không CP trên 10 năm. Ăn mòn theo dịch vụ: điểm sương, cuốn axit, xút, naphthenic, HTHA, muối amoni, rãnh hydro, lưu hoá ống không khử Si (A53, 5L) so với A106 ở ≥ 500 °F và S > 0,5 %, dưới cặn, clorua reformer, mối hàn, điểm nóng sấy hơi, wire cutting, graphit hoá; ống tạm phải cách ly hoặc đủ thiết kế, LOTO.

## Giá đỡ, tubing, ống chôn (7.4.5–7.4.8)

Ăn mòn điểm tiếp xúc là ăn mòn kẽ. Chân giả: nắp hàn kín, lỗ ≥ 1/4 in. ở điểm thấp; chân ngang lỗ hai đầu, dốc ra xa ống. Giá đỡ làm mát gây ngưng tụ trong. Fretting, galvanic (giá thép trên ống inox), CUI, nứt môi trường khi hàn giá trong amin, xút, ECSCC, móng, rung, giá treo lò xo. Tubing inox: clorua, nước, > 140 °F, ứng suất; khó quản lý bằng kiểm tra → Alloy 825, C-276, 20Cb3. Ống chôn: NACE SP0169, SP0274, API 570 §9; SAI không thay kiểm ống chôn; quan sát, drone; CIPS (2,5–20 ft); holiday (DCVG); điện trở suất (Wenner ASTM G57: ρ = 191,5 d R, cọc sâu < 4 % khoảng cách; soil bar; soil box); CP (SP0169); ILI, camera, GWT, đào, thử rò (suy giảm áp, vào/ra, thể tích một điểm, tracer, AE), từ khoảng cách lớn.
:::

::: en
## Location-specific damage

- **Injection points** may corrode an order of magnitude faster than the main stream, mostly localized; scan. Audit design, MOC, training, quills (visual, PT), spray patterns, anti-blowout features (NACE SP0114).
- **Mix points**: corrosion or thermal fatigue; grid UT, scanning, profile RT; angle-beam UT and PT for fatigue. **Table 2** ΔT limits (ferritic/austenitic): 450/300 °F for gas–gas, liquid–liquid and liquid main–gas secondary; **275/125 °F for gas main–liquid secondary**; exceeding them may call for a thermal sleeve. Complete mixing may take ≥ 100 diameters.
- **Deadlegs**: measure the stagnant end and the tie-in; salting/dew-point and convective high-point corrosion; remove unneeded deadlegs.
- **SAI**: corrosion typically from **12 in. below to 6 in. above** grade; with satisfactory CP, excavate only if coating damage is evident; consider digging 12 in. and removing tape; uncoated pipe 6–12 in. or guided wave; concrete/asphalt seals on unprotected lines over 10 years old.
- Non-silicon-killed pipe (A53, API 5L) corrodes faster than A106 at ≥ 500 °F with > 0.5 wt % sulfur.
- Contact point corrosion is crevice corrosion. Dummy legs: welded cap, ≥ 1/4 in. drain at the low point; horizontal legs drained at both ends and sloped away. Carbon steel supports on stainless pipe corrode galvanically.
- Stainless tubing: chlorides + water + > ~140 °F + stress → pitting and CSCC; too unpredictable for inspection; consider Alloy 825, C-276, 20Cb3.
- Buried piping: SAI inspection is not buried-pipe inspection; CIPS at 2.5–20 ft spacing; holiday surveys; **Wenner: ρ (Ω·cm) = 191.5 × d (ft) × R**, pins in line, equally spaced, depth < 4 % of spacing; CP monitoring; ILI (limits ≤ 4 in.), GWT, excavation (last inches by hand), leak tests (pressure decay, volume in/out cannot detect leaks with no flow, tracer, AE).
:::
