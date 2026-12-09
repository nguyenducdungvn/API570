# API Inspector Training — PHATECO

Website tự học luyện thi chứng chỉ Kiểm tra viên API, bắt đầu với **API 570 (đường ống đang vận hành)**. Khung dùng chung để sau này thêm API 510, 653, 1169, 936 chỉ bằng nội dung và cấu hình.

Trang: https://api570.phateco.vn

> **Miễn trừ:** Đây là tài liệu học tập do PHATECO biên soạn, diễn giải lại theo cách hiểu của người biên soạn. Không phải tài liệu của API hay ASME, không thay thế tiêu chuẩn gốc. Không chứa văn bản tiêu chuẩn; mọi câu hỏi đều tự soạn.

## Chạy trên máy

```bash
npm ci
npm run build   # sinh dist/ và chỉ mục tìm kiếm Pagefind
npm run check   # kiểm tra ngân hàng câu hỏi, liên kết, mã hoá, file cấm
npm run serve   # xem tại http://localhost:4321
```

Cần Node 20+.

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `content/site.json` | Tên trang, danh sách chứng chỉ |
| `content/certs/<cert>/cert.json` | Chương, BOK, phiên bản tiêu chuẩn đã dùng |
| `content/certs/<cert>/lessons/<Mx>/*.md` | Bài học, mỗi bài 3 bản: `::: dd` (VI dân dã), `::: cm` (VI chuẩn mực), `::: en` |
| `content/certs/<cert>/questions/<Mx>.json` | Ngân hàng câu hỏi theo chương |
| `scripts/` | Bộ dựng trang (`build.mjs`, `templates.mjs`), kiểm tra (`check.mjs`), sinh câu hỏi (`gen_*.py`) |
| `src/assets/` | CSS, JS: đổi phiên bản nội dung, trắc nghiệm, máy tính, mô hình 3D |
| `docs/` | Bàn giao, hướng dẫn thêm chứng chỉ, tiêu chí nghiệm thu, báo cáo kiểm tra |

## Xuất bản

Đẩy lên nhánh `main` thì GitHub Actions dựng và xuất bản lên GitHub Pages (`.github/workflows/pages.yml`). Tên miền riêng nằm ở `src/public/CNAME`. Xem `docs/BAN_GIAO.md` mục Xuất bản.

## Quy tắc

- Tuyệt đối không đưa file tiêu chuẩn (PDF/DOC/DOCX) hay bản chuyển Markdown của chúng vào kho. `npm run check` sẽ báo lỗi nếu thấy.
- Mỗi bài ghi rõ tiêu chuẩn, điều khoản, phiên bản và ngày cập nhật. Điểm chưa chắc đánh dấu "cần kiểm chứng".
