# Báo cáo kiểm tra chương M6 (vai Kiểm tra) — 10/12/2026

**Phạm vi:** 5 bài M6.1–M6.5 (3 bản mỗi bài), 98 câu `questions/M6.json`, máy tính `ix-calc` (trang Tính toán và trong bài M6.3, M6.4).
**Nguồn đối chiếu:** ASME BPVC Section IX-2025 (bản Markdown `_md/Ref Doc/ASME IX (2025).pdf.md` trên máy anh Dũng). BOK 2027 mục "Welding procedure and qualification evaluation".

| Hạng mục | Kết quả |
|---|---|
| Giới hạn đề theo BOK (1 quá trình, 1 kim loại điền đầy, P-1/3/4/5/8, 1330/1600 °F, không biến cốt yếu bổ sung, không brazing) | Khớp BOK |
| QW-200.1 (WPS: nội dung, đổi biến, định dạng), QW-200.2 (PQR: giá trị thực, tổ chức xác nhận, không sửa trừ biên tập) | Khớp |
| Tables QW-253, 254, 255, 256: biến cốt yếu / bổ sung / không cốt yếu | Khớp bản 2025 |
| QW-403.8, 403.9, 403.11, 404.4, 404.5, 404.30, 406.1, 407.1 (năm điều kiện PWHT), 408.2, 408.9, 409.1 | Khớp |
| Table QW/QB-422 (SA-106 B/C, SA-105, SA-516-70, SA-333-6, SA-335 P1/P11/P22/P5/P9, SA-312 TP304/316L), QW-432 F-No., QW-404.5 A-No. | Khớp |
| Table QW-451.1 (phạm vi T, t, số mẫu, ghi chú 3–6), QW-151, QW-153.1 (a)–(d), QW-161, QW-163 | Khớp |
| QW-301.2, QW-302.1–302.4, QW-304, QW-191.1.2.2, QW-321, QW-322, Tables QW-353–356, QW-423.1, QW-433, QW-452.1(a)(b), QW-452.3, QW-461.9 | Khớp |
| Bài tập M6.5: tính lại kéo (64.400 psi; 56.376 psi < 57.000 psi), phạm vi, F-No., hạn 6 tháng | Đúng |
| 98 câu (câu phạm vi, kéo, gia nhiệt, chiều dày thợ sinh bằng Python) | Đúng; A–D 25/25/24/24; đáp án dài nhất 18 % |
| Máy tính ix-calc: thử bằng trình duyệt (PQR 0,5/0,5 → 3/16–1 in., t 1 in., 2 kéo + 2 mặt + 2 chân; thợ 0,218 in., OD 2,375, 6G → 0,436 in., ≥ 1 in., mọi tư thế, 4 uốn) | Đúng, không lỗi console |
| `npm run build && npm run check` | Đạt (44 trang, 422 câu) |

**Lệch phiên bản:** Effectivity Sheet 2027 quy định ASME IX **2023**; thư mục chỉ có bản **2025**. Bản 2025 thêm biến cốt yếu bổ sung QW-409.30, QW-410.87, QW-410.92 (không ảnh hưởng đề), viết lại QW-163 và QW-191.4, sửa QW-153.1(c), QW-202.2, QW-304/305 (P-No. 54), Table QW-461.9. Mỗi bài có hộp "cần kiểm chứng" để đối chiếu khi có bản 2023.

**Ghi chú cho vai Chủ:** bảng QW-451.1 và QW-353–356 trong bản Markdown bị vỡ cột; em đã đọc lại theo thứ tự ô và đối chiếu ghi chú, kết quả khớp với cách hiểu thông dụng của bảng.

**Kết luận:** M6 đạt, chuyển `reviewed`, chờ anh Dũng duyệt.

## Lần soát 2 (10/12/2026): đối chiếu ASME IX-2023 (bản thi 2027)

- Nguồn: `ASME BPVC 2023 Section IX.pdf.md` (423 trang, trên máy, không đưa vào kho).
- Đã soát: QW-451.1, QW-452.1(b), QW-452.3, QW-461.9 (kể cả Note 3, ống ≥ 2⅞ in.), QW-153.1, QW-163, danh mục biến QW-253. Đều khớp nội dung bài.
- Khác biệt bản 2025 (chỉ ghi chú, không dùng cho thi): thêm QW-410.92; viết lại câu chữ QW-163/QW-191.4/QW-351/QW-202.2; P-No. 53→54. QW-409.30 và QW-410.87 đã có từ bản 2023.
- Hộp "cần kiểm chứng" chuyển thành ghi chú phiên bản; câu hỏi sinh lại với nguồn "ASME IX-2023".
