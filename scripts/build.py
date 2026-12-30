#!/usr/bin/env python3
"""Sinh trang bài viết, trang chuyên mục, trang giới thiệu, trang redirect URL cũ, sitemap.xml và robots.txt từ content/*.html.

Chạy: python3 scripts/build.py
Mỗi file trong content/ gồm phần đầu dạng `khoá: giá trị`, một dòng trống, rồi thân bài HTML.
Khoá hỗ trợ: slug, title, description, category, keyword, published, updated, read, faq (lặp lại: `câu hỏi || trả lời`).
Thân bài dùng <h2 id="..."> để tự tạo mục lục.
"""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diagrams import FIGS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
DIST = ROOT / "dist"
SITE = "https://aiagent.vn"
SITE_NAME = "AI Agent Việt Nam"
SITE_UPDATED = "2026-12-30"
PHONE_LABEL = "Liên hệ Mr Phương · 0375 839 806"

ORDER = [
    "ai-agent-la-gi-khac-chatbot-the-nao",
    "cach-chon-cong-cu-xay-dung-ai-agent",
    "cach-tao-ai-agent-dau-tien-tu-a-den-z",
    "tu-dong-hoa-quy-trinh-cong-viec-bang-ai-agent",
    "huong-dan-tao-ai-agent-phan-loai-email-tu-dong",
    "huong-dan-tao-ai-agent-bang-n8n-tu-a-den-z",
    "xay-dung-ai-agent-ban-hang-cskh-bang-dify",
    "lap-trinh-ai-agent-bang-python-voi-tool-calling",
    "huong-dan-viet-mcp-server-dau-tien-ket-noi-claude-cursor",
    "thiet-ke-he-thong-multi-agent-phoi-hop-nhieu-tac-nhan",
    "dua-ai-agent-len-production-kiem-thu-chi-phi-bao-mat",
    "khi-nao-nen-dung-ai-agent-cho-doanh-nghiep",
    "giao-thuc-mcp-ung-dung-doanh-nghiep",
    "mo-hinh-gpt-oss-la-gi",
    "huong-dan-su-dung-gemini-tu-a-den-z",
    "huong-dan-su-dung-chatgpt-tu-a-den-z",
    "huong-dan-su-dung-codex-openai",
    "huong-dan-su-dung-claude-va-claude-code",
    "huong-dan-su-dung-antigravity-google",
    "huong-dan-su-dung-grok-ai",
    "huong-dan-su-dung-gemini-va-antigravity-cho-giao-vien",
    "soan-giao-an-khbd-5512-bang-gemini-va-antigravity",
    "phan-loai-bai-tap-va-xay-dung-ngan-hang-de-bang-ai",
    "soan-de-thi-va-tao-tap-de-on-tap-bang-gemini-antigravity",
    "chuyen-pdf-sang-latex-va-word-cho-giao-vien-bang-ai",
    "json-prompt-la-gi",
    "9-prompt-bat-tu-duy-phan-bien",
    "300-prompt-mau-cua-openai",
    "tai-lieu-cua-google-gemini-the-art-of-the-prompt",
    "prompt-engineering-claude-a-z-huong-dan-toan-dien-tu-anthropic",
    "prompt-phuc-che-anh-cu-bang-chatgpt",
    "ai-prompt-them-chat-lieu-cho-hinh-anh",
    "50-phong-cach-tao-hinh-voi-chatgpt-plus",
    "trinh-tao-anh-dreamina-ai-la-gi",
    "mau-prompt-tao-xe-bien-hinh-transformer",
    "mau-prompt-cac-loai-chuyen-dong-camera-camera-movement",
    "huong-dan-su-dung-gamma-app-tao-bai-thuyet-trinh-tu-dong",
    "11-ung-dung-ai-lam-powerpoint-tu-dong",
    "tu-hoc-ai-cho-nguoi-moi-bat-dau-tu-hoc-ai-trong-6-tuan",
    "so-sanh-chatgpt-plus-va-chatgpt-api",
    "ai-text-to-cad-cong-cu-ai-tao-cad-tu-van-ban",
]

# Nhóm cụm chủ đề (topic clusters) để liên kết nội bộ chuẩn SEO hơn
CLUSTERS = {
    "agent": {
        "ai-agent-la-gi-khac-chatbot-the-nao",
        "cach-chon-cong-cu-xay-dung-ai-agent",
        "cach-tao-ai-agent-dau-tien-tu-a-den-z",
        "tu-dong-hoa-quy-trinh-cong-viec-bang-ai-agent",
        "huong-dan-tao-ai-agent-phan-loai-email-tu-dong",
        "huong-dan-tao-ai-agent-bang-n8n-tu-a-den-z",
        "xay-dung-ai-agent-ban-hang-cskh-bang-dify",
        "lap-trinh-ai-agent-bang-python-voi-tool-calling",
        "huong-dan-viet-mcp-server-dau-tien-ket-noi-claude-cursor",
        "thiet-ke-he-thong-multi-agent-phoi-hop-nhieu-tac-nhan",
        "dua-ai-agent-len-production-kiem-thu-chi-phi-bao-mat",
        "khi-nao-nen-dung-ai-agent-cho-doanh-nghiep",
        "giao-thuc-mcp-ung-dung-doanh-nghiep",
        "mo-hinh-gpt-oss-la-gi",
    },
    "prompt": {
        "json-prompt-la-gi",
        "9-prompt-bat-tu-duy-phan-bien",
        "300-prompt-mau-cua-openai",
        "tai-lieu-cua-google-gemini-the-art-of-the-prompt",
        "prompt-engineering-claude-a-z-huong-dan-toan-dien-tu-anthropic",
    },
    "visual": {
        "prompt-phuc-che-anh-cu-bang-chatgpt",
        "ai-prompt-them-chat-lieu-cho-hinh-anh",
        "50-phong-cach-tao-hinh-voi-chatgpt-plus",
        "trinh-tao-anh-dreamina-ai-la-gi",
        "mau-prompt-tao-xe-bien-hinh-transformer",
        "mau-prompt-cac-loai-chuyen-dong-camera-camera-movement",
        "ai-text-to-cad-cong-cu-ai-tao-cad-tu-van-ban",
    },
    "slide": {
        "huong-dan-su-dung-gamma-app-tao-bai-thuyet-trinh-tu-dong",
        "11-ung-dung-ai-lam-powerpoint-tu-dong",
    },
    "learn": {
        "tu-hoc-ai-cho-nguoi-moi-bat-dau-tu-hoc-ai-trong-6-tuan",
        "so-sanh-chatgpt-plus-va-chatgpt-api",
        "ai-agent-la-gi-khac-chatbot-the-nao",
        "tai-lieu-cua-google-gemini-the-art-of-the-prompt",
    },
    "assistants": {
        "huong-dan-su-dung-gemini-tu-a-den-z",
        "huong-dan-su-dung-chatgpt-tu-a-den-z",
        "huong-dan-su-dung-codex-openai",
        "huong-dan-su-dung-claude-va-claude-code",
        "huong-dan-su-dung-antigravity-google",
        "huong-dan-su-dung-grok-ai",
    },
    "education": {
        "huong-dan-su-dung-gemini-va-antigravity-cho-giao-vien",
        "soan-giao-an-khbd-5512-bang-gemini-va-antigravity",
        "phan-loai-bai-tap-va-xay-dung-ngan-hang-de-bang-ai",
        "soan-de-thi-va-tao-tap-de-on-tap-bang-gemini-antigravity",
        "chuyen-pdf-sang-latex-va-word-cho-giao-vien-bang-ai",
        "huong-dan-su-dung-gemini-tu-a-den-z",
        "huong-dan-su-dung-antigravity-google",
    },
}

# Chuyển hướng các URL cũ từ WordPress còn hiển thị trên Google Search Console (tránh 404)
REDIRECTS = {
    "dm/tutorials": "/bai-viet/",
    "dm/kien-thuc": "/bai-viet/",
    "dm/tin-tuc": "/bai-viet/",
    "page/2": "/bai-viet/",
    "page/3": "/bai-viet/",
    "page/4": "/bai-viet/",
    "page/17": "/bai-viet/",
    "cach-tao-avatar-bang-ai": "/50-phong-cach-tao-hinh-voi-chatgpt-plus/",
    "huong-dan-prompt-tao-anh-ngoi-nha-bup-be-tu-hinh-anh-cua-ban-bang-chatgpt": "/50-phong-cach-tao-hinh-voi-chatgpt-plus/",
    "huong-dan-prompt-tao-anh-hop-do-choi-figure-tu-hinh-anh-cua-ban-bang-chatgpt": "/50-phong-cach-tao-hinh-voi-chatgpt-plus/",
    "tong-hop-cach-tao-anh-quang-cao-bang-chatgpt": "/50-phong-cach-tao-hinh-voi-chatgpt-plus/",
    "co-dinh-nhan-vat-trong-dreamina": "/trinh-tao-anh-dreamina-ai-la-gi/",
    "ai-text-to-cad-cong-custao-cad-tu-van-ban": "/ai-text-to-cad-cong-cu-ai-tao-cad-tu-van-ban/",
    "300-prompt-mau-der-openai": "/300-prompt-mau-cua-openai/",
    "7-mau-chatgpt-prompt-huu-ich": "/9-prompt-bat-tu-duy-phan-bien/",
    "tai-lieu-hoc-ai-tri-tue-nhan-tao": "/tu-hoc-ai-cho-nguoi-moi-bat-dau-tu-hoc-ai-trong-6-tuan/",
    "khoa-hoc-ai-cho-cong-dong-cua-intel": "/tu-hoc-ai-cho-nguoi-moi-bat-dau-tu-hoc-ai-trong-6-tuan/",
    "ung-dung-ai-vao-ban-hang-9-minh-chung-thanh-cong": "/xay-dung-ai-agent-ban-hang-cskh-bang-dify/",
    "open-ai-gioi-thieu-bo-cong-cu-tao-ai-agent-responses-api": "/lap-trinh-ai-agent-bang-python-voi-tool-calling/",
    "cong-ty-klarna-ung-dung-tro-ly-ai-duoc-ho-tro-boi-openai-vao-cskh": "/xay-dung-ai-agent-ban-hang-cskh-bang-dify/",
    "ky-nghe-ngu-canh-cho-ai-agents-nhung-bai-hoc-tu-hanh-trinh-xay-dung-manus": "/thiet-ke-he-thong-multi-agent-phoi-hop-nhieu-tac-nhan/",
    "46-du-doan-ve-ai-cua-greg-isenberg": "/bai-viet/",
    "chatgpt-memory-ai-da-co-the-ghi-nho-dai-han": "/ai-agent-la-gi-khac-chatbot-the-nao/",
}

e = html.escape

COPY_JS = """<script>
(function(){
  document.querySelectorAll('.prose pre').forEach(function(pre){
    var wrap=document.createElement('div');
    wrap.className='pre-wrap';
    pre.parentNode.insertBefore(wrap,pre);
    wrap.appendChild(pre);
    var btn=document.createElement('button');
    btn.type='button';
    btn.className='copy-btn';
    btn.textContent='Sao chép';
    btn.addEventListener('click',function(){
      var txt=pre.textContent.trim();
      if(navigator.clipboard&&navigator.clipboard.writeText){
        navigator.clipboard.writeText(txt).then(done,fallback);
      }else{fallback();}
      function fallback(){
        var ta=document.createElement('textarea');
        ta.value=txt;ta.style.position='fixed';ta.style.opacity='0';
        document.body.appendChild(ta);ta.select();
        try{document.execCommand('copy');}catch(e){}
        document.body.removeChild(ta);done();
      }
      function done(){
        btn.textContent='Đã sao chép ✓';btn.classList.add('ok');
        setTimeout(function(){btn.textContent='Sao chép';btn.classList.remove('ok');},1800);
      }
    });
    wrap.appendChild(btn);
  });
})();
</script>"""


def parse(path):
    head_part, _, body = path.read_text(encoding="utf-8").partition("\n\n")
    meta = {"faq": []}
    for line in head_part.splitlines():
        key, _, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if key == "faq":
            q, _, a = value.partition("||")
            meta["faq"].append((q.strip(), a.strip()))
        else:
            meta[key] = value
    meta["body"] = render_figs(body.strip())
    return meta


def render_figs(body):
    def sub(m):
        name, _, cap = m.group(1).partition("|")
        return f'<figure class="figure">{FIGS[name.strip()]()}<figcaption>{e(cap.strip())}</figcaption></figure>'

    def sub_ui(m):
        parts = [p.strip() for p in m.group(1).split("|")]
        name = parts[0]
        alt = parts[1] if len(parts) > 1 else ""
        cap = parts[2] if len(parts) > 2 else alt
        return (
            f'<figure class="figure figure-ui">'
            f'<img src="/images/guides/{e(name)}.png" alt="{e(alt)}" width="1200" height="720" loading="lazy" decoding="async">'
            f'<figcaption>{e(cap)}</figcaption></figure>'
        )

    body = re.sub(r"\{\{fig:(.*?)\}\}", sub, body)
    body = re.sub(r"\{\{ui:(.*?)\}\}", sub_ui, body)
    return re.sub(r"(<table>.*?</table>)", r'<div class="table-wrap">\1</div>', body, flags=re.S)


def toc(body):
    items = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    if not items:
        return ""
    lis = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
    return f'<nav class="toc" aria-label="Mục lục"><strong>Nội dung bài viết</strong><ol>{lis}</ol></nav>'


def faq_html(faq):
    if not faq:
        return ""
    rows = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    return f'<section class="faq" aria-labelledby="faq-title"><h2 id="faq-title">Câu hỏi thường gặp</h2>{rows}</section>'


def head(title, description, url, og_type="website", extra="", image="default"):
    return f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0f2036">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{url}">
<meta property="og:locale" content="vi_VN">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og/{image}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/og/{image}.png">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/article.css">
{extra}</head>
"""


def chrome_top():
    return f"""<body>
<div class="topbar">Học AI Agent bằng tiếng Việt — <span>áp dụng vào công việc thật.</span></div>
<header class="wrap nav">
<a class="brand" href="/" aria-label="{SITE_NAME}, về trang chủ"><span class="brandmark"><img src="/assets/logo.svg" alt="" width="38" height="38"></span><span>aiagent<span style="color:#4a86e8">.vn</span></span></a>
<nav class="navlinks" aria-label="Điều hướng chính"><a href="/">Trang chủ</a><a href="/bai-viet/">Bài viết</a><a href="/#explore">Tài nguyên</a><a href="/about/">Giới thiệu</a></nav>
</header>
"""


def chrome_bottom(extra_js=""):
    return f"""<footer class="wrap footer"><div>© 2026 aiagent.vn · Cổng kiến thức AI Agent bằng tiếng Việt</div>
<nav aria-label="Điều hướng cuối trang"><a href="/">Trang chủ</a><a href="/bai-viet/">Tất cả bài viết</a><a href="/about/">Giới thiệu</a><a href="tel:0375839806">{PHONE_LABEL}</a></nav></footer>
{extra_js}</body>
</html>
"""


def jsonld(*objs):
    return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in objs)


def pick_related(a, all_articles):
    slug = a["slug"]
    my_clusters = [name for name, members in CLUSTERS.items() if slug in members]
    my_tokens = set(re.findall(r"[a-zà-ỹ0-9]+", a.get("keyword", "").lower()))
    idx = ORDER.index(slug)
    scored = []
    for pos, other_slug in enumerate(ORDER):
        if other_slug == slug:
            continue
        other = all_articles[other_slug]
        score = 0
        for cname in my_clusters:
            if other_slug in CLUSTERS[cname]:
                score += 6
        if other["category"] == a["category"]:
            score += 2
        other_tokens = set(re.findall(r"[a-zà-ỹ0-9]+", other.get("keyword", "").lower()))
        score += min(len(my_tokens & other_tokens), 4)
        dist = (pos - idx) % len(ORDER)
        scored.append((-score, dist, other))
    scored.sort(key=lambda x: (x[0], x[1]))
    return [x[2] for x in scored[:3]]


def article_page(a, all_articles):
    url = f"{SITE}/{a['slug']}/"
    crumbs = [("Trang chủ", f"{SITE}/"), ("Bài viết", f"{SITE}/bai-viet/"), (a["title"], url)]
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": a["title"],
            "description": a["description"],
            "inLanguage": "vi-VN",
            "datePublished": a["published"],
            "dateModified": a.get("updated", a["published"]),
            "mainEntityOfPage": url,
            "image": f"{SITE}/og/{a['slug']}.png",
            "keywords": a["keyword"],
            "author": {"@type": "Organization", "name": SITE_NAME, "url": SITE},
            "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE},
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)
            ],
        },
    ]
    if a["faq"]:
        schema.append(
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}}
                    for q, ans in a["faq"]
                ],
            }
        )
    related = pick_related(a, all_articles)
    rel = "".join(
        f'<a href="/{r["slug"]}/"><small>{e(r["category"])}</small><strong>{e(r["title"])}</strong></a>' for r in related
    )
    hero_img = ""
    if a.get("image"):
        alt_txt = e(a.get("image_alt", a["title"]))
        cap_txt = e(a.get("image_caption", a["title"]))
        hero_img = f'<figure class="figure figure-img hero-fig"><img src="{e(a["image"])}" alt="{alt_txt}" width="960" height="600" loading="eager" fetchpriority="high" decoding="async"><figcaption>{cap_txt}</figcaption></figure>\n'
    return (
        head(f"{a['title']} | {SITE_NAME}", a["description"], url, "article", jsonld(*schema), a["slug"])
        + chrome_top()
        + f"""<main class="narrow">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Trang chủ</a> › <a href="/bai-viet/">Bài viết</a> › {e(a['category'])}</nav>
<header class="article-head"><span class="kicker">{e(a['category'])}</span><h1>{e(a['title'])}</h1>
<p class="lede">{e(a['description'])}</p>
<div class="meta"><span>Đăng ngày <time datetime="{a['published']}">{fmt_date(a['published'])}</time></span><span>Cập nhật <time datetime="{a.get('updated', a['published'])}">{fmt_date(a.get('updated', a['published']))}</time></span><span>{a['read']} phút đọc</span></div></header>
{hero_img}{toc(a['body'])}
<article class="prose">
{a['body']}
</article>
{faq_html(a['faq'])}
<aside class="related" aria-labelledby="related-title"><h2 id="related-title">Đọc tiếp cùng chủ đề</h2><div class="related-grid">{rel}</div></aside>
<section class="cta" aria-labelledby="cta-title"><h2 id="cta-title">Cần triển khai AI Agent cho công việc của bạn?</h2><p>Mô tả quy trình bạn muốn tự động hóa, chúng tôi sẽ giúp chọn hướng đi phù hợp và thử nghiệm với quy mô nhỏ trước.</p><a class="btn" href="tel:0375839806">{PHONE_LABEL}</a></section>
</main>
"""
        + chrome_bottom(COPY_JS)
    )


def fmt_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)}/{int(m)}/{y}"


def index_page(all_articles):
    url = f"{SITE}/bai-viet/"
    title = f"Bài viết về AI Agent & Prompt bằng tiếng Việt | {SITE_NAME}"
    desc = "Tổng hợp bài viết hướng dẫn AI Agent và kỹ thuật Prompt bằng tiếng Việt: khái niệm, chọn công cụ, tạo agent đầu tiên, tự động hóa quy trình và ứng dụng doanh nghiệp."
    cats = ["All", "Learn", "Tools", "Agents", "Automation", "Tutorials"]
    cat_labels = {"All": "Tất cả"}
    filter_btns = "".join(
        f'<button type="button" class="filter{" active" if c == "All" else ""}" data-filter="{c}" aria-pressed="{"true" if c == "All" else "false"}">{cat_labels.get(c, c)}</button>'
        for c in cats
    )
    def card_html(a):
        thumb = ""
        if a.get("image"):
            alt_txt = e(a.get("image_alt", a["title"]))
            thumb = f'<img class="card-thumb" src="{e(a["image"])}" alt="{alt_txt}" width="480" height="300" loading="lazy" decoding="async">'
        return f'<a class="card" href="/{a["slug"]}/" data-cat="{e(a["category"])}" data-kw="{e(a.get("keyword", ""))}">{thumb}<small>{e(a["category"])} · {a["read"]} phút đọc</small><h2>{e(a["title"])}</h2><p>{e(a["description"])}</p></a>'

    cards = "".join(card_html(all_articles[s]) for s in ORDER)
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": "Bài viết về AI Agent",
            "url": url,
            "inLanguage": "vi-VN",
            "hasPart": [{"@type": "Article", "headline": all_articles[s]["title"], "url": f"{SITE}/{s}/"} for s in ORDER],
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "Bài viết", "item": url},
            ],
        },
    ]
    filter_js = """<script>
(function(){
  var btns=[].slice.call(document.querySelectorAll('.filter'));
  var cards=[].slice.call(document.querySelectorAll('.index-grid .card'));
  var input=document.getElementById('article-search');
  var empty=document.getElementById('article-empty');
  var active='All';
  function run(){
    var q=(input.value||'').trim().toLocaleLowerCase('vi');
    var shown=0;
    cards.forEach(function(c){
      var okCat=(active==='All'||c.dataset.cat===active);
      var hay=(c.textContent+' '+(c.dataset.kw||'')).toLocaleLowerCase('vi');
      var okQ=!q||hay.indexOf(q)!==-1;
      c.hidden=!(okCat&&okQ);
      if(!c.hidden) shown++;
    });
    empty.classList.toggle('show',shown===0);
    btns.forEach(function(b){
      var on=b.dataset.filter===active;
      b.classList.toggle('active',on);
      b.setAttribute('aria-pressed',String(on));
    });
  }
  btns.forEach(function(b){b.addEventListener('click',function(){active=b.dataset.filter;run();});});
  input.addEventListener('input',run);
})();
</script>"""
    return (
        head(title, desc, url, "website", jsonld(*schema))
        + chrome_top()
        + f"""<main class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Trang chủ</a> › Bài viết</nav>
<header class="article-head"><span class="kicker">Thư viện · {len(ORDER)} bài viết</span><h1>Bài viết về AI Agent &amp; Prompt bằng tiếng Việt</h1><p class="lede" style="max-width:740px">Từ khái niệm nền tảng, kỹ thuật viết prompt thực dụng đến cách tự tay xây và triển khai AI Agent trong công việc.</p></header>
<div class="index-controls"><div class="filters" role="group" aria-label="Lọc theo chủ đề">{filter_btns}</div><label class="search-box"><span aria-hidden="true">⌕</span><input id="article-search" type="search" placeholder="Tìm bài viết, prompt, công cụ..." aria-label="Tìm bài viết"></label></div>
<div class="index-grid">{cards}</div>
<p class="empty-msg" id="article-empty">Chưa có bài viết phù hợp. Hãy thử từ khóa khác.</p>
</main>
"""
        + chrome_bottom(filter_js)
    )


def about_page():
    url = f"{SITE}/about/"
    title = f"Giới thiệu về {SITE_NAME} | aiagent.vn"
    desc = "aiagent.vn là cổng kiến thức tiếng Việt về AI Agent, kỹ thuật viết prompt và tự động hóa quy trình thực tế cho cá nhân và doanh nghiệp nhỏ tại Việt Nam."
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "AboutPage",
            "name": f"Giới thiệu {SITE_NAME}",
            "url": url,
            "inLanguage": "vi-VN",
            "description": desc,
        },
        {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": SITE_NAME,
            "url": SITE,
            "logo": f"{SITE}/assets/logo.svg",
            "telephone": "+84-375-839-806",
            "areaServed": "VN",
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "Giới thiệu", "item": url},
            ],
        },
    ]
    return (
        head(title, desc, url, "website", jsonld(*schema), "about")
        + chrome_top()
        + f"""<main class="narrow">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Trang chủ</a> › Giới thiệu</nav>
<header class="article-head"><span class="kicker">Về chúng tôi</span><h1>AI Agent Việt Nam — Học để làm được việc thật</h1>
<p class="lede">aiagent.vn tập trung biên soạn hướng dẫn rõ ràng, dễ kiểm chứng bằng tiếng Việt về AI Agent, kỹ thuật viết prompt và tự động hóa quy trình cho cá nhân và doanh nghiệp.</p></header>
<article class="prose">
<h2>Sứ mệnh của aiagent.vn</h2>
<p>Tin tức về AI thay đổi từng ngày, nhưng phần lớn người đi làm và chủ doanh nghiệp nhỏ chỉ cần câu trả lời thẳng thắn cho ba câu hỏi: <strong>công cụ này làm được gì thật</strong>, <strong>bắt đầu từ đâu ít tốn kém nhất</strong>, và <strong>làm sao kiểm soát rủi ro khi đưa vào quy trình</strong>.</p>
<div class="about-grid">
<div class="about-card"><h3>Kiến thức nền rõ ràng</h3><p>Giải thích các khái niệm như AI Agent, MCP, JSON Prompt hay mô hình mã nguồn mở bằng ngôn ngữ đời thường, kèm sơ đồ trực quan.</p></div>
<div class="about-card"><h3>Mẫu thực hành dùng ngay</h3><p>Mỗi bài hướng dẫn đều có quy trình từng bước, mẫu câu lệnh sao chép được ngay và danh sách lỗi thường gặp để tránh mất thời gian.</p></div>
<div class="about-card"><h3>Tư duy kiểm soát rủi ro</h3><p>Không thần thánh hóa AI: luôn chỉ rõ khi nào automation đơn giản là đủ, và khi nào cần con người duyệt bước cuối.</p></div>
<div class="about-card"><h3>Đồng hành triển khai</h3><p>Tư vấn chọn công cụ và dựng thử nghiệm (pilot) quy mô nhỏ trước khi doanh nghiệp đầu tư mở rộng.</p></div>
</div>
<h2>Nguyên tắc biên tập</h2>
<ul>
<li><strong>Ưu tiên tính thực dụng:</strong> chỉ đưa vào bài những bước, bảng so sánh và mẫu prompt có thể kiểm chứng ngay.</li>
<li><strong>Cập nhật thường xuyên:</strong> rà soát lại hướng dẫn khi công cụ AI thay đổi tính năng hoặc mô hình mới ra mắt.</li>
<li><strong>Minh bạch về giới hạn:</strong> luôn nêu rõ lưu ý quyền riêng tư, bảo mật dữ liệu nội bộ và chi phí vận hành thực tế.</li>
</ul>
<h2>Bắt đầu khám phá</h2>
<p>Nếu bạn mới ghé thăm, hãy xem <a href="/ai-agent-la-gi-khac-chatbot-the-nao/">AI Agent là gì và khác chatbot ở điểm nào</a>, hoặc duyệt toàn bộ <a href="/bai-viet/">thư viện bài viết</a>.</p>
</article>
<section class="cta" aria-labelledby="cta-about"><h2 id="cta-about">Trao đổi trực tiếp về nhu cầu AI của bạn</h2><p>Bạn muốn tìm hiểu giải pháp tự động hóa cho đội ngũ hoặc cần tư vấn lộ trình học và áp dụng AI thực tế?</p><a class="btn" href="tel:0375839806">{PHONE_LABEL}</a></section>
</main>
"""
        + chrome_bottom()
    )


def redirect_page(target_path):
    target_url = f"{SITE}{target_path}"
    return f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Đang chuyển hướng… | {SITE_NAME}</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{target_url}">
<meta http-equiv="refresh" content="0;url={target_path}">
<script>window.location.replace({json.dumps(target_path)});</script>
</head>
<body style="font-family:sans-serif;padding:40px;text-align:center">
<p>Nội dung đã được chuyển tới <a href="{target_path}">{target_url}</a>.</p>
</body>
</html>
"""


def main():
    articles = {}
    for p in sorted(CONTENT.glob("*.html")):
        a = parse(p)
        articles[a["slug"]] = a
    missing = set(ORDER) ^ set(articles)
    if missing:
        raise SystemExit(f"ORDER và content/ không khớp: {sorted(missing)}")

    for a in articles.values():
        out = DIST / a["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(article_page(a, articles), encoding="utf-8")

    (DIST / "bai-viet").mkdir(exist_ok=True)
    (DIST / "bai-viet" / "index.html").write_text(index_page(articles), encoding="utf-8")

    (DIST / "about").mkdir(exist_ok=True)
    (DIST / "about" / "index.html").write_text(about_page(), encoding="utf-8")

    for old_path, target_path in REDIRECTS.items():
        if old_path in articles:
            continue
        out = DIST / old_path
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(redirect_page(target_path), encoding="utf-8")

    urls = [
        (f"{SITE}/", SITE_UPDATED, "1.0"),
        (f"{SITE}/bai-viet/", SITE_UPDATED, "0.8"),
        (f"{SITE}/about/", SITE_UPDATED, "0.7"),
    ]
    urls += [(f"{SITE}/{s}/", articles[s].get("updated", articles[s]["published"]), "0.9") for s in ORDER]
    sm = "".join(
        f"<url><loc>{u}</loc><lastmod>{d}</lastmod><priority>{p}</priority></url>\n" for u, d, p in urls
    )
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n',
        encoding="utf-8",
    )
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print(f"Đã sinh {len(articles)} bài viết, trang chuyên mục, /about/, {len(REDIRECTS)} trang chuyển hướng, sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
