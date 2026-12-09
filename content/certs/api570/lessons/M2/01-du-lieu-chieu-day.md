---
id: M2.1
title_vi: Các loại chiều dày và dữ liệu đo tại CML
title_en: Thickness terms and CML data
bok: I.A
status: reviewed
updated: 2026-12-09
refs: API 570, 5th Ed. (02/2024) + Addendum 1 (10/2025), §7.1.2, §7.2, §7.6 | API 570 §5.6 (CML) và §5.7 (đo chiều dày) | API RP 574, 5th Ed. (2024), Section 10 (chiều dày yêu cầu, chiều dày cảnh báo)
objectives_vi: Phân biệt t initial, t previous, t actual và t required | Hiểu vì sao các số đo phải lấy ở cùng một vị trí (CML) | Biết t required được tính trước khi cộng dư ăn mòn và dung sai chế tạo | Nhận ra các bẫy đơn vị inch/mm trong đề thi
objectives_en: Distinguish t initial, t previous, t actual and t required | Explain why readings must come from the same CML | Know that t required excludes corrosion allowance and mill tolerance | Avoid unit traps (inch/mm) in exam problems
terms: điểm theo dõi tình trạng = condition monitoring location (CML) | chiều dày ban đầu = initial thickness (t initial) | chiều dày lần đo trước = previous thickness (t previous) | chiều dày thực đo = actual thickness (t actual) | chiều dày yêu cầu = required thickness (t required) | dư ăn mòn = corrosion allowance | dung sai chế tạo = mill (manufacturer's) tolerance | chiều dày tối thiểu kết cấu = structural minimum thickness | chiều dày cảnh báo = minimum alert thickness
---
::: dd
## Bốn con số chiều dày, bốn "thời điểm" khác nhau

Hãy hình dung mỗi điểm đo trên ống như một **cái cân sức khoẻ** đặt cố định ở một chỗ. Muốn biết ống "gầy" đi nhanh hay chậm, ta phải cân **đúng chỗ đó** qua nhiều năm. Chỗ đặt cân ấy gọi là **CML** (điểm theo dõi tình trạng – *condition monitoring location*).

| Ký hiệu | Hiểu đơn giản | Khi nào có |
|---|---|---|
| t<sub>initial</sub> | Chiều dày "lúc mới cưới" của ống | Khi lắp mới, hoặc khi bắt đầu một môi trường ăn mòn mới (đổi môi chất, đổi nhiệt độ…) |
| t<sub>previous</sub> | Chiều dày lần khám trước | Một hoặc nhiều lần kiểm tra trước |
| t<sub>actual</sub> | Chiều dày đo hôm nay | Lần kiểm tra hiện tại |
| t<sub>required</sub> | Mức "không được mỏng hơn" | Tính từ công thức thiết kế (áp suất, kết cấu) |

Ba con số đầu là **số đo** ở cùng một CML. Con số cuối là **số tính ra**, giống như vạch đỏ trên thước: ống mỏng tới đó là phải xử lý.

## t<sub>required</sub> không cộng dư ăn mòn

Lúc thiết kế, kỹ sư thường cộng thêm "phần mòn dự trữ" (dư ăn mòn – *corrosion allowance*) và phần bù sai số khi cán ống (dung sai chế tạo – *mill tolerance*). Còn **t<sub>required</sub> dùng trong tính tuổi thọ thì chưa cộng hai phần này**. Lý do dễ hiểu: phần dự trữ chính là phần ta đang "tiêu dần" theo năm tháng.

API 570 (§7.6) còn nói thêm: t<sub>required</sub> lấy **giá trị lớn hơn** giữa chiều dày chịu áp suất và chiều dày tối thiểu để ống tự đứng vững (chiều dày tối thiểu kết cấu – *structural minimum thickness*). Ống nhỏ, áp thấp thường bị chiều dày kết cấu "khống chế".

<div class="trap"><b>Bẫy đề thi:</b> đề cho chiều dày danh nghĩa (nominal) và dư ăn mòn, rồi hỏi tuổi thọ còn lại. Đừng dùng chiều dày danh nghĩa làm t<sub>required</sub>. Hãy đọc đề xem t<sub>required</sub> có được cho sẵn không, hay phải tính từ áp suất.</div>

## Đơn vị: inch hay mm, đừng trộn

Đề thi API 570 dùng **cả hai hệ đơn vị**. Mẹo: viết đơn vị bên cạnh mọi con số khi tính nháp. Tốc độ ăn mòn ra **inch/năm** hoặc **mm/năm**; tuổi thọ còn lại ra **năm**. Một mil = 0,001 inch, 1 inch = 25,4 mm.

<div class="tip"><b>Ghi nhớ:</b> "Đo cùng chỗ – so cùng đơn vị – trừ ra phần còn lại." Ba con số đo phải cùng CML; t<sub>required</sub> là vạch đỏ, chưa cộng dư ăn mòn.</div>
:::
::: cm
## Các đại lượng chiều dày dùng trong đánh giá

Việc đánh giá ăn mòn theo API 570 dựa trên chuỗi số đo chiều dày tại **điểm theo dõi tình trạng (CML)**. API 570 §5.6 quy định việc thiết lập CML; §5.7 nêu các kỹ thuật đo (UT, RT profile…). Để tốc độ ăn mòn có ý nghĩa, các số đo phải lấy **tại cùng vị trí** qua các lần kiểm tra.

| Đại lượng | Định nghĩa (diễn giải theo API 570 §7.1.2, §7.2) |
|---|---|
| t<sub>initial</sub> | Chiều dày đo tại cùng vị trí với t<sub>actual</sub>, ở thời điểm lắp đặt ban đầu **hoặc** khi bắt đầu một môi trường ăn mòn mới |
| t<sub>previous</sub> | Chiều dày đo tại cùng vị trí với t<sub>actual</sub>, ở một hoặc nhiều lần kiểm tra trước |
| t<sub>actual</sub> | Chiều dày thực đo tại thời điểm kiểm tra, cho một vị trí hoặc chi tiết xác định |
| t<sub>required</sub> | Chiều dày yêu cầu tại cùng vị trí, tính theo công thức thiết kế (áp suất và kết cấu), **trước khi** cộng dư ăn mòn và dung sai chế tạo |

## Xác định t<sub>required</sub>

Theo API 570 §7.6, chiều dày yêu cầu của ống là **giá trị lớn hơn** giữa:

- chiều dày thiết kế chịu áp suất (*pressure design thickness*), tính theo code áp dụng (với ống công nghệ là ASME B31.3 §304.1.2);
- chiều dày tối thiểu kết cấu (*structural minimum thickness*).

Với dịch vụ rủi ro cao, kỹ sư đường ống nên cân nhắc tăng chiều dày yêu cầu để bù cho tải trọng chưa lường trước hoặc tổn hao kim loại chưa phát hiện. API RP 574 Section 10 hướng dẫn chi tiết cách xác định chiều dày chịu áp, chiều dày kết cấu và **chiều dày cảnh báo** (*minimum alert thickness*); Table 5 của RP 574 cho các giá trị ví dụ với ống thép carbon và thép hợp kim thấp làm việc dưới 400 °F (205 °C).

<div class="trap"><b>Lưu ý khi làm bài:</b> nếu đề cho t<sub>m</sub> theo B31.3 (đã gồm dư cơ khí, ăn mòn, xói mòn) thì đó không phải t<sub>required</sub> dùng trong công thức tuổi thọ còn lại của API 570.</div>

## Đơn vị

BOK yêu cầu thí sinh dùng thành thạo cả hệ US (inch, psi) và SI (mm, kPa). Giữ nguyên một hệ đơn vị xuyên suốt bài tính; chỉ quy đổi ở bước cuối nếu đề yêu cầu.

<div class="tip"><b>Tóm tắt:</b> ba số đo (t<sub>initial</sub>, t<sub>previous</sub>, t<sub>actual</sub>) phải cùng CML; t<sub>required</sub> là giá trị lớn hơn của chiều dày chịu áp và chiều dày kết cấu, không gồm dư ăn mòn và dung sai chế tạo.</div>
:::
::: en
## Thickness terms used in the assessment

API 570 corrosion assessment is built on repeated thickness readings at **condition monitoring locations (CMLs)**. CMLs are established per API 570 §5.6 and measured using the techniques in §5.7 (UT, profile RT, etc.). A corrosion rate is only meaningful when the readings are taken **at the same location** every time.

| Term | Meaning (paraphrased from API 570 §7.1.2 and §7.2) |
|---|---|
| t<sub>initial</sub> | Thickness at the same location as t<sub>actual</sub>, measured at initial installation **or** at the start of a new corrosion-rate environment |
| t<sub>previous</sub> | Thickness at the same location as t<sub>actual</sub>, measured at one or more previous inspections |
| t<sub>actual</sub> | Thickness measured at the time of inspection for a given location or component |
| t<sub>required</sub> | Required thickness at the same location, from the design formulas (pressure and structural), **before** corrosion allowance and manufacturer's tolerance are added |

## Determining t<sub>required</sub>

Per API 570 §7.6, the required thickness is the **greater** of:

- the pressure design thickness from the applicable code (ASME B31.3 §304.1.2 for process piping), and
- the structural minimum thickness.

For high-risk services the piping engineer should consider a higher required thickness to cover unknown loads or undiscovered metal loss. API RP 574 Section 10 explains pressure design, structural minimum and **minimum alert** thicknesses; RP 574 Table 5 gives example values for carbon and low-alloy steel piping below 400 °F (205 °C).

<div class="trap"><b>Exam tip:</b> B31.3 t<sub>m</sub> already includes mechanical, corrosion and erosion allowances. It is not the t<sub>required</sub> used in the API 570 remaining-life formula.</div>

## Units

The BOK expects candidates to work in both US customary (in., psi) and SI (mm, kPa). Stay in one unit system throughout a problem and convert only at the end if asked.

<div class="tip"><b>Summary:</b> the three readings (t<sub>initial</sub>, t<sub>previous</sub>, t<sub>actual</sub>) must be from the same CML; t<sub>required</sub> is the greater of pressure and structural thickness, excluding corrosion allowance and mill tolerance.</div>
:::
