#!/usr/bin/env bash
# Publish profile/README.md as the GitHub profile README (github.com/gogoymh/gogoymh).
# Usage: scripts/publish-profile.sh          publish; makes no commit when the live README already matches
#        scripts/publish-profile.sh --check  exit 0 only when the live README matches profile/README.md
set -euo pipefail
cd "$(dirname "$0")/.."

REPO="${PROFILE_REPO:-gogoymh/gogoymh}"
SRC=profile/README.md
log() { printf '[yuniverse-profile] %s\n' "$*"; }

command -v gh >/dev/null || { log "gh CLI not found"; exit 1; }
[ -f "$SRC" ] || { log "missing $SRC"; exit 1; }

tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
sha=""
if gh api "repos/$REPO/contents/README.md" > "$tmp/meta.json" 2>/dev/null; then
  sha="$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["sha"])' "$tmp/meta.json")"
  python3 -I -c 'import json,sys,base64; sys.stdout.buffer.write(base64.b64decode(json.load(open(sys.argv[1]))["content"]))' "$tmp/meta.json" > "$tmp/live.md"
fi

if [ -n "$sha" ] && cmp -s "$tmp/live.md" "$SRC"; then
  log "unchanged: $REPO README.md already matches $SRC"
  exit 0
fi
if [ "${1:-}" = "--check" ]; then
  log "out of date: $REPO README.md differs from $SRC"
  exit 1
fi

python3 -I - "$SRC" "$sha" > "$tmp/body.json" <<'PY'
import base64, json, sys
src, sha = sys.argv[1], sys.argv[2]
body = {
    "message": "docs: update the profile README from Yuniverse\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>",
    "content": base64.b64encode(open(src, "rb").read()).decode(),
}
if sha: body["sha"] = sha
json.dump(body, sys.stdout)
PY
commit="$(gh api -X PUT "repos/$REPO/contents/README.md" --input "$tmp/body.json" --jq .commit.sha)"
log "published $SRC to $REPO README.md (commit $commit)"
