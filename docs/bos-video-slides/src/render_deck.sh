#!/bin/bash
# usage: render_deck.sh [N ...]  (default: all 18) -> ../slideNN.png at 2048x1152
cd "$(dirname "$0")"
list="${@:-$(seq 1 18)}"
for n in $list; do
  f=$(printf "slide%02d.png" $n)
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
    --force-device-scale-factor=1.0666667 --window-size=1920,1080 --virtual-time-budget=8000 \
    --screenshot="$PWD/../$f" "file://$PWD/deck.html?s=$n" 2>/dev/null
  echo "$f $(sips -g pixelWidth -g pixelHeight ../$f | awk '/pixel/{printf $2" "}')"
done
