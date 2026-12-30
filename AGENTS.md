# Repository Guidelines

## Project Structure & Module Organization

This repository hosts aiagent.vn, a Vietnamese static website published through GitHub Pages.

- `content/*.html`: article sources with `key: value` metadata, a blank line, then HTML.
- `scripts/build.py`: article templates, article ordering (`ORDER`), index, sitemap, and robots generation.
- `scripts/diagrams.py`: reusable inline SVG diagrams referenced as `{{fig:name|Caption}}`.
- `scripts/og_images.py`: social sharing image generator.
- `dist/`: published website, including generated article directories and `og/` images. Edit the homepage (`dist/index.html`) and shared assets (`dist/assets/`) directly.
- `.github/workflows/pages.yml`: deploys `dist/` on pushes to `main`; it does not run the generators.

## Build, Test, and Development Commands

Run commands from the repository root with Python 3:

- `python3 scripts/build.py`: regenerate articles, `/bai-viet/`, `sitemap.xml`, and `robots.txt`. Uses the Python standard library.
- `python3 scripts/og_images.py`: regenerate 1200×630 PNG sharing images after adding articles or changing titles. Requires Google Chrome at the macOS path defined in the script and network access for web fonts.
- `python3 -m http.server 8000 --directory dist`: preview at `http://localhost:8000`.
- `git diff --check`: check whitespace before committing.

Commit regenerated output alongside its source changes.

## Coding Style & Naming Conventions

Use four-space indentation, `snake_case` Python functions, and uppercase module constants. Follow existing HTML/CSS formatting; no formatter or linter is configured.

Use lowercase, hyphen-separated article filenames and slugs, such as `ai-agent-la-gi-khac-chatbot-the-nao`. Keep filenames, metadata slugs, and `ORDER` entries aligned. Preserve Vietnamese text and UTF-8 encoding. Give article sections stable `<h2 id="...">` anchors for the generated table of contents.

## Testing Guidelines

There is no automated test suite or coverage threshold. For content or generator changes, run the build; it rejects mismatches between `ORDER` and article slugs. Preview affected pages at desktop and mobile widths. Check navigation, diagrams, tables, metadata, and sharing images. Review generated diffs for unrelated changes.

## Commit & Pull Request Guidelines

Follow history with short, imperative subjects such as `Add ...`, `Fix ...`, or `Refine ...`. Keep commits focused. PRs should describe the change, list validation performed, link related issues when applicable, and include screenshots for visual changes.

## Agent-Specific Instructions

Các quy tắc dưới đây áp dụng cho toàn bộ workspace `/Users/phuongphan/GitHub/aiagent`, bao gồm mọi thư mục con và mọi tác nhân làm việc trong workspace. Khi chỉ dẫn khác yêu cầu tự động tham vấn `advisor`, vẫn phải xin ý kiến Ông chủ theo quy tắc này trước khi gọi.

Trước mỗi lần tham vấn `advisor`, nêu rõ với Ông chủ vấn đề đang gặp khó khăn, những cách đã thử và lý do cần cố vấn; hỏi Ông chủ có muốn tham vấn hay không. Chỉ gọi `advisor` sau khi Ông chủ đồng ý cho lần tham vấn đó. Quy tắc này thay thế yêu cầu tự động tham vấn trước khi chốt kế hoạch, khi lỗi lặp lại hoặc trước khi tuyên bố hoàn thành.
