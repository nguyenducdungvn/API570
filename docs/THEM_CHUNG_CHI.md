# Hướng dẫn thêm một chứng chỉ mới (ví dụ API 510)

Khung trang không cần sửa mã. Chỉ thêm nội dung và cấu hình.

1. **Khai báo chứng chỉ** trong `content/site.json`: đổi `status` của mục (ví dụ `api510`) từ `soon` sang `open`.
2. **Tạo `content/certs/api510/cert.json`** theo mẫu của `api570/cert.json`:
   - `title`, `intro_vi`, `bokSource` (Body of Knowledge và Effectivity Sheet dùng làm khung),
   - `editionsUsed` (danh sách tiêu chuẩn và phiên bản thực dùng), `editionNote_vi` (ghi chú lệch phiên bản),
   - `chapters`: mỗi chương có `id` (M0, M1…), `title_vi`, `title_en`, `bok`, `status` (`planned` → `draft` → `reviewed` → `approved`).
3. **Viết bài** tại `content/certs/api510/lessons/<Mx>/NN-ten-bai.md`. Đầu bài (frontmatter) gồm:
   ```
   ---
   id: M2.1
   title_vi: ...
   title_en: ...
   bok: I.A
   status: draft
   updated: 2026-12-09
   refs: API 510, 11th Ed., §7.1 | ...        (ngăn cách bằng " | ")
   objectives_vi: ... | ...
   objectives_en: ... | ...
   terms: tiếng Việt = English | ...
   ---
   ```
   Thân bài có ba khối `::: dd`, `::: cm`, `::: en`, mỗi khối đóng bằng `:::`. Cùng số liệu ở cả ba bản.
   Có thể dùng: `<div class="f">` (công thức), `<div class="tip">`, `<div class="trap">` (bẫy hay gặp), `<div class="verify">` (cần kiểm chứng), và mô phỏng `<div class="sim" data-sim="cr-calc|cr-chart|mawp-calc|circuit-3d"></div>`.
4. **Câu hỏi** tại `content/certs/api510/questions/<Mx>.json`, mảng các đối tượng:
   `id, lesson, type (single|multi), book (open|closed), bok, topic, diff (1–3), stem, stem_vi, options[4], options_vi[4], answer[], explain_vi, ref, verify (true/false)`.
   Câu tính toán nên sinh bằng script (xem `scripts/gen_m2.py`) để số liệu luôn đúng. Đáp án đúng xoay đều A–D.
5. **Chạy** `npm run build && npm run check`. Sửa hết lỗi rồi mới đẩy lên.
6. **Tên miền**: tạo kho riêng (ví dụ `API510`) bằng cách sao khung này, sửa `src/public/CNAME` thành `api510.phateco.vn`, thêm bản ghi DNS CNAME như API 570. Hoặc giữ một kho chung và dùng đường dẫn `/api510/`.
7. **Vòng 3 vai**: chủ trì giao chương → triển khai viết bài + câu hỏi → kiểm tra đối chiếu nguồn, trả danh sách lỗi → sửa tới khi đạt (xem `TIEU_CHI_NGHIEM_THU.md`). Cập nhật `BAN_GIAO.md` sau mỗi phiên.
