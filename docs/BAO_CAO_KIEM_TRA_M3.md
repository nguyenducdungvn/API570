# Báo cáo kiểm tra chương M3 (vai Kiểm tra) — 09/12/2026

**Phạm vi:** 4 bài M3.1–M3.4 (3 bản mỗi bài), 60 câu `questions/M3.json`.
**Nguồn đối chiếu:** API 570 5th Ed. kèm Addendum 1 (10/2025), bản Markdown `API 570 2025.docx.md` trên máy anh Dũng.

| Hạng mục | Kết quả |
|---|---|
| §8.1.1–8.1.3: nguyên tắc B31.3, API 577, uỷ quyền (cải tạo cần piping engineer), hold point, phê duyệt, hàn khi đang chạy cần chủ sở hữu, nứt trong vận hành | Khớp |
| §8.1.4.1: ống bọc, hộp bao, miếng vá hàn góc (SMYS ≤ 40 ksi, FFS, không vá chồng, d = 4√(Rt)), rò Class 1 | Khớp; ký hiệu căn mất trong bản MD → "cần kiểm chứng" |
| §8.1.4.2 sửa vĩnh viễn, miếng vá chèn (ngấu hết, RT/UT 100 % Class 1–2, góc ≥ 1 in); §8.1.5 sửa không hàn, LDAR, bơm keo | Khớp |
| §8.2.1–8.2.3: API 2201, hot tap checklist, hồ sơ thợ và quy trình, PWHT cục bộ (300 °F, 2t, ≥ 2 cặp nhiệt) | Khớp |
| §8.2.4: gia nhiệt thay PWHT (P1 Gr 1–3, P3 Gr 1–2, 300/600 °F, 4 in hoặc 4t) và đắp có kiểm soát (P1/P3/P4, H8, −60 °F, 500 ± 50 °F × 2 h, H4), Table 3 | Khớp |
| §8.2.5–8.2.8: thiết kế, vật liệu (cảnh báo nứt giòn A105/A106/A234 WPB), NDE, thử áp sau sửa, mối khép kín (mặt bích trượt Class 150/500 °F, hàn lồng NPS ≤ 2, RT/UT + MT/PT) | Khớp |
| §8.3 rerating (a)–(i) và 3 trường hợp miễn thử kín | Khớp |
| §7.9–7.14: hồ sơ 4 loại, nội dung báo cáo, IDMS 90 ngày, ISO, hệ thống khuyến nghị, API 585, hoãn đơn giản (min 10 %/6 tháng) và hoãn theo rủi ro | Khớp; số mục 7.9.x suy theo thứ tự tiêu đề (bản MD không đánh số) |
| §9: giám sát 6 tháng, điện thế 3–5 năm, > 100 ft, Table 4 (5/10/15; thử kín một nửa khi không CP), thử 110 % MOP 8 h/4 h/5 %, đào 6–8 ft, ống lồng, lớp bọc, kẹp, hồ sơ | Khớp |
| 60 câu: đáp án đối chiếu từng câu | Đúng cả 60; A–D 15/15/15/15; đáp án dài nhất 23 % (đã viết lại phương án nhiễu cho 13 câu, ban đầu 30 %) |
| `npm run build && npm run check` | Đạt (38 trang, 324 câu) |

**Kết luận:** M3 đạt, chuyển `reviewed`, chờ anh Dũng duyệt.
