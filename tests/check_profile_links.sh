#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PATH="$tmp:$PATH" TRACE="$tmp/trace" TARGET RESPONSE
cat > "$tmp/gh" <<'MOCK'
#!/usr/bin/env bash
set -eu
[[ $# == 4 && $1 == api && $3 == --jq && $4 == .visibility ]]
echo "$2" >> "$TRACE"
if [[ $2 == "$TARGET" ]]; then
  case "$RESPONSE" in
    recover)
      if [[ $(grep -Fxc "$2" "$TRACE") -eq 1 ]]; then
        echo 'gh: No server is currently available to service your request. Sorry about that. Please try resubmitting your request and contact us if the problem persists. (HTTP 503)' >&2
        exit 1
      fi ;;
    [0-9]*)
      echo '{"message":"request failed"}'
      echo "gh: request failed (HTTP $RESPONSE)" >&2
      exit 1 ;;
    *) echo "$RESPONSE"; exit 0 ;;
  esac
fi
echo public
MOCK
cat > "$tmp/sleep" <<'MOCK'
#!/bin/sh
echo "sleep $1" >> "$TRACE"
MOCK
chmod +x "$tmp/gh" "$tmp/sleep"

# Establish the normal request order from the profile documents.
grep -ohE 'https://github\.com/gogoymh/[A-Za-z0-9._-]+' profile/{,preconquer/}README.md |
  sort -u | sed 's|https://github.com/|repos/|' > "$tmp/repos"
echo repos/preconquer/preconquer >> "$tmp/repos"

run_case() {
  RESPONSE=$1
  : > "$TRACE"
  : > "$tmp/expected"
  while read -r repo; do
    echo "$repo" >> "$tmp/expected"
    [[ $repo == "$TARGET" ]] || continue
    case "$RESPONSE" in
      recover) printf '%s\n' 'sleep 1' "$repo" >> "$tmp/expected" ;;
      503) printf '%s\n' 'sleep 1' "$repo" 'sleep 2' "$repo" >> "$tmp/expected"; break ;;
      *) break ;;
    esac
  done < "$tmp/repos"
  status=0
  bash tests/check_profile.sh links > "$tmp/out" 2> "$tmp/err" || status=$?
  diff -u "$tmp/expected" "$TRACE"
  url="https://github.com/${TARGET#repos/}"
  case "$RESPONSE" in
    recover)
      [[ $status == 0 ]]
      grep -q '^ok branding' "$tmp/out"
      grep -q '^ok links' "$tmp/out"
      [[ ! -s "$tmp/err" ]]
      return ;;
    private|internal) expected="not public: $url" ;;
    [0-9]*) expected=$(printf 'lookup failed: %s\ngh: request failed (HTTP %s)' "$url" "$RESPONSE") ;;
    *) expected="unexpected visibility for $url: '$RESPONSE'" ;;
  esac
  [[ $status == 1 && ! -s "$tmp/out" ]]
  diff -u <(echo "$expected") "$tmp/err"
}

for TARGET in repos/gogoymh/auto-ontology-mcp repos/preconquer/preconquer; do
  case "${1:-}" in
    recovery) run_case recover ;;
    exhausted) run_case 503 ;;
    permanent) for response in private internal 403 404 '' unknown; do run_case "$response"; done ;;
    *) exit 2 ;;
  esac
done
echo "ok $1"
