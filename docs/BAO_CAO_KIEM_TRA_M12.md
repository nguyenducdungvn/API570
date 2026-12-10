# Báo cáo kiểm tra chương M12 (vai Kiểm tra) — 10/12/2026

**Phạm vi:** 6 bài M12.1–M12.6 (3 bản mỗi bài), 149 câu `questions/M12.json`, máy tính `pcc2-calc` (6 chế độ: miếng vá Art. 212, ống bọc Art. 206, tấm chèn Art. 201, CE hàn khi vận hành Art. 210, áp thử và van an toàn Art. 501, năng lượng thử khí và khoảng cách an toàn Phụ lục 501-II/III).
**Nguồn đối chiếu:** ASME PCC-2–2022 (`_md/Ref Doc/ASME PCC-2 (2022).pdf.md`; công thức dạng ảnh đối chiếu bằng ảnh trang PDF tr. 98, 276, 282). Effectivity Sheet 2027 yêu cầu PCC-2 2022: đúng bản đang có. BOK 570 liệt kê Art. 101, 201, 206, 209, 210, 211, 212, 304, 305, 306, 501, 502 (kèm phụ lục).

| Hạng mục | Kết quả |
|---|---|
| Art. 101: phạm vi, 5 Part, shall/should/may, định nghĩa, bộ luật sau xây dựng, tuổi thọ sửa chữa, hồ sơ | Khớp |
| Art. 201: bán kính góc 3/6 in., tối thiểu min(12t, 15 in.), vòi 6 in./2×OD, tạo hình nguội 5 %, khoảng cách 6 in./max(10 in., 8tw)/min(8tw, 8 in.)/2tw, giao ≥ 30° hoặc doghouse, GTAW lớp chân | Khớp |
| Art. 206: Type A/B, 2/3 Tp, E 0,8/1,0, 1,4Tp, dài ≥ 4 in. và +2 in. mỗi phía, khe 3/32 in., 50–80 % áp, chờ 24/48 h | Khớp |
| Art. 212: 650 °F, chồng 1 in., Fcp, FLp, Lmin = 2√(Rm t), FA = w·0,55·Sa, Sw ≤ 1,5Sa, khe 3/16 và 1/16 in. | Khớp (công thức đối chiếu ảnh trang) |
| Art. 209: 3 mục đích PWHT, giới hạn, Table 209-4.1-1, QW-290 | Khớp; số mục API 510 trong bảng là bản cũ (ghi "cần kiểm chứng") |
| Art. 211: 3 mm, số lớp, back clad 6 mm/1,5 mm, 309→308, UCL-23, API RP 934, 2-1/4Cr/38 mm, 5 mm lớp đầu, FN 4–10/3–10, AWS A4.2, ferricyanide 2 phút/6 %, 24 inch-đường kính | Khớp |
| Art. 304: mài, xẻ nhiệt +1/16 in., vát 3:1, 5 bước, kiểm, thử xuyên thành, Phụ lục 304-I (lapping 0,002 in.) | Khớp |
| Art. 210: cháy thủng/nứt hydro, 4,8/6,4 mm, que 2,4 mm, chỉ thép cacbon, lưu lượng, 3 loại mối hàn, biến số thiết yếu, CE, thử macro/HV10/nick-break/uốn, Phụ lục 210-1, chờ 24–72 h | Khớp; số mẫu Table 210-4.2.1-1 bị xáo trong MD, ghi "cần kiểm chứng" |
| Art. 305, 306: 0,8 mm mặt nâng, độ nhám B16.5, PCC-1 App. D, 10 % RTJ→RF, xoá chữ R, App. 6/8; kẹp: 3 điều kiện khi có nứt, rủi ro, cơ chế hỏng mới, tải, thông hơi, lắp trượt, thử theo rủi ro | Khớp |
| Art. 501: MDMT + 30 °F, 35 °F, eq. (1) 1,3, eq. (2) 1,5, 90 % SMYS, van an toàn min(Pt+50, 1,1Pt) và khí max(Pt+10, 1,1Pt), 77 %, clorua 50/5 ppm, giữ 10 phút giảm 30 %, 10 ngày, khí 1,1, 200 triệu ft-lb, 8D, E = 360·Pat·V[...], TNT, R = 100 ft hoặc Rscaled(2TNT)^1/3, các bước thử khí, thử kín 35 % | Khớp (eq. (3), (4), (III-1) đối chiếu ảnh trang) |
| Art. 502: áp dụng, gãy giòn, NDE thay, 8 loại thường miễn thử (50 % mặt bích, 10 % ống) | Khớp |
| 149 câu (khoảng 40 câu tính: tấm chèn, ống bọc, miếng vá, CE, áp thử, van an toàn, năng lượng, khoảng cách) | A–D 38/37/37/37; đáp án đúng dài nhất 19 % |
| Máy tính pcc2-calc: thử bằng trình duyệt cả 6 chế độ (miếng vá 300 psi, 16 in.: Fcp 2 344 lb/in., Lmin 3,42 in., Sw 29 297 ≤ 30 000; thử khí 150 psig 400 ft³: 11,8 triệu ft-lb, 7,95 lb TNT, 126 ft) | Đúng, không lỗi console |
| `npm run build && node scripts/check.mjs` | Đạt (65 bài, 1336 câu) |

**Ghi chú:** chiều dày ống bọc Type B trong máy tính ước theo công thức màng mỏng chỉ để minh hoạ (PCC-2 dẫn về bộ luật áp dụng); đã ghi rõ trên giao diện.

**Kết luận:** M12.1–M12.6 đạt (`reviewed`).
