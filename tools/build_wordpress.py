#!/usr/bin/env python3
"""index.html から WordPress プラグイン「grit-top2026」を生成する。

トップページ・ブログ（一覧／記事）・お知らせ（一覧／記事）を新デザインで表示する。
使い方: python3 tools/build_wordpress.py
出力先: dist-wordpress/grit-top2026/  （このフォルダを zip にして管理画面からアップロード）
"""
import re
import shutil
import time
from pathlib import Path

from build_school_mock import U12_MAIN, U15_MAIN

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist-wordpress"
PLUGIN = "grit-top2026"
ASSET_DIR = "top2026"  # プラグイン内での画像・CSS・JS の置き場所

PLUGIN_MAIN = """<?php
/**
 * Plugin Name: GRIT トップページ 2026
 * Description: トップページ・ブログ・お知らせを 2026年リニューアル版のデザインで表示します。無効化すると元のテーマの表示に戻ります。
 * Version: {VER}
 * Author: グリットコーチング・ジャパン株式会社
 *
 * このプラグインは tools/build_wordpress.py で自動生成しています。直接編集しないでください。
 */

if ( ! defined( 'ABSPATH' ) ) {
  exit;
}

define( 'GRIT_TOP2026_URL', plugin_dir_url( __FILE__ ) . '{ASSET_DIR}' );
define( 'GRIT_TOP2026_VER', '{VER}' );
define( 'GRIT_TOP2026_LINE_URL', 'https://s.lmes.jp/landing-qr/2005957649-Lx6O9Wo7?uLand=tfTxc5' );
define( 'GRIT_TOP2026_CONTACT_DESCRIPTION', 'グリットコーチング・ジャパン株式会社への法人・団体の方からのお問い合わせフォームです。スクール運営、講演会、留学支援、イベント企画などのご相談を受け付けています。保護者の方のお問い合わせ・無料体験のお申し込みはLINEで受け付けています。' );

// 対象ページだけテンプレートを差し替える（それ以外のページは元のテーマのまま）
add_filter( 'template_include', function ( $template ) {
  $dir = __DIR__ . '/templates/';
  if ( is_front_page() ) {
    return $dir . 'front-page.php';
  }
  if ( is_post_type_archive( array( 'blog', 'news' ) ) ) {
    return $dir . 'archive.php';
  }
  if ( is_singular( array( 'blog', 'news' ) ) ) {
    return $dir . 'single.php';
  }
  if ( is_page( 'contact' ) ) {
    return $dir . 'contact.php';
  }
  if ( is_author() ) {
    return $dir . 'author.php';
  }
  $grit_course = grit_top2026_school_course();
  if ( $grit_course ) {
    return $dir . 'school-' . $grit_course . '.php';
  }
  return $template;
}, 99 );

// 記事内に残っている申込リンクの仮URLを、お問い合わせフォームに置き換える
add_filter( 'the_content', function ( $content ) {
  return str_replace( '{{FREE_TRIAL_URL}}', esc_url( home_url( '/contact/' ) ), $content );
} );

/** 一覧のサムネイル：アイキャッチ → 本文の最初の画像 → 既定の練習写真 */
function grit_top2026_thumb( $post_id, $index = 0 ) {
  $thumb = get_the_post_thumbnail_url( $post_id, 'medium_large' );
  if ( ! $thumb && preg_match( '/<img[^>]+src=["\\']([^"\\']+)["\\']/i', get_post_field( 'post_content', $post_id ), $m ) ) {
    $thumb = $m[1];
  }
  if ( ! $thumb ) {
    $defaults = array( 'blog-1.webp', 'camp-u12.webp', 'course-u15.webp', 'blog-2.webp', 'course-u12.webp' );
    $thumb = GRIT_TOP2026_URL . '/images/' . $defaults[ $index % count( $defaults ) ];
  }
  return $thumb;
}

/** 一覧の要約：記事に埋め込まれた説明文 → 手入力の抜粋 → 本文の冒頭 */
function grit_top2026_excerpt( $post_id ) {
  $content = get_post_field( 'post_content', $post_id );
  if ( preg_match( '/META_DESCRIPTION:\\s*(.*?)\\s*-->/s', $content, $m ) ) {
    return $m[1];
  }
  if ( has_excerpt( $post_id ) ) {
    return get_the_excerpt( $post_id );
  }
  // 冒頭の執筆者表記・経歴は要約に含めない
  $content = preg_replace( '#<p class="author-byline">.*?</p>|<details.*?</details>|<script.*?</script>#s', '', $content );
  return wp_trim_words( wp_strip_all_tags( $content ), 80, '…' );
}

/**
 * スクールのコース詳細ページ（固定ページ /school/u12/・/school/u15/）なら 'u12' / 'u15' を返す。それ以外は ''。
 * LP（/u12-school/・/u15-school/）とは別のページ
 */
function grit_top2026_school_course() {
  if ( ! is_page() ) {
    return '';
  }
  $uri = get_page_uri( get_queried_object_id() );
  return in_array( $uri, array( 'school/u12', 'school/u15' ), true ) ? substr( $uri, 7 ) : '';
}

// 親ページ /school/ には中身がないので、トップページのコース紹介へ移動する
// （あとでスクール一覧ページを作るときに外せるよう、一時的な転送 302 にしている）
add_action( 'template_redirect', function () {
  if ( is_page() && 'school' === get_page_uri( get_queried_object_id() ) ) {
    wp_safe_redirect( home_url( '/#course' ), 302 );
    exit;
  }
} );

/** このプラグインのテンプレートで表示しているページか */
function grit_top2026_is_ours() {
  return is_front_page() || is_post_type_archive( array( 'blog', 'news' ) ) || is_singular( array( 'blog', 'news' ) ) || is_author() || '' !== grit_top2026_school_course();
}

// 表示を軽くする：このプラグインのページでは、使っていない絵文字スクリプトを出さない
add_action( 'template_redirect', function () {
  if ( ! grit_top2026_is_ours() ) {
    return;
  }
  remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
  remove_action( 'wp_print_styles', 'print_emoji_styles' );
} );

// 表示を軽くする：このプラグインのページで使っていない CSS・JS を読み込まない
add_action( 'wp_enqueue_scripts', function () {
  if ( ! grit_top2026_is_ours() ) {
    return;
  }
  // 記事ページは本文にブロック・jQuery・Instagram の埋め込みを使う可能性があるので、そのまま残す
  // （トップページも固定ページなので is_singular() だけだと記事扱いになる。投稿タイプで絞る）
  if ( is_singular( array( 'blog', 'news' ) ) ) {
    return;
  }
  // Instagram Feed のCSS（トップと一覧にはフィードを置いていない）
  wp_dequeue_style( 'sbi_styles' );
  wp_dequeue_style( 'sbi-tokens-local' );
  // ブロックエディタ用のCSS（トップと一覧は本文を出さないので不要）
  wp_dequeue_style( 'wp-block-library' );
  wp_dequeue_style( 'wp-block-library-theme' );
  wp_dequeue_style( 'classic-theme-styles' );
  wp_dequeue_style( 'global-styles' );
  // ページ内スクロール（CSS の scroll-behavior: smooth で同じ動きになる）と、それだけが使う jQuery
  wp_dequeue_script( 'page-scroll-to-id-plugin-script' );
  wp_dequeue_script( 'jquery' );
}, 100 );

// 検索結果の説明文：All in One SEO の説明文欄が空の記事だけ、本文に埋め込んだ説明文（なければ抜粋・本文の冒頭）を使う
function grit_top2026_fallback_description() {
  if ( is_page( 'contact' ) ) {
    return GRIT_TOP2026_CONTACT_DESCRIPTION;
  }
  if ( ! is_singular( array( 'blog', 'news' ) ) ) {
    return '';
  }
  $text = trim( preg_replace( '/\\s+/u', ' ', wp_strip_all_tags( grit_top2026_excerpt( get_queried_object_id() ) ) ) );
  return mb_strlen( $text ) > 160 ? mb_substr( $text, 0, 159 ) . '…' : $text;
}

add_filter( 'aioseo_description', function ( $description ) {
  if ( '' !== trim( (string) $description ) ) {
    return $description;
  }
  $fallback = grit_top2026_fallback_description();
  return '' !== $fallback ? $fallback : $description;
} );

// All in One SEO 4.6 は「説明文を自動生成しない」設定だと、説明文欄が空の記事で上のフィルターを通さずに終わる。
// その場合は AIOSEO が何も出力しないので、ここで説明文を1つだけ出力する（AIOSEO が出す記事では何もしない）
add_action( 'wp_head', function () {
  if ( ! ( is_singular( array( 'blog', 'news' ) ) || is_page( 'contact' ) ) || ! function_exists( 'aioseo' ) ) {
    return;
  }
  if ( '' !== trim( (string) aioseo()->meta->description->getDescription() ) ) {
    return;
  }
  $fallback = grit_top2026_fallback_description();
  if ( '' !== $fallback ) {
    echo '<meta name="description" content="' . esc_attr( $fallback ) . '" />' . "\n";
  }
}, 2 );

// SNS でシェアされたときの説明文も、空なら同じ文で補う
add_filter( 'aioseo_facebook_tags', function ( $tags ) {
  if ( is_array( $tags ) && empty( $tags['og:description'] ) ) {
    $fallback = grit_top2026_fallback_description();
    if ( '' !== $fallback ) {
      $tags['og:description'] = $fallback;
    }
  }
  return $tags;
} );

add_filter( 'aioseo_twitter_tags', function ( $tags ) {
  if ( is_array( $tags ) && empty( $tags['twitter:description'] ) ) {
    $fallback = grit_top2026_fallback_description();
    if ( '' !== $fallback ) {
      $tags['twitter:description'] = $fallback;
    }
  }
  return $tags;
} );

// 構造化データのパンくずで、トップページの名前が「家」になる（AIOSEO の既定ラベル Home の和訳）。「ホーム」に直す。
// トップページを指す項目（@id が https://gritcoaching.co.jp/#listItem）を、nextItem・previousItem の中も含めて置き換える
function grit_top2026_fix_home_crumb( $node, $home_id ) {
  if ( ! is_array( $node ) ) {
    return $node;
  }
  if ( isset( $node['@id'], $node['name'] ) && $home_id === $node['@id'] ) {
    $node['name'] = 'ホーム';
  }
  foreach ( $node as $key => $child ) {
    if ( is_array( $child ) ) {
      $node[ $key ] = grit_top2026_fix_home_crumb( $child, $home_id );
    }
  }
  return $node;
}

add_filter( 'aioseo_schema_output', function ( $graphs ) {
  return grit_top2026_fix_home_crumb( $graphs, home_url( '/' ) . '#listItem' );
} );

// 著者（記事の投稿者）：ログイン名 auto_write のユーザー＝表示名「辻尾真二」
define( 'GRIT_TOP2026_AUTHOR_LOGIN', 'auto_write' );
define( 'GRIT_TOP2026_AUTHOR_PHOTO_ID', 2285 ); // メディアの author-tsujio.jpg（320×320）

// 著者のプロフィール写真を辻尾さんの写真にする（WordPress 標準は Gravatar のみのため）。
// get_avatar() と AIOSEO の構造化データ（Person の image）の両方に効く
add_filter( 'pre_get_avatar_data', function ( $args, $id_or_email ) {
  $user_id = 0;
  if ( is_numeric( $id_or_email ) ) {
    $user_id = (int) $id_or_email;
  } elseif ( $id_or_email instanceof WP_User ) {
    $user_id = $id_or_email->ID;
  } elseif ( $id_or_email instanceof WP_Post ) {
    $user_id = (int) $id_or_email->post_author;
  } elseif ( $id_or_email instanceof WP_Comment ) {
    $user_id = (int) $id_or_email->user_id;
  } elseif ( is_string( $id_or_email ) && is_email( $id_or_email ) ) {
    $found   = get_user_by( 'email', $id_or_email );
    $user_id = $found ? $found->ID : 0;
  }
  $author = get_user_by( 'login', GRIT_TOP2026_AUTHOR_LOGIN );
  if ( ! $author || $user_id !== $author->ID ) {
    return $args;
  }
  $size = isset( $args['size'] ) ? (int) $args['size'] : 96;
  $img  = wp_get_attachment_image_src( GRIT_TOP2026_AUTHOR_PHOTO_ID, $size <= 150 ? 'thumbnail' : 'medium' );
  if ( $img ) {
    $args['url']          = $img[0];
    $args['found_avatar'] = true;
  }
  return $args;
}, 10, 2 );

// 著者ページの古いURL（/blog/author/auto_write/）を新しいURLへ 301 転送する（2026-11-10 にURLを変更）
add_action( 'template_redirect', function () {
  if ( ! is_404() ) {
    return;
  }
  $path = (string) wp_parse_url( isset( $_SERVER['REQUEST_URI'] ) ? wp_unslash( $_SERVER['REQUEST_URI'] ) : '', PHP_URL_PATH );
  if ( ! preg_match( '#/author/' . GRIT_TOP2026_AUTHOR_LOGIN . '(/|$)#', $path ) ) {
    return;
  }
  $author = get_user_by( 'login', GRIT_TOP2026_AUTHOR_LOGIN );
  if ( $author ) {
    wp_safe_redirect( get_author_posts_url( $author->ID ), 301 );
    exit;
  }
}, 1 );

// 著者ページ：記事は投稿タイプ blog / news なので、著者の一覧にそれを出す（標準では post だけ）
add_action( 'pre_get_posts', function ( $query ) {
  if ( ! is_admin() && $query->is_main_query() && $query->is_author() ) {
    $query->set( 'post_type', array( 'blog', 'news' ) );
    $query->set( 'posts_per_page', 12 );
  }
} );

/** 投稿タイプごとの表示名 */
function grit_top2026_label( $type ) {
  return 'news' === $type ? 'お知らせ' : 'ブログ';
}

// ブログ記事の URL を /blog/blog/〜 から /blog/〜 に短くした（2026-11-20）。
// 管理画面のパーマリンク設定を「投稿名（/%postname%/）」にすると、ブログは /blog/〜、お知らせは /news/〜、著者は /author/〜 になる。
// 古い URL（/blog/blog/〜・/blog/news/〜・/blog/author/〜 など）へのアクセスは、新しい URL へ 301 転送する。
// パーマリンク設定を変える前にこのプラグインを入れても動きは変わらない（設定が /%postname%/ のときだけ転送する）
add_action( 'init', function () {
  if ( '/%postname%/' !== get_option( 'permalink_structure' ) || is_admin() ) {
    return;
  }
  $uri  = isset( $_SERVER['REQUEST_URI'] ) ? wp_unslash( $_SERVER['REQUEST_URI'] ) : '';
  $path = (string) wp_parse_url( $uri, PHP_URL_PATH );
  if ( ! preg_match( '#^/blog/(blog|news|author|category|tag)(/.*)?$#', $path, $m ) ) {
    return;
  }
  $rest   = isset( $m[2] ) && '' !== $m[2] ? $m[2] : '/';
  $target = ( 'blog' === $m[1] ? '/blog' : '/' . $m[1] ) . $rest;
  $query  = (string) wp_parse_url( $uri, PHP_URL_QUERY );
  wp_redirect( home_url( $target ) . ( '' !== $query ? '?' . $query : '' ), 301 );
  exit;
}, 1 );
"""

HEAD = """<?php
/**
 * {DOC}
 *
 * このファイルは tools/build_wordpress.py で自動生成しています。直接編集しないでください。
 * タイトル・説明文・OGP は All in One SEO が wp_head() で出力します。
 */
$grit_top = GRIT_TOP2026_URL;
$grit_ver = GRIT_TOP2026_VER;
?><!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
  <meta charset="<?php bloginfo( 'charset' ); ?>">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="icon" href="<?php echo esc_url( home_url( '/wp-content/uploads/2024/05/favicon.png' ) ); ?>">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>{PRELOAD}
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Montserrat:wght@400;600;700;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="<?php echo $grit_top; ?>/css/main.css?ver=<?php echo $grit_ver; ?>">{EXTRA_CSS}
  <?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
"""

TAIL = """
<?php wp_footer(); ?>
</body>
</html>
"""

BLOG_CSS = '\n  <link rel="stylesheet" href="<?php echo $grit_top; ?>/css/blog.css?ver=<?php echo $grit_ver; ?>">'
SCHOOL_CSS = BLOG_CSS + '\n  <link rel="stylesheet" href="<?php echo $grit_top; ?>/css/school.css?ver=<?php echo $grit_ver; ?>">'

# 一覧・記事ページで共通のカード
CARD = """        <article class="blog-card">
          <a href="<?php the_permalink(); ?>">
            <div class="blog-thumb">
              <img src="<?php echo esc_url( grit_top2026_thumb( get_the_ID(), $grit_i ) ); ?>" alt="" loading="lazy">
            </div>
            <div class="blog-card-body">
              <div class="blog-meta"><span class="blog-tag"><?php echo esc_html( grit_top2026_label( get_post_type() ) ); ?></span><p class="blog-date"><?php echo esc_html( get_the_date( 'Y.m.d' ) ); ?></p></div>
              <h3 class="blog-title"><?php the_title(); ?></h3>{EXCERPT}
            </div>
          </a>
        </article>"""

CARD_EXCERPT = '\n              <p class="blog-excerpt"><?php echo esc_html( grit_top2026_excerpt( get_the_ID() ) ); ?></p>'

HOME_BLOG_LOOP = """<div class="blog-grid">
<?php
$grit_blog = new WP_Query( array(
  'post_type'           => 'blog',
  'posts_per_page'      => 3,
  'ignore_sticky_posts' => true,
) );
$grit_i = 0;
while ( $grit_blog->have_posts() ) : $grit_blog->the_post();
?>
""" + CARD.replace("{EXCERPT}", "") + """
<?php
  $grit_i++;
endwhile;
wp_reset_postdata();
?>
      </div>
      <div class="blog-more">
        <a href="<?php echo esc_url( get_post_type_archive_link( 'blog' ) ); ?>" class="blog-more-link">ブログ一覧へ →</a>
      </div>"""

HOME_NEWS_LOOP = """<ul class="news-list">
<?php
$grit_news = new WP_Query( array(
  'post_type'           => 'news',
  'posts_per_page'      => 5,
  'ignore_sticky_posts' => true,
) );
while ( $grit_news->have_posts() ) : $grit_news->the_post();
?>
        <li>
          <a href="<?php the_permalink(); ?>">
            <time class="news-date" datetime="<?php echo esc_attr( get_the_date( 'Y-m-d' ) ); ?>"><?php echo esc_html( get_the_date( 'Y.m.d' ) ); ?></time>
            <span class="news-title"><?php the_title(); ?></span>
          </a>
        </li>
<?php
endwhile;
wp_reset_postdata();
?>
      </ul>
      <div class="blog-more">
        <a href="<?php echo esc_url( get_post_type_archive_link( 'news' ) ); ?>" class="blog-more-link">お知らせ一覧へ →</a>
      </div>"""

ARCHIVE_MAIN = """<?php
$grit_type  = get_query_var( 'post_type' );
$grit_type  = is_array( $grit_type ) ? reset( $grit_type ) : $grit_type;
$grit_label = grit_top2026_label( $grit_type );
$grit_lead  = 'news' === $grit_type
  ? 'グリットコーチングからのお知らせです。'
  : '元Jリーガーのコーチ陣が、子どものサッカーと成長について、グラウンドで見てきたことをお伝えします。';
$grit_i = 0;
?>
  <section class="page-hero">
    <div class="page-hero-inner">
      <ol class="breadcrumb"><li><a href="<?php echo esc_url( home_url( '/' ) ); ?>">ホーム</a></li><li><?php echo esc_html( $grit_label ); ?></li></ol>
      <span class="section-label"><?php echo 'news' === $grit_type ? 'NEWS' : 'BLOG'; ?></span>
      <h1 class="page-hero-title"><?php echo esc_html( $grit_label ); ?></h1>
      <p class="page-hero-lead"><?php echo esc_html( $grit_lead ); ?></p>
    </div>
  </section>

  <section class="blog-archive">
    <div class="blog-archive-inner">
<?php if ( have_posts() ) : ?>
<?php if ( ! is_paged() ) : the_post(); ?>
      <article class="blog-pickup">
        <a href="<?php the_permalink(); ?>">
          <div class="blog-thumb">
            <img src="<?php echo esc_url( grit_top2026_thumb( get_the_ID(), $grit_i++ ) ); ?>" alt="">
          </div>
          <div>
            <p class="blog-pickup-label">LATEST</p>
            <h2 class="blog-title"><?php the_title(); ?></h2>
            <p class="blog-excerpt"><?php echo esc_html( grit_top2026_excerpt( get_the_ID() ) ); ?></p>
            <div class="blog-meta"><span class="blog-tag"><?php echo esc_html( $grit_label ); ?></span><p class="blog-date"><?php echo esc_html( get_the_date( 'Y.m.d' ) ); ?></p></div>
          </div>
        </a>
      </article>
<?php endif; ?>
      <div class="blog-grid">
<?php while ( have_posts() ) : the_post(); ?>
""" + CARD.replace("{EXCERPT}", CARD_EXCERPT) + """
<?php $grit_i++; endwhile; ?>
      </div>
<?php
the_posts_pagination( array(
  'mid_size'  => 1,
  'prev_text' => '←',
  'next_text' => '→',
) );
?>
<?php else : ?>
      <p>まだ記事がありません。</p>
<?php endif; ?>
    </div>
  </section>
"""

SINGLE_MAIN = """<?php
the_post();
$grit_type    = get_post_type();
$grit_label   = grit_top2026_label( $grit_type );
$grit_archive = get_post_type_archive_link( $grit_type );
// 辻尾が書いた記事にだけ執筆者を表示する
$grit_by_tsujio = false !== strpos( get_post_field( 'post_content', get_the_ID() ), '辻尾' );
$grit_cover     = get_the_post_thumbnail_url( get_the_ID(), 'full' );
if ( ! $grit_cover && 'blog' === $grit_type ) {
  $grit_cover = grit_top2026_thumb( get_the_ID(), get_the_ID() );
}
?>
  <section class="page-hero post-hero<?php echo $grit_cover ? '' : ' post-hero--plain'; ?>">
    <div class="page-hero-inner post-hero-inner">
      <ol class="breadcrumb"><li><a href="<?php echo esc_url( home_url( '/' ) ); ?>">ホーム</a></li><li><a href="<?php echo esc_url( $grit_archive ); ?>"><?php echo esc_html( $grit_label ); ?></a></li><li>記事</li></ol>
      <div class="blog-meta"><span class="blog-tag"><?php echo esc_html( $grit_label ); ?></span><p class="blog-date"><?php echo esc_html( get_the_date( 'Y.m.d' ) ); ?></p></div>
      <h1 class="post-title"><?php the_title(); ?></h1>
<?php if ( $grit_by_tsujio ) : ?>
      <div class="post-author-mini">
        <img src="<?php echo $grit_top; ?>/images/tsujio.webp" alt="">
        <p>辻尾 真二<span>グリットコーチング 代表 / 元プロサッカー選手</span></p>
      </div>
<?php endif; ?>
    </div>
  </section>

<?php if ( $grit_cover ) : ?>
  <div class="post-cover">
    <img src="<?php echo esc_url( $grit_cover ); ?>" alt="">
  </div>
<?php endif; ?>

  <article class="post-body">
<?php the_content(); ?>
  </article>

<?php if ( $grit_by_tsujio ) : ?>
  <aside class="post-author">
    <div class="post-author-card">
      <img src="<?php echo $grit_top; ?>/images/tsujio.webp" alt="辻尾真二">
      <div>
        <span class="section-label">WRITER</span>
        <p class="post-author-name">辻尾 真二</p>
        <p class="post-author-role">代表 / 元プロサッカー選手</p>
        <p class="post-author-bio">清水エスパルス、サンフレッチェ広島（2012年J1優勝）、大分トリニータ、ツエーゲン金沢、SC相模原でプレー。器用ではなくてもコツコツやり抜く力でプロへの道を拓いた経験から、グリットコーチングを統括する。</p>
      </div>
    </div>
  </aside>
<?php endif; ?>

<?php
$grit_related = new WP_Query( array(
  'post_type'           => $grit_type,
  'posts_per_page'      => 3,
  'post__not_in'        => array( get_the_ID() ),
  'ignore_sticky_posts' => true,
) );
$grit_i = 0;
if ( $grit_related->have_posts() ) :
?>
  <section class="post-related">
    <div class="post-related-inner">
      <div class="blog-header">
        <span class="section-label">RELATED</span>
        <h2 class="section-title">ほかの記事</h2>
      </div>
      <div class="blog-grid">
<?php while ( $grit_related->have_posts() ) : $grit_related->the_post(); ?>
""" + CARD.replace("{EXCERPT}", "") + """
<?php $grit_i++; endwhile; wp_reset_postdata(); ?>
      </div>
      <div class="blog-more">
        <a href="<?php echo esc_url( $grit_archive ); ?>" class="blog-more-link"><?php echo esc_html( $grit_label ); ?>一覧へ →</a>
      </div>
    </div>
  </section>
<?php endif; ?>
"""


AUTHOR_MAIN = """<?php
$grit_author = get_queried_object();
$grit_name   = $grit_author instanceof WP_User ? $grit_author->display_name : '';
$grit_bio    = $grit_author instanceof WP_User ? get_the_author_meta( 'description', $grit_author->ID ) : '';
$grit_photo  = $grit_author instanceof WP_User ? get_avatar_url( $grit_author->ID, array( 'size' => 300 ) ) : '';
$grit_is_tsujio = $grit_author instanceof WP_User && GRIT_TOP2026_AUTHOR_LOGIN === $grit_author->user_login;
$grit_i = 0;
?>
  <section class="page-hero">
    <div class="page-hero-inner">
      <ol class="breadcrumb"><li><a href="<?php echo esc_url( home_url( '/' ) ); ?>">ホーム</a></li><li><a href="<?php echo esc_url( get_post_type_archive_link( 'blog' ) ); ?>">ブログ</a></li><li><?php echo esc_html( $grit_name ); ?></li></ol>
      <span class="section-label">WRITER</span>
      <h1 class="page-hero-title"><?php echo esc_html( $grit_name ); ?></h1>
<?php if ( $grit_is_tsujio ) : ?>
      <p class="page-hero-lead">グリットコーチング 代表 / 元プロサッカー選手</p>
<?php endif; ?>
    </div>
  </section>

  <section class="author-profile-page">
    <div class="post-author-card">
<?php if ( $grit_photo ) : ?>
      <img src="<?php echo esc_url( $grit_photo ); ?>" alt="<?php echo esc_attr( $grit_name ); ?>" width="120" height="120">
<?php endif; ?>
      <div>
        <span class="section-label">PROFILE</span>
        <p class="post-author-name"><?php echo esc_html( $grit_name ); ?></p>
<?php if ( $grit_is_tsujio ) : ?>
        <p class="post-author-role">代表 / 元プロサッカー選手</p>
<?php endif; ?>
<?php if ( $grit_bio ) : ?>
        <p class="post-author-bio"><?php echo esc_html( $grit_bio ); ?></p>
<?php endif; ?>
<?php if ( $grit_is_tsujio ) : ?>
        <dl class="author-career">
          <dt>選手経歴</dt>
          <dd>
            <ul>
              <li>2008-2012 清水エスパルス</li>
              <li>2012 サンフレッチェ広島（J1優勝）</li>
              <li>2013 大分トリニータ</li>
              <li>2014-2016 ツエーゲン金沢</li>
              <li>2017-2018 SC相模原</li>
            </ul>
          </dd>
        </dl>
        <p class="author-links"><a href="https://www.instagram.com/gritcoaching_japan/" target="_blank" rel="noopener">Instagram</a><a href="https://www.youtube.com/@GRITcoaching2024" target="_blank" rel="noopener">YouTube</a></p>
<?php endif; ?>
      </div>
    </div>
  </section>

  <section class="blog-archive author-posts">
    <div class="blog-archive-inner">
      <div class="blog-header">
        <span class="section-label">ARTICLES</span>
        <h2 class="section-title"><?php echo esc_html( $grit_name ); ?>の記事</h2>
      </div>
<?php if ( have_posts() ) : ?>
      <div class="blog-grid">
<?php while ( have_posts() ) : the_post(); ?>
""" + CARD.replace("{EXCERPT}", CARD_EXCERPT) + """
<?php $grit_i++; endwhile; ?>
      </div>
<?php
the_posts_pagination( array(
  'mid_size'  => 1,
  'prev_text' => '←',
  'next_text' => '→',
) );
?>
<?php else : ?>
      <p>まだ記事がありません。</p>
<?php endif; ?>
    </div>
  </section>
"""

CONTACT_MAIN = """<?php
the_post();
// フォームは MW WP Form のまま使う。ページ本文に入っている旧デザインの囲み（見出しなど）は使わず、フォームのショートコードだけを表示する
$grit_form = preg_match( '/\\[mwform_formkey[^\\]]*\\]/', get_post_field( 'post_content', get_the_ID() ), $grit_m ) ? $grit_m[0] : '';
?>
  <section class="page-hero">
    <div class="page-hero-inner">
      <ol class="breadcrumb"><li><a href="<?php echo esc_url( home_url( '/' ) ); ?>">ホーム</a></li><li>お問い合わせ</li></ol>
      <span class="section-label">CONTACT</span>
      <h1 class="page-hero-title">お問い合わせ</h1>
      <p class="page-hero-lead">法人・団体の方からのお問い合わせ窓口です。スクール運営、講演会、留学支援、イベント企画などのご相談は、下のフォームからお送りください。</p>
    </div>
  </section>

  <section class="contact-page">
    <div class="contact-inner">
      <aside class="contact-parent">
        <div class="contact-parent-body">
          <span class="contact-parent-label">保護者の方へ</span>
          <h2 class="contact-parent-title">保護者の方のお問い合わせはLINEで受け付けています</h2>
          <p class="contact-parent-text">スクールの内容・コース・無料体験についてのご質問やお申し込みは、LINE公式アカウントからお気軽にどうぞ。</p>
        </div>
        <a href="<?php echo esc_url( GRIT_TOP2026_LINE_URL ); ?>" class="contact-line-btn" target="_blank" rel="noopener">LINEで問い合わせる</a>
      </aside>

      <div class="contact-form-area">
        <div class="contact-form-header">
          <span class="section-label">FOR BUSINESS</span>
          <h2 class="section-title">法人・団体の方のお問い合わせ</h2>
        </div>
<?php
if ( $grit_form ) {
  echo do_shortcode( $grit_form ); // phpcs:ignore WordPress.Security.EscapeOutput -- MW WP Form が出力するフォーム
} else {
  the_content();
}
?>
      </div>
    </div>
  </section>
"""


def replace_block(html, start, end, new):
    a = html.index(start)
    b = html.index(end, a) + len(end)
    return html[:a] + new + html[b:]


def to_wp(body, on_home):
    """静的 HTML のパスとリンクを WordPress 用に置き換える"""
    body = body.replace("assets/images/", "<?php echo $grit_top; ?>/images/")
    body = body.replace('<script src="assets/js/main.js"></script>',
                        '<script src="<?php echo $grit_top; ?>/js/main.js?ver=<?php echo $grit_ver; ?>"></script>')
    body = body.replace('<a href="/" class="header-logo">',
                        '<a href="<?php echo esc_url( home_url( \'/\' ) ); ?>" class="header-logo">')
    body = body.replace('href="blog.html"', 'href="<?php echo esc_url( get_post_type_archive_link( \'blog\' ) ); ?>"')
    if not on_home:
        # トップページ内の見出しへのリンクは、ほかのページからはトップに飛ばす
        body = re.sub(r'href="#(?!contact)([a-z]+)"',
                      lambda m: f'href="<?php echo esc_url( home_url( \'/#{m.group(1)}\' ) ); ?>"', body)
    # 自社サイト内のリンクは同じタブで開く
    body = re.sub(r'(href="https://gritcoaching\.co\.jp/[^"]*") target="_blank" rel="noopener"', r"\1", body)
    return body


def school_main(main):
    """見本ページ（u12-school.html など）の本文を WordPress 用にする。ページ内の目次リンク（#overview など）はそのまま残す"""
    body = main.replace('href="index.html#course"', "href=\"<?php echo esc_url( home_url( '/#course' ) ); ?>\"")
    body = body.replace('href="index.html"', "href=\"<?php echo esc_url( home_url( '/' ) ); ?>\"")
    body = body.replace('"https://s.lmes.jp/landing-qr/2005957649-Lx6O9Wo7?uLand=tfTxc5"',
                        '"<?php echo esc_url( GRIT_TOP2026_LINE_URL ); ?>"')
    assert "index.html" not in body and "s.lmes.jp" not in body
    return to_wp(body, True)


def main():
    ver = time.strftime("%Y%m%d%H%M")
    src = (ROOT / "index.html").read_text(encoding="utf-8")
    body = re.search(r"<body>(.*?)</body>", src, re.S).group(1).strip("\n")
    header = re.search(r"  <header class=\"site-header\".*?</header>", body, re.S).group(0)
    footer = body[body.index('  <section class="cta" id="contact">'):]

    home = replace_block(body, '<div class="blog-grid">', "</article>\n      </div>", HOME_BLOG_LOOP)
    home = replace_block(home, '<ul class="news-list">', "</ul>", HOME_NEWS_LOOP)

    def head(doc, extra="", preload=""):
        return HEAD.replace("{DOC}", doc).replace("{EXTRA_CSS}", extra).replace("{PRELOAD}", preload)

    # トップ画の写真は最初に表示されるので、先に読み込みを始める
    hero_preload = "".join(
        f'\n  <link rel="preload" as="image" href="<?php echo $grit_top; ?>/images/{name}" fetchpriority="high">'
        for name in re.findall(r"hero-bg-half\" style=\"background-image: url\('assets/images/([^']+)'\)", home))
    assert hero_preload, "トップ画の写真が見つかりません"

    # お問い合わせページの下の案内では、自分自身への「お問い合わせ」ボタンを出さない
    self_link = '\n        <a href="https://gritcoaching.co.jp/contact/" class="cta-btn-secondary">お問い合わせ</a>'
    assert self_link in footer, "フッターのお問い合わせボタンが見つかりません"
    contact_footer = to_wp(footer.replace(self_link, ""), False)

    pages = {
        "front-page.php": head("トップページ", preload=hero_preload) + to_wp(home, True) + TAIL,
        "archive.php": head("ブログ・お知らせの一覧", BLOG_CSS)
            + to_wp(header, False) + "\n\n" + ARCHIVE_MAIN + "\n" + to_wp(footer, False) + TAIL,
        "single.php": head("ブログ・お知らせの記事", BLOG_CSS)
            + to_wp(header, False) + "\n\n" + SINGLE_MAIN + "\n" + to_wp(footer, False) + TAIL,
        "author.php": head("著者ページ（プロフィールと執筆した記事の一覧）", BLOG_CSS)
            + to_wp(header, False) + "\n\n" + AUTHOR_MAIN + "\n" + to_wp(footer, False) + TAIL,
        "contact.php": head("お問い合わせ（MW WP Form のフォームを新デザインで表示）", BLOG_CSS)
            + to_wp(header, False) + "\n\n" + CONTACT_MAIN + "\n" + contact_footer + TAIL,
        "school-u12.php": head("U12フィジカルスキルのコース詳細（/school/u12/。本文は tools/build_school_mock.py）", SCHOOL_CSS)
            + to_wp(header, False) + "\n\n" + school_main(U12_MAIN) + "\n" + to_wp(footer, False) + TAIL,
        "school-u15.php": head("U15インテリジェンスのコース詳細（/school/u15/。本文は tools/build_school_mock.py）", SCHOOL_CSS)
            + to_wp(header, False) + "\n\n" + school_main(U15_MAIN) + "\n" + to_wp(footer, False) + TAIL,
    }

    if OUT.exists():
        shutil.rmtree(OUT)
    plugin = OUT / PLUGIN
    (plugin / "templates").mkdir(parents=True)
    (plugin / f"{PLUGIN}.php").write_text(
        PLUGIN_MAIN.replace("{VER}", ver).replace("{ASSET_DIR}", ASSET_DIR), encoding="utf-8")
    for name, php in pages.items():
        (plugin / "templates" / name).write_text(php, encoding="utf-8")
    for sub in ("css", "js", "images"):
        shutil.copytree(ROOT / "assets" / sub, plugin / ASSET_DIR / sub,
                        ignore=shutil.ignore_patterns(".DS_Store"))
    shutil.copy(ROOT / "tools" / "設置手順.md", OUT / "設置手順.md")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
