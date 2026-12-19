#!/bin/bash
# usage: render.sh slideNN  -> ../slideNN.png (2048x1152)
cd "$(dirname "$0")"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1.0666667 --window-size=1920,1080 \
  --screenshot="$PWD/../$1.png" "file://$PWD/$1.html" 2>/dev/null
sips -g pixelWidth -g pixelHeight "../$1.png" | awk '/pixel/{printf $2" "}'; echo
