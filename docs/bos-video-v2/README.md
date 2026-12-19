# BoS理論 予習動画 v3（台本 v2・16スライド）

- スライド: claude.ai アーティファクト「BoS理論 要約動画スライド」を `slides/` に 1920×1080 PNG で書き出し
- 音声: ElevenLabs Web で全文を一括生成（Kozy - Professional Japanese Narration / Eleven v4 / 安定性0.5・類似性0.75）→ `narration/full.mp3`（6分44秒）
- 読み替え（読み上げ用のみ）: GRIT coaching→グリット コーチング、河岸 貴→かわぎし たかし、田中碧→たなかあお、BoS→ビーオーエス、11人→じゅういちにん
- 切り替え位置: `cuts.txt`（秒）。whisper.cpp の文字起こしで15か所すべて前後の言葉を確認済み
- 組み立て: `bash build.sh` → `~/Downloads/BoS理論_予習動画_v3.mp4`（7分00秒、各スライドの前0.3秒・後0.7秒に間）
- 音声を差し替えるときは `narration/full.mp3` を置き換え、`cuts.txt` を測り直してから分割と `build.sh` をやり直す
