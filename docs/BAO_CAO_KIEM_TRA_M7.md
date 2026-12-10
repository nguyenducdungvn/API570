# Báo cáo kiểm tra chương M7 (vai Kiểm tra) — 10/12/2026

**Phạm vi:** 6 bài M7.1–M7.6 (3 bản mỗi bài), 127 câu `questions/M7.json`, máy tính `rp577-calc` (trang Tính toán và trong các bài M7.1, M7.3, M7.5, M7.6).
**Nguồn đối chiếu:** API RP 577 bản 2025 (Markdown `_md/API 510 - Pressure Vessel Inspector/02_Tieu_Chuan_Codes/API RP 577 2025.docx.md` trên máy anh Dũng). BOK 2027: RP 577 thi toàn bộ.

| Hạng mục | Kết quả |
|---|---|
| §4.1–4.9 quá trình hàn (SMAW, GTAW, GMAW và các dạng chuyển dịch, FCAW, SAW, hàn đinh, plasma, điện khí), Annex A ký hiệu que | Khớp |
| §5 vật liệu (P-No., F-No., A-No., bảo quản que hydro thấp), §6 WPS/PQR (các bước soát), §7 thợ hàn (WPQ §7.6, soát WPQ §7.7, chữ ký không uỷ quyền) | Khớp |
| §8.1–8.11 khuyết tật và NDE: Table 5 phương pháp phù hợp, VT (6–24 in., ≥ 30°), MT (hai hướng vuông góc, pie gauge), PT (3 hệ), RT (IQI Table 7, chữ "B", DWE/SWV 3 phim 120°, DWE/DWV ≤ NPS 3), UT (kiểm hệ thống, quét ≥ +6 dB, chồng 10 %), độ cứng, LT | Khớp |
| §9.1–9.7 kiểm tra trước, trong, sau khi hàn; PWHT; thử áp; chứng nhận NDE của chủ sở hữu | Khớp |
| §10.1–10.9 luyện kim: HAZ, cỡ hạt, gia nhiệt (CE, 2 in./3 lần bề rộng), nhiệt luyện, tính hàn, inox austenit (ferit delta, nhạy hoá 800–1650 °F), hợp kim niken; Table 11 độ cứng | Khớp |
| §11 hàn trên thiết bị đang vận hành (thủng, nứt; lưu lượng 1,3–4,0 ft/s; ¼ in.; Table 13), hàn trong môi trường xút, CDW (500 °F ± 50 °F, 2 h; vùng giữ nhiệt 4 in. hoặc 4t), §12 an toàn | Khớp |
| 127 câu (câu CE, IQI, độ cứng sinh bằng Python) | Đúng; A–D 32/32/32/31; đáp án đúng dài nhất 17 %; không còn phương án trùng |
| Máy tính rp577-calc: thử bằng trình duyệt 4 chế độ (CE 0,411 → thường cần gia nhiệt; IQI 0,492 in. → No. 17, lỗ 2T, Ir-192; hot tap 0,28 in.; Table 11 thép cacbon 215 HB > 200 HB) | Đúng, không lỗi console |
| `npm run build && node scripts/check.mjs` | Đạt (51 trang, 549 câu, 36 bài) |

**Lệch phiên bản:** Effectivity Sheet 2027 quy định RP 577 **3rd Ed. 2020**; thư mục chỉ có bản **2025**. Số mục, số bảng (Table 5, 7, 11, 13) và số hình có thể lệch giữa hai bản; mỗi bài có hộp "cần kiểm chứng" để đối chiếu khi có bản 2020.

**Ghi chú cho vai Chủ:** tham chiếu trong câu hỏi chỉ ghi tới mức 2 (ví dụ §8.8) để giảm rủi ro lệch đánh số giữa 2020 và 2025.

**Kết luận:** M7 đạt, chuyển `reviewed`, chờ anh Dũng duyệt.

## Lần soát 2 (10/12/2026): đối chiếu API RP 577 3rd Ed. 2020 (bản thi 2027)

- Nguồn: `API RP 577 2020.pdf.md` (194 trang, trên máy, không đưa vào kho).
- Mục lục §1–§12, Annex A/B/C, Tables 1–13 trùng số với bản 2025 ở mọi chỗ bài học và câu hỏi dẫn.
- Con số đã soát khớp: GMAW-MSC (§4.4.2.2), ACFM tới 900 °F, TECA, PT ≤ 125 °F, VT 100 fc và J-1, Ir-192 0,25–3 in. / Co-60 1,5–7 in., độ đen 1,8/2,0–4,0, Table 7 (IQI 12–30), +6 dB và giảm 6 dB, 80 % khuyết tật đã biết, Table 1 (P-No.), Table 11 (200/225/241 HB), CE < 0,35 / 0,35–0,55 / > 0,55, hot tap 1,3 ft/s và 4,0 ft/s, H4 khi CE > 0,42 %, 36 in., 70 °F, CDW (H8, −60 °F, 500 ± 50 °F trong 2 giờ, C ≤ 0,35 %).
- Sửa: Annex A nhận dạng que/dây là A.6–A.10 (không phải A.5); bỏ chú thích "bản 2025 thêm GMAW-MSC" vì bản 2020 đã có.
- 18 hộp "cần kiểm chứng" chuyển thành ghi chú phiên bản; câu hỏi sinh lại với nguồn "API RP 577-2020".
