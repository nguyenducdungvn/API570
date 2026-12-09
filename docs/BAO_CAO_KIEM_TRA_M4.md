# Báo cáo kiểm tra chương M4 (vai Kiểm tra) — 09/12/2026

**Phạm vi:** 7 bài M4.1–M4.7 (3 bản mỗi bài), 96 câu hỏi `questions/M4.json`, máy tính `b313-calc` ở trang Tính toán.
**Nguồn đối chiếu:** ASME B31.3-2024 (bản Markdown trên máy anh Dũng, không đưa vào kho). Effectivity Sheet 2027 ghi B31.3 bản 2024, khớp bản đang có.

| Hạng mục | Kết quả |
|---|---|
| M4.1 Ej (Table A-2 bản 2024, BOK gọi A-1B), Ec (Table 302.3.3C/A-3), các mức tăng hệ số | Khớp |
| M4.2 t = PD/[2(SEW+PY)], điều kiện t < D/6, bảng Y, tm = t + c, tấm bịt cố định; ví dụ tính bằng Python | Khớp; công thức tấm bịt ghi "cần kiểm chứng" |
| M4.3 §345: thuỷ lực 1,5P·ST/S, khí nén 1,1P tới 1,33P (mới ở bản 2024), 10 phút, đồng hồ, van an toàn 110 %, thử nhạy | Khớp |
| M4.4 §323.2.2 (a)–(h), Table 323.2.2-2 (10 hàng chiều dày × 4 đường cong), miễn thử tỉ số ứng suất ≤ 0,3 tới −155 °F, giảm theo Figure 323.2.2-2 không dưới −55 °F, mối hàn dưới −20 °F, mẫu < 2,5 mm | Khớp (đã sửa (g) sau đối chiếu: thêm mốc −155 °F và mục (h)) |
| M4.4 Table 323.3.5-1 năng lượng Charpy | Giá trị khớp; nhãn 2 cột năng lượng mất khi chuyển MD → ghi "cần kiểm chứng" |
| M4.5 Table 330.1.1-1 gia nhiệt, vùng gia nhiệt 3 in/1,5T, Table 331.1.1-1 PWHT, thời gian giữ, Table 331.1.2-1 hạ nhiệt độ, chiều dày kiểm soát, Table 331.1.3-1 miễn trừ, tốc độ nung | Khớp; điều kiện miễn P-No. 4/5A chỉ tóm ý → "cần kiểm chứng" |
| M4.6 Table C-1C nhóm 1 và 3, mốc 70 °F, nội suy, §319.1 | Khớp; tên nhóm vật liệu → "cần kiểm chứng" |
| M4.7 §341.3.1 thời điểm kiểm tra, §341.3.3, lấy mẫu luỹ tiến §341.3.4 (a)–(f), §341.4.1–341.4.3, tiêu chí A, C, D, I, J, L, chỉ thị tròn ≤ 3 lần | Khớp; tiêu chí E, F, G, H, K bị xáo trộn trong bản MD nên không đưa giá trị |
| 96 câu: đáp án đối chiếu từng câu; câu tính toán sinh bằng Python | Đúng cả 96 |
| A–D | 24/24/24/24 |
| Đáp án đúng là phương án dài nhất duy nhất | 19 % |
| `npm run build && npm run check` | Đạt (29 trang, 212 câu) |

**Kết luận:** M4 đạt, chuyển `reviewed`, chờ anh Dũng duyệt. Khi có bản PDF trong tay, nên soát 4 hộp "cần kiểm chứng" (công thức tấm bịt, nhãn cột Charpy, miễn PWHT P-No. 4/5A, tiêu chí E–K của Table 341.3.2-1).
