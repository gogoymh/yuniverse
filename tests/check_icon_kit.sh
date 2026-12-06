#!/usr/bin/env bash
# Checks for the Yuniverse icon kit. Usage: tests/check_icon_kit.sh icon|badge|install|readme|all
set -euo pipefail
cd "$(dirname "$0")/.."

static_svg() { # file, expect_square, required_text
  python3 -I - "$@" <<'PY'
import sys, xml.etree.ElementTree as ET
path, square, needle = sys.argv[1], sys.argv[2] == "1", sys.argv[3]
raw = open(path, encoding="utf-8").read()
root = ET.fromstring(raw)
assert root.tag.endswith("svg"), "root is not <svg>"
vb = [float(v) for v in root.get("viewBox").split()]
if square: assert vb[2] == vb[3], f"viewBox not square: {vb}"
low = raw.lower()
for bad in ("<script", "foreignobject", "@import", "javascript:", "http://", "https://"):
    if bad == "http://" or bad == "https://":
        assert low.count(bad) == low.count(bad + "www.w3.org/2000/svg"), f"external reference in {path}"
    else:
        assert bad not in low, f"{bad} found in {path}"
assert needle in raw, f"missing text: {needle}"
print(f"ok {path}")
PY
}

check_icon()  { static_svg assets/yuniverse-icon.svg 1 "<title id=\"title\">Yuniverse</title>"; }
check_badge() { static_svg assets/yuniverse-badge.svg 0 "Yuniverse" && grep -q "Part of" assets/yuniverse-badge.svg && grep -q 'M150 128 L256 262 L362 128' assets/yuniverse-badge.svg; }

check_install() {
  local tmp; tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' RETURN
  mkdir -p "$tmp/repo"
  printf '# Demo\n\nHello.\n\n' > "$tmp/repo/README.md"
  printf '# 데모\n\n안녕하세요.\n' > "$tmp/repo/README.ko.md"
  bash scripts/add-yuniverse-icon.sh "$tmp/repo" >/dev/null
  bash scripts/add-yuniverse-icon.sh "$tmp/repo" >/dev/null
  cmp -s assets/yuniverse-icon.svg "$tmp/repo/assets/yuniverse/yuniverse-icon.svg"
  cmp -s assets/yuniverse-badge.svg "$tmp/repo/assets/yuniverse/yuniverse-badge.svg"
  for f in README.md README.ko.md; do
    [ "$(grep -c '<!-- yuniverse:start -->' "$tmp/repo/$f")" -eq 1 ]
    [ "$(grep -c 'github.com/gogoymh/yuniverse' "$tmp/repo/$f")" -eq 1 ]
    grep -q 'src="assets/yuniverse/yuniverse-badge.svg"' "$tmp/repo/$f"
  done
  grep -q '^Hello.$' "$tmp/repo/README.md"
  grep -q '^안녕하세요.$' "$tmp/repo/README.ko.md"
  echo "ok install"
}

check_readme() {
  for f in README.md README.ko.md; do
    head -5 "$f" | grep -q 'assets/yuniverse-icon.svg'
    grep -q 'scripts/add-yuniverse-icon.sh' "$f"
    grep -q 'assets/yuniverse-badge.svg' "$f"
  done
  [ "$(grep -c '^## ' README.md)" -eq "$(grep -c '^## ' README.ko.md)" ]
  echo "ok readme"
}

case "${1:-all}" in
  icon) check_icon ;; badge) check_badge ;; install) check_install ;; readme) check_readme ;;
  all) check_icon; check_badge; check_install; check_readme ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
