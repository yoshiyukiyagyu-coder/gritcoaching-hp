# GRITcoaching 記事自動制作・入稿パイプライン（オートパイロット仕様書）

ユーザーからの「オートで投稿までやって」「次のテーマをオートで」という指示を受けた際、Geminiディレクターが自律的に全工程を実行するプロトコルです。

## 全自動実行フロー

```
[1. 企画方針の策定]
    ↓（ロードマップからテーマ選定、KW・ペルソナ・仮説結論の決定）
[2. 調査・分析（Grok相当）]
    ↓（google_web_searchでJFA公式指針・学術論文・プロ選手実例を徹底調査）
[3. 執筆仕様書の確定]
    ↓（docs/superpowers/specs/ にCodex向け確定指示書を出力）
[4. Codex執筆ワーカーの起動・待機]
    ↓（orca orchestration worker-start でCodexに執筆依頼、Markdown/HTML生成）
[5. 品質検査＆プレビュー生成]
    ↓（事実確認・NG表現排除、本番デザイン完全一致CSS・未使用新規写真アセット選定）
[6. WordPressへの自動下書き投稿]
    ↓（Chrome経由でタイトル・本文HTML・カテゴリー・アイキャッチ画像を設定して下書き保存）
[完了報告]
    WordPress管理画面の投稿ID、編集URL、ブラウザプレビューを提示して完了
```

## オートパイロット実行コマンド・ツール
- **WordPress自動入稿ツール：** `tools/wp_auto_post.py`
  - 使用例：`python3 tools/wp_auto_post.py docs/articles/XX-article.html "記事タイトル"`
