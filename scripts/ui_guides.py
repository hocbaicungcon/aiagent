#!/usr/bin/env python3
"""Sinh 17 ảnh hướng dẫn giao diện ứng dụng có mũi tên đánh số (1200x720) tại dist/images/guides/*.png.

Chạy: python3 scripts/ui_guides.py
"""
import html
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

OUT = build.DIST / "images" / "guides"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
e = html.escape

BASE_CSS = """
*{box-sizing:border-box}
body{margin:0;width:1200px;height:720px;background:#eef3fb;font-family:'DM Sans',sans-serif;color:#14202f;position:relative;overflow:hidden}
.win{position:absolute;left:36px;top:84px;width:1128px;height:546px;border-radius:16px;overflow:hidden;border:1px solid #cbd7ea;box-shadow:0 18px 46px rgba(15,32,54,.14);display:flex;flex-direction:column;background:#fff}
.win.dark{background:#0f172a;color:#e2e8f0;border-color:#26344d}
.titlebar{height:38px;background:#f4f7fc;border-bottom:1px solid #dde6f3;display:flex;align-items:center;padding:0 14px;gap:8px;font-size:12px;font-weight:700;color:#475569;flex:0 0 auto}
.win.dark .titlebar{background:#162033;border-bottom-color:#26344d;color:#cbd5e1}
.dots{display:flex;gap:6px;margin-right:8px}.dots i{width:10px;height:10px;border-radius:50%;display:block;background:#cbd5e1}.dots i:nth-child(1){background:#f87171}.dots i:nth-child(2){background:#fbbf24}.dots i:nth-child(3){background:#34d399}
.urlpill{background:#fff;border:1px solid #dce5f2;border-radius:999px;padding:3px 12px;font-size:11px;font-weight:600;color:#334155}
.win.dark .urlpill{background:#0b1220;border-color:#293852;color:#94a3b8}
.body{flex:1;display:flex;min-height:0}
.sb{width:236px;background:#f8fafd;border-right:1px solid #e2e8f0;padding:14px 12px;display:flex;flex-direction:column;gap:8px;flex:0 0 auto}
.win.dark .sb{background:#111b2e;border-right-color:#24324a}
.sb-item{padding:8px 10px;border-radius:9px;font-size:12.5px;font-weight:600;color:#334155;display:flex;align-items:center;justify-content:space-between}
.win.dark .sb-item{color:#cbd5e1}
.sb-item.act{background:#dbeafe;color:#1d4ed8}
.win.dark .sb-item.act{background:#1e3a8a;color:#dbeafe}
.sb-lbl{font-size:10.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#64748b;margin:6px 4px 2px}
.main{flex:1;display:flex;flex-direction:column;padding:16px 20px;gap:12px;min-width:0;position:relative}
.split{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:14px;min-height:0}
.panel{border:1px solid #dbe4f0;border-radius:12px;background:#fafcff;padding:12px 14px;display:flex;flex-direction:column;gap:8px;overflow:hidden}
.win.dark .panel{background:#131f35;border-color:#273652}
.panel-h{font-family:Manrope,sans-serif;font-size:13px;font-weight:800;display:flex;justify-content:space-between;align-items:center}
.msg{background:#f1f5f9;border-radius:11px;padding:10px 12px;font-size:12.5px;line-height:1.5;color:#1e293b}
.msg.u{background:#e0ecff;color:#0f2036;align-self:flex-end;max-width:82%}
.win.dark .msg{background:#1b2942;color:#e2e8f0}
.win.dark .msg.u{background:#1d4ed8;color:#fff}
.inputbox{margin-top:auto;border:1.5px solid #93c5fd;border-radius:13px;background:#fff;padding:10px 12px;display:flex;flex-direction:column;gap:8px}
.win.dark .inputbox{background:#0d1626;border-color:#3b82f6}
.promptline{font-size:12.5px;color:#0f172a;font-weight:500}
.win.dark .promptline{color:#e2e8f0}
.toolbar{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.chip{display:inline-flex;align-items:center;gap:5px;padding:5px 10px;border-radius:999px;font-size:11.5px;font-weight:700;background:#f1f5f9;color:#334155;border:1px solid #dce5f2}
.chip.hi{background:#dbeafe;color:#1d4ed8;border-color:#93c5fd}
.chip.darkhi{background:#1e3a8a;color:#bfdbfe;border-color:#3b82f6}
.btn{display:inline-flex;align-items:center;gap:6px;padding:6px 12px;border-radius:8px;font-size:12px;font-weight:700;background:#1d4ed8;color:#fff}
.btn.sec{background:#e2e8f0;color:#1e293b}
.win.dark .btn.sec{background:#24334d;color:#e2e8f0}
.code{font-family:ui-monospace,Menlo,monospace;font-size:12px;line-height:1.55;white-space:pre-wrap}
.diff-add{background:rgba(34,197,94,.16);color:#86efac;padding:2px 6px;border-radius:4px;display:block}
.diff-del{background:rgba(239,68,68,.16);color:#fca5a5;padding:2px 6px;border-radius:4px;display:block}
.node-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;align-items:center;height:100%;padding:24px 10px}
.node{background:#fff;border:1.5px solid #93c5fd;border-radius:13px;padding:14px 12px;box-shadow:0 8px 20px rgba(15,32,54,.06)}
.win.dark .node{background:#16233b;border-color:#3b82f6}
.node strong{display:block;font-family:Manrope,sans-serif;font-size:13px;margin-bottom:4px}
.node small{font-size:11.5px;color:#64748b;display:block;line-height:1.4}
.win.dark .node small{color:#94a3b8}
/* Callout pills placed cleanly in top/bottom margins */
.badge{position:absolute;height:52px;background:#fff;border:2px solid #e11d48;border-radius:12px;padding:6px 12px;display:flex;align-items:center;gap:10px;box-shadow:0 8px 20px rgba(225,29,72,.14);z-index:20}
.badge .n{width:28px;height:28px;border-radius:50%;background:#e11d48;color:#fff;font:800 14px Manrope,sans-serif;display:grid;place-items:center;flex:0 0 auto}
.badge .txt strong{display:block;font:800 13px/1.2 Manrope,sans-serif;color:#0f172a}
.badge .txt small{display:block;font-size:11.5px;color:#475569;margin-top:2px}
svg.ov{position:absolute;inset:0;width:1200px;height:720px;pointer-events:none;z-index:15}
"""


def render_calls(calls):
    """Mỗi callout là dict: pos=('top-left'|'top-right'|'bot-left'|'bot-right'), num, title, sub, tx, ty."""
    slots = {
        "top-left": (36, 16, 540, 290, 68),
        "top-right": (624, 16, 540, 894, 68),
        "bot-left": (36, 652, 540, 290, 652),
        "bot-right": (624, 652, 540, 894, 652),
    }
    badges = []
    paths = []
    for c in calls:
        bx, by, bw, sx, sy = slots[c["pos"]]
        tx, ty = c["tx"], c["ty"]
        mid_y = (sy + ty) / 2
        badges.append(
            f'<div class="badge" style="left:{bx}px;top:{by}px;width:{bw}px">'
            f'<span class="n">{c["num"]}</span>'
            f'<span class="txt"><strong>{e(c["title"])}</strong><small>{e(c["sub"])}</small></span>'
            f"</div>"
        )
        paths.append(
            f'<path d="M{sx} {sy} C{sx} {mid_y:.0f}, {tx} {mid_y:.0f}, {tx} {ty}" '
            f'fill="none" stroke="#e11d48" stroke-width="3" marker-end="url(#arr)"/>'
            f'<circle cx="{tx}" cy="{ty}" r="11" fill="rgba(225,29,72,.16)" stroke="#e11d48" stroke-width="2.5"/>'
        )
    svg = (
        '<svg class="ov" viewBox="0 0 1200 720" xmlns="http://www.w3.org/2000/svg">'
        '<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M1 1L9 5L1 9z" fill="#e11d48"/></marker></defs>'
        + "".join(paths)
        + "</svg>"
    )
    return "".join(badges) + svg


def page_wrap(win_html, calls, dark=False):
    cls = "win dark" if dark else "win"
    return (
        '<!doctype html><meta charset="utf-8">'
        '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@700;800&display=swap" rel="stylesheet">'
        f"<style>{BASE_CSS}</style>"
        f'<div class="{cls}">{win_html}</div>'
        f"{render_calls(calls)}"
    )


def tbar(url, title):
    return f'<div class="titlebar"><span class="dots"><i></i><i></i><i></i></span><span class="urlpill">{e(url)}</span><span>{e(title)}</span></div>'


def s_gemini_overview():
    win = tbar("gemini.google.com", "Google Gemini") + """
    <div class="body">
      <div class="sb">
        <div class="btn" style="justify-content:center">+ Cuộc trò chuyện mới</div>
        <div class="sb-lbl">Gems</div>
        <div class="sb-item act">Khám phá Gems (Explore) <span>★</span></div>
        <div class="sb-item">Biên tập kỹ thuật <span>•</span></div>
        <div class="sb-lbl">Gần đây</div>
        <div class="sb-item">Khảo sát CRM 2026</div>
        <div class="sb-item">Tóm tắt họp tuần</div>
      </div>
      <div class="main">
        <div style="display:flex;justify-content:space-between;align-items:center">
          <div style="font:800 18px Manrope,sans-serif">Xin chào, bắt đầu nghiên cứu hôm nay</div>
          <div class="toolbar"><span class="chip hi">Workspace: Drive &amp; Gmail ĐÃ BẬT</span><span class="chip">Gemini Pro ▾</span></div>
        </div>
        <div class="msg">Kế hoạch nghiên cứu 4 bước: (1) So sánh 5 nền tảng CRM Việt Nam, (2) Kiểm tra bảng giá mới nhất, (3) Tổng hợp phàn nàn phổ biến, (4) Xuất báo cáo kèm nguồn...</div>
        <div class="inputbox">
          <div class="promptline">@Google Drive Tóm tắt file Báo_gia_Q1.pdf và đối chiếu với thị trường hiện nay...</div>
          <div class="toolbar">
            <span class="chip">+ Tải tệp / @Drive</span>
            <span class="chip hi">Deep Research</span>
            <span class="chip hi">Canvas</span>
            <span class="btn" style="margin-left:auto">Gửi ↗</span>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Mục Khám phá Gems", "sub": "Tạo và lưu trợ lý riêng dùng lặp lại hằng ngày", "tx": 154, "ty": 212},
        {"pos": "top-right", "num": 2, "title": "Kết nối Workspace & Chọn mô hình", "sub": "Bật quyền đọc Drive, Gmail và chọn gói mô hình", "tx": 965, "ty": 156},
        {"pos": "bot-left", "num": 3, "title": "Đính kèm tệp bằng @Drive", "sub": "Gọi thẳng tài liệu Google Drive vào câu lệnh", "tx": 345, "ty": 530},
        {"pos": "bot-right", "num": 4, "title": "Bật Deep Research / Canvas", "sub": "Chọn nghiên cứu đa nguồn hoặc khung soạn song song", "tx": 495, "ty": 584},
    ]
    return page_wrap(win, calls)


def s_gemini_canvas():
    win = tbar("gemini.google.com/app", "Google Gemini · Canvas") + """
    <div class="body">
      <div class="main">
        <div class="split">
          <div class="panel">
            <div class="panel-h"><span>Hội thoại chỉnh sửa</span><span class="chip">Canvas Đang Bật</span></div>
            <div class="msg u">Bôi đen đoạn 2 và rút gọn thành 3 ý chính dễ hiểu hơn.</div>
            <div class="msg">Đã cập nhật trực tiếp phần được chọn trong khung Canvas bên phải mà không làm xáo trộn phần còn lại.</div>
            <div class="inputbox" style="margin-top:auto">
              <div class="promptline">Thêm biểu đồ cột so sánh chi phí trước và sau...</div>
              <div class="toolbar"><span class="chip">Độ dài</span><span class="chip">Giọng điệu</span><span class="btn" style="margin-left:auto">Cập nhật</span></div>
            </div>
          </div>
          <div class="panel" style="background:#fff">
            <div class="panel-h">
              <span>Công cụ tính ROI &amp; Báo cáo</span>
              <div class="toolbar"><span class="chip hi">Preview (Xem trước)</span><span class="btn">Xuất Google Docs</span></div>
            </div>
            <div style="font-size:13px;line-height:1.6;color:#1e293b">
              <p style="margin:0 0 8px"><strong>1. Tóm tắt hiệu quả triển khai CSKH tự động</strong></p>
              <p style="margin:0 0 8px;background:#fef08a;padding:6px 8px;border-radius:6px">• Giảm 45% thời gian phản hồi tin nhắn ngoài giờ.<br>• Tự động lọc và chuyển 20% ca phức tạp cho nhân viên.<br>• Tiết kiệm trung bình 32 giờ xử lý mỗi tuần.</p>
              <div class="code" style="background:#0f172a;color:#e2e8f0;padding:10px;border-radius:8px">&lt;div class="roi-card"&gt;Tiết kiệm ước tính: 14.500.000đ/tháng&lt;/div&gt;</div>
            </div>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Khung chat điều khiển bên trái", "sub": "Ra lệnh chỉnh sửa cục bộ mà không viết lại cả bài", "tx": 260, "ty": 230},
        {"pos": "top-right", "num": 2, "title": "Nút Preview & Xuất Google Docs", "sub": "Chạy thử bản mẫu web ngay hoặc đẩy sang Docs", "tx": 970, "ty": 162},
        {"pos": "bot-left", "num": 3, "title": "Thanh chỉnh độ dài / giọng điệu", "sub": "Tinh chỉnh nhanh văn phong ngay dưới ô nhập", "tx": 260, "ty": 572},
        {"pos": "bot-right", "num": 4, "title": "Vùng bôi đen chỉnh từng đoạn", "sub": "Chọn đúng đoạn văn hoặc khối code cần AI sửa", "tx": 830, "ty": 360},
    ]
    return page_wrap(win, calls)


def s_chatgpt_projects():
    win = tbar("chatgpt.com", "ChatGPT · Projects") + """
    <div class="body">
      <div class="sb">
        <div class="sb-lbl">Projects</div>
        <div class="sb-item act">📁 Website Bán Hàng Q1 <span>•</span></div>
        <div class="sb-item">📁 Tài liệu Nội bộ CSKH</div>
        <div class="sb-lbl">Đoạn chat trong Project</div>
        <div class="sb-item">Soạn trang giới thiệu</div>
        <div class="sb-item">Bảng giá &amp; FAQ khách</div>
      </div>
      <div class="main">
        <div style="display:flex;justify-content:space-between;align-items:center">
          <div style="font:800 18px Manrope,sans-serif">Project: Website Bán Hàng Q1</div>
          <span class="chip hi">Shared Context: 4 tệp + Chỉ dẫn riêng</span>
        </div>
        <div class="split">
          <div class="panel">
            <div class="panel-h"><span>Tệp tài liệu (Add files)</span><span class="btn sec">+ Add files</span></div>
            <div class="msg">📄 Bang_gia_2026.pdf</div>
            <div class="msg">📄 Ho_so_san_pham.docx</div>
            <div class="msg">📄 Quy_chuan_giong_van.md</div>
          </div>
          <div class="panel">
            <div class="panel-h"><span>Chỉ dẫn Project (Instructions)</span><span class="btn sec">Chỉnh sửa</span></div>
            <div class="msg">Chỉ trích dẫn giá và tính năng có trong tài liệu đã nạp. Viết câu ngắn dưới 22 chữ, kết thúc bằng 3 việc tiếp theo.</div>
          </div>
        </div>
        <div class="inputbox">
          <div class="promptline">Tạo luồng chat mới trong Project: Viết email giới thiệu gói tiêu chuẩn...</div>
          <div class="toolbar"><span class="chip">Search</span><span class="chip">Deep Research</span><span class="btn" style="margin-left:auto">Gửi</span></div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Thư mục Projects ở thanh trái", "sub": "Tách riêng từng dự án để không lẫn ngữ cảnh", "tx": 140, "ty": 190},
        {"pos": "top-right", "num": 2, "title": "Mục Add instructions khóa quy tắc", "sub": "Mọi đoạn chat trong Project đều tự tuân theo chỉ dẫn này", "tx": 960, "ty": 212},
        {"pos": "bot-left", "num": 3, "title": "Nạp tài liệu nền qua Add files", "sub": "Tải sẵn bảng giá, PDF, quy chuẩn dùng chung lâu dài", "tx": 430, "ty": 212},
        {"pos": "bot-right", "num": 4, "title": "Mở chat mới kế thừa toàn bộ Project", "sub": "Không cần gửi lại file hay nhắc lại bối cảnh mỗi lần hỏi", "tx": 690, "ty": 530},
    ]
    return page_wrap(win, calls)


def s_chatgpt_canvas():
    win = tbar("chatgpt.com", "ChatGPT · Canvas") + """
    <div class="body">
      <div class="main">
        <div class="split">
          <div class="panel">
            <div class="panel-h"><span>Luồng trò chuyện</span><span class="chip hi">/canvas</span></div>
            <div class="msg u">/canvas Viết bài đề xuất giải pháp tự động hóa hóa đơn cho SME.</div>
            <div class="msg">Tôi đã mở bản nháp trong khung Canvas. Bạn có thể bôi đen đoạn bất kỳ để chỉnh sửa tại chỗ.</div>
            <div class="inputbox" style="margin-top:auto">
              <div class="promptline">Hoặc nhập yêu cầu chỉnh tiếp tại đây...</div>
              <div class="toolbar"><span class="btn" style="margin-left:auto">Gửi</span></div>
            </div>
          </div>
          <div class="panel" style="background:#fff">
            <div class="panel-h">
              <span>Đề xuất giải pháp SME</span>
              <div class="toolbar"><span class="chip">↶ Previous version</span><span class="btn sec">Copy</span></div>
            </div>
            <div style="font-size:13px;line-height:1.6">
              <p style="margin:0 0 8px"><strong>1. Bài toán nhập liệu thủ công</strong></p>
              <p style="margin:0 0 8px;background:#dbeafe;padding:8px;border-radius:8px;border:1px solid #93c5fd">Mỗi tháng kế toán mất 25–40 giờ đối chiếu hóa đơn PDF và Excel.<span style="display:inline-block;margin-left:8px;background:#1d4ed8;color:#fff;padding:2px 8px;border-radius:6px;font-size:11px;font-weight:700">Ask ChatGPT</span></p>
              <p style="margin:0">2. Lộ trình thử nghiệm 14 ngày không rủi ro...</p>
            </div>
            <div style="margin-top:auto;display:flex;justify-content:flex-end;gap:8px">
              <span class="chip hi">Chỉnh độ dài</span><span class="chip hi">Giọng văn</span><span class="chip hi">Rà lỗi</span>
            </div>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Gọi chế độ bằng lệnh /canvas", "sub": "Mở khung biên tập song song ngay từ đầu phiên chat", "tx": 210, "ty": 212},
        {"pos": "top-right", "num": 2, "title": "Nút Previous version hoàn tác", "sub": "Quay lại phiên bản trước nếu lỡ sửa quá tay", "tx": 935, "ty": 162},
        {"pos": "bot-left", "num": 3, "title": "Bôi đen đoạn + bấm Ask ChatGPT", "sub": "Chỉ sửa đúng đoạn được chọn, giữ nguyên phần còn lại", "tx": 930, "ty": 308},
        {"pos": "bot-right", "num": 4, "title": "Menu phím tắt góc dưới phải", "sub": "Chỉnh nhanh độ dài, văn phong hoặc rà lỗi câu chữ/code", "tx": 950, "ty": 565},
    ]
    return page_wrap(win, calls)


def s_codex_cli():
    win = tbar("Terminal — ~/du-an-cua-ban", "OpenAI Codex CLI") + """
    <div class="body">
      <div class="main" style="background:#0b1220;color:#e2e8f0">
        <div style="display:flex;justify-content:space-between;align-items:center">
          <span class="chip darkhi">Đang đọc: AGENTS.md (workspace-write · approval: on-request)</span>
          <span class="chip darkhi">Model: codex-agent</span>
        </div>
        <div class="panel" style="flex:1">
          <div class="code">$ codex "Thêm hàm validatePhoneVN vào src/utils/phone.ts và chạy npm test"
<span style="color:#93c5fd">• Đã đọc AGENTS.md: dùng TypeScript strict, chạy `npm test` sau khi sửa.</span>
<span class="diff-add">+ export function validatePhoneVN(phone: string): boolean {</span>
<span class="diff-add">+   return /^(03|05|07|08|09)[0-9]{8}$/.test(phone.trim());</span>
<span class="diff-add">+ }</span>
<span class="diff-del">- // TODO: validate phone</span>
<span style="color:#4ade80">✔ Chạy trong sandbox: `npm test` — 18/18 tests passed (0.8s)</span></div>
          <div style="margin-top:auto;border:1px solid #3b82f6;background:#172554;border-radius:10px;padding:10px 14px;display:flex;align-items:center;justify-content:space-between">
            <span style="font-size:12.5px;font-weight:700">Phê duyệt ghi 2 tệp (phone.ts, phone.test.ts)?</span>
            <div class="toolbar"><span class="btn">[Y] Áp dụng diff</span><span class="btn sec">[N] Hủy bỏ</span></div>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Tự động đọc AGENTS.md & Sandbox", "sub": "Nạp quy chuẩn repo và giới hạn quyền ghi trong workspace", "tx": 260, "ty": 152},
        {"pos": "top-right", "num": 2, "title": "Lệnh giao việc cụ thể kèm test", "sub": "Chỉ rõ tên file, yêu cầu và lệnh kiểm thử cần chạy", "tx": 640, "ty": 210},
        {"pos": "bot-left", "num": 3, "title": "Xem Diff xanh/đỏ & kết quả Test", "sub": "Agent tự chạy npm test xác nhận xanh trước khi báo xong", "tx": 340, "ty": 385},
        {"pos": "bot-right", "num": 4, "title": "Hộp xác nhận duyệt thay đổi", "sub": "Người dùng kiểm tra diff rồi mới bấm áp dụng vào repo", "tx": 930, "ty": 546},
    ]
    return page_wrap(win, calls, dark=True)


def s_codex_cloud():
    win = tbar("chatgpt.com/codex", "OpenAI Codex Cloud") + """
    <div class="body">
      <div class="sb">
        <div class="sb-lbl">Repository</div>
        <div class="sb-item act">hocbaicungcon/app (main)</div>
        <div class="sb-lbl">Tác vụ nền (Tasks)</div>
        <div class="sb-item act">● Sửa unit test auth/ <span>2p</span></div>
        <div class="sb-item">✓ Nâng cấp ESLint v9 <span>5p</span></div>
      </div>
      <div class="main">
        <div class="inputbox" style="margin-top:0">
          <div class="promptline">Sửa toàn bộ test đang fail trong tests/auth/ theo đúng AGENTS.md và đảm bảo npm test pass.</div>
          <div class="toolbar"><span class="chip hi">Repo: hocbaicungcon/app</span><span class="chip">Branch: main</span><span class="btn" style="margin-left:auto">Chạy trên Cloud</span></div>
        </div>
        <div class="split">
          <div class="panel">
            <div class="panel-h"><span>Container Logs</span><span class="chip" style="background:#dcfce7;color:#166534">Tests Passed</span></div>
            <div class="code" style="font-size:11.5px;color:#334155">[1] Clone repo &amp; đọc AGENTS.md
[2] Cài dependencies trong sandbox
[3] Sửa tests/auth/login.test.ts
[4] npm test -&gt; 24/24 passed</div>
          </div>
          <div class="panel">
            <div class="panel-h"><span>Diff sẵn sàng</span><span class="btn">Create Pull Request</span></div>
            <div class="code" style="font-size:11.5px;background:#0f172a;color:#e2e8f0;padding:8px;border-radius:8px"><span class="diff-add">+ expect(res.status).toBe(401);</span><span class="diff-del">- expect(res.status).toBe(200);</span></div>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Chọn GitHub Repo & Branch", "sub": "Kết nối kho mã nguồn để container Cloud tự kéo code", "tx": 150, "ty": 190},
        {"pos": "top-right", "num": 2, "title": "Giao tác vụ chạy nền dài", "sub": "Mô tả đầu việc kèm điều kiện test xanh rồi bấm Chạy", "tx": 995, "ty": 212},
        {"pos": "bot-left", "num": 3, "title": "Theo dõi Log cài đặt & Test", "sub": "Container chạy độc lập không làm chậm máy cá nhân", "tx": 370, "ty": 440},
        {"pos": "bot-right", "num": 4, "title": "Kiểm tra Diff & Tạo Pull Request", "sub": "Đọc lại thay đổi rồi bấm mở PR trực tiếp về GitHub", "tx": 995, "ty": 318},
    ]
    return page_wrap(win, calls)


def s_claude_projects():
    win = tbar("claude.ai/projects", "Claude · Projects & Artifacts") + """
    <div class="body">
      <div class="sb">
        <div class="sb-lbl">Project Knowledge</div>
        <div class="sb-item act">📄 Bang_gia_dich_vu.pdf</div>
        <div class="sb-item">📄 Quy_trinh_trien_khai.md</div>
        <div class="sb-item">⚙ Set project instructions</div>
      </div>
      <div class="main">
        <div class="split">
          <div class="panel">
            <div class="panel-h"><span>Hội thoại Project</span><span class="chip">Claude Sonnet</span></div>
            <div class="msg u">Dựa vào bảng giá, tạo một Artifact dạng bảng chọn gói dịch vụ tương tác bằng tiếng Việt.</div>
            <div class="msg">Tôi đã tạo Artifact ở khung bên phải dựa trên 3 gói hiện có trong Project Knowledge.</div>
          </div>
          <div class="panel" style="background:#fff">
            <div class="panel-h">
              <span>Artifact: Chọn gói dịch vụ</span>
              <div class="toolbar"><span class="btn sec">Copy code</span><span class="btn">Publish Artifact</span></div>
            </div>
            <div style="border:1px solid #cbd5e1;border-radius:10px;padding:12px;background:#f8fafc">
              <div style="font:700 13px Manrope,sans-serif;margin-bottom:8px">Quy mô đội ngũ: [10–50 nhân sự ▾]</div>
              <div style="background:#dbeafe;border-radius:8px;padding:10px;font-size:12.5px">
                <strong>Gợi ý: Gói Growth</strong><br>• 3 quyền lợi lõi từ tài liệu<br>• Nút sao chép cấu hình đã chọn
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Nạp tài liệu vào Project Knowledge", "sub": "Giữ PDF và quy tắc chung để không phải dán lại", "tx": 140, "ty": 190},
        {"pos": "top-right", "num": 2, "title": "Nút Copy & Publish Artifact", "sub": "Sao chép mã nguồn hoặc chia sẻ link trang tương tác", "tx": 1020, "ty": 162},
        {"pos": "bot-left", "num": 3, "title": "Yêu cầu tạo Artifact trực quan", "sub": "Chỉ rõ loại giao diện/biểu đồ và ràng buộc dữ liệu", "tx": 410, "ty": 290},
        {"pos": "bot-right", "num": 4, "title": "Khung phải chạy thử trực tiếp", "sub": "Bấm tương tác ngay với bảng chọn, sơ đồ hoặc web", "tx": 860, "ty": 370},
    ]
    return page_wrap(win, calls)


def s_claude_code():
    win = tbar("Terminal — ~/du-an", "Claude Code CLI") + """
    <div class="body">
      <div class="main" style="background:#0b1220;color:#e2e8f0">
        <div style="display:flex;justify-content:space-between;align-items:center">
          <span class="chip darkhi">Đã nạp: CLAUDE.md (50 dòng quy ước + lệnh pytest -q)</span>
          <span class="chip darkhi">Lệnh nhanh: /clear · claude -c · claude -p --max-turns 3</span>
        </div>
        <div class="panel" style="flex:1">
          <div class="code">$ claude "Tách logic tính chiết khấu sang app/services/discount.py và chạy pytest -q"
<span style="color:#93c5fd">● Kế hoạch: sửa 2 tệp (services/discount.py, tests/test_discount.py)</span>
<span class="diff-add">+ def calc_discount(total: int, tier: str) -&gt; int: ...</span>
<span style="color:#4ade80">✔ Chạy pytest -q: 32 passed in 1.14s</span>

&gt; Tạo một artifact tổng hợp toàn bộ thay đổi nhánh hiện tại để team duyệt PR.
<span style="color:#fbbf24">★ Đã xuất Claude Code Artifact: https://claude.ai/artifacts/pr-walkthrough-84</span></div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Tự đọc CLAUDE.md ở gốc dự án", "sub": "Nhận diện kiến trúc thư mục và lệnh test bắt buộc", "tx": 240, "ty": 152},
        {"pos": "top-right", "num": 2, "title": "Các cờ tiết kiệm ngữ cảnh & CI", "sub": "Dùng /clear đổi việc, -c tiếp tục, -p chạy script tự động", "tx": 935, "ty": 152},
        {"pos": "bot-left", "num": 3, "title": "Sửa nhiều tệp & chạy pytest xác nhận", "sub": "Agent trình bày kế hoạch, sửa code và chỉ báo xong khi test xanh", "tx": 340, "ty": 335},
        {"pos": "bot-right", "num": 4, "title": "Tạo Claude Code Artifact tóm tắt PR", "sub": "Đóng gói diff và log thành trang web trực quan dễ duyệt", "tx": 740, "ty": 465},
    ]
    return page_wrap(win, calls, dark=True)


def s_antigravity_app():
    win = tbar("Antigravity App", "Google Antigravity") + """
    <div class="body">
      <div class="sb">
        <div class="sb-item act">Projects (du-an-web)</div>
        <div class="sb-item">Scheduled Tasks (/schedule)</div>
        <div class="sb-item">Plugins &amp; MCP Servers</div>
        <div class="sb-item">Settings (Sandbox ON)</div>
      </div>
      <div class="main">
        <div class="split" style="grid-template-columns:1.15fr .85fr">
          <div class="panel">
            <div class="panel-h"><span>Chat Canvas</span><span class="chip darkhi">Gemini 4 Neon (High) ▾</span></div>
            <div class="msg u">/plan Đọc @src/routes/ và @tests/api.test.ts, bổ sung validate đơn hàng và chạy lại test.</div>
            <div class="msg"><strong>Implementation Plan:</strong><br>1. Thêm kiểm tra mã sản phẩm &amp; số lượng &gt; 0.<br>2. Bổ sung 4 test case và chạy kiểm thử.</div>
            <div class="inputbox" style="margin-top:auto">
              <div class="promptline">@ file/MCP hoặc gõ / để chọn slash command...</div>
            </div>
          </div>
          <div class="panel">
            <div class="panel-h"><span>Auxiliary Pane</span><span class="chip darkhi">Sandbox: ON</span></div>
            <div class="msg">📄 <strong>Artifacts:</strong> walkthrough.md</div>
            <div class="msg">📝 <strong>Files Changed:</strong> 2 tệp (+42 / -4)</div>
            <div class="msg">💻 <strong>Terminals:</strong> npm test ✔ 18/18</div>
            <div class="msg">🌐 <strong>Browser:</strong> Kiểm thử giao diện OK</div>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Thanh trái quản lý Project, MCP, Settings", "sub": "Mở lịch hẹn /schedule, cài Skills và bật Sandbox", "tx": 140, "ty": 190},
        {"pos": "top-right", "num": 2, "title": "Chọn mô hình Gemini 4 Neon / Carbon / Hydrogen", "sub": "Đổi mô hình & mức suy luận hoặc Orchestrator theo độ khó", "tx": 665, "ty": 162},
        {"pos": "bot-left", "num": 3, "title": "Dùng @ mention & /plan trong Chat Canvas", "sub": "Ghim đúng file, duyệt kế hoạch trước khi sửa code", "tx": 410, "ty": 575},
        {"pos": "bot-right", "num": 4, "title": "Auxiliary Pane theo dõi toàn bộ tiến trình", "sub": "Xem trực tiếp Artifacts, Files Changed, Terminal và Browser", "tx": 930, "ty": 365},
    ]
    return page_wrap(win, calls, dark=True)


def s_antigravity_ide_cli():
    win = tbar("IDE Extension (VS Code / JetBrains) + Terminal agy", "Google Antigravity IDE & CLI") + """
    <div class="body">
      <div class="main" style="background:#0b1220;color:#e2e8f0">
        <div class="split">
          <div class="panel">
            <div class="panel-h"><span>IDE Extension · orders.ts</span><span class="chip darkhi">Tab-to-Jump · ⌘+I</span></div>
            <div class="code">function createOrder(item: OrderInput) {
<span style="background:#1e3a8a;color:#bfdbfe;padding:2px 6px;border-radius:4px;display:block">⌘+I: "Kiểm tra số lượng &gt; 0 và viết docstring"</span>
<span class="diff-add">+ if (item.qty &lt;= 0) throw new Error("Invalid qty");</span>
<span class="diff-del">- // chưa kiểm tra số lượng</span>
  return saveOrder(item); <span style="color:#64748b">[Tab: nhảy tới dòng tiếp theo]</span>
}</div>
            <div style="margin-top:auto" class="toolbar"><span class="btn">Accept Diff</span><span class="btn sec">Reject</span></div>
          </div>
          <div class="panel">
            <div class="panel-h"><span>Terminal: agy CLI</span><span class="chip darkhi">~/.gemini/antigravity-cli/settings.json</span></div>
            <div class="code">$ agy
&gt; /help   <span style="color:#94a3b8"># xem các lệnh gạch chéo</span>
&gt; /usage  <span style="color:#4ade80"># kiểm tra hạn mức gói hiện tại</span>
&gt; @conversation  <span style="color:#93c5fd"># đồng bộ phiên từ App</span></div>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Lệnh nội tuyến ⌘+I / Ctrl+I", "sub": "Bôi đen hàm bất kỳ để sửa hoặc thêm docstring tại chỗ", "tx": 260, "ty": 235},
        {"pos": "top-right", "num": 2, "title": "Khởi chạy nhanh bằng lệnh agy", "sub": "Dùng ngay trong terminal với cấu hình đồng bộ từ App", "tx": 780, "ty": 215},
        {"pos": "bot-left", "num": 3, "title": "Inline Diff & Tab-to-Jump", "sub": "Nhấn Tab nhận gợi ý hoặc Accept/Reject từng thay đổi", "tx": 260, "ty": 385},
        {"pos": "bot-right", "num": 4, "title": "Lệnh /help, /usage & @conversation", "sub": "Tra cứu lệnh, kiểm tra quota và gọi lại phiên đã chạy", "tx": 780, "ty": 315},
    ]
    return page_wrap(win, calls, dark=True)


def s_grok_deepsearch():
    win = tbar("grok.com", "Grok AI · DeepSearch") + """
    <div class="body">
      <div class="main">
        <div class="inputbox" style="margin-top:0">
          <div class="promptline">Dùng DeepSearch tổng hợp phản hồi về [Tên công cụ] trong 14 ngày gần nhất: 3 điểm mới + 5 lời khen/chê kèm link nguồn.</div>
          <div class="toolbar">
            <span class="chip hi">DeepSearch (Web + X) ✓</span>
            <span class="chip">Think</span>
            <span class="chip">Imagine</span>
            <span class="btn" style="margin-left:auto">Tìm kiếm ↗</span>
          </div>
        </div>
        <div class="panel" style="flex:1">
          <div class="panel-h"><span>Báo cáo tổng hợp (đã duyệt 28 bài trên X &amp; Web)</span><span class="chip">Trích dẫn trực tiếp</span></div>
          <div class="msg"><strong>1. Thông báo chính thức (kèm nguồn):</strong> Cập nhật tính năng xử lý bảng tính mới ngày 22/12 [Nguồn 1].</div>
          <div class="msg"><strong>2. Thảo luận nổi bật trên X:</strong> Người dùng đánh giá cao tốc độ xử lý, nhưng một số phản ánh lỗi định dạng tiếng Việt có dấu ở bản beta [Bài đăng @dev_vn] [Diễn đàn #12].</div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Khóa mốc thời gian trong Prompt", "sub": "Ghi rõ 7 hoặc 14 ngày gần nhất để tránh trộn tin cũ", "tx": 330, "ty": 156},
        {"pos": "top-right", "num": 2, "title": "Chọn chế độ Think hoặc Imagine", "sub": "Chuyển nhanh sang suy luận sâu hoặc tạo hình minh họa", "tx": 325, "ty": 192},
        {"pos": "bot-left", "num": 3, "title": "Bật nút DeepSearch (Web + X)", "sub": "Tổng hợp đồng thời web công khai và thảo luận thời gian thực", "tx": 155, "ty": 208},
        {"pos": "bot-right", "num": 4, "title": "Kiểm chứng lại qua liên kết trích dẫn", "sub": "Luôn mở bài gốc trên X để phân biệt tin chính thức và tin đồn", "tx": 890, "ty": 355},
    ]
    return page_wrap(win, calls)


def s_grok_imagine():
    win = tbar("grok.com", "Grok · Think Mode & Grok Imagine") + """
    <div class="body">
      <div class="main">
        <div class="split">
          <div class="panel">
            <div class="panel-h"><span>Think Mode (Suy luận từng bước)</span><span class="btn sec">■ Dừng sửa giả định</span></div>
            <div class="msg"><strong>Thinking (12s) ▾</strong><br>Bước 1: Chia 1.200 tin nhắn theo tỷ lệ 80% mô hình nhỏ, 20% mô hình lớn.<br>Bước 2: Nhân hệ số 3x vào giờ cao điểm khuyến mãi &rarr; kiểm tra giới hạn rate limit.</div>
            <div class="msg u">Tính lại khi tỷ lệ ca khó tăng lên 35%.</div>
          </div>
          <div class="panel" style="background:#fff">
            <div class="panel-h"><span>Grok Imagine (Tạo &amp; Sửa ảnh)</span><span class="btn">Tải ảnh về</span></div>
            <div style="height:210px;border-radius:10px;background:linear-gradient(135deg,#dbeafe,#f1f5f9);border:1px solid #cbd5e1;display:grid;place-items:center;font-weight:700;color:#1e3a8a">
              [Ảnh minh họa bàn làm việc gỗ sồi &amp; ánh nắng sáng]
            </div>
            <div class="inputbox" style="margin-top:auto">
              <div class="promptline">Chỉnh sửa tiếp: Đổi tách cà phê sang màu xanh gốm men rạn...</div>
            </div>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Mở xem mạch Thinking... từng bước", "sub": "Kiểm tra cách mô hình lập luận công thức và giả định", "tx": 210, "ty": 235},
        {"pos": "top-right", "num": 2, "title": "Tải ảnh về hoặc chỉnh sửa tiếp", "sub": "Lưu kết quả từ Grok Imagine sau khi kiểm tra chi tiết", "tx": 1065, "ty": 162},
        {"pos": "bot-left", "num": 3, "title": "Nút Dừng sửa giả định nếu lệch", "sub": "Bổ sung điều kiện ngay nếu thấy mô hình đi sai hướng", "tx": 465, "ty": 162},
        {"pos": "bot-right", "num": 4, "title": "Tinh chỉnh ảnh ngay bằng câu lệnh", "sub": "Mô tả chi tiết cần đổi chất liệu, ánh sáng ở khung dưới", "tx": 860, "ty": 560},
    ]
    return page_wrap(win, calls)


def s_gamma():
    win = tbar("gamma.app", "Gamma App · Tạo bài thuyết trình") + """
    <div class="body">
      <div class="sb">
        <div class="sb-lbl">Slide Cards (8)</div>
        <div class="sb-item act">1. Trang bìa &amp; Mục tiêu</div>
        <div class="sb-item">2. Bối cảnh thị trường</div>
        <div class="sb-item">3. Bảng so sánh giải pháp</div>
        <div class="sb-item">4. Lộ trình triển khai</div>
      </div>
      <div class="main">
        <div style="display:flex;justify-content:space-between;align-items:center">
          <div class="toolbar"><span class="chip hi">Paste in text / Generate</span><span class="chip hi">Theme: Navy Clean ▾</span></div>
          <div class="btn">Export (PowerPoint / PDF) ▾</div>
        </div>
        <div class="panel" style="flex:1;background:#fff;justify-content:center;align-items:center">
          <div style="width:720px;border:1.5px solid #cbd5e1;border-radius:14px;padding:28px;background:#f8fafc">
            <div style="font:800 22px Manrope,sans-serif;color:#0f2036;margin-bottom:10px">Kế hoạch tự động hóa quy trình CSKH</div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;font-size:13px">
              <div style="background:#fff;padding:12px;border-radius:10px;border:1px solid #dbe4f0"><strong>Mục tiêu Q1</strong><br>Giảm 40% thời gian phản hồi</div>
              <div style="background:#fff;padding:12px;border-radius:10px;border:1px solid #dbe4f0"><strong>Kiểm soát</strong><br>Chuyển người duyệt ca khó</div>
            </div>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Chọn Paste in text hoặc Generate", "sub": "Dán dàn ý chuẩn bị sẵn để slide bám sát số liệu thật", "tx": 360, "ty": 156},
        {"pos": "top-right", "num": 2, "title": "Nút Export sang PowerPoint / PDF", "sub": "Xuất tệp .pptx để chỉnh lại font tiếng Việt nếu cần", "tx": 1030, "ty": 156},
        {"pos": "bot-left", "num": 3, "title": "Sắp xếp & sửa từng Slide Card", "sub": "Thêm, xóa hoặc đổi bố cục từng thẻ ở thanh bên trái", "tx": 140, "ty": 290},
        {"pos": "bot-right", "num": 4, "title": "Đổi Theme màu sắc đồng bộ", "sub": "Áp dụng cùng một bộ màu và phông chữ cho toàn bài", "tx": 555, "ty": 156},
    ]
    return page_wrap(win, calls)


def s_n8n():
    win = tbar("localhost:5678", "n8n · AI Agent Workflow") + """
    <div class="body">
      <div class="main" style="background:#f8fafc">
        <div class="node-grid">
          <div class="node"><strong>1. Webhook Trigger</strong><small>Nhận form từ website / Landing page</small></div>
          <div class="node" style="border-color:#1d4ed8;background:#eff6ff"><strong>2. AI Agent Node</strong><small>System Prompt + Window Buffer Memory</small></div>
          <div class="node"><strong>3. Tools &amp; Parser</strong><small>Google Sheets (bảng giá) + Structured JSON</small></div>
          <div class="node"><strong>4. CRM &amp; Telegram</strong><small>Lưu dòng khách hàng + bắn thông báo sale</small></div>
        </div>
        <div class="panel" style="height:120px;flex:0 0 auto">
          <div class="panel-h"><span>JSON Output đã chuẩn hóa</span><span class="chip" style="background:#dcfce7;color:#166534">Execution Succeeded</span></div>
          <div class="code" style="font-size:12px">{"intent": "bao_gia", "urgency": "high", "summary": "Khách hỏi gói 20 nhân sự, cần gọi lại trong hôm nay"}</div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Node 1: Webhook nhận dữ liệu đầu vào", "sub": "Kích hoạt luồng tự động ngay khi khách gửi form", "tx": 180, "ty": 240},
        {"pos": "top-right", "num": 2, "title": "Node 3: Gắn Tool & ép chuẩn JSON", "sub": "Tra bảng giá thật và khóa đầu ra bằng Structured Output", "tx": 740, "ty": 240},
        {"pos": "bot-left", "num": 3, "title": "Node 2: AI Agent + Bộ nhớ hội thoại", "sub": "Kết nối mô hình ngôn ngữ để hiểu và phân loại nhu cầu", "tx": 460, "ty": 340},
        {"pos": "bot-right", "num": 4, "title": "Node 4: Lưu Sheets & báo Telegram", "sub": "Ghi dữ liệu sạch và đẩy cảnh báo tức thì cho đội sale", "tx": 1020, "ty": 340},
    ]
    return page_wrap(win, calls)


def s_dify():
    win = tbar("cloud.dify.ai", "Dify · Chatflow Bán hàng & CSKH") + """
    <div class="body">
      <div class="main" style="background:#f8fafc">
        <div class="node-grid">
          <div class="node"><strong>1. Start &amp; Classifier</strong><small>Phân loại: Hỏi giá / Tra đơn / Khiếu nại</small></div>
          <div class="node"><strong>2. Knowledge RAG</strong><small>Tìm đoạn khớp (Score Threshold &ge; 0.5)</small></div>
          <div class="node" style="border-color:#1d4ed8;background:#eff6ff"><strong>3. LLM + System Prompt</strong><small>Khóa quy tắc: không tự bịa giá ngoài tài liệu</small></div>
          <div class="node"><strong>4. Answer / Handoff</strong><small>Trả lời webchat hoặc chuyển nhân viên CSKH</small></div>
        </div>
        <div class="panel" style="height:125px;flex:0 0 auto">
          <div class="panel-h"><span>Kiểm tra log &amp; Publish</span><span class="btn">Publish &amp; Lấy mã nhúng Web</span></div>
          <div class="msg"><strong>Trích dẫn RAG khớp 0.84:</strong> Gói Doanh nghiệp 1.200.000đ/tháng — hỗ trợ tối đa 15 tài khoản.</div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Bước 1: Phân loại ý định (Classifier)", "sub": "Tách riêng câu hỏi mua hàng với ca khiếu nại cần người xử lý", "tx": 180, "ty": 235},
        {"pos": "top-right", "num": 2, "title": "Bước 3: System Prompt chống bịa giá", "sub": "Bắt buộc trả lời đúng ngữ cảnh RAG hoặc báo thiếu thông tin", "tx": 740, "ty": 235},
        {"pos": "bot-left", "num": 3, "title": "Bước 2: Kho tri thức RAG có ngưỡng lọc", "sub": "Đặt Score Threshold để chặn đoạn tài liệu không liên quan", "tx": 460, "ty": 340},
        {"pos": "bot-right", "num": 4, "title": "Bước 4: Rẽ nhánh CSKH & Publish Web", "sub": "Chuyển nhân viên ca khó hoặc nhúng widget chat lên website", "tx": 1020, "ty": 340},
    ]
    return page_wrap(win, calls)


def s_dreamina():
    win = tbar("dreamina.capcut.com", "Dreamina AI · Tạo ảnh & Cố định nhân vật") + """
    <div class="body">
      <div class="sb">
        <div class="sb-lbl">Thiết lập tạo ảnh</div>
        <div class="sb-item act">📷 Reference: Cố định mặt <span>✓</span></div>
        <div class="sb-item">Tỷ lệ khung hình: 16:9 ▾</div>
        <div class="sb-item">Model: Image 3.0 ▾</div>
        <div class="btn" style="margin-top:auto;justify-content:center">Generate (Tạo ảnh)</div>
      </div>
      <div class="main">
        <div class="inputbox" style="margin-top:0">
          <div class="promptline">Nhân vật tham chiếu mặc áo sơ mi trắng ngồi đọc sách trong quán cà phê sáng, ánh nắng dịu...</div>
        </div>
        <div class="split">
          <div class="panel" style="align-items:center;justify-content:center;background:#f8fafc">
            <div style="font:700 14px Manrope,sans-serif;color:#1e3a8a">[Kết quả giữ nguyên gương mặt nhân vật]</div>
          </div>
          <div class="panel" style="justify-content:space-between">
            <div class="panel-h"><span>Chuyển sang Video</span><span class="btn">Image to Video ↗</span></div>
            <div class="msg">Chọn ảnh ưng ý nhất để tạo chuyển động camera nhẹ (Zoom in chậm, giữ nét nhân vật).</div>
          </div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "Tải ảnh mẫu vào Character Reference", "sub": "Giữ đồng nhất gương mặt nhân vật qua nhiều khung cảnh", "tx": 150, "ty": 195},
        {"pos": "top-right", "num": 2, "title": "Mô tả bối cảnh mới trong ô Prompt", "sub": "Chỉ thay trang phục, hành động và ánh sáng quanh nhân vật", "tx": 580, "ty": 155},
        {"pos": "bot-left", "num": 3, "title": "Chọn tỷ lệ khung hình & Model", "sub": "Đặt đúng 16:9 hoặc 9:16 trước khi bấm Generate", "tx": 150, "ty": 295},
        {"pos": "bot-right", "num": 4, "title": "Nút Image to Video dựng clip ngắn", "sub": "Biến ảnh nhân vật hoàn chỉnh thành video có chuyển động", "tx": 1030, "ty": 290},
    ]
    return page_wrap(win, calls)


def s_chatgpt_restore():
    win = tbar("chatgpt.com", "ChatGPT · Phục chế ảnh cũ") + """
    <div class="body">
      <div class="main">
        <div class="split">
          <div class="panel" style="align-items:center;justify-content:center;background:#f1f5f9">
            <span class="chip">Ảnh gốc (có vết xước &amp; ố vàng)</span>
            <div style="width:280px;height:210px;border-radius:10px;background:#cbd5e1;display:grid;place-items:center;font-weight:700;color:#475569">[Ảnh chân dung đen trắng cũ]</div>
          </div>
          <div class="panel" style="align-items:center;justify-content:center;background:#fff">
            <span class="chip hi">Ảnh sau bước 1 (sạch xước, giữ nét mặt)</span>
            <div style="width:280px;height:210px;border-radius:10px;background:#dbeafe;display:grid;place-items:center;font-weight:700;color:#1e3a8a">[Ảnh đã khử xước, giữ nguyên gương mặt]</div>
          </div>
        </div>
        <div class="inputbox">
          <div class="promptline">Bước 2: Tô màu nhẹ tự nhiên phù hợp thập niên 1980, áo dài trắng, giữ nguyên hoàn toàn gương mặt...</div>
          <div class="toolbar"><span class="chip hi">+ Tải ảnh gốc rõ nét</span><span class="btn" style="margin-left:auto">Gửi chỉnh bước tiếp</span></div>
        </div>
      </div>
    </div>"""
    calls = [
        {"pos": "top-left", "num": 1, "title": "So sánh trực tiếp với ảnh gốc", "sub": "Kiểm tra kỹ mắt, mũi, miệng xem có bị biến dạng không", "tx": 290, "ty": 280},
        {"pos": "top-right", "num": 2, "title": "Chỉ đi từng bước nhỏ (xóa xước trước)", "sub": "Xong bước làm sạch ổn định rồi mới tô màu hoặc làm nét", "tx": 860, "ty": 280},
        {"pos": "bot-left", "num": 3, "title": "Bấm dấu + tải ảnh gốc độ phân giải cao", "sub": "Ảnh đầu vào càng rõ nét, AI càng ít suy đoán sai khuôn mặt", "tx": 150, "ty": 584},
        {"pos": "bot-right", "num": 4, "title": "Gửi lệnh tinh chỉnh bước tiếp theo", "sub": "Ghi rõ màu sắc thật biết trước như màu áo, bối cảnh", "tx": 550, "ty": 530},
    ]
    return page_wrap(win, calls)


GUIDES = {
    "gemini-ui-overview": s_gemini_overview,
    "gemini-canvas-preview": s_gemini_canvas,
    "chatgpt-projects-ui": s_chatgpt_projects,
    "chatgpt-canvas-ui": s_chatgpt_canvas,
    "codex-cli-ui": s_codex_cli,
    "codex-cloud-ui": s_codex_cloud,
    "claude-projects-artifacts-ui": s_claude_projects,
    "claude-code-cli-ui": s_claude_code,
    "antigravity-app-ui": s_antigravity_app,
    "antigravity-ide-cli-ui": s_antigravity_ide_cli,
    "grok-deepsearch-ui": s_grok_deepsearch,
    "grok-imagine-ui": s_grok_imagine,
    "gamma-ui": s_gamma,
    "n8n-ui": s_n8n,
    "dify-ui": s_dify,
    "dreamina-ui": s_dreamina,
    "chatgpt-restore-ui": s_chatgpt_restore,
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for name, fn in GUIDES.items():
            src = tmp_dir / f"{name}.html"
            src.write_text(fn(), encoding="utf-8")
            dest = OUT / f"{name}.png"
            subprocess.run(
                [
                    CHROME,
                    "--headless=new",
                    "--no-sandbox",
                    "--disable-gpu",
                    "--hide-scrollbars",
                    "--force-device-scale-factor=1",
                    "--window-size=1200,720",
                    "--virtual-time-budget=6000",
                    f"--screenshot={dest}",
                    f"file://{src}",
                ],
                check=True,
                capture_output=True,
            )
            print("đã tạo", dest.relative_to(build.ROOT))


if __name__ == "__main__":
    main()
