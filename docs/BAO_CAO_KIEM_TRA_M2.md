# Báo cáo kiểm tra chương M2 (vai Kiểm tra) — 09/12/2026

**Phạm vi:** 7 bài M2.1–M2.7 (3 bản mỗi bài), 66 câu hỏi `questions/M2.json`, 3 mô phỏng (cr-calc, cr-chart, mawp-calc) và mô hình 3D mạch ống.
**Nguồn đối chiếu:** API 570 5th Ed. (02/2024) kèm Addendum 1 (10/2025): §6.3.1–6.3.4, §7.1–7.6, Annex C (bản trích lưu trên máy anh Dũng, không đưa vào kho).

## Kết quả

| Hạng mục | Kết quả |
|---|---|
| Công thức LT/ST (§7.1.2), RL (§7.2), t_required = max(áp suất, kết cấu) (§7.6) | Khớp |
| Chu kỳ: min(½ RL, Table 1); RL < 4 năm → toàn bộ RL, tối đa 2 năm (§6.3.3) | Khớp |
| Table 1 (C1 5/5, C2 10/5, C3 10/10, C4 tuỳ chọn, điểm phun 3 năm, SAI theo cấp) và ghi chú a–c | Khớp |
| Ống vận hành không liên tục; rà soát chu kỳ sau mỗi lần kiểm tra, khi vượt IOW | Khớp |
| Phân cấp Class 1–4 (§6.3.4.2–6.3.4.5), ví dụ xăng 550 °F, ngưỡng 50 °F/10 °C, H₂S > 3 % khối lượng | Khớp |
| Ống mới / đổi dịch vụ (§7.3: 4 cách, đo trực tiếp sau 6 tháng), ống thay cùng loại (§7.4) | Khớp |
| MAWP: t_actual − 2 × hao mòn dự kiến; vật liệu không rõ → cấp thấp nhất, E thấp nhất (§7.5); Annex C | Khớp |
| 66 câu hỏi: đáp án đối chiếu từng câu; 19 câu tính kiểm lại bằng tay | Đúng cả 66 |
| Phân bố đáp án A/B/C/D | 17/17/16/16 |
| Đáp án đúng là phương án dài nhất duy nhất | 15 % (ngưỡng ≤ 25 %) |
| `npm run check` | Đạt |
| Trang: lỗi console (trang chủ, bài, luyện thi, công cụ 3D, tra cứu) | Không có |

## Lỗi đã phát hiện và đã sửa trong vòng triển khai
1. Câu Q055 có phương án nhiễu quá yếu; Q066 có hai phương án trùng → đã thay.
2. 55 % câu có đáp án đúng dài nhất → đã viết lại phương án nhiễu cho 13 câu, còn 15 %.
3. Nhãn máy tính có chỉ số dưới bị vỡ dòng → đã sửa giao diện.
4. Biểu thức thừa trong lời dẫn tiếng Việt câu MAWP → đã xoá.

## Ghi chú, cần kiểm chứng (không chặn nghiệm thu)
- Annex C NOTE 2 ghi công thức 2SEt/D lấy từ "B31.3 Equation 3b"; bài học viết chung là "dẫn tới B31.3" và trình bày thêm eq. (3a) giải theo P. Nên đối chiếu số hiệu phương trình với bản B31.3 anh đang có khi làm chương M4.
- Phiên bản: dùng API 570 bản có Addendum 1 (10/2025), mới hơn bản Effectivity Sheet 2027 yêu cầu (5th Ed. 02/2024). Anh Dũng đã đồng ý dùng bản mới hơn.
- Câu Q016 (ống nhỏ, áp thấp thường do chiều dày kết cấu quyết định) dựa trên RP 574 §10, không phải nguyên văn API 570.

**Kết luận:** M2 đạt tiêu chí để chuyển sang `reviewed`. Chờ anh Dũng duyệt để chuyển `approved`.
