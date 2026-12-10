# Cấu trúc đề thi API dùng chung cho khung website (570, 510, 653)

Cập nhật 10/12/2026.

| Mục | Giá trị |
|---|---|
| Tổng số câu | 170 (110 đóng sách + 60 mở sách; có câu pretest không tính điểm) |
| Ngày thi | 7,5 giờ |
| Thứ tự | Hướng dẫn ngắn → đóng sách 2,75 giờ → nghỉ trưa 45 phút → mở sách 3,75 giờ |
| Nghỉ trưa | Tối đa 45 phút, tính từ lúc thí sinh bấm nộp phần đóng sách |
| Khi làm bài | Được bỏ qua câu khó; cắm cờ câu cần xem lại; xem danh sách câu chưa làm và câu cắm cờ |
| Khi nộp | Bắt buộc làm hết tất cả các câu; máy nhắc số câu chưa làm và số câu cắm cờ để xác nhận lần cuối |

## Cài đặt trong website

- `cert.json` → `mock`: `closed_n` 110, `open_n` 60, `closed_min` 165, `open_min` 225, `break_min` 45, `short` 50, `target` 75, và hạn ngạch câu theo chương (`closed`, `open`). Chứng chỉ mới (510, 653) chỉ cần khai báo khối này với hạn ngạch theo chương của mình.
- `src/assets/mock.js`: hai chế độ.
  - **Luyện tập**: nghỉ giữa hai phần thoải mái, bấm giờ tuỳ chọn.
  - **Thi thật**: đúng giờ từng phần và giờ nghỉ, có đồng hồ đếm ngược nổi; trạng thái lưu localStorage (`mockrun_<cert>`), mở lại trang vẫn làm tiếp. Hết giờ phần thi thì tự nộp; hết giờ nghỉ thì phần mở sách tự bắt đầu. Vào phần mở sách sớm được; giờ nghỉ thừa không cộng vào giờ làm bài (phần 2 luôn đúng 3,75 giờ).

## Chấm điểm thi thử (thang quy đổi 200–500)

- Cấu hình trong `cert.json` → `mock.scale` = `{min 200, pass 400, max 500, cut_pct 70}`.
- Tỷ lệ đúng x (%) trên toàn đề (đóng sách + mở sách): x ≤ 70 → 200 + 200·x/70; x > 70 → 400 + 100·(x − 70)/30; làm tròn. Đạt khi ≥ 400. Ví dụ 75 % ≈ 417, 60 % ≈ 371.
- Lý do: API ICP báo điểm quy đổi 200–500, đỗ 400 cho mọi kỳ thi, số câu đúng ứng với 400 thay đổi theo từng đề và không công bố. Tính trên toàn bộ 170 câu (anh Dũng chốt 10/12/2026). Đề thật có 30 câu pretest không tính điểm, API chấm 140 câu và điều chỉnh ngưỡng bằng equating; khi đối chiếu 5 phiếu thật (đo vị trí chấm) mốc 67 % khớp hơn, nhưng vị trí chấm phản ánh 140 câu chính thức, nên web giữ 70 % trên 170 câu.
- Phiếu kết quả: ô tròn ĐẠT/CHƯA ĐẠT + điểm, thông tin thí sinh (họ tên tự nhập), ngày, đề, chế độ, mã kết quả; 11 mảng kiến thức (`mock.domains`, gán theo bài học hoặc chương) dạng thanh cam → xanh; bảng điểm từng phần (đúng/tổng, %, thời gian); nút in/lưu PDF. Không dùng logo hay nhãn hiệu của API hoặc Prometric.
- Khi làm web 510/653: khai báo `mock.domains` theo các mảng trong BOK của từng chứng chỉ.
- Phiếu có mục **Nhận xét và hướng ôn tập**: điểm ước tính nếu thi thật (dao động = quy đổi với ngưỡng 65 % và 75 %), số câu cần đúng thêm để chạm 400, các mảng dưới 70 % (yếu nhất trước) kèm tối đa 4 bài có câu sai nhiều nhất, có liên kết tới bài.

## Trang Các điểm yếu của bạn (`/api570/diem-yeu/`, `src/assets/weak.js`)

- Nguồn: lịch sử thi thử (mỗi lần lưu điểm từng mảng), phiếu điểm thật người học tự nhập (vị trí chấm 0–100, lưu localStorage), hoặc ví dụ ẩn danh `cert.json → weakcase`.
- Phân loại mỗi mảng: Cải thiện (lần cuối − lần đầu ≥ +10), Đi xuống (≤ −10 so với lần đầu hoặc lần trước), Không ổn định (lên rồi xuống ≥ 15, hoặc tụt ≥ 15 từ mức ≥ 65), Dậm chân còn thấp (< 65), Ổn định.
- Ưu tiên = (100 − điểm lần cuối) + thưởng theo xu hướng; 3 mảng đầu vào giai đoạn cấp tốc, 4 mảng tiếp vào củng cố. Mỗi mảng có link bài và nút luyện câu lọc theo bài (`/luyen-thi/?les=...`).
- Thêm 10/12/2026 (chỉ ghi ở tài liệu nội bộ, không hiện trên site): bài M1.5 Ma trận trách nhiệm + 21 câu cho mảng Roles and Responsibilities.
