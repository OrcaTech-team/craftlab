#!/usr/bin/env bash
# Render the before/after examples to PNG with headless Chrome, then trim the
# empty page background so the files in assets/screenshots/ are exactly the
# content. Requires google-chrome (or chromium) and python3 with Pillow.
#
#   ./scripts/render-screenshots.sh
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
root="$(cd "$here/../../.." && pwd)"
out="$root/assets/screenshots"
chrome="${CHROME:-google-chrome}"
mkdir -p "$out"

render() { # name file width height
  local name="$1" file="$2" w="$3" h="$4"
  "$chrome" --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
    --force-device-scale-factor=1 --window-size="${w},${h}" \
    --virtual-time-budget=6000 \
    --screenshot="$out/$name.png" "file://$file" >/dev/null 2>&1
  python3 - "$out/$name.png" <<'PY'
import sys
from PIL import Image
path = sys.argv[1]
im = Image.open(path).convert("RGB")
w, h = im.size
bg = im.getpixel((3, h - 3))
px = im.load()
last = h - 1
for y in range(h - 1, 0, -1):
    row = [px[x, y] for x in range(0, w, 7)]
    if any(sum(abs(a - b) for a, b in zip(c, bg)) > 12 for c in row):
        last = min(h - 1, y + 28)
        break
if last < h - 1:
    im.crop((0, 0, w, last)).save(path)
print(f"{path.split('/')[-1]}: {w}x{last}")
PY
}

for cond in before after; do
  file="$root/skills/arabic-rtl-design/examples/$cond/index.html"
  render "rtl-$cond-desktop" "$file" 1280 2400
  render "rtl-$cond-mobile" "$file" 390 2000
done
