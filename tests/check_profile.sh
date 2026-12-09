#!/usr/bin/env bash
# Checks for the GitHub profile README. Usage: tests/check_profile.sh content|links|live|publish|all
set -euo pipefail
cd "$(dirname "$0")/.."
SRC=profile/README.md
BANNER="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg"

check_content() {
  head -1 "$SRC" | grep -qF "src=\"$BANNER\""
  grep -qF 'href="https://github.com/gogoymh/yuniverse"' "$SRC"
  grep -q '^```mermaid$' "$SRC"
  for s in preconquer meta-agentic-mcp auto-ontology-mcp ontology-anything git-ontology-agent drawing-mcp fewshot-ai-photo-sorter sentence-monster scholar-monster; do
    grep -qi -- "$s" "$SRC" || { echo "missing service: $s" >&2; return 1; }
  done
  for u in 'scholar.google.com/citations?user=JtqCb5kAAAAJ' 'linkedin.com/in/gogoymh' 'https://goyodrive.com'; do
    grep -qF "$u" "$SRC" || { echo "missing link: $u" >&2; return 1; }
  done
  # A profile README lives in another repo, so relative links would break there.
  ! grep -Eq '\]\((\./|assets/|docs/|[A-Za-z0-9_-]+\.md)|src="(\./|assets/)' "$SRC"
  ! grep -q 'd-means\*\*\]' "$SRC"   # algorithm names are capitalized (D-means)
  echo "ok content"
}

check_links() {
  local repos; repos="$(grep -oE 'https://github\.com/gogoymh/[A-Za-z0-9._-]+' "$SRC" | sort -u)"
  [ -n "$repos" ]
  for url in $repos; do
    local name="${url##*/}"
    [ "$(gh api "repos/gogoymh/$name" --jq .visibility)" = public ] || { echo "not public: $url" >&2; return 1; }
  done
  for s in ontology-anything scholar-monster sentence-monster; do
    grep -E "^\| \*\*$s\*\* .*🔒 Private \|$" "$SRC" >/dev/null || { echo "$s not shown as unlinked private" >&2; return 1; }
  done
  grep -E '^\| \[\*\*Preconquer\*\*\]\(https://goyodrive\.com/.*🔒 Private \|$' "$SRC" >/dev/null
  echo "ok links ($(echo "$repos" | wc -l | tr -d ' ') public repos)"
}

check_live() { bash scripts/publish-profile.sh --check; echo "ok live"; }

check_publish() {
  local before after out
  before="$(gh api repos/gogoymh/gogoymh/commits --jq '.[0].sha')"
  out="$(bash scripts/publish-profile.sh)"
  after="$(gh api repos/gogoymh/gogoymh/commits --jq '.[0].sha')"
  echo "$out" | grep -q 'unchanged' && [ "$before" = "$after" ] || { echo "publish was not a no-op: $out" >&2; return 1; }
  echo "ok publish (no new commit)"
}

case "${1:-all}" in
  content) check_content ;; links) check_links ;; live) check_live ;; publish) check_publish ;;
  all) check_content; check_links; check_live; check_publish ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
