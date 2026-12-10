# Báo cáo kiểm tra chương M10 (vai Kiểm tra) — 10/12/2026

**Phạm vi:** 7 bài M10.1–M10.7 (3 bản mỗi bài), 192 câu `questions/M10.json`, máy tính `rp574-calc` (6 chế độ).
**Nguồn đối chiếu:** API RP 574 5th Ed. 2024 kèm Addendum 1 (2025) (`_md/Ref Doc/API 574 (2024) Addendum 2025.pdf.md`). BOK 570 (2/2027 và 6/2027) mục V: toàn bộ RP 574.

| Hạng mục | Kết quả |
|---|---|
| §1, 4–6: phạm vi (không gồm thiết bị đo, ống lò, van điều khiển), NPS ≥ 14 = OD thực, van, khe co giãn, tấm gia cường (lỗ báo 1/4 in.), FRP | Khớp |
| §7.1–7.3, 7.6–7.9: phân loại, mạch ống, CCD (API 970), IOW, PMI, baseline | Khớp |
| §7.4: điểm phun (scan, gấp 10 lần dòng chính), điểm trộn Table 2 (450/300/275/125 °F), deadleg, ống chôn, Wenner 191,5·d·R, giá đỡ | Khớp |
| §7.5, Table 3: chịu lửa (vi sóng), mỏi nhiệt (vị trí 3 và 9 giờ), rão 900 °F cho 1-1/4Cr, gãy giòn, đóng băng, FRP (UV, nứt sao, phồng HCl) | Khớp |
| §8–10.3, Table 4: nửa tuổi thọ, an toàn (API 2217A), GWT, EMAT NPS 4–24, Creeping Head, PT ít clorua, B16.20, SBP 60–1000 rpm, ống mềm 1,5 × MAWP, CUI 75/50, 50/33, 25/10 % | Khớp |
| §10.4–10.7, Annex D: IP và echo–echo, doubling (< 0,100 in., 1,5 ×), +1 %/100 °F (dòng 5579 nguồn), quét ≤ 6 in./s, RT ~4 lần, Barlow (OD), D/6, tmin = lớn hơn; ví dụ NPS 2 Class 150 → 0,050 in., NPS 14 Class 300 600 psig → 0,208 in.; van 1,5PD/2SE; lỗ báo 1/8 in. đường kính (10.6.6); FRP kiểm lần đầu trong 2 năm, 85 % bong vẫn qua thử | Khớp (câu lỗ báo đã sửa theo 10.6.6) |
| §11–14, Annex A, C: hạ định mức, FFS, sửa chữa, thử kín ≤ 35 %, Category D 150 psi/366 °F, MIC 2–5 tuần, hơi ≤ áp vận hành, OSHA 1910.119, log chuẩn, hệ số biến thiên > 10 %, không bỏ ngoại lai | Khớp |
| 192 câu (8 câu tính: hiệu chỉnh UT nhiệt độ, Barlow, van; vòng lặp điểm trộn và Wenner) | A–D 48/48/48/48; đáp án đúng dài nhất 24 % (đã cân lại ~68 phương án nhiễu) |
| Máy tính rp574-calc: thử bằng trình duyệt cả 6 chế độ (NPS 14 Class 300 600 psig → 0,208 in., áp suất quyết định) | Đúng, không lỗi console |
| `npm run build && node scripts/check.mjs` | Đạt (54 bài, 1015 câu) |

**Lưu ý phiên bản:** Effectivity Sheet 2/2027 và 6/2027 yêu cầu đúng RP 574 5th Ed. 2/2024 kèm Addendum 1 (3/2025), trùng bản đã dùng.

**Kết luận:** M10.1–M10.7 đạt (`reviewed`).
