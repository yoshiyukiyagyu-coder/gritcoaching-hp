#!/usr/bin/env python3
"""snapshot/ の現行本文（2026-11-30 取得）から、リライト案の本文 drafts/*.html を作る。

各置換は「元の文字列がちょうど1回ある」ことを確認してから行う（ズレたら止まる）。
触らない部分は現行のまま残るので、差分は diff drafts/ と snapshot/ で確認できる。
実行: python3 docs/seo-rewrite-2026-11-30/build_drafts.py
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
SNAP = HERE / "snapshot"
OUT = HERE / "drafts"
OUT.mkdir(exist_ok=True)

LINE = "https://s.lmes.jp/landing-qr/2005957649-Lx6O9Wo7?uLand=tfTxc5"
U12 = "https://gritcoaching.co.jp/school/u12/"
U15 = "https://gritcoaching.co.jp/school/u15/"
LINK_STYLE = 'style="color:#000032;font-weight:700;text-decoration:underline;text-underline-offset:3px;"'
BOX_STYLE = 'style="margin:1.6em 0;padding:20px 24px;background:#f4f5fb;border-left:4px solid #ee0044;border-radius:8px;"'

META = json.loads((HERE / "meta.json").read_text())


def once(s, old, new):
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"置換元が {n} 件（1件のはず）: {old[:60]!r}")
    return s.replace(old, new)


def fix_jsonld(s, pid, extra_faq):
    """記事内の Article / FAQPage JSON-LD を新しい見出し・説明文・画像に合わせる。"""
    m = META[str(pid)]

    def repl(mt):
        d = json.loads(mt.group(1))
        if d.get("@type") == "Article":
            d["headline"] = m["post_title"]
            d["description"] = m["aioseo_description"]
            d["image"] = m["image"]
            d["dateModified"] = "__DATE_MODIFIED__"  # apply.py が適用日に置き換える
        elif d.get("@type") == "FAQPage":
            for q, a in extra_faq:
                d["mainEntity"].append({"@type": "Question", "name": q,
                                        "acceptedAnswer": {"@type": "Answer", "text": a}})
        return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + "\n</script>"

    s2, n = re.subn(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', repl, s, flags=re.S)
    if n != 2:
        raise SystemExit(f"{pid}: JSON-LD が {n} 個（2個のはず）")
    return s2


def faq_html(q, a):
    return f"<h3>Q. {q}</h3>\n<p>{a}</p>\n"


# ---------------------------------------------------------------- 2323 オフザボール
def build_2323():
    s = (SNAP / "2323-content.html").read_text()

    # 1) 冒頭に「先に答え」ボックス（検索語「オフザボールとは」「意味」に最初の画面で答える）
    answer = (
        f'<div class="answer-box" {BOX_STYLE}>'
        '<p style="margin:0 0 .6em;font-weight:700;color:#000032;">先に答え：オフザボールとは？</p>'
        '<p style="margin:0 0 .6em;"><strong>オフザボール（オフ・ザ・ボール／off the ball）とは、サッカーで自分がボールを持っていない時間と、その時間の動き・準備のこと</strong>です。'
        'プロの試合でも、1人の選手がボールを持っている時間は1試合で平均1分前後（研究により約53秒〜約81秒）。試合の大半は、ボールを持っていない時間です。</p>'
        '<p style="margin:0 0 .4em;">オフザボールが上手い選手は、主に次の3つをしています。</p>'
        '<p style="margin:0 0 .3em;">1. 首を振って、ボールが来る前に周りを見ておく</p>'
        '<p style="margin:0 0 .3em;">2. 次に起きることを予測して、立つ位置を先に決める</p>'
        '<p style="margin:0;">3. 自分が動くことで、味方のパスの選択肢を増やす</p>'
        "</div>"
    )
    s = once(s, "<p>こんにちは。GRITcoaching の辻尾です。</p>",
             "<p>こんにちは。GRITcoaching の辻尾です。</p>" + answer)

    # 2) 定義直後の導線に、小学生（U12）向けの一文を追加
    old_cta = (
        f'<a href="{U15}" {LINK_STYLE}>U15コース(中学1〜3年生)の内容・日程・料金を見る →</a>'
        f'<span style="margin:0 .6em;color:#999;">/</span><a href="{LINE}" style="color:#06C755;font-weight:700;">LINEで無料体験を申し込む</a></p></div>'
    )
    new_cta = old_cta[:-len("</div>")] + (
        '<p style="margin:12px 0 0;font-size:0.9rem;">小学生のお子さんには、U12コース（小学2〜6年生・金曜）があります。'
        "ボールの受け方・奪い方など、試合の大半を占める「ボールを持たない時間」の頭と身体の使い方を、元Jリーガーが直接指導しています。"
        f'<br><a href="{U12}" {LINK_STYLE}>U12コース(小学2〜6年生)の内容・日程・料金を見る →</a></p></div>'
    )
    s = once(s, old_cta, new_cta)

    # 3) 見出しを検索語（上手い選手／動き方）に合わせる
    s = once(s, "<h2>オフ・ザ・ボールで、うまい選手は何を考えているのか</h2>",
             "<h2>オフザボールが上手い選手の動き方3つ——何を考えているのか</h2>")

    # 4) 3つの動きのまとめ（効果）。本文中の研究・説明の範囲で書く
    effect = (
        "<p><strong>この3つが身につくと、何が変わるのか。</strong>"
        "ボールを受ける前に「見る」と「予測」が済んでいるので、受けた瞬間に次のプレーを選ぶ余裕が生まれます。"
        "首振りとパス成功の関係は「小さいが、プラス」という研究結果でしたが、そこに立ち位置と味方との関係づくりが重なると、"
        "ボールに触っていない時間も、チームのチャンスに関わり続けられるようになります。</p>\n"
    )
    anchor = '<div class="cta-inline" style="margin:2.4em 0;padding:20px 22px;border:2px solid #06C755;border-radius:12px;background:#f5fff8;">\n  <p style="margin:0 0 10px;font-weight:700;">「うちの子は、ボールのない時間に'
    s = once(s, anchor, effect + anchor)

    # 5) 表記・事実をコース公式ページ（/school/u15/）に合わせる
    s = s.replace("保崎淳", "保﨑淳")
    s = once(s, "<p>対象は中学生男女(中1〜中3)。毎週木曜日の19:00〜21:00、スポルティーボ南与野で活動しています。</p>",
             "<p>対象は中学生男女(中1〜中3)。木曜19:00〜21:00に、スポルティーヴォ南与野(さいたま市)で実地トレーニング(月3回)を行い、月1回はオンライン講義です。</p>")

    # 6) FAQ を1問追加（オンザボールとの違い）
    q = "オフザボールとオンザボールの違いは何ですか?"
    a = ("オンザボールは自分がボールを持っている時間とそのプレー、オフザボールはボールを持っていない時間とその動き・準備のことです。"
         "1人の選手がボールを持つ時間は試合のごく一部なので、評価の多くはオフザボールの質で決まります。")
    s = once(s, "<h3>Q. サッカーのインテリジェンスは、中学生からでも伸ばせますか?</h3>",
             faq_html(q, a) + "<h3>Q. サッカーのインテリジェンスは、中学生からでも伸ばせますか?</h3>")

    # 7) 末尾CTAに U12 への導線
    tail_old = f'<a href="{U15}" {LINK_STYLE}>U15コース(中学1〜3年生)の内容・日程・料金を見る →</a></p>\n</section>'
    tail_new = (f'<a href="{U15}" {LINK_STYLE}>U15コース(中学1〜3年生)の内容・日程・料金を見る →</a></p>\n'
                f'  <p style="margin:8px 0 0;font-size:0.9rem;"><a href="{U12}" {LINK_STYLE}>小学生は U12コース(小学2〜6年生)の内容・日程・料金を見る →</a></p>\n</section>')
    s = once(s, tail_old, tail_new)

    s = fix_jsonld(s, 2323, [(q, a)])
    (OUT / "2323-content.html").write_text(s)


# ---------------------------------------------------------------- 2286 プロになるには
def build_2286():
    s = (SNAP / "2286-content.html").read_text()

    # 1) 3つの道の直後に「この記事の要点（年代別）」。すべてインタビュー本文の発言から要約
    summary = (
        f'<div class="answer-box" {BOX_STYLE}>'
        '<p style="margin:0 0 .6em;font-weight:700;color:#000032;">この記事の要点：年代ごとに大事にしたいこと</p>'
        '<p style="margin:0 0 .4em;"><strong>小学生のうち</strong>：ボール扱いだけでなく、身体の土台づくり。辻尾は「今 GRITcoaching でやっているようなフィジカルのトレーニングは、当時まったくしてこなかった」と振り返っています。</p>'
        '<p style="margin:0 0 .4em;"><strong>中学・高校のチーム選び</strong>：強いチームかどうかより、そのチームの中心になれるか。トレセン経験がなく、中学は部活だった辻尾も、高校選手権での全国大会出場をきっかけにプロを目指しました。</p>'
        '<p style="margin:0;"><strong>どの年代でも</strong>：意欲を持ってやり抜く力（グリット）と、人の意見を聞ける素直さ。</p>'
        "</div>"
    )
    s = once(s, "プロへの道は一つではありません。</p></div>",
             "プロへの道は一つではありません。</p></div>" + summary)

    # 2) 「小学生の自分に会えるなら」の直後に U12 への導線（事実は /school/u12/ の記載に合わせる）
    u12_box = (
        f'<div class="cta-inline" {BOX_STYLE}>'
        '<p style="margin:0 0 8px;font-weight:700;color:#000032;">小学生のうちに、身体の土台をつくりたい方へ</p>'
        '<p style="margin:0 0 10px;font-size:0.9rem;">GRITcoaching のU12コース（小学2〜6年生・金曜・さいたま市南与野）は、元U-18/U-19日本代表フィジカルコーチの津越智雄がトレーニングを監修し、元Jリーガーの保﨑淳が毎回直接指導しています。</p>'
        f'<p style="margin:0;font-size:0.9rem;"><a href="{U12}" {LINK_STYLE}>U12コース(小学2〜6年生)の内容・日程・料金を見る →</a>'
        f'<span style="margin:0 .6em;color:#999;">/</span><a href="{LINE}" style="color:#06C755;font-weight:700;">LINEで無料体験を申し込む</a></p>'
        "</div>"
    )
    s = once(s, "ゴールデンエイジの正解</a>で詳しく書いています。)</p>",
             "ゴールデンエイジの正解</a>で詳しく書いています。)</p>" + u12_box)

    # 3) 環境選びの中間CTAに U15 への導線
    s = s.replace("保崎淳", "保﨑淳")
    mid_old = (f'<p style="margin:0;"><a href="{LINE}" style="display:inline-block;padding:12px 22px;border-radius:999px;background:#06C755;color:#fff;font-weight:700;text-decoration:none;">LINEで無料体験を申し込む</a></p>\n</div>\n<h2>子供が試合に出られないとき')
    mid_new = (f'<p style="margin:0;"><a href="{LINE}" style="display:inline-block;padding:12px 22px;border-radius:999px;background:#06C755;color:#fff;font-weight:700;text-decoration:none;">LINEで無料体験を申し込む</a></p>\n'
               '  <p style="margin:12px 0 0;font-size:0.9rem;">中学生のお子さんには、U15コース（中学1〜3年生・木曜夜）があります。BoS理論の著者・河岸貴が監修したカリキュラムで、ボールを持っていない時間の判断を学びます。'
               f'<br><a href="{U15}" {LINK_STYLE}>U15コース(中学1〜3年生)の内容・日程・料金を見る →</a></p>\n'
               '</div>\n<h2>子供が試合に出られないとき')
    s = once(s, mid_old, mid_new)

    # 4) FAQ 追加（検索語「トレセン 経験 なし プロ」）
    q = "トレセン経験がなくても、プロサッカー選手になれますか?"
    a = ("トレセン経験の有無だけで決まるわけではありません。辻尾自身、地域のトレセンに選ばれたことはなく、中学は部活でプレーしていましたが、"
         "高校選手権で全国大会に出たことをきっかけに本格的にプロを目指しました。大切なのは、今いるチームで中心になれるか、そして意欲を持ってやり抜けるかです。")
    s = once(s, "<h3>Q. 中学のチームは、強豪を選べば正解ですか？</h3>",
             faq_html(q, a) + "<h3>Q. 中学のチームは、強豪を選べば正解ですか？</h3>")

    # 5) 末尾CTAに U12/U15 の詳細ページ
    tail_old = 'text-decoration:none;">LINEで無料体験を申し込む</a></p></section>'
    tail_new = ('text-decoration:none;">LINEで無料体験を申し込む</a></p>'
                f'<p style="margin:12px 0 0;font-size:0.9rem;"><a href="{U12}" {LINK_STYLE}>U12コース(小学2〜6年生)を見る →</a>'
                f'<span style="margin:0 .6em;color:#999;">/</span><a href="{U15}" {LINK_STYLE}>U15コース(中学1〜3年生)を見る →</a></p></section>')
    s = once(s, tail_old, tail_new)

    s = fix_jsonld(s, 2286, [(q, a)])
    (OUT / "2286-content.html").write_text(s)


if __name__ == "__main__":
    build_2323()
    build_2286()
    print("drafts/2323-content.html, drafts/2286-content.html を作成しました")
