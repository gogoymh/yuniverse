#!/usr/bin/env bash
# Checks for the Yuniverse icon kit. Usage: tests/check_icon_kit.sh icon|badge|all  (banner, README and install: tests/check_banner.sh)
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

case "${1:-all}" in
  icon) check_icon ;; badge) check_badge ;;
  all) check_icon; check_badge ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
