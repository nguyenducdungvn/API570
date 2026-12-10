# Bàn giao — Website đào tạo API 570 (Đợt 1)

**Ngày:** 09/12/2026 · **Kho:** https://github.com/nguyenducdungvn/API570 · **Tên miền:** https://api570.phateco.vn

## 1. Đã làm trong phiên này
- Khung trang tĩnh tự viết (Node + marked + Pagefind + Three.js), không phụ thuộc framework, dùng lại được cho 510/653/1169/936.
- Các trang: trang chủ, trang chứng chỉ (kèm bảng BOK ↔ bài học), trang chương, trang bài (3 bản nội dung, thuật ngữ, kiểm tra nhanh 5 câu, đánh dấu đã học), luyện thi (chọn chương, open/closed book, số câu, ngôn ngữ, bấm giờ, ôn phần yếu), công cụ (3 máy tính + mô hình 3D), tra cứu (tìm toàn văn + từ điển thuật ngữ), hồ sơ (tên/email lưu trên máy, tiến độ, ngày thi tự chọn, xuất/nhập/xoá dữ liệu), giới thiệu và miễn trừ.
- Chương mẫu **M2** (tốc độ ăn mòn, tuổi thọ còn lại, chu kỳ, phân cấp, ống mới, MAWP): 7 bài, 66 câu hỏi, đã qua vòng kiểm tra (xem `BAO_CAO_KIEM_TRA_M2.md`).
- Xuất bản tự động lên GitHub Pages qua GitHub Actions; tên miền riêng `api570.phateco.vn`.

## 2. Bảng BOK ↔ bài học ↔ trạng thái

| Chương | Nội dung | BOK | Trạng thái |
|---|---|---|---|
| **M0** | **Định hướng kỳ thi API ICP và cách học** | **Chung** | **Đã kiểm tra 2/2 bài, 34 câu** |
| M0.1 | Kỳ thi, BOK, Effectivity Sheet 2/2027–6/2027 | Chung | Đã kiểm tra |
| M0.2 | Lộ trình học, đóng/mở sách, dùng website, chiến lược phòng thi | Chung | Đã kiểm tra |
| **M1** | **API 570: phạm vi, định nghĩa, tổ chức, kế hoạch kiểm tra, RBI** | **IV** | **Đã kiểm tra, chờ duyệt** |
| M1.1 | Phạm vi áp dụng (§1) | IV | Đã kiểm tra |
| M1.2 | Thuật ngữ cốt lõi (§3) | IV | Đã kiểm tra |
| M1.3 | Tổ chức, trách nhiệm, chứng chỉ inspector (§4, Annex A) | IV | Đã kiểm tra |
| M1.4 | Kế hoạch kiểm tra và RBI (§5.1–5.3) | IV | Đã kiểm tra |
| **M2** | **Tốc độ ăn mòn, tuổi thọ còn lại, chu kỳ, MAWP** | **I · Tính toán** | **Đã kiểm tra, chờ duyệt** |
| M2.1 | Dữ liệu chiều dày (t_initial, t_previous, t_actual, t_required) | I.A | Đã kiểm tra |
| M2.2 | Tốc độ ăn mòn LT/ST, thống kê | I.A (a/b) | Đã kiểm tra |
| M2.3 | Tuổi thọ còn lại | I.A (c) | Đã kiểm tra |
| M2.4 | Chu kỳ kiểm tra (½ RL, Table 1) | I.A · IV | Đã kiểm tra |
| M2.5 | Phân cấp đường ống Class 1–4 | IV | Đã kiểm tra |
| M2.6 | Ống mới, đổi dịch vụ, ống thay thế | I.A | Đã kiểm tra |
| M2.7 | MAWP của ống đã ăn mòn | I.C | Đã kiểm tra |
| **M3** | **Sửa chữa, cải tạo, rerating, hồ sơ, ống chôn ngầm** | **IV · V** | **Đã kiểm tra (4/4 bài, 60 câu)** |
| M3.1 | Sửa chữa và cải tạo (§8.1) | IV · V | Đã kiểm tra |
| M3.2 | Hàn sửa, hot tap, PWHT và phương án thay, thử áp sau sửa (§8.2) | II · IV | Đã kiểm tra |
| M3.3 | Rerating, hồ sơ, khuyến nghị, hoãn kiểm tra (§7.9–7.14, §8.3) | IV · V | Đã kiểm tra |
| M3.4 | Ống chôn ngầm (§9, Table 4) | IV · V | Đã kiểm tra |
| **M4** | **ASME B31.3** | **I · II · III** | **Đã kiểm tra (7/7 bài, 96 câu)** |
| M4.1 | Hệ số E<sub>j</sub>, E<sub>c</sub> (§302.3.3–302.3.4) | I | Đã kiểm tra |
| M4.2 | Chiều dày ống thẳng, tấm bịt cố định (§304.1, §304.5.3) | I | Đã kiểm tra |
| M4.3 | Thử kín thuỷ lực, khí nén, thay thế (§345) | I · III | Đã kiểm tra |
| M4.4 | Thử va đập, nhiệt độ thấp (§323.2.2, Table 323.2.2-2, 323.3.5-1) | I | Đã kiểm tra |
| M4.5 | Gia nhiệt trước, PWHT (§330, §331) | I · III | Đã kiểm tra |
| M4.6 | Giãn nở nhiệt (Appendix C, Table C-1C) | I | Đã kiểm tra |
| M4.7 | Phạm vi kiểm tra, lấy mẫu luỹ tiến, tiêu chí chấp nhận (§341) | I · III | Đã kiểm tra |
| **M5** | **ASME B16.5 mặt bích** | **I · V** | **Đã kiểm tra (3/3 bài, 52 câu)** |
| M5.1 | Phạm vi, vật liệu, ghi nhãn (§1, §4, §5, Table 1.1-1) | V | Đã kiểm tra |
| M5.2 | Định mức áp suất–nhiệt độ, class kinh tế, nhiệt độ tối đa (§2, Table 2-1.1C) | I | Đã kiểm tra |
| M5.3 | Kích thước, mặt làm kín, bu lông, thử áp (§6, §8, Tables 3C, 7C–11C) | I · V | Đã kiểm tra |
| **M6** | **ASME IX: soát WPS / PQR / WPQ** | **II** | **Đã kiểm tra (5/5 bài, 98 câu)** |
| M6.1 | Bộ ba WPS – PQR – WPQ, phạm vi đề, P-No./F-No./A-No. (QW-200, QW-422, QW-432) | II | Đã kiểm tra |
| M6.2 | Biến số WPS theo quá trình (QW-253–256, QW-406.1, QW-407.1) | II | Đã kiểm tra |
| M6.3 | PQR: phạm vi chiều dày, thử kéo, thử uốn (QW-451.1, QW-153, QW-163) | II | Đã kiểm tra |
| M6.4 | WPQ: biến của thợ, phạm vi, RT/UT, hạn 6 tháng (QW-300, QW-452, QW-461.9) | II | Đã kiểm tra |
| M6.5 | Bài tập soát một bộ WPS – PQR – WPQ có lỗi | II | Đã kiểm tra |
| **M7** | **API RP 577: kiểm tra hàn và luyện kim** | **II · V** | **Đã kiểm tra (6/6 bài, 127 câu)** |
| M7.1 | Quá trình hàn và ký hiệu que (§4, Annex A) | II | Đã kiểm tra |
| M7.2 | Vật liệu hàn, quy trình, thợ hàn (§5–§7) | II | Đã kiểm tra |
| M7.3 | Khuyết tật hàn và các phương pháp NDE (§8) | II · V | Đã kiểm tra |
| M7.4 | Công tác kiểm tra hàn trước, trong, sau (§9) | II | Đã kiểm tra |
| M7.5 | Luyện kim hàn, gia nhiệt, nhiệt luyện, độ cứng (§10) | II | Đã kiểm tra |
| M7.6 | Hàn trên thiết bị đang vận hành, CDW, an toàn (§11, §12) | II | Đã kiểm tra |
| **M8** | **ASME V: Article 1, 2, 6, 7, 9, 10, SE-797** | **III** | **Đã kiểm tra 4/6 bài, 152 câu** |
| M8.1 | Section V tổng quát và Article 1 | III | Đã kiểm tra |
| M8.2 | Article 2 RT (IQI Table T-276, Ug, độ đen, "B") | III | Đã kiểm tra |
| M8.3 | Article 6 PT và Phụ lục II, III | III | Đã kiểm tra |
| M8.4 | Article 7 MT (gông, que) | III | Đã kiểm tra |
| M8.5 | Article 9 VT và Article 10 thử kín (Phụ lục I) | III | Bản nháp: thiếu văn bản Article 10 |
| M8.6 | SE-797 đo dày siêu âm | III | Bản nháp: thiếu văn bản SE-797 |
| **M9** | **API RP 571: 15 cơ chế hư hỏng thuộc BOK** | **V** | **Đã kiểm tra 5/5 bài, 122 câu** |
| M9.1 | Định nghĩa §2; khí quyển 3.8, CUI 3.22, đất 3.57, galvanic 3.31 | V | Đã kiểm tra |
| M9.2 | Amine SCC 3.3, xút 3.14, caustic SCC 3.15, Cl SCC 3.17 | V | Đã kiểm tra |
| M9.3 | Nước nồi hơi 3.9, HCl 3.37, nước chua 3.58, MIC 3.45 | V | Đã kiểm tra |
| M9.4 | Xói mòn 3.27, mỏi cơ học 3.43, lưu hoá 3.61 | V | Đã kiểm tra |
| M9.5 | Bảng tổng hợp, bài tập nhận diện, máy tính `rp571-calc` | V | Đã kiểm tra |
| **M10** | **API RP 574-2024 (Addendum 1, 2025)** | **V** | **Đã kiểm tra 7/7 bài, 192 câu** |
| M10.1 | Thành phần đường ống §1, 4, 5, 6 | V | Đã kiểm tra |
| M10.2 | Lập kế hoạch kiểm tra §7.1–7.3, 7.6–7.9 | V | Đã kiểm tra |
| M10.3 | Hư hỏng theo vị trí §7.4 (điểm trộn Table 2, ống chôn, Wenner) | V | Đã kiểm tra |
| M10.4 | Cơ chế hư hỏng cụ thể §7.5, Table 3 | V | Đã kiểm tra |
| M10.5 | Tần suất §8, an toàn §9, kiểm ngoài/trong/bộ phận §10.1–10.3, Table 4 | V | Đã kiểm tra |
| M10.6 | Đo dày, tmin, phương pháp khác §10.4–10.7, Annex D | V | Đã kiểm tra |
| M10.7 | Kết quả, sửa chữa, thử áp, hồ sơ §11–14, Annex A, C | V | Đã kiểm tra |
| **M11** | **API RP 576-2024 (§5, 6.1–6.5, §7) và RP 578-2023** | **V** | **Đã kiểm tra 5/5 bài, 172 câu** |
| M11.1 | RP 576 §5 nguyên nhân PRD hoạt động sai (bối cảnh §4) | V | Đã kiểm tra |
| M11.2 | RP 576 6.1–6.4.2 trách nhiệm, lịch sử, kiểm đang chạy | V | Đã kiểm tra |
| M11.3 | RP 576 6.4.3–6.5, §7 thử tại chỗ, đại tu, "như nhận", hồ sơ; máy tính `rp576-calc` | V | Đã kiểm tra |
| M11.4 | RP 578 §1–5 chương trình MVP, retro-PMI, bảo dưỡng | V | Đã kiểm tra |
| M11.5 | RP 578 §6–9, Annex A phương pháp PMI, đánh giá, hồ sơ, thống kê | V | Đã kiểm tra |
| **M12** | **ASME PCC-2–2022 (12 Article thuộc BOK)** | **V** | **Đã kiểm tra 6/6 bài, 149 câu** |
| M12.1 | Art. 101 giới thiệu, Art. 201 tấm chèn | V | Đã kiểm tra |
| M12.2 | Art. 206 ống bọc, Art. 212 miếng vá hàn góc; máy tính `pcc2-calc` | V | Đã kiểm tra |
| M12.3 | Art. 209 thay PWHT, Art. 211 đắp hàn/lớp phủ, Art. 304 đào bỏ khuyết tật | V | Đã kiểm tra |
| M12.4 | Art. 210 hàn khi đang vận hành | V | Đã kiểm tra |
| M12.5 | Art. 305 sửa mặt bích, Art. 306 kẹp cơ khí | V | Đã kiểm tra |
| M12.6 | Art. 501 thử áp, thử kín; Art. 502 NDE thay thử áp | V | Đã kiểm tra |
| M13 | Ôn tổng hợp và thi thử | Toàn bộ | Kế hoạch |

## 3. Phiên bản tiêu chuẩn đã dùng
Theo quyết định của anh Dũng (09/12/2026): dùng các bản mới hơn đang có trong thư mục (API 570 kèm Addendum 1 10/2025; ASME IX 2025; ASME V 2023 (đúng bản thi, anh bổ sung 10/12, đã đối chiếu 2025); B16.5 2020 (đúng bản thi); RP 577 2025) thay cho bản Effectivity Sheet 2027 yêu cầu. Mỗi bài ghi phiên bản đã dùng.

## 4. Xuất bản
- **GitHub Pages (đang dùng):** đẩy lên `main` là tự dựng và xuất bản.
- **Việc anh Dũng cần làm:** ở trang quản lý DNS của phateco.vn, thêm bản ghi `CNAME`, tên `api570`, giá trị `nguyenducdungvn.github.io`. Sau đó vào GitHub → Settings → Pages, ô **Custom domain** điền `api570.phateco.vn`, bấm Save (với cách xuất bản bằng Actions, file CNAME không tự áp dụng). Khi DNS chạy (vài phút đến vài giờ), bật "Enforce HTTPS".
- Trong lúc chờ tên miền, trang chạy tại https://nguyenducdungvn.github.io/API570/ (mọi đường dẫn đã là tương đối nên chạy được ở cả hai nơi).
- **Cloudflare Pages (tuỳ chọn, nếu muốn chuyển):** đăng nhập Cloudflare bằng nddzungx@gmail.com → Workers & Pages → Create → Pages → Connect to Git → chọn kho API570 → Build command `npm run build`, Output `dist` → Deploy. Sau đó thêm tên miền tuỳ chỉnh `api570.phateco.vn` và đổi CNAME sang địa chỉ `*.pages.dev` Cloudflare cấp. Cloudflare tự kéo mã từ GitHub nên không cần tải lên từ máy.

## 5. Việc tiếp theo

**Cập nhật 09/12 (Đợt 2):** xong M1 (4 bài, 50 câu, xem `BAO_CAO_KIEM_TRA_M1.md`). Đang làm M4 (ASME B31.3): xong M4.1–M4.3 (46 câu, máy tính B31.3 ở trang Tính toán). Sau đó xong M4.4–M4.7 (tổng M4: 7 bài, 96 câu, xem `BAO_CAO_KIEM_TRA_M4.md`, còn 4 hộp "cần kiểm chứng" cần soát với PDF). Xong M5 (B16.5: 3 bài, 52 câu, máy tính định mức mặt bích; xem `BAO_CAO_KIEM_TRA_M5.md`; lưu ý thư mục chỉ có B16.5-2025, kỳ thi dùng 2020, khác ở §2.6 thử hệ thống 1,6× và một số định mức). Xong M3 (API 570 §7.9–7.14, §8, §9: 4 bài, 60 câu, xem `BAO_CAO_KIEM_TRA_M3.md`). Đã có B16.5-2020 trong thư mục: M5 đã đối chiếu và sửa theo bản 2020. Tiếp theo: M6 (ASME IX), M7 (RP 577), M8 (ASME V), M9–M12, M0. Lưu ý: pneumatic test bản 2024 có giới hạn trên 1,33P; BOK gọi bảng E là A-1A/A-1B, bản 2024 là A-2/A-3.

1. Anh Dũng duyệt M2 (nội dung, giọng văn bản dân dã, giao diện) → chốt mẫu.
2. Làm M1 và M4 (nền tảng API 570 + B31.3), rồi M5–M12 theo kế hoạch, mỗi chương qua vòng 3 vai.
3. M13: đề thi thử đầy đủ (170 câu, tỉ lệ open/closed book như đề thật).
4. Bổ sung mô phỏng 2D/3D cho từng chương (mặt bích, ảnh RT, mối hàn, van an toàn).
5. Nếu tìm được bộ MSTS 570: dùng làm tham khảo đối chiếu phạm vi kiến thức (không sao chép).

## 6. Ghi chú kỹ thuật
- Dựng: `npm ci && npm run build`; kiểm: `npm run check`.
- Dữ liệu học viên chỉ lưu trên trình duyệt (localStorage: `profile`, `done`, `last`, `examdate`, `qstats`, `pv`). Không có máy chủ, không thu thập dữ liệu.
- Tài liệu tiêu chuẩn và bản trích chỉ nằm trên máy anh (D:\Cong-viec\02_Dao-tao-API\_md), không bao giờ đưa vào kho.

**Cập nhật 10/12:** xong M6 (ASME IX-2025: 5 bài, 98 câu, máy tính `ix-calc` phạm vi PQR/WPQ; xem `BAO_CAO_KIEM_TRA_M6.md`). Đề 2027 dùng ASME IX 2023, bài ghi rõ điểm cần đối chiếu. Tiếp theo: M7 (RP 577), M8 (ASME V), M9–M12, M0.

**Cập nhật 10/12 (M7):** xong M7 (API RP 577-2025: 6 bài, 127 câu, máy tính `rp577-calc` gồm CE, IQI, hot tap, độ cứng Table 11; xem `BAO_CAO_KIEM_TRA_M7.md`). Đề 2027 dùng RP 577 bản 2020. Tiếp theo: M8 (ASME V), M9–M12, M0.

**Cập nhật 10/12 (M8):** xong M8 (ASME V-2025: 6 bài, 152 câu, máy tính `asmev-calc`; xem `BAO_CAO_KIEM_TRA_M8.md`). Bản ASME V trong thư mục thiếu thân Article 10 và SE-797 nên M8.5, M8.6 để bản nháp, cần anh bổ sung tài liệu. Tiếp theo: M9 (RP 571), M10–M12, M0.


**Cập nhật 10/12 (M9):** xong M9 (API RP 571-2020: 5 bài, 122 câu, máy tính `rp571-calc` gợi ý cơ chế theo vật liệu, nhiệt độ, môi trường; xem `BAO_CAO_KIEM_TRA_M9.md`). Chỉ dạy Section 2 và 15 cơ chế BOK liệt kê. Tiếp theo: M10 (RP 574), M11 (RP 576, RP 578), M12 (PCC-2), M0.

**Cập nhật 10/12 (M10):** xong M10 (API RP 574-2024 kèm Addendum 1/2025: 7 bài, 192 câu, máy tính `rp574-calc` 6 chế độ: tmin ống theo Annex D, tmin van, điện trở suất đất Wenner, điểm trộn Table 2, phạm vi CUI Table 4, hiệu chỉnh UT nhiệt độ/doubling; xem `BAO_CAO_KIEM_TRA_M10.md`). Tiếp theo: M11 (RP 576, RP 578), M12 (PCC-2), M0.

**Cập nhật 10/12 (M11):** xong M11 (RP 576-2024 phần thi §5, 6.1–6.5, §7 và RP 578-2023: 5 bài, 172 câu, máy tính `rp576-calc`; xem `BAO_CAO_KIEM_TRA_M11.md`). Tiếp theo: M12 (PCC-2), M0.

**Cập nhật 10/12 (M12):** xong M12 (ASME PCC-2–2022: 6 bài phủ 12 Article BOK, 149 câu, máy tính `pcc2-calc` 6 chế độ; xem `BAO_CAO_KIEM_TRA_M12.md`). Bản PCC-2 trong thư mục đúng bản Effectivity 2027. Tiếp theo: M0 (định hướng kỳ thi), M13 (thi thử).

**Cập nhật 10/12 (M0):** xong M0 (2 bài, 34 câu; xem `BAO_CAO_KIEM_TRA_M0.md`). Số liệu cấu trúc đề, điều kiện dự thi lấy từ khung chương trình PHATECO, cần kiểm chứng với Candidate Handbook trên api.org/ICP. Đã xong M0–M12 (67 bài, 1 370 câu). Còn lại: M13 (ôn tổng hợp, đề thi thử 170 câu); bổ sung ASME V Article 10 và SE-797 cho M8.5, M8.6.

**Cập nhật 10/12 (chiều): ASME V 2023 và M13, chương trình đủ M0–M13.**
- Anh bổ sung ASME V 2023 (1007 trang) và 2025 (1125 trang); đã chuyển sang Markdown (`_md/API 570 - Piping Inspector/ASME Sec V ... 2023.pdf.md`, `...2025.pdf.md`), thêm vào `_md/_MUC_LUC.md`, thư viện `E:\0_KhoKienThuc\Thu-vien-API` (ASME V nay lấy bản 2023 làm chính, dựng lại chỉ mục, ghi nhật ký).
- M8 soát lại theo bản 2023: viết lại M8.5 phần Article 10 + Phụ lục I và toàn bộ M8.6 SE-797; M8.1–M8.4 giá trị giống 2025 (khác năm SNT-TC-1A/CP-189; T-940 chỉ có ở 2025). 166 câu, bỏ hết cờ kiểm chứng. Xem lần soát 2 trong `BAO_CAO_KIEM_TRA_M8.md`.
- M13 xong: 2 bài (ôn đóng sách, bản đồ tra cứu mở sách + thi thử), 41 câu, đề thi thử 170 câu/50 câu ở trang Luyện thi. Xem `BAO_CAO_KIEM_TRA_M13.md`.
- Sửa lỗi thống kê câu sai không lưu (quiz.js).
- Tổng: 69 bài, 1 425 câu, 14 chương đều `reviewed`.
- **Tài liệu còn thiếu so với Effectivity Sheet 2027:** ASME IX bản 2023 (đang dùng 2025, M6 còn hộp kiểm chứng), API RP 577 3rd Ed. 2020 (đang dùng 2025, M7 còn hộp kiểm chứng), API Candidate Handbook mới nhất (để chốt cấu trúc đề, điểm, thời gian). Các hộp kiểm chứng còn lại khác: M3.1 (ký hiệu căn bị mất khi chuyển MD), M4 (tên bảng E theo BOK), M9 (đối chiếu bảng dạng ảnh RP 571).

## Phiên 10/12/2026 (chiều)

- **Cấu trúc đề chung API 570/510/653** (xem `CAU_TRUC_DE_THI_API.md`): 170 câu = 110 đóng sách 2,75 giờ + nghỉ trưa tối đa 45 phút (tính từ lúc nộp phần 1; vào sớm được, giờ nghỉ thừa không cộng vào giờ làm bài) + 60 mở sách 3,75 giờ. Cập nhật M0, M13 và `cert.json` → `mock`.
- **Thi thử viết lại** (`src/assets/mock.js`): chế độ Luyện tập (nghỉ thoải mái, bấm giờ tuỳ chọn) và Thi thật (đúng giờ, đồng hồ đếm ngược nổi); mỗi màn một câu, bỏ qua, cắm cờ, danh sách lọc câu chưa làm/cắm cờ; phải làm đủ mới nộp, xác nhận cuối nêu số câu cắm cờ; hết giờ tự nộp; lưu trạng thái để mở lại trang làm tiếp.
- **M6 → ASME IX-2023, M7 → API RP 577 3rd Ed. 2020** (anh đã bổ sung đúng bản thi). Hết hộp kiểm chứng ở M6, M7; xem lần soát 2 trong `BAO_CAO_KIEM_TRA_M6.md`, `BAO_CAO_KIEM_TRA_M7.md`.
- Văn phong: không ghi "anh Dũng đã xác nhận" trong nội dung.
- **Kho tri thức:** chuyển IX 2023, RP 577 2020, API 570 Course Notes và toàn bộ tài liệu API 936 (khoảng 1 650 file) sang `_md`; `_MUC_LUC.md` 1 634 file; Thu-vien-API thêm 4 dòng code API 936.
- **Còn thiếu:** API Candidate Handbook (cấu trúc đề đã chốt theo thông tin anh đưa, nên không còn gấp); MSTS 570.
- **Việc tiếp:** dựng web API 936 hoặc 510/653 trên cùng khung khi anh chọn.
