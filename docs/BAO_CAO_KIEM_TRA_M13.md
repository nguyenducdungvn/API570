# Báo cáo kiểm tra M13: Ôn tổng hợp và thi thử (10/12/2026)

**Vai kiểm tra:** Claude (soát nội dung, chạy thử trên trình duyệt). **Nguồn:** các bài M1–M12 đã ở trạng thái `reviewed`; số liệu cấu trúc đề từ khung chương trình PHATECO (`_md/API 570 - Piping Inspector/01_Khung_Chuong_Trinh/...`).

| Hạng mục | Kết quả |
|---|---|
| M13.1 Ôn tổng hợp đóng sách: bảng con số neo theo tài liệu, mỗi dòng dẫn về bài gốc; hộp "cặp số dễ lẫn" (25 %/35 %, 10 phút/15 phút/8 giờ, 24 in./6–24 in., 1 %/100 °F) | Mọi con số lấy từ hộp Bẫy và nội dung các bài đã soát; dòng thợ hàn 3G+4G sửa lại cho khớp QW-461.9 |
| M13.2 Bản đồ tra cứu mở sách: dạng câu → bảng/điều khoản → bài; kỹ thuật tra; cách dùng đề thi thử; kế hoạch ôn lại; ngày thi | Điều khoản lấy từ tham chiếu đã dùng trong ngân hàng câu hỏi; chỗ chưa chắc ghi ở mức mục (RP 571 §3, RP 576 §5, §6) |
| 41 câu M13 (gen_m13.py): 26 câu so sánh liên tài liệu, 15 câu tính (chu kỳ đo chiều dày, áp thử B31.3, thử hệ thống B16.5-2020, hiệu chỉnh UT nóng, dải đồng hồ) | A–D 11/10/10/10; đáp án dài nhất 20 %; tham chiếu đối chiếu với câu gốc M1–M12 |
| Đề thi thử (src/assets/mock.js, khung trong cert.json `mock`): 170 câu = phần 1 đóng sách 110 câu/165 phút + phần 2 mở sách 60 câu/225 phút; đề rút gọn 50 câu (32 + 18); Đề số 1–3 cố định (lấy đoạn khác nhau của danh sách xáo cố định, ít trùng) hoặc ngẫu nhiên | Thử Playwright: đầy đủ ra đúng 110 và 60 câu, rút gọn 32 câu; nộp phần, tự nộp khi hết giờ; kết quả theo phần, theo chương (thấp nhất trước, link về chương), xem lại câu sai; lưu lịch sử 30 lần; không lỗi console |
| Hạn ngạch theo chương: đóng sách M1 14, M2 18, M3 12, M4 6, M5 4, M6 4, M7 8, M8 8, M9 12, M10 12, M11 8, M12 4; mở sách M2 4, M3 4, M4 12, M5 6, M6 8, M7 5, M8 6, M9 3, M10 5, M11 3, M12 4 | Do PHATECO đặt theo trọng tâm BOK (API 570 nhiều nhất); đủ câu trong ngân hàng cho 3 đề |
| Sửa lỗi có sẵn: quiz.js lấy `window.APIT` lúc nạp (trước app.js) nên thống kê câu sai không được lưu và bảng "Thống kê điểm yếu" luôn trống | Đã sửa (gọi APIT lúc dùng); bảng điểm yếu nay hiện theo "chương · chủ đề" |
| `npm run build && node scripts/check.mjs` | Đạt (69 bài, 1 425 câu) |

**Lưu ý:** mục tiêu ≥ 75 % mỗi phần là ngưỡng luyện tập của PHATECO, không phải điểm đỗ chính thức. Cấu trúc 170 câu và thời gian từng phần theo khung PHATECO, cần đối chiếu Candidate Handbook mới nhất (api.org bị chặn ở môi trường làm việc nên chưa kiểm chứng).

**Kết luận:** M13 đạt (`reviewed`). Chương trình API 570 đủ M0–M13.
