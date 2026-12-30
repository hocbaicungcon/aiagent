# Rà soát Search Console và bổ sung nội dung ngày 30/12/2026

## Nguồn và giới hạn

Nguồn: tệp nén `aiagent.vn-Performance-on-Search-2026-12-30.zip` (7 file CSV: `Chart.csv`, `Queries.csv`, `Pages.csv`, `Countries.csv`, `Devices.csv`, `Search appearance.csv`, `Filters.csv`). Bộ lọc `Search type: Web (text-based)`, `Date: Last 3 months`. `Chart.csv` bao phủ 29/09–28/12/2026 (91 ngày) với tổng 334 lượt nhấp, 8.474 lượt hiển thị, CTR tính lại 3,94%. `Queries.csv` có 246 truy vấn; `Pages.csv` có 42 URL (bao gồm URL phân mảnh `#...`). Các bảng là tổng hợp riêng, không có bảng chéo truy vấn–URL nên việc ghép truy vấn với từng bài là suy luận biên tập.

`Countries.csv` ghi nhận Việt Nam chiếm 328/334 lượt nhấp và 8.177/8.474 lượt hiển thị (CTR 4,01%, vị trí trung bình 7,95). `Devices.csv` ghi nhận Desktop 213 nhấp / 5.513 hiển thị (CTR 3,86%, vị trí 9,77) và Mobile 120 nhấp / 2.933 hiển thị (CTR 4,09%, vị trí 6,32). `Search appearance.csv` không có dòng dữ liệu.

## Phát hiện chính

| Dữ liệu | Nhận định và hành động |
| --- | --- |
| `https://aiagent.vn/ai-prompt-them-chat-lieu-cho-hinh-anh/`: 1 nhấp, 9 hiển thị, CTR 11,11%, vị trí 5,67 | Trước đó URL này đang redirect về bài 50 phong cách. Nâng cấp thành bài viết chuẩn SEO độc lập tại đúng slug với công thức 5 lớp, bảng từ khóa Việt–Anh, 4 mẫu prompt và sơ đồ `chat-lieu-anh`. |
| `https://aiagent.vn/thiet-ke-he-thong-multi-agent-phoi-hop-nhieu-tac-nhan/` (1 nhấp, 37 hiển thị, vị trí 5,92) và `https://aiagent.vn/xay-dung-ai-agent-ban-hang-cskh-bang-dify/` (29 hiển thị, vị trí 5,66) | Cả hai URL đã có bài đầy đủ trên `origin/main` từ commit `5100a68`; giữ nguyên và đồng bộ vào bản build hiện tại (tổng 30 bài viết). |
| `https://aiagent.vn/ai-agent-la-gi-khac-chatbot-the-nao/`: 1 nhấp, 153 hiển thị, CTR 0,65%, vị trí 13,98; nhiều truy vấn như `ai agent khác gì so với chatbot truyền thống cho một ví dụ minh họa`, `tao cycle của ai agent gồm những bước nào`, `agentic ai là gì` | Bổ sung ví dụ minh họa song song cụ thể, thuật ngữ chu trình TAO (Thought – Action – Observation) / ReAct, FAQ về Agentic AI và liên kết sang bài Multi-Agent. |
| `https://aiagent.vn/prompt-phuc-che-anh-cu-bang-chatgpt/`: 54 nhấp, 1.644 hiển thị, CTR 3,28%, vị trí 5,60; nhiều biến thể `câu lệnh phục hồi ảnh cũ chatgpt`, `prompt khôi phục ảnh cũ` | Bổ sung từ khóa `prompt khôi phục ảnh cũ`, cập nhật `updated: 2026-12-30` và nối liên kết sang bài thêm chất liệu ảnh (giữ nguyên công cụ ghép prompt tương tác). |
| `8i8gent.com`: 463 hiển thị, 0 nhấp; `ai agent congnghe.it.com`: 94 hiển thị, 0 nhấp | Truy vấn chứa tên miền khác; tiếp tục bỏ qua, không tạo nội dung nhắm các từ khóa này. |
| `http://aiagent.vn/`: 50 nhấp, 1.304 hiển thị (so với HTTPS: 174 nhấp, 4.221 hiển thị) | Vẫn còn lượng hiển thị ở giao thức HTTP; cần kiểm tra lại cấu hình Enforce HTTPS trên GitHub Pages / DNS khi rà kỹ thuật. |

## Nội dung đã thực hiện

- Thêm sơ đồ SVG `chat-lieu-anh` trong `scripts/diagrams.py`.
- Bổ sung bài viết độc lập `content/ai-prompt-them-chat-lieu-cho-hinh-anh.html`, thêm vào `ORDER` và `CLUSTERS["visual"]` trong `scripts/build.py`, đồng thời gỡ khỏi `REDIRECTS`.
- Cập nhật tối ưu SEO 2 bài hiện có (`ai-agent-la-gi-khac-chatbot-the-nao.html` và `prompt-phuc-che-anh-cu-bang-chatgpt.html`), giữ nguyên `published: 2026-10-22` và đặt `updated: 2026-12-30`.
- Cập nhật `SITE_UPDATED = "2026-12-30"` trong `scripts/build.py`, chạy lại `scripts/build.py` (30 bài viết) và `scripts/og_images.py`.

## Theo dõi sau khi triển khai

Sau khi push lên `main` để GitHub Pages triển khai `dist/`:
1. Kiểm tra lại trong Google Search Console: gửi lại `sitemap.xml` và dùng URL Inspection yêu cầu lập chỉ mục cho `/ai-prompt-them-chat-lieu-cho-hinh-anh/` cùng 2 bài vừa cập nhật.
2. Theo dõi sau 28 ngày đối chiếu: CTR và vị trí của cụm `ai agent khác chatbot`, cụm phục chế ảnh cũ và bài thêm chất liệu cho hình ảnh.
3. Rà riêng cấu hình HTTPS Enforce cho domain `aiagent.vn` để gom tín hiệu từ `http://aiagent.vn/` về `https://aiagent.vn/`.
