# Báo cáo kiểm tra chương M0 (vai Kiểm tra) — 10/12/2026

**Phạm vi:** 2 bài M0.1 (kỳ thi, BOK, Effectivity Sheet) và M0.2 (lộ trình, cách học, cách dùng website, chiến lược phòng thi), 34 câu `questions/M0.json`.
**Nguồn đối chiếu:** `570_BOK_final_Feb_June 2027` và `570_Publications EffectivitySheet_Final_Feb_June 2027` (thư mục API 570 - Piping Inspector), khung chương trình PHATECO `API_570_Khung_Chuong_Trinh_Dao_Tao.docx` (mục 4: cấu trúc đề, điều kiện dự thi, tái chứng nhận).

| Hạng mục | Kết quả |
|---|---|
| Quy tắc đọc BOK (chỉ bản Effectivity, ví dụ không loại trừ, API 570 ưu tiên về hàn, PQR/WPQ ký và ghi ngày) | Khớp BOK |
| 11 tài liệu, phiên bản, phạm vi (RP 571 15 cơ chế, RP 576 §5/6.1–6.5/7, Section V Art. 1, 2, 6, 7, 9, 10, 23 SE-797, IX chỉ hàn, PCC-2 12 Article) | Khớp Effectivity Sheet |
| Tám nhóm tính toán, danh sách loại trừ B31.3, giới hạn rà soát hàn (P-No. 1, 3, 4, 5, 8; 1 330/1 600 °F), MT yoke/prod | Khớp BOK |
| Cấu trúc đề (170 = 140 + 30 pretest, ≈ 110 đóng/60 mở sách, Prometric), điều kiện kinh nghiệm, chu kỳ 3 năm | Lấy từ khung chương trình PHATECO; **cần kiểm chứng** với Candidate Handbook trên api.org/ICP (không truy cập được api.org từ môi trường làm việc). Câu hỏi liên quan gắn cờ `verify` |
| 34 câu | A–D 9/9/8/8; đáp án đúng dài nhất 3 % |
| `npm run build && node scripts/check.mjs` | Đạt (67 bài, 1370 câu) |

**Kết luận:** M0.1–M0.2 đạt (`reviewed`), với lưu ý kiểm chứng số liệu kỳ thi trước khi giới thiệu cho học viên.
