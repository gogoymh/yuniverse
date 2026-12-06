#!/usr/bin/env bash
# Checks for the animated Yuniverse banner. Usage: tests/check_banner.sh banner|animates|readme|install|all
set -euo pipefail
cd "$(dirname "$0")/.."
BANNER=assets/yuniverse-banner.svg
URL="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"

check_banner() {
  # The committed banner must match what the generator writes.
  local tmp; tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' RETURN
  python3 -I scripts/build-banner.py "$tmp/b.svg" 2>/dev/null
  cmp -s "$tmp/b.svg" "$BANNER" || { echo "banner is stale: run scripts/build-banner.py" >&2; return 1; }
  python3 -I - "$BANNER" <<'PY'
import re, sys, xml.etree.ElementTree as ET
path = sys.argv[1]
raw = open(path, encoding="utf-8").read()
root = ET.fromstring(raw)
assert root.tag.endswith("svg") and root.get("shape-rendering") == "crispEdges", "not a pixel (crispEdges) svg"
low = raw.lower()
for bad in ("<script", "foreignobject", "@import", "javascript:", "<image", "href="):
    assert bad not in low, f"{bad} found"
assert low.count("http") == low.count("http://www.w3.org/2000/svg"), "external reference found"
assert 'M150 128 L256 262 L362 128' in raw and 'M256 262 L256 398' in raw, "brand icon is missing"
frames = re.findall(r"@keyframes\s+[\w-]+", raw)
assert len(frames) >= 8, f"only {len(frames)} animations"
assert raw.count("steps(") >= 8, "animations are not stepped (8-bit)"
assert "prefers-reduced-motion" in raw, "no reduced-motion fallback"
assert len(raw.encode()) < 200_000, "banner too large"
print(f"ok banner ({len(frames)} animations, {len(raw.encode())} bytes)")
PY
}

check_animates() {
  [ -x "$CHROME" ] || { echo "Chrome not found: $CHROME" >&2; return 1; }
  local tmp; tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' RETURN
  for t in 250 1450; do
    "$CHROME" --headless=new --disable-gpu --hide-scrollbars --no-first-run --no-default-browser-check \
      --user-data-dir="$tmp/profile" --window-size=1200,320 --virtual-time-budget=$t \
      --screenshot="$tmp/f$t.png" "file://$PWD/$BANNER" >/dev/null 2>&1
  done
  python3 -I - "$tmp/f250.png" "$tmp/f1450.png" <<'PY'
import sys, zlib, struct
def pixels(path):  # minimal PNG decoder (8-bit RGB/RGBA, non-interlaced), no third-party deps
    data = open(path, "rb").read(); pos = 8; idat = b""
    while pos < len(data):
        n, kind = struct.unpack(">I4s", data[pos:pos + 8]); chunk = data[pos + 8:pos + 8 + n]; pos += 12 + n
        if kind == b"IHDR": w, h, depth, ctype = struct.unpack(">IIBB", chunk[:10])
        elif kind == b"IDAT": idat += chunk
    bpp = {2: 3, 6: 4}[ctype]; raw = zlib.decompress(idat); stride = w * bpp; rows = []; prev = bytearray(stride); i = 0
    for _ in range(h):
        f = raw[i]; line = bytearray(raw[i + 1:i + 1 + stride]); i += 1 + stride
        for x in range(stride):
            a = line[x - bpp] if x >= bpp else 0; b = prev[x]; c = prev[x - bpp] if x >= bpp else 0
            if f == 1: line[x] = (line[x] + a) & 255
            elif f == 2: line[x] = (line[x] + b) & 255
            elif f == 3: line[x] = (line[x] + (a + b) // 2) & 255
            elif f == 4:
                p = a + b - c; pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append(bytes(line[k] for k in range(stride) if k % bpp < 3)); prev = line
    return w, h, rows
w1, h1, a = pixels(sys.argv[1]); w2, h2, b = pixels(sys.argv[2])
assert (w1, h1) == (w2, h2) == (1200, 320), f"unexpected size {w1}x{h1}"
lit = sum(1 for row in a for k in range(0, len(row), 3) if max(row[k:k + 3]) > 160)
changed = sum(1 for ra, rb in zip(a, b) for k in range(0, len(ra), 3) if ra[k:k + 3] != rb[k:k + 3])
share = changed / (w1 * h1)
assert lit > 5000, f"banner looks blank ({lit} bright pixels)"
assert share > 0.01, f"banner did not move ({share:.2%} pixels changed)"
print(f"ok animates ({share:.1%} of pixels changed in 1.2s, {lit} bright pixels)")
PY
}

check_readme() {
  for f in README.md README.ko.md; do
    head -5 "$f" | grep -q 'src="assets/yuniverse-banner.svg"'
    grep -q "$URL" "$f"
    grep -q 'scripts/add-yuniverse-icon.sh' "$f"
    ! grep -q 'yuniverse-hero.svg' "$f"
  done
  [ ! -e assets/yuniverse-hero.svg ]
  [ "$(grep -c '^## ' README.md)" -eq "$(grep -c '^## ' README.ko.md)" ]
  echo "ok readme"
}

check_install() {
  local tmp; tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' RETURN
  mkdir -p "$tmp/repo"
  printf '# Demo\n\nHello.\n\n' > "$tmp/repo/README.md"
  printf '# 데모\n\n안녕하세요.\n' > "$tmp/repo/README.ko.md"
  bash scripts/add-yuniverse-icon.sh "$tmp/repo" >/dev/null
  bash scripts/add-yuniverse-icon.sh "$tmp/repo" >/dev/null
  for f in README.md README.ko.md; do
    [ "$(grep -c '<!-- yuniverse:start -->' "$tmp/repo/$f")" -eq 1 ]
    [ "$(grep -c "src=\"$URL\"" "$tmp/repo/$f")" -eq 1 ]
    [ "$(grep -c 'href="https://github.com/gogoymh/yuniverse"' "$tmp/repo/$f")" -eq 1 ]
  done
  grep -q '^Hello.$' "$tmp/repo/README.md"
  grep -q '^안녕하세요.$' "$tmp/repo/README.ko.md"
  [ ! -e "$tmp/repo/assets" ]
  echo "ok install"
}

case "${1:-all}" in
  banner) check_banner ;; animates) check_animates ;; readme) check_readme ;; install) check_install ;;
  all) check_banner; check_animates; check_readme; check_install ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
