#!/usr/bin/env python3
"""Tìm và tải 36 ảnh minh họa CC0 (StockSnap) về dist/images/<slug>.jpg, tối ưu kích thước bằng sips.

Chạy: python3 scripts/fetch_images.py
"""
import json
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

OUT_DIR = build.DIST / "images"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

# Từ khóa tìm kiếm tiếng Anh sát chủ đề từng bài viết
QUERIES = {
    "ai-agent-la-gi-khac-chatbot-the-nao": ["artificial intelligence", "robot", "technology"],
    "cach-chon-cong-cu-xay-dung-ai-agent": ["tools", "workspace", "software"],
    "cach-tao-ai-agent-dau-tien-tu-a-den-z": ["programming", "laptop", "developer"],
    "tu-dong-hoa-quy-trinh-cong-viec-bang-ai-agent": ["workflow", "office", "automation"],
    "huong-dan-tao-ai-agent-phan-loai-email-tu-dong": ["email", "inbox", "laptop"],
    "huong-dan-tao-ai-agent-bang-n8n-tu-a-den-z": ["network", "circuit", "data"],
    "xay-dung-ai-agent-ban-hang-cskh-bang-dify": ["customer service", "support", "chat"],
    "lap-trinh-ai-agent-bang-python-voi-tool-calling": ["python", "coding", "screen"],
    "huong-dan-viet-mcp-server-dau-tien-ket-noi-claude-cursor": ["server", "code", "terminal"],
    "thiet-ke-he-thong-multi-agent-phoi-hop-nhieu-tac-nhan": ["teamwork", "collaboration", "meeting"],
    "dua-ai-agent-len-production-kiem-thu-chi-phi-bao-mat": ["security", "cybersecurity", "server"],
    "khi-nao-nen-dung-ai-agent-cho-doanh-nghiep": ["business", "strategy", "meeting"],
    "giao-thuc-mcp-ung-dung-doanh-nghiep": ["connection", "data", "office"],
    "mo-hinh-gpt-oss-la-gi": ["computer", "hardware", "chip"],
    "huong-dan-su-dung-gemini-tu-a-den-z": ["research", "workspace", "tablet"],
    "huong-dan-su-dung-chatgpt-tu-a-den-z": ["chat", "typing", "desk"],
    "huong-dan-su-dung-codex-openai": ["terminal", "code", "keyboard"],
    "huong-dan-su-dung-claude-va-claude-code": ["developer", "monitor", "coding"],
    "huong-dan-su-dung-antigravity-google": ["software", "desk", "laptop"],
    "huong-dan-su-dung-grok-ai": ["news", "analytics", "phone"],
    "huong-dan-su-dung-gemini-va-antigravity-cho-giao-vien": ["teacher", "classroom", "education"],
    "soan-giao-an-khbd-5512-bang-gemini-va-antigravity": ["lesson", "notebook", "teacher"],
    "phan-loai-bai-tap-va-xay-dung-ngan-hang-de-bang-ai": ["mathematics", "library", "books"],
    "soan-de-thi-va-tao-tap-de-on-tap-bang-gemini-antigravity": ["exam", "paper", "pen"],
    "chuyen-pdf-sang-latex-va-word-cho-giao-vien-bang-ai": ["document", "typing", "desk"],
    "json-prompt-la-gi": ["code", "script", "computer"],
    "9-prompt-bat-tu-duy-phan-bien": ["thinking", "brainstorm", "notebook"],
    "300-prompt-mau-cua-openai": ["writing", "keyboard", "desk"],
    "tai-lieu-cua-google-gemini-the-art-of-the-prompt": ["notebook", "pen", "writing"],
    "prompt-engineering-claude-a-z-huong-dan-toan-dien-tu-anthropic": ["document", "reading", "desk"],
    "prompt-phuc-che-anh-cu-bang-chatgpt": ["vintage", "retro", "camera"],
    "ai-prompt-them-chat-lieu-cho-hinh-anh": ["texture", "wood", "material"],
    "50-phong-cach-tao-hinh-voi-chatgpt-plus": ["painting", "art", "palette"],
    "trinh-tao-anh-dreamina-ai-la-gi": ["digital art", "design", "creative"],
    "mau-prompt-tao-xe-bien-hinh-transformer": ["sports car", "car", "futuristic"],
    "mau-prompt-cac-loai-chuyen-dong-camera-camera-movement": ["cinema", "camera", "filmmaking"],
    "huong-dan-su-dung-gamma-app-tao-bai-thuyet-trinh-tu-dong": ["presentation", "slides", "office"],
    "11-ung-dung-ai-lam-powerpoint-tu-dong": ["conference", "meeting", "projector"],
    "tu-hoc-ai-cho-nguoi-moi-bat-dau-tu-hoc-ai-trong-6-tuan": ["study", "learning", "books"],
    "so-sanh-chatgpt-plus-va-chatgpt-api": ["finance", "analytics", "calculator"],
    "ai-text-to-cad-cong-cu-ai-tao-cad-tu-van-ban": ["architecture", "blueprint", "engineering"],
}

_SEARCH_CACHE = {}


def search_stocksnap(query):
    if query in _SEARCH_CACHE:
        return _SEARCH_CACHE[query]
    q = urllib.parse.quote(query)
    url = f"https://stocksnap.io/api/search-photos/{q}/relevance/desc/1"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.loads(r.read())
    results = data.get("results", [])
    _SEARCH_CACHE[query] = results
    time.sleep(0.3)
    return results


def download_and_optimize(img_id, dest):
    url = f"https://cdn.stocksnap.io/img-thumbs/960w/{img_id}.jpg"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read()
    dest.write_bytes(data)
    subprocess.run(
        ["sips", "-Z", "960", "-s", "format", "jpeg", "-s", "formatOptions", "78", str(dest)],
        check=True,
        capture_output=True,
    )


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    used_ids = set()
    manifest = {}

    for slug in build.ORDER:
        dest = OUT_DIR / f"{slug}.jpg"
        if dest.exists():
            continue
        queries = QUERIES[slug] + ["technology", "workspace", "computer"]
        picked = None
        for q in queries:
            try:
                items = search_stocksnap(q)
            except Exception as exc:
                print(f"Cảnh báo tìm '{q}': {exc}")
                continue
            for it in items:
                img_id = it.get("img_id")
                w = int(it.get("img_width") or 0)
                h = int(it.get("img_height") or 0)
                if not img_id or img_id in used_ids or w < 900 or h <= 0:
                    continue
                ratio = w / h
                if 1.2 <= ratio <= 2.2:
                    picked = (img_id, q, w, h)
                    break
            if picked:
                break

        if not picked:
            raise SystemExit(f"Không tìm được ảnh ngang phù hợp cho {slug}")

        img_id, q, w, h = picked
        used_ids.add(img_id)
        download_and_optimize(img_id, dest)
        size_kb = dest.stat().st_size // 1024
        manifest[slug] = {"img_id": img_id, "query": q, "orig": f"{w}x{h}", "kb": size_kb}
        print(f"OK {slug}: {img_id} ({q}, {w}x{h} -> {size_kb} KB)")

    print(f"Hoàn tất {len(manifest)} ảnh độc nhất trong {OUT_DIR}")


if __name__ == "__main__":
    main()
