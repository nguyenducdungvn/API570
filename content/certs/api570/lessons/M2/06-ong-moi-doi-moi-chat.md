---
id: M2.6
title_vi: Ống mới, đổi điều kiện vận hành và ống thay thế
title_en: New piping, changes in service and replacement piping
bok: I.A · IV
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §7.3, §7.4
objectives_vi: Nêu bốn cách ước tính tốc độ ăn mòn cho ống mới hoặc đổi điều kiện vận hành | Biết yêu cầu đo trực tiếp sau 6 tháng khi không ước tính được tin cậy | Chọn tốc độ ăn mòn cho ống sửa chữa hoặc thay thế cùng loại | Biết phải sửa lại tốc độ khi phát hiện giả định sai
objectives_en: List the four ways to estimate a corrosion rate for new piping or changed service | Know the 6-month on-stream measurement requirement | Select the rate for repaired or in-kind replacement piping | Know that an inaccurate assumed rate must be corrected
terms: ống lắp mới = newly installed piping | đổi điều kiện vận hành = change in service | dịch vụ tương tự = same or similar service | cảm biến siêu âm gắn cố định = permanently installed ultrasonic sensors | mẫu thử ăn mòn = corrosion coupon | đầu dò ăn mòn = corrosion probe | thay thế cùng loại = in-kind replacement | tốc độ trung bình của mạch = circuit average rate
---
::: dd
## Ống mới thì lấy đâu ra tốc độ ăn mòn?

Ống mới chưa có "lịch sử cân nặng", nên phải **đoán có cơ sở**. API 570 cho bốn cách (dùng một trong các cách):

1. **Học hàng xóm:** lấy dữ liệu của ống chạy **cùng hoặc tương tự** môi chất mà chủ sở hữu đã thu thập.
2. **Gắn cảm biến:** đặt cảm biến siêu âm đúng chỗ để theo dõi.
3. **Hỏi chuyên gia ăn mòn** ước tính.
4. **Tra tài liệu đã công bố** về ống cùng hoặc tương tự dịch vụ.

Nếu không có số đáng tin, thì **đo chiều dày định kỳ** cho tới khi có tốc độ đáng tin. Mẫu thử ăn mòn (coupon) hoặc đầu dò ăn mòn giúp biết lúc nào nên đo.

## "Sau 6 tháng phải đo"

Khi **cả bốn cách** trên đều không áp dụng được một cách tự tin, kế hoạch kiểm tra **phải** gồm việc **đo trực tiếp mức hao mòn khi ống đang chạy, sau 6 tháng vận hành**. Mục đích là không để ăn mòn nhanh bất ngờ âm thầm diễn ra. Con số sau 6 tháng chưa chắc là tốc độ thật (vì sai số đo khi khoảng cách ngắn), nhưng đủ để định hướng kế hoạch.

Nếu sau này thấy tốc độ đã giả định **sai**, thì **phải sửa** tốc độ dùng trong tính tuổi thọ.

## Ống sửa chữa hoặc thay mới cùng loại

Thay một đoạn ống mới cùng vật liệu vào chỗ cũ: tốc độ ăn mòn **không bắt đầu từ số 0**. Lấy tốc độ **xấu nhất đã đo được trước đây ở chỗ thay**, hoặc **tốc độ trung bình của cả mạch**.

<div class="trap"><b>Bẫy:</b> "Ống vừa thay mới nên coi như chưa ăn mòn" là <b>sai</b>. Môi chất vẫn vậy thì ống mới cũng sẽ mòn như ống cũ.</div>

<div class="tip"><b>Ghi nhớ:</b> "Mới thì mượn số; không mượn được thì 6 tháng đo; thay cùng loại thì lấy số xấu nhất cũ."</div>
:::
::: cm
## Ống lắp mới hoặc thay đổi điều kiện vận hành (API 570 §7.3)

Với hệ thống/mạch ống mới, hoặc mạch có điều kiện dịch vụ thay đổi, phải dùng **một trong các phương pháp** sau để xác định tốc độ ăn mòn có thể xảy ra; từ đó xác định tuổi thọ còn lại và chu kỳ kiểm tra:

a) tính từ dữ liệu owner-operator thu thập trên đường ống vận hành trong dịch vụ **giống hoặc tương tự**;
b) xác định bằng **cảm biến siêu âm** bố trí phù hợp trên đường ống;
c) **chuyên gia ăn mòn** ước tính;
d) ước tính từ **dữ liệu đã công bố** về đường ống trong dịch vụ giống hoặc tương tự.

Nếu không xác định được tốc độ ăn mòn khả dĩ, nên thực hiện đo chiều dày ban đầu và các lần đo tiếp theo ở chu kỳ phù hợp cho tới khi có tốc độ ăn mòn tin cậy. Thiết bị theo dõi ăn mòn (coupon, probe) có thể giúp định thời điểm đo trực tiếp. Nếu sau đó xác định tốc độ đã giả định là không chính xác, **phải** điều chỉnh tốc độ ăn mòn trong tính toán tuổi thọ còn lại theo tốc độ thực tế.

Khi các cách a) đến d) **không thể áp dụng một cách tin cậy**, để tránh tốc độ ăn mòn tăng nhanh bất ngờ mà không phát hiện, kế hoạch kiểm tra **phải** bao gồm việc xác định mức thay đổi hao hụt thành ống khi đang vận hành bằng **đo trực tiếp sau 6 tháng vận hành**. Số liệu này có thể chưa phản ánh tốc độ thật (do sai số đo khi khoảng cách ngắn), nhưng bảo đảm có dữ liệu để định hướng kế hoạch.

## Ống hiện hữu và ống thay thế (API 570 §7.4)

- Tốc độ ăn mòn tính theo một trong các phương pháp của §7.1.
- Với ống **đã sửa chữa** hoặc **thay thế cùng loại** (*in-kind*), tốc độ ăn mòn được xác lập theo **tốc độ đo được xấu nhất trước đó tại vị trí thay thế** hoặc **tốc độ trung bình của mạch**.
- Nếu tính toán cho thấy tốc độ giả định không chính xác, tốc độ dùng cho giai đoạn tiếp theo phải được điều chỉnh theo tốc độ thực tế.

<div class="tip"><b>Tóm tắt:</b> ống mới/đổi dịch vụ: dữ liệu tương tự, cảm biến UT, chuyên gia ăn mòn hoặc tài liệu công bố; không tin cậy → đo trực tiếp sau 6 tháng. Ống thay cùng loại: tốc độ xấu nhất trước đó tại chỗ thay hoặc trung bình mạch.</div>
:::
::: en
## New piping or changes in service (API 570 §7.3)

For a new piping system/circuit, or one whose service conditions are changing, **one of the following** shall be used to determine the probable corrosion rate, from which remaining life and interval follow:

a) data collected by the owner-operator on piping in the **same or similar** service;
b) appropriately placed **ultrasonic sensors** on the piping;
c) an estimate by a **corrosion specialist**;
d) **published data** on piping in the same or similar service.

If a probable rate cannot be determined, initial and subsequent thickness measurements should be taken at appropriate intervals until a credible rate is established; coupons or probes can help time the measurements. If the assumed rate is later found to be inaccurate, the rate in the remaining-life calculation **shall** be amended to the actual rate.

Where a) through d) cannot be applied with confidence, the inspection plan **shall** include on-stream **direct measurement of wall loss after 6 months of service**. This may not give a true rate (short-interval measurement error), but ensures data are available to direct the plan.

## Existing and replacement piping (API 570 §7.4)

- Corrosion rates are calculated by one of the methods in §7.1.
- For **repaired or in-kind replacement** piping, the rate shall be based on the **previous worst-case measured rate at the replacement location** or the **circuit average rate**.
- If calculations show an inaccurate assumed rate, the rate for the next period shall be adjusted to the actual rate.

<div class="tip"><b>Summary:</b> new/changed service: similar-service data, UT sensors, corrosion specialist or published data; if not credible → direct measurement after 6 months. In-kind replacement: previous worst-case rate at that location or the circuit average.</div>
:::
