# Báo cáo kiểm tra chương M11 (vai Kiểm tra) — 10/12/2026

**Phạm vi:** 5 bài M11.1–M11.5 (3 bản mỗi bài), 172 câu `questions/M11.json`, máy tính `rp576-calc` (4 chế độ: kết quả thử áp đặt "như nhận"/sau chỉnh, chọn dải đồng hồ và áp thử kín, lift assist, thống kê PMI LOD/LOQ/RSD).
**Nguồn đối chiếu:** API RP 576 5th Ed. 9/2024 (`_md/Ref Doc/API RP 576-2024.pdf.md`, có đánh số mục) và API RP 578 4th Ed. 2/2023 (`_md/Ref Doc/API RP 578-2023.pdf.md`). BOK 570 (2/2027, 6/2027): RP 576 chỉ §5, 6.1–6.5, §7; RP 578 toàn bộ. Effectivity Sheet yêu cầu đúng hai bản này.

| Hạng mục | Kết quả |
|---|---|
| RP 576 §4 (chỉ làm bối cảnh, ghi rõ không thuộc phạm vi thi) | Khớp |
| §5.1–5.11: ăn mòn (đĩa nổ trước/sau, O-ring, ống xếp), mặt tựa (3 vân quang, chatter, wire drawing, quá cỡ, xả lỏng qua van hơi), lò xo (gần như luôn do ăn mòn, H2S), chỉnh đặt (xưởng, khí/hơi/nước, đồng hồ hằng năm, 1/3 giữa, không snubber), tắc bẩn, galling, sai vật liệu, nhận dạng, thao tác (chở đứng, tháo dây cần nâng, Section I lắp đứng; đĩa nổ không lắp lại, áp nổ trong dải chế tạo), chênh áp, bích mù khi thử thuỷ lực | Khớp |
| §6.1–6.4.2: ba nhóm trách nhiệm, lịch sử (demand rate, rò), lý do kiểm (API 521), ba phương pháp, danh mục a–s, nhận dạng (Section XIII 3.9, API 2000), sau xả (API 585) | Khớp |
| 6.4.3–6.4.4: nửa hành trình, thiết bị hạn chế hành trình, lift assist (F/A + Pin, rủi ro, cảnh báo), trình tự tháo (vào trước, ra sau, xả thân), Section I không van chặn, "như nhận" (trước làm sạch, lần đầu, 150 % kẹt đóng, API 581 130 %), thay soft goods, dung sai ±2 psi ≤ 70 psi / ±3 % > 70 psi / UG-153 0…+10 %, thử kín 90 % (API 527) | Khớp |
| 6.5 nồi hơi (cơ cấu nâng 75 %), §7 hồ sơ | Khớp |
| RP 578 §1–9, Annex A: thép cacbon không là hợp kim; lô một mẻ nấu; 4.1–4.8; MVP văn bản, tới 100 %; MTR không thay PMI; nhà phân phối có kho; retro-PMI (NPS ≤ 2…); nút hàn; autogenous; XRF (Mg–U, không C, B; 60–80 grit); OES ba nhóm (16 nguyên tố; nguồn đánh lửa); Seebeck 300 °F (< 5 % Cr, austenit); một mẫu loại → cả lô đáng ngờ; mã màu, mù màu, bút không Al/Pb/Zn/S/Cl; lưu hồ sơ khi thiết bị còn ở vị trí ban đầu; LOD 3σ 99 %, LOQ 10σ = 3,33 LOD | Khớp |
| 172 câu (11 câu tính: dải đồng hồ, lift assist, dung sai ±3 %, LOD/LOQ) | A–D 43/43/43/43; đáp án đúng dài nhất 20 % (đã cân lại ~135 phương án nhiễu) |
| Máy tính rp576-calc: thử bằng trình duyệt cả 4 chế độ (150 psig mở 162 → thử lại 153 gần CDTP; 230 psig → ≥ 150 % kẹt đóng; lift assist 850/1,287 + 95 = 755,5 psig) | Đúng, không lỗi console |
| `npm run build && node scripts/check.mjs` | Đạt (59 bài, 1187 câu) |

**Kết luận:** M11.1–M11.5 đạt (`reviewed`).
