#!/usr/bin/env python3
"""スクールのコース詳細ページ（u12-school.html・u15-school.html）のデザイン見本を作る。

今の /u12-school/・/u15-school/（LP）の内容を、ホームページと同じヘッダー・フッター・配色で並べ直したもの。
本番の URL・LP には触らない。
使い方: python3 tools/build_school_mock.py
"""
from pathlib import Path

from build_blog_mock import page

ROOT = Path(__file__).resolve().parent.parent
LINE_URL = "https://s.lmes.jp/landing-qr/2005957649-Lx6O9Wo7?uLand=tfTxc5"

U12_MAIN = f"""  <section class="page-hero school-hero">
    <div class="page-hero-inner school-hero-inner">
      <div class="school-hero-text">
        <ol class="breadcrumb"><li><a href="index.html">ホーム</a></li><li><a href="index.html#course">スクール</a></li><li>U12フィジカルスキル</li></ol>
        <span class="section-label">COURSE / U12</span>
        <h1 class="page-hero-title">U12フィジカルスキル</h1>
        <p class="school-hero-catch">"ボールなし"の時間を、プロが鍛える。</p>
        <p class="page-hero-lead">ボールの受け方・奪い方・球際・身体の使い方。試合の大半を占める「ボールを持たない時間」の頭と身体の使い方を、元Jリーガーが直接指導する小学生向けのサッカースクールです。</p>
        <ul class="school-hero-tags">
          <li>小学2〜6年生</li>
          <li>金曜・月3回＋オンライン月1回</li>
          <li>さいたま市・南与野</li>
          <li>無料体験あり</li>
        </ul>
        <div class="school-hero-actions">
          <a href="{LINE_URL}" class="btn-primary">無料体験を申し込む（LINEで1分）</a>
          <a href="#price" class="school-link-light">料金・時間を見る ↓</a>
        </div>
      </div>
      <figure class="school-hero-photo">
        <img src="assets/images/course-u12.webp" alt="球際で競り合う選手たち">
      </figure>
    </div>
  </section>

  <nav class="school-toc" aria-label="このページの目次">
    <div class="school-toc-inner">
      <a href="#overview">概要</a>
      <a href="#why">なぜ今か</a>
      <a href="#method">指導の特徴</a>
      <a href="#program">練習内容</a>
      <a href="#coaches">指導陣</a>
      <a href="#voices">保護者の声</a>
      <a href="#price">料金・時間</a>
      <a href="#faq">よくある質問</a>
      <a href="#trial">無料体験</a>
    </div>
  </nav>

  <section class="school-section" id="overview">
    <div class="school-inner">
      <span class="section-label">OVERVIEW</span>
      <h2 class="section-title">コース概要</h2>
      <dl class="school-facts">
        <div><dt>対象</dt><dd>小学2〜6年生<br><small>サッカーチームに所属して1年以上の方</small></dd></div>
        <div><dt>日時</dt><dd>金曜 17:00〜／18:30〜<br><small>実地トレーニング月3回（1回75分）＋オンライン講義月1回<br>2〜4年生 17:00〜18:15／5・6年生 18:30〜19:45</small></dd></div>
        <div><dt>会場</dt><dd>スポルティーヴォ南与野<br><small>埼玉県さいたま市</small></dd></div>
        <div><dt>月額</dt><dd>15,000円（税抜）<br><small>入会金 10,000円（税抜）・別途ユニフォーム代</small></dd></div>
        <div><dt>定員</dt><dd>各クラス20名<br><small>定員に達し次第、締め切ります</small></dd></div>
        <div><dt>指導</dt><dd>元Jリーガーが直接指導<br><small>元U-18/U-19日本代表フィジカルコーチ監修</small></dd></div>
      </dl>
      <p class="school-notice"><strong>短期集中トレーニングに参加されたご家庭へ</strong>　入会金10,000円が無料になります。あの2日間で見えた変化を、続けて積み上げませんか。</p>
    </div>
  </section>

  <section class="school-section school-section--gray" id="problem">
    <div class="school-inner school-split">
      <div>
        <span class="section-label">PROBLEM</span>
        <h2 class="section-title">こんな姿に、<br>心当たりは<br>ありませんか？</h2>
      </div>
      <div>
        <ul class="school-checklist">
          <li>練習では上手いのに、試合になると消えてしまう</li>
          <li>ボールに触れる回数が少なく、試合での存在感が薄い</li>
          <li>1対1や球際で負けて、すぐにボールを失う</li>
          <li>ボールを持っていない時に、どこに動けばいいか分かっていない</li>
          <li>チームの練習だけでは物足りない。でも、何を足せばいいか分からない</li>
        </ul>
        <div class="school-prose">
          <p>選手1人がボールに触れられるのは、1試合でわずか数分と言われています。試合の80%以上は"ボールなし"の時間です。</p>
          <p>ボールを持っていない時に「どこに立つか・いつ動くか」というオフザボールの基本と、球際で勝つための身体の使い方は、チーム練習ではほとんど教えられていません。「球際負けるな！」「強くいけ！」という気持ちの指導だけでは、身につかないのです。</p>
          <p>ドリブルやテクニックのスクールはたくさんあります。GRITcoachingは、その"ボールなし"の時間を鍛える場所をつくりました。</p>
        </div>
      </div>
    </div>
  </section>

  <section class="school-section" id="why">
    <div class="school-inner school-split">
      <div>
        <span class="section-label">GOLDEN AGE</span>
        <h2 class="section-title">なぜ、"今"なのか</h2>
        <div class="school-prose">
          <p>神経系の発達は、12歳ごろまでにほぼ100%に達すると言われています（スキャモンの発育曲線）。</p>
          <p>見た動きをすぐに真似できる9〜12歳は「ゴールデンエイジ」と呼ばれ、身体操作やステップスキルの習得に最も適した時期とされています。この時期に"ボールなし"の動きの質まで鍛えられるかどうかが、その後の伸びを大きく左右します。</p>
        </div>
      </div>
      <figure class="school-chart">
        <svg viewBox="0 0 400 260" role="img" aria-label="スキャモンの発育曲線の概念図。神経型は12歳ごろまでにほぼ100%に達し、一般型は思春期にかけて伸びる。">
          <rect x="187" y="20" width="49" height="200" class="chart-band"/>
          <text x="211" y="192" text-anchor="middle" class="chart-band-label">ゴールデンエイジ</text>
          <text x="211" y="207" text-anchor="middle" class="chart-band-label">9〜12歳</text>
          <line x1="40" y1="220" x2="390" y2="220" class="chart-axis"/>
          <line x1="40" y1="20" x2="40" y2="220" class="chart-axis"/>
          <text x="32" y="24" text-anchor="end" class="chart-tick">100%</text>
          <text x="32" y="124" text-anchor="end" class="chart-tick">50</text>
          <text x="32" y="224" text-anchor="end" class="chart-tick">0</text>
          <text x="40" y="240" text-anchor="middle" class="chart-tick">0</text>
          <text x="105" y="240" text-anchor="middle" class="chart-tick">4</text>
          <text x="170" y="240" text-anchor="middle" class="chart-tick">8</text>
          <text x="236" y="240" text-anchor="middle" class="chart-tick">12</text>
          <text x="301" y="240" text-anchor="middle" class="chart-tick">16</text>
          <text x="366" y="240" text-anchor="middle" class="chart-tick">20歳</text>
          <path d="M40 220 C 80 120, 120 60, 200 40 S 300 24, 366 20" class="chart-line-neural"/>
          <path d="M40 220 C 80 160, 140 160, 220 150 S 300 60, 366 20" class="chart-line-general"/>
        </svg>
        <figcaption>
          <span class="chart-key chart-key--neural">神経型（運動神経・身体操作）</span>
          <span class="chart-key chart-key--general">一般型（身長・体重など）</span>
          <small>※スキャモンの発育曲線をもとにした概念図です。</small>
        </figcaption>
      </figure>
    </div>
  </section>

  <section class="school-section school-section--navy" id="method">
    <div class="school-inner">
      <span class="section-label">METHOD</span>
      <h2 class="section-title">"教わった"で終わらせず、<br>"試合で出る"まで持っていく</h2>
      <p class="school-lead-light">スクールで身につけた動きが週末の試合で出ないのは、練習と試合のあいだに"段差"があるからです。元U-18/U-19日本代表フィジカルコーチが監修したカリキュラムを、毎回4つのステップで積み上げ、その段差を埋めます。</p>
      <ol class="school-steps">
        <li><span class="school-step-num">01</span><p>思った通りに身体が動く</p></li>
        <li><span class="school-step-num">02</span><p>動きの型を覚える</p></li>
        <li><span class="school-step-num">03</span><p>判断の負荷の中で使う</p></li>
        <li><span class="school-step-num">04</span><p>試合形式で再現する</p></li>
      </ol>
    </div>
  </section>

  <section class="school-section" id="outcome">
    <div class="school-inner">
      <span class="section-label">OUTCOME</span>
      <h2 class="section-title">身につく力</h2>
      <div class="school-outcomes">
        <article class="school-outcome">
          <p class="school-outcome-label">攻撃面</p>
          <h3>"呼ばれる選手"になる</h3>
          <p>「今、どこに動くべきか」が分かるから、味方が顔を上げた瞬間に動き出せる。相手DFとの駆け引きに勝ち、フリーで受けたり、決定的なパスコースを作り出したりできる選手になります。</p>
          <blockquote>「次の日のサッカーで、ボールを受けれる回数が明らかに増えていた。」<cite>参加者アンケートより</cite></blockquote>
        </article>
        <article class="school-outcome">
          <p class="school-outcome-label">守備面</p>
          <h3>チームの「穴」を埋める判断力</h3>
          <p>常に周囲を認知し、自分の「立つべき場所」をすぐに修正できるようになるため、守備で迷う時間が短くなります。安定したプレーで、チームに欠かせない存在になっていきます。</p>
          <blockquote>「教わったタイミングを意識してディフェンスしたら、今までより抜かれなかった。」<cite>参加者アンケートより</cite></blockquote>
        </article>
        <article class="school-outcome">
          <p class="school-outcome-label">精神・意識面</p>
          <h3>"考えている顔"で試合をする</h3>
          <p>常に「次に何をすべきか」を考えているため、試合を通じて集中力が途切れません。局面ごとの最適な選択肢を知り、サッカーの原理原則を理解する選手へと成長します。</p>
          <blockquote>「サッカーに取り組む姿勢が大きく変わり、いつも自らイメージする習慣がつきました。」<cite>参加者アンケートより</cite></blockquote>
        </article>
      </div>
    </div>
  </section>

  <section class="school-section school-section--gray" id="program">
    <div class="school-inner">
      <span class="section-label">PROGRAM</span>
      <h2 class="section-title">練習内容</h2>
      <p class="school-lead">月ごとにテーマを決めて、"ボールなし"の時間に必要な力をバランス良く鍛えます。</p>
      <ul class="school-themes">
        <li>オフザボール（ボールを受ける）</li>
        <li>オフザボール（ボールを奪う）</li>
        <li>球際の強さ</li>
        <li>1v1の強さ</li>
        <li>走り方・身体操作</li>
      </ul>
      <h3 class="school-subtitle">1回75分の流れ</h3>
      <ol class="school-menu">
        <li><span>01</span><h4>コーディネーショントレーニング</h4><p>思った通りに身体を動かす身体操作のトレーニング。反応の速さやリズム感を養い、運動神経を鍛えます。</p></li>
        <li><span>02</span><h4>ステップスキルトレーニング</h4><p>テーマに応じたサイドステップ・クロスステップ・反転などを対人形式で習得。認知や判断力も養います。</p></li>
        <li><span>03</span><h4>1on1・2on2トレーニング</h4><p>実際の試合で起こり得る場面で、予測・判断・認知・味方へのサポートなどの「サッカー脳」を鍛えます。</p></li>
        <li><span>04</span><h4>ゲーム</h4><p>学んだ動きを試合形式で使います。ゲーム後はみんなで振り返りを行います。</p></li>
      </ol>
      <div class="school-extras">
        <article>
          <h3>年3回のフィジカル測定</h3>
          <p>データに基づいたフィードバックで、成長を確かめます。</p>
          <ul class="school-themes school-themes--small">
            <li>30mダッシュ</li><li>アジリティテスト</li><li>立ち幅跳び</li><li>垂直跳び</li><li>YO-YOテスト</li>
          </ul>
        </article>
        <article>
          <h3>月1回のオンライン講義</h3>
          <p>トレーニングの振り返りと次月のテーマ共有。自宅でできる体幹トレーニング・ストレッチ、メンタルコーチング、保護者の方に向けた栄養学の講義も行います。</p>
        </article>
      </div>
    </div>
  </section>

  <section class="coach school-coach" id="coaches">
    <div class="coach-inner">
      <div class="coach-header">
        <span class="section-label">COACH</span>
        <h2 class="section-title">指導陣</h2>
      </div>
      <div class="coach-grid">
        <article class="coach-card">
          <img decoding="async" loading="lazy" src="assets/images/hozaki.webp" alt="保﨑淳" class="coach-photo">
          <div class="coach-body">
            <p class="coach-role">メインコーチ</p>
            <h3 class="coach-name">保﨑 淳</h3>
            <div class="coach-divider"></div>
            <p class="coach-credentials">元Jリーガー</p>
            <p class="coach-bio">水戸ホーリーホック（2009-2011）、ザスパ草津（2012-2013）、ツエーゲン金沢（2014）、SC相模原（2016-2018）でプレー。毎回のトレーニングを直接指導します。</p>
          </div>
        </article>
        <article class="coach-card">
          <img decoding="async" loading="lazy" src="assets/images/tsukoshi.webp" alt="津越智雄" class="coach-photo">
          <div class="coach-body">
            <p class="coach-role">トレーニング監修</p>
            <h3 class="coach-name">津越 智雄</h3>
            <div class="coach-divider"></div>
            <p class="coach-credentials">元U-18/U-19日本代表フィジカルコーチ</p>
            <p class="coach-bio">蔚山現代（韓国1部・2016-2020）、FC町田ゼルビア（2021-2022）、U-18日本代表（2023）、横浜F・マリノス（2024）でフィジカルコーチを務める。2020年AFCアジアチャンピオンズリーグ優勝。</p>
          </div>
        </article>
        <article class="coach-card">
          <img decoding="async" loading="lazy" src="assets/images/tsujio.webp" alt="辻尾真二" class="coach-photo">
          <div class="coach-body">
            <p class="coach-role">スクール代表</p>
            <h3 class="coach-name">辻尾 真二</h3>
            <div class="coach-divider"></div>
            <p class="coach-credentials">元プロサッカー選手 / グリットコーチング・ジャパン株式会社 代表</p>
            <p class="coach-bio">清水エスパルス、サンフレッチェ広島、大分トリニータ、ツエーゲン金沢、SC相模原でプレー。</p>
          </div>
        </article>
      </div>
      <blockquote class="school-founder">
        <p>日本のサッカースクールを見ていて、サッカーに偏った動きばかりで、身体操作がおろそかになっている子が多いと感じていました。サッカーにおけるフィジカルスキルを身につければ、子どもたちはもっとサッカーを楽しめるはず。それが、このスクールを立ち上げた原体験です。</p>
        <p>僕自身、器用な選手ではありませんでした。それでも、コツコツと今やるべきことをやり続けて、プロへの階段を開くことができた。だから"やり抜く力（グリット）"は、プロになるかどうかに関わらず、社会で役立つ力だと思っています。</p>
        <cite>スクール代表　辻尾 真二</cite>
      </blockquote>
    </div>
  </section>

  <section class="school-section" id="voices">
    <div class="school-inner">
      <span class="section-label">VOICE</span>
      <h2 class="section-title">参加したご家庭の声</h2>
      <p class="school-lead">短期集中トレーニング・通期スクール参加者アンケートより（掲載の同意をいただいた回答を抜粋）</p>
      <ul class="school-voices">
        <li>技術だけでなく、上に行くための強い気持ちにまで踏み込んでくれるスクールは本当にありません。初日の帰宅後から『朝練したい』と言い出しました。</li>
        <li>次の日のサッカーで、ボールを受けれる回数が明らかに増えていた。</li>
        <li>教わったタイミングを意識してディフェンスしたら、今までより抜かれなかった。いいところはいい、悪いところははっきりダメだと言ってくれるので、分かりやすかった。</li>
        <li>トレーニング後、チーム練習に戻ってからも粘り強いディフェンスができており、本人にとっても物凄く刺激のある内容でした。</li>
        <li>通期でお世話になっていますが、サッカーに取り組む姿勢が大きく変わり、いつも自らイメージする習慣がつきました。</li>
      </ul>
    </div>
  </section>

  <section class="school-section school-section--gray" id="price">
    <div class="school-inner">
      <span class="section-label">PRICE &amp; SCHEDULE</span>
      <h2 class="section-title">料金・時間</h2>
      <div class="school-price-grid">
        <div class="school-price-card">
          <h3>料金</h3>
          <dl class="school-price-list">
            <div><dt>月額</dt><dd><span class="school-price-num">15,000</span>円（税抜）</dd></div>
            <div><dt>入会金</dt><dd><span class="school-price-num">10,000</span>円（税抜）</dd></div>
          </dl>
          <p class="school-price-sub">実地トレーニング1回あたり 5,000円</p>
          <h4>月額に含まれるもの</h4>
          <ul class="school-included">
            <li>月3回の実地トレーニング（1回75分・元Jリーガー直接指導）</li>
            <li>元U-18/U-19日本代表フィジカルコーチ監修カリキュラム</li>
            <li>月1回のオンライン講義（自宅トレーニング・メンタル・保護者向け栄養学）</li>
            <li>年3回のフィジカル測定とデータフィードバック</li>
          </ul>
          <p class="school-small">※別途ユニフォーム代が必要です。<br>※短期集中トレーニングの参加者は入会金が無料です。<br>※サッカーチームに所属して1年以上の方が対象です。</p>
        </div>
        <div class="school-price-card">
          <h3>金曜クラス</h3>
          <p class="school-venue">会場：スポルティーヴォ南与野（埼玉県さいたま市）</p>
          <table class="school-schedule">
            <thead><tr><th scope="col">クラス</th><th scope="col">時間</th></tr></thead>
            <tbody>
              <tr><th scope="row">小学2〜4年生</th><td>17:00〜18:15</td></tr>
              <tr><th scope="row">小学5・6年生</th><td>18:30〜19:45</td></tr>
            </tbody>
          </table>
          <p class="school-small">※実地トレーニングは月3回（1回75分）です。このほか、オンライン講義が月1回あります。<br>※各クラス定員20名。定員に達し次第、募集を締め切ります。</p>
        </div>
      </div>
    </div>
  </section>

  <section class="school-section" id="faq">
    <div class="school-inner">
      <span class="section-label">FAQ</span>
      <h2 class="section-title">よくある質問</h2>
      <div class="school-faq">
        <details open><summary>チームの練習と両立できますか？</summary><p>週1回・金曜夕方のみのため、チーム練習や週末の試合と両立できます。</p></details>
        <details><summary>ついていけるか不安です</summary><p>学年別クラス・各クラス定員20名です。上手さではなく「今の動きの質」に合わせて指導します。</p></details>
        <details><summary>体験には何が必要ですか？</summary><p>練習着・トレーニングシューズ（スパイク不可）・ボール・飲み物をご持参ください。いつもの練習と同じ準備で大丈夫です。</p></details>
      </div>
    </div>
  </section>

  <section class="school-section school-section--gray" id="trial">
    <div class="school-inner">
      <span class="section-label">FREE TRIAL</span>
      <h2 class="section-title">無料体験の流れ</h2>
      <ol class="school-flow">
        <li><span>01</span><p>LINEを追加し、届いたフォームに入力（1分）</p></li>
        <li><span>02</span><p>当日は、練習着・トレーニングシューズ（スパイク不可）・ボール・飲み物を持って会場へ</p></li>
        <li><span>03</span><p>通常クラスにそのまま参加（75分）</p></li>
        <li><span>04</span><p>終了後、コーチからお子さまの課題を直接フィードバック</p></li>
      </ol>
      <p class="school-small school-center">※その場で入会を決めていただく必要はありません。体験してから、ご家庭でご検討ください。</p>
      <div class="school-center"><a href="{LINE_URL}" class="btn-primary">無料体験を申し込む（LINEで1分）</a></div>
    </div>
  </section>

  <div class="school-sticky-cta">
    <a href="{LINE_URL}" class="btn-primary">無料体験を申し込む</a>
  </div>
"""


U15_MAIN = f"""  <section class="page-hero school-hero">
    <div class="page-hero-inner school-hero-inner">
      <div class="school-hero-text">
        <ol class="breadcrumb"><li><a href="index.html">ホーム</a></li><li><a href="index.html#course">スクール</a></li><li>U15インテリジェンス</li></ol>
        <span class="section-label">COURSE / U15</span>
        <h1 class="page-hero-title">U15インテリジェンス</h1>
        <p class="school-hero-catch">"考えろ"の、考え方を教える。</p>
        <p class="page-hero-lead">「今ピッチで何が起きているか」を読み、最適解を選ぶ力＝サッカーIQ。ドイツ・ブンデスリーガの育成現場で言語化された〈BoS理論〉をもとに、元Jリーガーが毎回直接指導する中学生向けのサッカースクールです。</p>
        <ul class="school-hero-tags">
          <li>中学1〜3年生（男女）</li>
          <li>木曜・月3回＋オンライン月1回</li>
          <li>さいたま市・南与野</li>
          <li>無料体験あり</li>
        </ul>
        <div class="school-hero-actions">
          <a href="{LINE_URL}" class="btn-primary">無料体験を申し込む（LINEで1分）</a>
          <a href="#price" class="school-link-light">料金・時間を見る ↓</a>
        </div>
      </div>
      <figure class="school-hero-photo">
        <img src="assets/images/course-u15.webp" alt="ボールを中心に動く選手たち">
      </figure>
    </div>
  </section>

  <nav class="school-toc" aria-label="このページの目次">
    <div class="school-toc-inner">
      <a href="#overview">概要</a>
      <a href="#why">なぜ今か</a>
      <a href="#bos">BoS理論</a>
      <a href="#method">指導の特徴</a>
      <a href="#program">練習内容</a>
      <a href="#coaches">指導陣</a>
      <a href="#voices">保護者の声</a>
      <a href="#price">料金・時間</a>
      <a href="#faq">よくある質問</a>
      <a href="#trial">無料体験</a>
    </div>
  </nav>

  <section class="school-section" id="overview">
    <div class="school-inner">
      <span class="section-label">OVERVIEW</span>
      <h2 class="section-title">コース概要</h2>
      <dl class="school-facts">
        <div><dt>対象</dt><dd>中学1〜3年生（男女）<br><small>サッカーチームに所属して1年以上の方</small></dd></div>
        <div><dt>日時</dt><dd>木曜 19:00〜21:00<br><small>実地トレーニング月3回（1回120分）＋オンライン講義月1回</small></dd></div>
        <div><dt>会場</dt><dd>スポルティーヴォ南与野<br><small>埼玉県さいたま市</small></dd></div>
        <div><dt>月額</dt><dd>20,000円（税抜）<br><small>入会金 10,000円（税抜）・別途ユニフォーム代</small></dd></div>
        <div><dt>定員</dt><dd>20名（先着順）<br><small>定員に達し次第、締め切ります</small></dd></div>
        <div><dt>指導</dt><dd>元Jリーガー 保﨑 淳が毎回指導<br><small>『現代サッカーの教科書 BoS理論』著者 河岸 貴 監修</small></dd></div>
      </dl>
      <p class="school-notice"><strong>短期集中トレーニングに参加されたご家庭へ</strong>　入会金10,000円が無料になります。あの2日間で見えた"判断"の変化を、毎月積み上げませんか。</p>
    </div>
  </section>

  <section class="school-section school-section--gray" id="problem">
    <div class="school-inner school-split">
      <div>
        <span class="section-label">PROBLEM</span>
        <h2 class="section-title">こんな姿に、<br>心当たりは<br>ありませんか？</h2>
      </div>
      <div>
        <ul class="school-checklist">
          <li>足元の技術はあるのに、中学に上がってから試合に出られない</li>
          <li>ボールを持てば何かできるのに、持っていない時間に消えている</li>
          <li>球際・当たり合いで、簡単にボールを失う</li>
          <li>「周りを見ろ」と言われるが、どこを見ればいいのか分かっていない</li>
          <li>セレクションや次のステップに向けて、"これが武器"と言えるものがない</li>
          <li>チームの練習だけでは足りない。でも、何を足せばいいか分からない</li>
        </ul>
        <div class="school-prose">
          <p>「もっと周りを見ろ」「球際で負けるな」と言われても、"どこを見るのか"も"いつ行くのか"も、教わっていません。</p>
          <p>原因は、お子さまの努力不足ではありません。「認知」と「判断」は言葉にするのが難しく、日本の育成現場では長いあいだ"気持ち"の問題として片づけられてきました。</p>
          <p>中学に上がると、相手は速く、強く、賢くなり、「止めて、見て、考える」時間は消えていきます。足元の技術だけで抜けてきた選手ほど、この壁にぶつかります。試合の大半を占める「ボールを持っていない時間の頭の使い方」を、言葉にして教える場所。それがこのスクールです。</p>
        </div>
      </div>
    </div>
  </section>

  <section class="school-section" id="why">
    <div class="school-inner school-split">
      <div>
        <span class="section-label">WHY NOW</span>
        <h2 class="section-title">なぜ、中学生の<br>"今"なのか</h2>
        <div class="school-prose">
          <p>運動神経などの神経系は、12歳ごろまでにほぼ完成すると言われています（スキャモンの発育曲線）。では中学生はもう遅いのか。逆です。ここから、伸びるものが入れ替わります。</p>
          <p>13〜15歳は身長・体重が急に伸びる時期です。体のサイズが変わっている最中に技術だけを積み増しても、試合では出にくくなります。</p>
          <p>一方でこの年代は、戦術的な理解力や論理的に考える力が伸びる時期ともされています。"判断"を言葉で受け取れるようになるのが、ちょうどこの3年間です。当たり負けも、寄せの速さも、"頭の使い方"で埋められる部分があります。</p>
        </div>
      </div>
      <figure class="school-chart">
        <svg viewBox="0 0 400 260" role="img" aria-label="スキャモンの発育曲線の概念図。神経型は12歳ごろにほぼ伸びきり、一般型（身長・体重）は13〜15歳に大きく伸びる。">
          <rect x="252" y="20" width="33" height="200" class="chart-band"/>
          <text x="268" y="192" text-anchor="middle" class="chart-band-label">13〜15歳</text>
          <text x="268" y="207" text-anchor="middle" class="chart-band-label">＝U-15</text>
          <line x1="40" y1="220" x2="390" y2="220" class="chart-axis"/>
          <line x1="40" y1="20" x2="40" y2="220" class="chart-axis"/>
          <text x="32" y="24" text-anchor="end" class="chart-tick">100%</text>
          <text x="32" y="124" text-anchor="end" class="chart-tick">50</text>
          <text x="32" y="224" text-anchor="end" class="chart-tick">0</text>
          <text x="40" y="240" text-anchor="middle" class="chart-tick">0</text>
          <text x="105" y="240" text-anchor="middle" class="chart-tick">4</text>
          <text x="170" y="240" text-anchor="middle" class="chart-tick">8</text>
          <text x="236" y="240" text-anchor="middle" class="chart-tick">12</text>
          <text x="301" y="240" text-anchor="middle" class="chart-tick">16</text>
          <text x="366" y="240" text-anchor="middle" class="chart-tick">20歳</text>
          <path d="M40 220 C 80 120, 120 60, 200 40 S 300 24, 366 20" class="chart-line-neural"/>
          <path d="M40 220 C 80 160, 140 160, 220 150 S 300 60, 366 20" class="chart-line-general"/>
        </svg>
        <figcaption>
          <span class="chart-key chart-key--neural">神経型（運動神経・身体操作）</span>
          <span class="chart-key chart-key--general">一般型（身長・体重など）</span>
          <small>※スキャモンの発育曲線をもとにした概念図です。年代の区分や呼び方は、育成の現場で一般に用いられている考え方によります。</small>
        </figcaption>
      </figure>
    </div>
  </section>

  <section class="school-section school-section--navy" id="bos">
    <div class="school-inner">
      <span class="section-label">BoS THEORY</span>
      <div class="school-bos-intro">
        <div>
          <h2 class="section-title">ボールを奪う時間も、<br>つなぐ時間も、<br>ぜんぶ「攻撃」だ。</h2>
          <p class="school-lead-light">〈BoS理論〉（Ball oriented Soccer）は、ドイツ・ブンデスリーガの育成現場で磨かれた、「ボールを基準に、11人が何を見て、何を選ぶか」を言語化した体系です。なぜその位置に立つのか、なぜそのタイミングで行くのかを、ひとつずつ原則として説明できるから、教わった側が自分で再現できます。カリキュラムは、次の3つを背骨にしています。</p>
        </div>
        <figure class="school-book">
          <img src="assets/images/bos-book.webp" alt="河岸貴 著『サッカー BoS理論 ボールを中心に考え、ゴールを奪う方法』の表紙" width="600" height="881" loading="lazy">
          <figcaption>カリキュラム監修・河岸 貴の著書<br><strong>『サッカー BoS理論』</strong></figcaption>
        </figure>
      </div>
      <div class="school-principles">
        <article><span class="school-step-num">01</span><h3>保持と非保持を、切り分けない</h3><p>守備は耐える時間ではなく、奪った瞬間が最大のチャンス。「奪う」も「つなぐ」も同じ"攻撃"として扱います。</p></article>
        <article><span class="school-step-num">02</span><h3>認知 → 判断 → 実行</h3><p>受けてから考えるのでは遅い。受ける前に、見て、決める。この順番を毎回のトレーニングで体に通します。</p></article>
        <article><span class="school-step-num">03</span><h3>自分で選べるようになる</h3><p>「なぜ今それを選んだのか」を自分の言葉で言えるところまで。監督に言われなくても、ピッチで正解を選べることがゴールです。</p></article>
      </div>
    </div>
  </section>

  <section class="school-section" id="method">
    <div class="school-inner">
      <span class="section-label">METHOD</span>
      <h2 class="section-title">"教わった"を、<br>"試合で出る"まで持っていく</h2>
      <p class="school-lead">スクールで身につけた判断が週末の試合で出ないのは、練習と試合のあいだに"段差"があるからです。毎回のトレーニングを4つのステップで積み上げ、その段差を埋めます。</p>
      <ol class="school-menu">
        <li><span>01</span><h4>原則を知る</h4><p>何を見て、何を選ぶか。言葉で先に渡します。</p></li>
        <li><span>02</span><h4>制限された状況で使う</h4><p>条件を絞り、原則を確実に再現させます。</p></li>
        <li><span>03</span><h4>判断の負荷を上げて使う</h4><p>相手のいる状況で、迷う時間を削っていきます。</p></li>
        <li><span>04</span><h4>ゲーム形式で再現する</h4><p>試合の中で出す。最後に全員で言葉にして終わります。</p></li>
      </ol>
      <p class="school-notice">月1回のオンライン講義でその月のテーマをインプットし、木曜のピッチで使い、翌月の講義で振り返る。インプットから振り返りまでを、1か月のサイクルで回します。</p>
    </div>
  </section>

  <section class="school-section school-section--gray" id="outcome">
    <div class="school-inner">
      <span class="section-label">OUTCOME</span>
      <h2 class="section-title">監督が、真っ先に名前を書く選手へ</h2>
      <div class="school-outcomes">
        <article class="school-outcome">
          <p class="school-outcome-label">攻撃面</p>
          <h3>受ける前に、次が決まっている</h3>
          <p>「今どこに動くべきか」が分かるから、味方が顔を上げた瞬間に動き出せる。囲まれても慌てず、プレスを引き込んでいなして前進できるようになります。</p>
          <blockquote>「次の日のサッカーで、ボールを受けれる回数が明らかに増えていた。」<cite>Grit 短期集中トレーニング 参加者アンケートより（2026年1月）</cite></blockquote>
        </article>
        <article class="school-outcome">
          <p class="school-outcome-label">守備面</p>
          <h3>"いつ奪いに行くか"が分かる</h3>
          <p>トリガー（合図）を読めるようになり、突っ込んで剥がされる回数が減ります。走る量ではなく、立つ場所と体の向きで相手の選択肢を先に消せるようになります。</p>
          <blockquote>「守備で出る、出ないの判断基準が分かったと言っていました。」<cite>U-15 短期集中トレーニング 参加者アンケートより（2026年7月）</cite></blockquote>
        </article>
        <article class="school-outcome">
          <p class="school-outcome-label">精神・意識面</p>
          <h3>指示待ちが、終わる</h3>
          <p>「なぜそれを選んだか」を自分の言葉で言えるようになります。常に次を考えているため、試合が終わるまで集中が途切れません。この"自分で考えて選ぶ力"は、ピッチを離れても残ります。</p>
          <blockquote>「サッカーに取り組む姿勢が大きく変わり、いつも自らイメージする習慣がつきました。」<cite>Grit 通期スクール 参加者アンケートより（2026年1月）</cite></blockquote>
        </article>
      </div>
      <p class="school-small">※（2026年1月）の2件は、U-15通期コースの開講前の回答です。</p>
    </div>
  </section>

  <section class="school-section" id="program">
    <div class="school-inner">
      <span class="section-label">PROGRAM</span>
      <h2 class="section-title">練習内容</h2>
      <p class="school-lead">月ごとにテーマを決めて、"判断"に必要な力をバランスよく鍛えます。テーマの例：</p>
      <ul class="school-themes">
        <li>非保持（いつ奪いに行くか）</li>
        <li>保持（プレスをかいくぐる）</li>
        <li>球際・デュエル</li>
        <li>立ち位置と体の向き</li>
        <li>切り替え（奪った直後）</li>
      </ul>
      <h3 class="school-subtitle">1回120分の流れ</h3>
      <ol class="school-menu school-menu--gray">
        <li><span>01</span><h4>その日の原則を共有する</h4><p>何を見て、何を選ぶか。ピッチに立つ前に言葉で渡し、「なんとなく」を「今こうする」に変えます。</p></li>
        <li><span>02</span><h4>局面トレーニング</h4><p>条件を絞った状況で、原則を確実に再現させます。迷わなくなるまで繰り返します。</p></li>
        <li><span>03</span><h4>対人・グループ戦術</h4><p>相手のいる状況へ。判断の負荷を上げ、認知・予測・味方とのサポート関係まで含めて使い切ります。</p></li>
        <li><span>04</span><h4>ゲーム＋振り返り</h4><p>試合形式で再現し、最後は全員でその日の判断を言葉にして終わります。</p></li>
      </ol>
      <h3 class="school-subtitle">木曜のピッチ以外に、月額に含まれるもの</h3>
      <div class="school-extras school-extras--3">
        <article>
          <h3>月1回のオンライン講義</h3>
          <p>その月のテーマのインプットと、前月の振り返り。自宅でできるトレーニングについてもお話しします。担当は代表の辻尾 真二で、回によっては外部講師が担当します。選手・保護者のどちらもご参加いただけます。</p>
        </article>
        <article>
          <h3>1on1面談（ご希望に応じて随時）</h3>
          <p>「学んだ判断を、試合で出せたか」をコーチと1対1で振り返ります。LINEでも、当日コーチに直接でもお申し付けください。</p>
        </article>
        <article>
          <h3>ドイツ提携クラブへの練習参加</h3>
          <p>優秀選手には、ドイツ提携クラブでの練習参加をご案内します。※全員が対象ではありません。選考のうえご案内します。</p>
        </article>
      </div>
    </div>
  </section>

  <section class="coach school-coach" id="coaches">
    <div class="coach-inner">
      <div class="coach-header">
        <span class="section-label">COACH</span>
        <h2 class="section-title">指導陣</h2>
        <p class="coach-lead">欧州最先端のメソッドを日本に伝えた本人がカリキュラムを監修し、Jリーグの実戦を生きた指導者が毎回ピッチに立ちます。</p>
      </div>
      <div class="coach-grid">
        <article class="coach-card">
          <img decoding="async" loading="lazy" src="assets/images/kawagishi.webp" alt="河岸貴" class="coach-photo">
          <div class="coach-body">
            <p class="coach-role">カリキュラム監修</p>
            <h3 class="coach-name">河岸 貴</h3>
            <div class="coach-divider"></div>
            <p class="coach-credentials">元VfBシュトゥットガルト育成コーチ / 『現代サッカーの教科書 BoS理論』著者</p>
            <p class="coach-bio">日本にBoS理論を伝えた本人が、このスクールのカリキュラムを監修しています。※日々のトレーニングの指導は保﨑が行います。</p>
          </div>
        </article>
        <article class="coach-card">
          <img decoding="async" loading="lazy" src="assets/images/hozaki.webp" alt="保﨑淳" class="coach-photo">
          <div class="coach-body">
            <p class="coach-role">メインコーチ</p>
            <h3 class="coach-name">保﨑 淳</h3>
            <div class="coach-divider"></div>
            <p class="coach-credentials">元Jリーガー</p>
            <p class="coach-bio">水戸ホーリーホック（2009-2011）、ザスパ草津（2012-2013）、ツエーゲン金沢（2014）、SC相模原（2016-2018）でプレー。監修されたカリキュラムを、選手一人ひとりに毎回落とし込みます。</p>
          </div>
        </article>
        <article class="coach-card">
          <img decoding="async" loading="lazy" src="assets/images/tsujio.webp" alt="辻尾真二" class="coach-photo">
          <div class="coach-body">
            <p class="coach-role">代表・オンライン講義</p>
            <h3 class="coach-name">辻尾 真二</h3>
            <div class="coach-divider"></div>
            <p class="coach-credentials">元プロサッカー選手 / J1・J2通算200試合以上</p>
            <p class="coach-bio">清水エスパルス、サンフレッチェ広島、大分トリニータ、ツエーゲン金沢、SC相模原でプレー。「世界基準で育てる」を掲げてドイツ流メソッドの導入を牽引し、月1回のオンライン講義を担当します。</p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="school-section" id="voices">
    <div class="school-inner">
      <span class="section-label">VOICE</span>
      <h2 class="section-title">参加したご家庭の声</h2>
      <p class="school-lead">2026年7月〈U-15 短期集中トレーニング〉の参加者アンケートより、掲載にご同意いただいた回答です。指導は通期コースと同じ保﨑 淳。通期の在校生の声は、集まりしだい追加します。</p>
      <ul class="school-voices">
        <li>本人曰く、サッカーの一つ一つの動作に意味があるということがわかった。とのことです。経験も浅く、周りをどう見るか、どこにいればいいのか、ということを具体的に教えてもらったように思います。</li>
        <li>今回の2日間だけでは、中々身につかないと思ったのと同時に、すごく贅沢な時間を過ごすことができました。</li>
        <li>(暑さのせいも若干あると思いますが)頭が疲れている様子だったこと。考えることが多すぎたと言っていた事。見ているよりもプレー速度が早いよって教えてくれた事。</li>
        <li>プレーに対する姿勢が変わりました。</li>
        <li>トレーニングは見ていなかったですが、課題をしっかりと指摘してもらってよかった</li>
      </ul>
    </div>
  </section>

  <section class="school-section school-section--gray" id="price">
    <div class="school-inner">
      <span class="section-label">PRICE &amp; SCHEDULE</span>
      <h2 class="section-title">料金・時間</h2>
      <div class="school-price-grid">
        <div class="school-price-card">
          <h3>料金</h3>
          <dl class="school-price-list">
            <div><dt>月額</dt><dd><span class="school-price-num">20,000</span>円（税抜）</dd></div>
            <div><dt>入会金</dt><dd><span class="school-price-num">10,000</span>円（税抜）</dd></div>
          </dl>
          <p class="school-price-sub">実地トレーニング1回あたり 約6,700円</p>
          <h4>月額に含まれるもの</h4>
          <ul class="school-included">
            <li>月3回の実地トレーニング（1回120分・元Jリーガーが直接指導）</li>
            <li>『現代サッカーの教科書 BoS理論』著者・河岸 貴 監修カリキュラム</li>
            <li>月1回のオンライン講義（選手・保護者のどちらもご参加いただけます）</li>
            <li>1on1面談（ご希望に応じて随時）</li>
            <li>ドイツ提携クラブへの練習参加のご案内（優秀選手対象）</li>
          </ul>
          <p class="school-small">※別途ユニフォーム代が必要です。<br>※短期集中トレーニングの参加者は入会金が無料です。<br>※サッカーチームに所属して1年以上の方が対象です。</p>
        </div>
        <div class="school-price-card">
          <h3>木曜クラス</h3>
          <p class="school-venue">会場：スポルティーヴォ南与野（埼玉県さいたま市）</p>
          <table class="school-schedule">
            <thead><tr><th scope="col">クラス</th><th scope="col">時間</th></tr></thead>
            <tbody>
              <tr><th scope="row">中学1〜3年生（男女）</th><td>19:00〜21:00</td></tr>
            </tbody>
          </table>
          <p class="school-small">※定員20名（先着順）。定員に達し次第、募集を締め切ります。<br>※実地トレーニングは木曜の夜のみのため、チーム練習や週末の試合と重なりにくい設計です。</p>
        </div>
      </div>
    </div>
  </section>

  <section class="school-section" id="faq">
    <div class="school-inner">
      <span class="section-label">FAQ</span>
      <h2 class="section-title">よくある質問</h2>
      <div class="school-faq">
        <details open><summary>チームの練習や週末の試合と両立できますか？</summary><p>実地トレーニングは木曜の夜のみのため、平日のチーム練習や週末の試合と重なりにくい設計です。「チームで出た課題を、木曜に言葉にして持ち帰る」という使い方を想定しています。1on1面談は、LINEでも当日コーチに直接でもお申し付けいただけ、日程はご都合に合わせて調整します。</p></details>
        <details><summary>河岸貴さんから直接教われますか？</summary><p>ピッチでの指導は、元Jリーガーの保﨑 淳が毎回担当します。河岸 貴の担当はカリキュラムの監修です。ただし月1回のオンライン講義には、河岸が登壇する回があり、その回は選手も直接話を聞けます（毎回ではありません）。</p></details>
        <details><summary>ついていけるか不安です</summary><p>上手さの優劣ではなく「今の判断の質」に合わせて指導します。定員20名で、保﨑 淳が一人ひとりの現在地を見たうえで声をかけます。</p></details>
        <details><summary>女子も参加できますか？</summary><p>参加できます。中学生であれば男女どちらも対象です。扱うのは「判断」なので、体格や性別を問わず武器になります。</p></details>
        <details><summary>サッカーを続けるか、まだ分かりません。受ける意味はありますか？</summary><p>あります。ここで扱う「自分で状況を読み、最適解を選ぶ力」は、進路選択の場面でも働く"考える習慣"そのものです。</p></details>
        <details><summary>体験には何が必要ですか？</summary><p>練習着・トレーニングシューズ・ボール・飲み物をご持参ください。いつもの練習と同じ準備で大丈夫です。</p></details>
        <details><summary>短期集中トレーニングに参加しました。何か違いはありますか？</summary><p>入会金10,000円が無料になります。お申し込み後のLINEのトークで、参加済みであることをお知らせください。</p></details>
      </div>
    </div>
  </section>

  <section class="school-section school-section--gray" id="trial">
    <div class="school-inner">
      <span class="section-label">FREE TRIAL</span>
      <h2 class="section-title">無料体験の流れ</h2>
      <ol class="school-flow school-flow--5">
        <li><span>01</span><p>LINEを追加し、届いたフォームに入力（1分）</p></li>
        <li><span>02</span><p>トークで体験日をご案内します</p></li>
        <li><span>03</span><p>当日は、練習着・トレーニングシューズ・ボール・飲み物を持って会場へ</p></li>
        <li><span>04</span><p>通常クラスにそのまま参加（120分）</p></li>
        <li><span>05</span><p>終了後、コーチからお子さまの課題を直接フィードバック</p></li>
      </ol>
      <p class="school-small school-center">※その場で入会を決めていただく必要はありません。体験してから、ご家庭でご検討ください。</p>
      <div class="school-center"><a href="{LINE_URL}" class="btn-primary">無料体験を申し込む（LINEで1分）</a></div>
    </div>
  </section>

  <div class="school-sticky-cta">
    <a href="{LINE_URL}" class="btn-primary">無料体験を申し込む</a>
  </div>
"""

# 見本ページのファイル名・タイトル・本文（WordPress 用は tools/build_wordpress.py が同じ本文を使う）
PAGES = {
    "u12": ("u12-school.html", "U12フィジカルスキル（小学生サッカースクール）", U12_MAIN),
    "u15": ("u15-school.html", "U15インテリジェンス（中学生サッカースクール）", U15_MAIN),
}


def main():
    for name, title, body in PAGES.values():
        html = page(title, body)
        html = html.replace(
            '<link rel="stylesheet" href="assets/css/blog.css">',
            '<link rel="stylesheet" href="assets/css/blog.css">\n  <link rel="stylesheet" href="assets/css/school.css">',
        )
        (ROOT / name).write_text(html, encoding="utf-8")
        print(f"wrote {name}")


if __name__ == "__main__":
    main()
