#!/bin/bash
# スライド画像 + スライドごとの音声 (narration/NN_*.mp3) → BoS理論_予習動画_v3.mp4
# 音声が無いスライドは止まる。各スライドは「音声の長さ + 前後の間」だけ表示する。
set -euo pipefail
cd "$(dirname "$0")"
PRE=0.3; POST=0.7; OUT="${1:-$HOME/Downloads/BoS理論_予習動画_v3.mp4}"
tmp=$(mktemp -d); list="$tmp/list.txt"; : > "$list"
for png in slides/slide*.png; do
  n=${png#slides/slide}; n=${n%.png}
  mp3=$(ls narration/${n}_*.mp3 2>/dev/null | head -1)
  [ -n "$mp3" ] || { echo "音声がありません: narration/${n}_*.mp3"; exit 1; }
  dur=$(python3 -c "print($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$mp3")+$PRE+$POST)")
  ffmpeg -loglevel error -y -loop 1 -framerate 30 -i "$png" -i "$mp3" \
    -af "adelay=${PRE}s:all=1,apad=pad_dur=${POST}" -ar 48000 -ac 2 \
    -c:v libx264 -tune stillimage -pix_fmt yuv420p -c:a aac -b:a 192k -t "$dur" "$tmp/$n.mp4"  # -shortest は静止画ループで最大2秒はみ出すため長さを明示
  echo "file '$tmp/$n.mp4'" >> "$list"
  printf '%s  %s\n' "$n" "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$tmp/$n.mp4")"
done
ffmpeg -loglevel error -y -f concat -safe 0 -i "$list" -c copy "$OUT"
echo "出力: $OUT ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT") 秒)"
