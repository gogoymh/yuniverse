#!/usr/bin/env bash
# Add the Yuniverse icon and "Part of Yuniverse" badge to another project's repository.
# Usage: scripts/add-yuniverse-icon.sh <path-to-repo> [<path-to-repo> ...]
# Safe to run again: the README block is replaced, never duplicated.
set -euo pipefail

HUB_URL="https://github.com/gogoymh/yuniverse"
SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../assets" && pwd)"
START="<!-- yuniverse:start -->"
END="<!-- yuniverse:end -->"

log() { printf '[yuniverse-icon] %s\n' "$*"; }

[ "$#" -ge 1 ] || { echo "usage: $0 <path-to-repo> [...]" >&2; exit 2; }

add_block() {
  local readme="$1"
  local tmp
  tmp="$(mktemp)"
  # Drop any previous block, then trim trailing blank lines.
  awk -v s="$START" -v e="$END" '
    $0 == s { skip = 1; next }
    $0 == e { skip = 0; next }
    !skip { lines[++n] = $0 }
    END { while (n > 0 && lines[n] ~ /^[[:space:]]*$/) n--; for (i = 1; i <= n; i++) print lines[i] }
  ' "$readme" > "$tmp"
  cat >> "$tmp" <<BLOCK

$START
<p align="center">
  <a href="$HUB_URL"><img src="assets/yuniverse/yuniverse-badge.svg" alt="Part of Yuniverse" height="32"></a>
</p>
$END
BLOCK
  mv "$tmp" "$readme"
  log "badge block written: $readme"
}

for repo in "$@"; do
  if [ ! -d "$repo" ]; then log "skip, not a directory: $repo"; continue; fi
  dest="$repo/assets/yuniverse"
  mkdir -p "$dest"
  cp "$SRC_DIR/yuniverse-icon.svg" "$SRC_DIR/yuniverse-badge.svg" "$dest/"
  log "icon and badge copied: $dest"
  found=0
  for readme in "$repo/README.md" "$repo/README.ko.md"; do
    if [ -f "$readme" ]; then add_block "$readme"; found=1; fi
  done
  [ "$found" -eq 1 ] || log "no README.md or README.ko.md in $repo; assets only"
done
