# Báo cáo kiểm tra chương M9 (vai Kiểm tra) — 10/12/2026

**Phạm vi:** 5 bài M9.1–M9.5 (3 bản mỗi bài), 122 câu `questions/M9.json`, máy tính `rp571-calc` (gợi ý cơ chế hư hỏng từ vật liệu, nhiệt độ và 15 điều kiện môi trường).
**Nguồn đối chiếu:** API RP 571 3rd Ed. 2020 (`02_Tieu_Chuan_Codes/API_RP 571 (2020).docx.md`). BOK 570 (2/2027 và 6/2027) mục V: Section 2 và các mục 3.3, 3.8, 3.9, 3.14, 3.15, 3.17, 3.22, 3.27, 3.31, 3.37, 3.43, 3.45, 3.57, 3.58, 3.61.

| Hạng mục | Kết quả |
|---|---|
| §2 định nghĩa: thép hợp kim thấp ≤ 9 % Cr, inox ≥ 10,5 % Cr, hợp kim niken > 30 % Ni, HSLA < 0,1 % Ti/V/Nb, inox 400 mactenxit (410…), "L" = cacbon thấp | Khớp |
| 3.8 khí quyển (tăng tới 250 °F; biển ~20 mpy, nông thôn khô < 1 mpy; chỗ tựa giá đỡ), 3.22 CUI (10–350 °F thép, 140–350 °F inox 300, 280–350 °F duplex; sơn trước khi bảo ôn; lá nhôm; bóc bảo ôn là cách chắc nhất), 3.57 đất (mặt phân cách đất–khí; sơn + CP), 3.31 galvanic (cực dương nhỏ/cực âm lớn, mặt bích cách điện) | Khớp |
| 3.3 amine SCC (MEA, DEA; amin nghèo; 1175 ± 25 °F; nứt theo biên hạt chứa oxit; PWHT bất kể nhiệt độ vì steam out), 3.14 xút (> 170 °F; Alloy 400), 3.15 caustic SCC (1150 °F, 1 h; niken tốt nhất; tránh steam out), 3.17 Cl SCC (> 140 °F; Ni 8–12 %; > 35 % rất bền, > 45 % gần miễn; không có ngưỡng dưới; pH < 2 ăn mòn đều) | Khớp |
| 3.9 nồi hơi (O2 rỗ, CO2 rãnh nhẵn, FAC nguy nhất ~300 °F, BFW pH 9,2–9,6, ren), 3.37 HCl (pH < 4,5; inox không dùng được; Alloy 400, titan; giọt ngưng đầu tiên; 20 ppm clorua), 3.58 nước chua (pH 4,5–7; FeS; FCC, coker; inox 300 dưới 140 °F), 3.45 MIC (0–235 °F; 3 ft/s; rỗ hình chén; titan bền) | Khớp |
| 3.27 xói mòn (đa số do ăn mòn; thép cacbon, đồng; tăng schedule làm tăng vận tốc; 6 giờ), 3.43 mỏi (thiết kế là chính; giới hạn bền mỏi cho thép và titan; hàn lồng ống nhỏ; vết bãi biển), 3.61 lưu hoá (bắt đầu > 450 °F, thực tế > 500 °F; Cr quyết định; Si < 0,10 %; thứ tự CS > LAS > 400 > 300; 9Cr-1Mo) | Khớp |
| 122 câu (10 tình huống nhận diện ở M9.5) | A–D 31/31/30/30; đáp án đúng dài nhất 9 % (đã cân lại 44 phương án nhiễu); không câu nào cần gắn cờ kiểm chứng câu hỏi; 13 hộp "cần kiểm chứng" trong bài cho điểm diễn giải |
| Máy tính rp571-calc: thử bằng trình duyệt (inox 300, 250 °F, có bảo ôn, nước có clorua → 3.22 CUI + 3.17 Cl SCC mặt ngoài; 3.17 Cl SCC nguy cơ cao) | Đúng, không lỗi console |
| `npm run build && node scripts/check.mjs` | Đạt (64 trang, 823 câu, 47 bài) |

**Lưu ý phiên bản:** Effectivity 2027 dùng RP 571 3rd Ed. 2020, đúng bản đang có. Số mục 3.x giữ nguyên theo bản 2020.

**Kết luận:** M9.1–M9.5 đạt (`reviewed`).
