# Báo cáo kiểm tra chương M8 (vai Kiểm tra) — 10/12/2026

**Phạm vi:** 6 bài M8.1–M8.6 (3 bản mỗi bài), 152 câu `questions/M8.json`, máy tính `asmev-calc` (7 chế độ: IQI T-276, Ug, độ đen, dòng que MT, PT, đồng hồ thử kín, hiệu chỉnh nhiệt độ đo dày).
**Nguồn đối chiếu:** ASME BPVC Section V-2025 (`02_Tieu_Chuan_Codes/ASME V (2025).docx.md` và PDF trong `Ref Doc`; Table T-276 và T-274.2 đọc trực tiếp từ ảnh trang PDF). BOK 2027 mục Nondestructive Examination.

| Hạng mục | Kết quả |
|---|---|
| Article 1: T-110 (bắt buộc khi viện dẫn, 6 tháng), T-120 (A ưu tiên hơn B; SNT-TC-1A, CP-189, ISO 9712), T-150, T-160, T-170 (inspection/examination), T-180, T-190 | Khớp |
| Article 2: T-221 đến T-225, T-262 (3 tháng, ±0,05, ±0,1, đầu ca/8 h), T-271 (DWV ≤ 3½ in., 3 phim 120°, 2 phim 90°, 3 phim 60/120°), T-274 (Ug), T-275, T-276 (Table T-276), T-277, T-282 (1,8/2,0–4,0; −15/+30 %), T-283, T-284, T-285, T-291, T-292 | Khớp |
| Article 6 và Phụ lục II, III: 1 in., 40–125 °F, Table T-672 (5/10 phút, ×2 ở 40–50 °F), 2 h, 50 psi/110 °F, cấm xối dung môi, hiện ướt cho màu, 10–60 phút, 100 fc, 2 fc, 5 phút, 1000 µW/cm², Table T-621.1, S ≤ 0,1 % (niken), Cl+F ≤ 0,1 % (inox, titan), khối nhôm 2024 3/8 in. | Khớp |
| Article 7 (gông, que): hai lần vuông góc, liên tục, 100–125 / 90–110 A/in., ≤ 8 in., gông AC 10 lb, DC 40 lb, ampe kế ±10 % ba mức, lắng 0,1–0,4 / 1,2–2,4 mL, nửa sóng ×2, T-764 bản 2025 | Khớp |
| Article 9: J-1 hằng năm, 24 in. và 30°, 100 fc, vạch 1/32 in., checklist, T-991 | Khớp |
| Article 10 (T-1031, T-1061) và Phụ lục I | **Không có văn bản gốc trong thư mục** (bản 2025 chỉ có mục lục). Lấy từ tài liệu học MSTS 510 phần 7 có trích dẫn và hiểu biết chung; câu hỏi gắn cờ "cần kiểm chứng"; bài M8.5 để trạng thái **Bản nháp** |
| Article 23 SE-797 | **Không có văn bản gốc** (PDF dừng ở SA-609). Con số 1 %/100 °F, 1000 °F, hai khối chuẩn lấy từ MSTS; câu hỏi gắn cờ; bài M8.6 để **Bản nháp** |
| 152 câu (câu IQI, Ug, độ đen, dòng que, đồng hồ, hiệu chỉnh nhiệt sinh bằng Python) | A–D 38/38/38/38; đáp án dài nhất 14 %; 28 câu gắn cờ kiểm chứng |
| Máy tính asmev-calc: thử 7 chế độ bằng trình duyệt (0,375 + 0,125 in. → IQI 17 / dây 7 phía nguồn, 15 / 6 phía phim; Ug 0,0075 in.; độ đen 2,6 → 2,2–3,4; que 1 in. × 6 in. → 600–750 A; PT 45 °F → 10 phút; đồng hồ 150 psi → 225–600 psi; 0,412 in. ở 470 °F → 0,396 in.) | Đúng, không lỗi console |
| `npm run build && node scripts/check.mjs` | Đạt (58 trang, 701 câu, 42 bài) |

**Đáng chú ý trong bản 2025:** Article 9 chỉ ghi "trong vòng 24 in." (RP 577 ghi 6–24 in.); T-764.1 chỉ cho dùng dưỡng hình bánh, shim, đầu dò Hall với kỹ thuật dọc, vòng, đa hướng; yêu cầu đèn UV-A LED theo SE-2297/SE-3022.

**Việc cần anh Dũng:** bổ sung bản ASME V đầy đủ (có Article 10 và Article 23 SE-797), tốt nhất là bản 2023 theo Effectivity Sheet, để soát M8.5 và M8.6.

**Kết luận:** M8.1–M8.4 đạt (`reviewed`); M8.5, M8.6 chờ nguồn (`draft`).

---

## Lần soát 2 (10/12/2026): đối chiếu ASME V-2023 đầy đủ

**Nguồn:** anh Dũng bổ sung "ASME Sec V Non destructive Examination 2023.pdf" (1007 trang) và "…2025.pdf" (1125 trang). Đã chuyển sang `_md/API 570 - Piping Inspector/ASME Sec V Non destructive Examination 2023.pdf.md` và `…2025.pdf.md` (có dấu `<!-- trang N -->`).

| Hạng mục | Kết quả |
|---|---|
| Article 10 (T-1031 dải đồng hồ ~2×, 1½–4×; T-1041 sạch khô; T-1044 ≤ 25 % áp thiết kế; T-1051, T-1052 thử kín trước thử thuỷ lực; T-1061 hiệu chuẩn ≥ 1 lần/năm; T-1091) | Đã đọc bản 2023, viết lại M8.5 phần LT |
| Phụ lục I (I-1071 giữ 15 phút; I-1072 40–125 °F, 5–50 °C; I-1032 cấm xà phòng gia dụng; I-1076/I-1081 bọt liên tục; I-1082 đánh dấu, xả áp, sửa, thử lại; Table I-1021 biến thiết yếu) | Khớp, câu hỏi mới |
| Article 23 SE-797 (= ASTM E797/E797M-21): ≤ 93 °C, T = Vt/2, khối chuẩn vận tốc đã biết, 3 nhóm máy, đường trễ ≥ 10 MHz cho < 0,6 mm, đầu dò kép phi tuyến < 3 mm, Case I–IV (ví dụ 5 × 10 + 4 = 54 mm), §9.1 đầu dò kép cho mặt rỗ, §9.3 tốc độ quét ghi trong quy trình, §9.5 tới 540 °C, +1 %/55 °C, §9.6 nửa chu kỳ, §9.7 nên dùng A-scan, §6.2.1 nhân sự theo hợp đồng | Viết lại toàn bộ M8.6 |
| Bỏ khỏi M8.6 các câu không có trong SE-797 (sơn làm số đọc lớn, tách lớp, số đọc gấp đôi) | Đã bỏ |
| M8.1–M8.4 so 2023 với 2025: Table T-276, T-274.2, T-282, Table T-672, T-676.4 (1000 µW/cm², 2 fc, 5 phút, LED SE-2297/SE-3022), T-761, T-764.1, T-765 | Giống nhau về giá trị thi |
| Khác biệt 2023/2025 cần biết | SNT-TC-1A và CP-189 bản 2020 (2023) so với 2024 (2025); T-940 (bề mặt VT) chỉ có trong 2025; T-922, T-1031(a), T-765 được viết lại ở 2025 nhưng con số không đổi |
| Câu hỏi M8 | 166 câu (M8.5 25, M8.6 22), không còn câu gắn cờ kiểm chứng; A–D 42/42/41/41; đáp án dài nhất 19 % |
| `npm run build && node scripts/check.mjs` | Đạt (67 bài, 1384 câu) |

**Kết luận lần 2:** cả 6 bài M8 đạt (`reviewed`), tham chiếu chính chuyển sang ASME V-2023.
