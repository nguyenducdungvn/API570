# Báo cáo kiểm tra chương M5 (vai Kiểm tra) — 09/12/2026

**Phạm vi:** 3 bài M5.1–M5.3 (3 bản mỗi bài), 52 câu `questions/M5.json`, máy tính `b165-calc` (trang Tính toán và trong bài M5.2).
**Nguồn đối chiếu:** ASME B16.5-2025 (bản Markdown trên máy anh Dũng). BOK 2027 mục B16.5: Scope, P-T Ratings, Markings, Materials, Dimensions, Test; tính áp suất làm việc, nhiệt độ tối đa, class kinh tế, áp suất thử hệ thống, kích thước tối thiểu.

| Hạng mục | Kết quả |
|---|---|
| §1.1 phạm vi (Class 150–1500 NPS ½–24, Class 2500 NPS ½–12; đúc/rèn; tấm cho mặt bích mù, giảm), §1.3–1.9 | Khớp |
| Table 1.1-1 nhóm 1.1, 1.2, 1.4, 1.5, 1.9, 1.10, 1.13, 1.14, 2.1–2.3 | Khớp |
| §4 ghi nhãn (MSS SP-25, số mẻ cho đúc, R + số rãnh, nhiệt độ không bắt buộc, Case) | Khớp |
| §5.1 tấm chỉ cho mặt bích mù và giảm không cổ; một khối | Khớp |
| §2.1–2.5 định mức, nội suy theo nhiệt độ, mối nối hỗn hợp, dưới 100 °F, rò trên 400/750 °F | Khớp |
| Table 2-1.1C toàn bảng, 2-1.2C, 2-2.2C (trích) | Khớp bản 2025 |
| §6.4 mặt gờ 0,06/0,25 in cộng thêm ngoài tf, độ nhám, Table 3C, §6.5, §6.6, §2.7 | Khớp |
| Table 7C, 8C, 10C, 11C (O, tf, vòng bu lông, lỗ, số × cỡ bu lông) | Khớp |
| §8 thử vỏ phụ kiện 1,5 × định mức 100 °F làm tròn lên 25 psi, 60/120/180 s, ≤ 125 °F | Khớp |
| 52 câu (câu tra bảng, nội suy, thử áp sinh bằng Python) | Đúng cả 52; A–D 13/13/13/13; đáp án dài nhất 13 % |
| Máy tính b165-calc: thử bằng trình duyệt (650 °F, 600 psig → Class 400, 780 °F, thử 1.500 psig) | Đúng, không lỗi console |
| `npm run build && npm run check` | Đạt (33 trang, 264 câu) |

**Lệch phiên bản quan trọng:** kỳ thi 2027 dùng B16.5 **2020**; thư mục chỉ có bản **2025**. Bản 2025 sửa §2.6 (thử hệ thống tới **1,6 lần** định mức 100 °F) và §8.1 (mặt bích không bắt buộc nhà sản xuất thử), và sửa định mức một số nhóm (mục ghi 23-2509). Bài ghi cả hai và đánh dấu "cần kiểm chứng": theo bản 2020 thường được trích, thử hệ thống không vượt **1,5 lần định mức 100 °F làm tròn lên 25 psi**. Nên có bản B16.5-2020 để đối chiếu nguyên văn.

**Kết luận:** M5 đạt, chuyển `reviewed`, chờ anh Dũng duyệt.

## Bổ sung 09/12 (tối): đối chiếu B16.5-2020

Anh Dũng đã bỏ bản **B16.5-2020** vào thư mục, em đã chuyển sang Markdown và đối chiếu:
- §1.1, §2.1–2.5, §4, §5.1, §6.4–6.6, §8, Table 1.1-1, Tables 7C, 8C, 10C, 11C, 3C: **khớp** nội dung bài.
- Table 2-1.1C và 2-2.2C: **giống hệt** bản 2025.
- Table 2-1.2C ở 600 °F: bản 2020 là 140/605/805/1.210/1.815/3.025/5.040 psig (2025: 615/825/1.235/1.850/3.085/5.145); bản 2020 có thêm hàng 800 °F trở lên. Đã sửa máy tính b165-calc theo bản 2020.
- §2.4 bản 2020: hàng đầu bảng "−20 tới 100 °F", dưới −20 °F không lớn hơn định mức ở −20 °F. Đã sửa bài M5.2.
- §2.6 bản 2020: thử thuỷ lực hệ thống **1,5 lần định mức 100 °F, làm tròn lên bội số 25 psi** (2025: tới 1,6 lần). §8.1 bản 2020: mặt bích không bắt buộc thử áp. Đã sửa bài M5.3, bỏ hết hộp "cần kiểm chứng" của M5.
