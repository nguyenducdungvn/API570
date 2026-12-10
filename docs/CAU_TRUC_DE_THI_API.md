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
