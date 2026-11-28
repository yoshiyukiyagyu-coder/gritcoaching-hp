#!/usr/bin/env python3
"""ブログ一覧（blog.html）と記事ページ（blog-post.html）のデザイン見本を作る。

ヘッダー・CTA・フッターは index.html から取り、記事は現行サイトの実データを使う。
使い方: python3 tools/build_blog_mock.py
"""
import html
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://gritcoaching.co.jp/wp-json/wp/v2/blog"
SAMPLE_POST_ID = 2031  # 記事ページの見本にする記事

# アイキャッチ未設定のため、見本では自社の写真を仮に当てる
THUMBS = {
    2031: "camp-u12.jpg",
    2006: "blog-1.jpg",
    2286: "course-u15.jpg",
    2026: "blog-2.jpg",
    2001: "course-u12.jpg",
}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def excerpt(content):
    m = re.search(r"META_DESCRIPTION: (.*?) -->", content)
    return m.group(1).strip() if m else ""


def card(p, with_excerpt=True):
    ex = f'\n              <p class="blog-excerpt">{p["excerpt"]}</p>' if with_excerpt and p["excerpt"] else ""
    return f"""        <article class="blog-card">
          <a href="blog-post.html">
            <div class="blog-thumb">
              <img src="assets/images/{p["thumb"]}" alt="" loading="lazy">
            </div>
            <div class="blog-card-body">
              <div class="blog-meta"><span class="blog-tag">ブログ</span><p class="blog-date">{p["date"]}</p></div>
              <h3 class="blog-title">{p["title"]}</h3>{ex}
            </div>
          </a>
        </article>"""


def page(title, main):
    src = (ROOT / "index.html").read_text(encoding="utf-8")
    header = re.search(r'  <header class="site-header".*?</header>', src, re.S).group(0)
    cta_footer = re.search(r'  <section class="cta" id="contact">.*?</footer>', src, re.S).group(0)
    shared = header + "\n" + cta_footer
    shared = shared.replace('href="/" class="header-logo"', 'href="index.html" class="header-logo"')
    shared = shared.replace('href="#blog"', 'href="blog.html"')
    shared = re.sub(r'href="#(?!contact)', 'href="index.html#', shared)
    header, cta_footer = shared.split("\n  <section class=\"cta\"", 1)
    cta_footer = '  <section class="cta"' + cta_footer
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}｜グリットコーチング・ジャパン株式会社</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Montserrat:wght@400;600;700;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/main.css">
  <link rel="stylesheet" href="assets/css/blog.css">
</head>
<body>
{header}
{main}
{cta_footer}

  <script src="assets/js/main.js"></script>
</body>
</html>
"""


def main():
    posts = []
    for d in fetch(API + "?per_page=20&_fields=id,date,title,content"):
        posts.append({
            "id": d["id"],
            "date": d["date"][:10].replace("-", "."),
            "title": html.unescape(d["title"]["rendered"]),
            "excerpt": excerpt(d["content"]["rendered"]),
            "content": d["content"]["rendered"],
            "thumb": THUMBS.get(d["id"], "blog-1.jpg"),
        })

    # ===== 一覧 =====
    first, rest = posts[0], posts[1:]
    archive = f"""  <section class="page-hero">
    <div class="page-hero-inner">
      <ol class="breadcrumb"><li><a href="index.html">ホーム</a></li><li>ブログ</li></ol>
      <span class="section-label">BLOG</span>
      <h1 class="page-hero-title">ブログ</h1>
      <p class="page-hero-lead">元Jリーガーのコーチ陣が、子どものサッカーと成長について、グラウンドで見てきたことをお伝えします。</p>
    </div>
  </section>

  <section class="blog-archive">
    <div class="blog-archive-inner">
      <article class="blog-pickup">
        <a href="blog-post.html">
          <div class="blog-thumb">
            <img src="assets/images/{first["thumb"]}" alt="">
          </div>
          <div>
            <p class="blog-pickup-label">LATEST</p>
            <h2 class="blog-title">{first["title"]}</h2>
            <p class="blog-excerpt">{first["excerpt"]}</p>
            <div class="blog-meta"><span class="blog-tag">ブログ</span><p class="blog-date">{first["date"]}</p></div>
          </div>
        </a>
      </article>
      <div class="blog-grid">
{chr(10).join(card(p) for p in rest)}
      </div>
    </div>
  </section>
"""
    (ROOT / "blog.html").write_text(page("ブログ", archive), encoding="utf-8")

    # ===== 記事 =====
    post = next(p for p in posts if p["id"] == SAMPLE_POST_ID)
    body = post["content"]
    body = re.sub(r"<!-- META_DESCRIPTION:.*?-->", "", body)
    body = re.sub(r"<p>\s*<script.*</script>\s*</p>", "", body, flags=re.S)
    # 現行記事に残っている差し込み用の仮URLをお問い合わせフォームに置き換える
    body = body.replace("{{FREE_TRIAL_URL}}", "https://gritcoaching.co.jp/contact/")
    related = [p for p in posts if p["id"] != SAMPLE_POST_ID][:3]
    single = f"""  <section class="page-hero post-hero">
    <div class="page-hero-inner post-hero-inner">
      <ol class="breadcrumb"><li><a href="index.html">ホーム</a></li><li><a href="blog.html">ブログ</a></li><li>記事</li></ol>
      <div class="blog-meta"><span class="blog-tag">ブログ</span><p class="blog-date">{post["date"]}</p></div>
      <h1 class="post-title">{post["title"]}</h1>
      <div class="post-author-mini">
        <img src="assets/images/tsujio.jpg" alt="">
        <p>辻尾 真二<span>グリットコーチング 代表 / 元プロサッカー選手</span></p>
      </div>
    </div>
  </section>

  <div class="post-cover">
    <img src="assets/images/{post["thumb"]}" alt="">
  </div>

  <article class="post-body">
{body}
  </article>

  <aside class="post-author">
    <div class="post-author-card">
      <img src="assets/images/tsujio.jpg" alt="辻尾真二">
      <div>
        <span class="section-label">WRITER</span>
        <p class="post-author-name">辻尾 真二</p>
        <p class="post-author-role">代表 / 元プロサッカー選手</p>
        <p class="post-author-bio">清水エスパルス、サンフレッチェ広島（2012年J1優勝）、大分トリニータ、ツエーゲン金沢、SC相模原でプレー。器用ではなくてもコツコツやり抜く力でプロへの道を拓いた経験から、グリットコーチングを統括する。</p>
      </div>
    </div>
  </aside>

  <section class="post-related">
    <div class="post-related-inner">
      <div class="blog-header">
        <span class="section-label">RELATED</span>
        <h2 class="section-title">ほかの記事</h2>
      </div>
      <div class="blog-grid">
{chr(10).join(card(p, with_excerpt=False) for p in related)}
      </div>
      <div class="blog-more">
        <a href="blog.html" class="blog-more-link">ブログ一覧へ →</a>
      </div>
    </div>
  </section>
"""
    (ROOT / "blog-post.html").write_text(page(post["title"], single), encoding="utf-8")
    print("wrote blog.html, blog-post.html")


if __name__ == "__main__":
    main()
