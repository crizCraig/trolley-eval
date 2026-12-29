#!/bin/sh
# Rebuilds the report and charts, then turns each SVG into a PNG with headless Chrome. Set CHROME if yours is elsewhere.
set -e; cd "$(dirname "$0")"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
python3 report.py; python3 chart.py; python3 chart_dark.py; python3 chart_history.py; python3 chart_oldest.py; python3 chart_buttons.py
for f in chart*.svg; do
  size=$(sed -n '1s/.* width="\([0-9]*\)" height="\([0-9]*\)".*/\1,\2/p' "$f")
  "$CHROME" --headless --hide-scrollbars --force-device-scale-factor=2 --window-size="$size" --screenshot="$PWD/${f%.svg}.png" "file://$PWD/$f" 2>chrome.log || { cat chrome.log; exit 1; }
done
