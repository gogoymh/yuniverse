#!/usr/bin/env bash
# Publish GitHub profile READMEs managed in this repository:
#   gogoymh    -> profile/README.md            -> github.com/gogoymh/gogoymh
#   preconquer -> profile/preconquer/README.md -> github.com/preconquer/preconquer
#
# Usage:
#   scripts/publish-profile.sh [--check] [all|gogoymh|preconquer]
#   scripts/publish-profile.sh [all|gogoymh|preconquer] [--check]
#
# Behavior:
#   - Default target is "all" (publishes both gogoymh and preconquer).
#   - If PROFILE_REPO is set without an explicit target, only that repo is
#     targeted with profile/README.md for backward compatibility.
#   - With --check, exits 0 only when every targeted live README matches local.
#   - Makes no commit when the live README already matches.
set -euo pipefail
cd "$(dirname "$0")/.."

log() { printf '[yuniverse-profile] %s\n' "$*"; }

command -v gh >/dev/null || { log "gh CLI not found"; exit 1; }

CHECK=0
TARGET=""
for arg in "$@"; do
  case "$arg" in
    --check) CHECK=1 ;;
    all|gogoymh|preconquer)
      if [ -n "$TARGET" ]; then
        log "unexpected extra target: $arg"
        exit 2
      fi
      TARGET="$arg"
      ;;
    -h|--help)
      sed -n '2,15p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      log "unknown argument: $arg"
      exit 2
      ;;
  esac
done

if [ -z "$TARGET" ]; then
  if [ -n "${PROFILE_REPO:-}" ]; then
    TARGET="gogoymh"
  else
    TARGET="all"
  fi
fi

GOGOYMH_REPO="${PROFILE_REPO:-gogoymh/gogoymh}"
PRECONQUER_REPO="${PRECONQUER_PROFILE_REPO:-preconquer/preconquer}"

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

publish_one() {
  local name="$1" repo="$2" src="$3"
  [ -f "$src" ] || { log "missing $src"; return 1; }

  local meta="$tmp/${name}-meta.json"
  local live="$tmp/${name}-live.md"
  local body="$tmp/${name}-body.json"
  local sha=""

  if gh api "repos/$repo/contents/README.md" > "$meta" 2>/dev/null; then
    sha="$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["sha"])' "$meta")"
    python3 -I -c 'import json,sys,base64; sys.stdout.buffer.write(base64.b64decode(json.load(open(sys.argv[1]))["content"]))' "$meta" > "$live"
  fi

  if [ -n "$sha" ] && cmp -s "$live" "$src"; then
    log "unchanged: $repo README.md already matches $src"
    return 0
  fi

  if [ "$CHECK" -eq 1 ]; then
    log "out of date: $repo README.md differs from $src"
    return 1
  fi

  python3 -I - "$src" "$sha" > "$body" <<'PY'
import base64, json, sys
src, sha = sys.argv[1], sys.argv[2]
body = {
    "message": "docs: update the profile README from Yuniverse",
    "content": base64.b64encode(open(src, "rb").read()).decode(),
}
if sha:
    body["sha"] = sha
json.dump(body, sys.stdout)
PY
  local commit
  commit="$(gh api -X PUT "repos/$repo/contents/README.md" --input "$body" --jq .commit.sha)"
  log "published $src to $repo README.md (commit $commit)"
}

status=0
case "$TARGET" in
  gogoymh)
    publish_one gogoymh "$GOGOYMH_REPO" profile/README.md || status=1
    ;;
  preconquer)
    publish_one preconquer "$PRECONQUER_REPO" profile/preconquer/README.md || status=1
    ;;
  all)
    publish_one gogoymh "$GOGOYMH_REPO" profile/README.md || status=1
    publish_one preconquer "$PRECONQUER_REPO" profile/preconquer/README.md || status=1
    ;;
esac

exit "$status"
