#!/usr/bin/env bash
# Add the animated Yuniverse banner (with the brand icon inside) to other projects' READMEs.
# The banner is referenced by URL from this hub repo, so every project shows the latest version
# and nothing is copied. Usage: scripts/add-yuniverse-icon.sh <path-to-repo> [<path-to-repo> ...]
# Safe to run again: the README block is replaced, never duplicated.
set -euo pipefail

HUB_URL="https://github.com/gogoymh/yuniverse"
BANNER_URL="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg"
START="<!-- yuniverse:start -->"
END="<!-- yuniverse:end -->"

log() { printf '[yuniverse-banner] %s\n' "$*"; }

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
  <a href="$HUB_URL"><img src="$BANNER_URL" alt="Part of Yuniverse" width="100%"></a>
</p>
$END
BLOCK
  mv "$tmp" "$readme"
  log "banner block written: $readme"
}

for repo in "$@"; do
  if [ ! -d "$repo" ]; then log "skip, not a directory: $repo"; continue; fi
  found=0
  for readme in "$repo/README.md" "$repo/README.ko.md"; do
    if [ -f "$readme" ]; then add_block "$readme"; found=1; fi
  done
  [ "$found" -eq 1 ] || log "no README.md or README.ko.md in $repo; nothing to do"
done
