#!/usr/bin/env bash
# Checks for the GitHub profile READMEs (gogoymh/gogoymh and preconquer/preconquer).
# Usage: tests/check_profile.sh content|links|live|publish|all
set -euo pipefail
cd "$(dirname "$0")/.."
GOGOYMH_SRC="${GOGOYMH_SRC:-profile/README.md}"
PRECONQUER_SRC=profile/preconquer/README.md
BANNER="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg"

check_no_relative_links() {
  local src="$1"
  # A profile README lives in another repo, so relative links would break there.
  ! grep -Eq '\]\((\./|assets/|docs/|[A-Za-z0-9_-]+\.md)|src="(\./|assets/)' "$src" \
    || { echo "relative link found in $src" >&2; return 1; }
}

check_content() {
  # --- gogoymh/gogoymh ---
  head -1 "$GOGOYMH_SRC" | grep -qF "src=\"$BANNER\""
  grep -qF 'href="https://github.com/gogoymh/yuniverse"' "$GOGOYMH_SRC"
  grep -qF 'https://github.com/preconquer' "$GOGOYMH_SRC"
  grep -q '^```mermaid$' "$GOGOYMH_SRC"
  for s in preconquer meta-agentic-mcp auto-ontology-mcp ontology-anything meta-ontology-lean git-ontology-agent drawing-mcp composing-mcp fewshot-ai-photo-sorter sentence-monster scholar-monster; do
    grep -qi -- "$s" "$GOGOYMH_SRC" || { echo "missing service in $GOGOYMH_SRC: $s" >&2; return 1; }
  done
  for u in 'scholar.google.com/citations?user=JtqCb5kAAAAJ' 'linkedin.com/in/gogoymh' 'https://goyodrive.com'; do
    grep -qF "$u" "$GOGOYMH_SRC" || { echo "missing link in $GOGOYMH_SRC: $u" >&2; return 1; }
  done
  check_no_relative_links "$GOGOYMH_SRC"
  ! grep -q 'd-means\*\*\]' "$GOGOYMH_SRC"   # algorithm names are capitalized (D-means)

  # --- preconquer/preconquer ---
  [ -f "$PRECONQUER_SRC" ] || { echo "missing $PRECONQUER_SRC" >&2; return 1; }
  grep -qF "src=\"$BANNER\"" "$PRECONQUER_SRC" || { echo "missing Yuniverse banner in $PRECONQUER_SRC" >&2; return 1; }
  grep -qF 'https://github.com/gogoymh/yuniverse' "$PRECONQUER_SRC" || { echo "missing Yuniverse link in $PRECONQUER_SRC" >&2; return 1; }
  grep -qF 'https://goyodrive.com/product/preconquer/' "$PRECONQUER_SRC" || { echo "missing product link in $PRECONQUER_SRC" >&2; return 1; }
  grep -q '^```mermaid$' "$PRECONQUER_SRC" || { echo "missing mermaid diagram in $PRECONQUER_SRC" >&2; return 1; }
  for tool in "Agent orchestrator" "Browser use" "Computer use" "Messenger" "Notes" "Issue tracker"; do
    grep -qF "$tool" "$PRECONQUER_SRC" || { echo "missing tool in $PRECONQUER_SRC: $tool" >&2; return 1; }
  done
  for os in macOS Windows Linux; do
    grep -qF "$os" "$PRECONQUER_SRC" || { echo "missing platform in $PRECONQUER_SRC: $os" >&2; return 1; }
  done
  for s in meta-agentic-mcp auto-ontology-mcp ontology-anything git-ontology-agent drawing-mcp composing-mcp; do
    grep -qF "https://github.com/gogoymh/$s" "$PRECONQUER_SRC" || { echo "missing Yuniverse repo link in $PRECONQUER_SRC: $s" >&2; return 1; }
  done
  check_no_relative_links "$PRECONQUER_SRC"
  ! grep -Eiq '(merges it|main branch|\$[0-9]+)' "$PRECONQUER_SRC" \
    || { echo "disallowed phrasing or pricing found in $PRECONQUER_SRC" >&2; return 1; }

  echo "ok content (gogoymh + preconquer)"
}

check_links() {
  local repos
  repos="$(grep -ohE 'https://github\.com/gogoymh/[A-Za-z0-9._-]+' "$GOGOYMH_SRC" "$PRECONQUER_SRC" | sort -u)"
  [ -n "$repos" ]
  for url in $repos; do
    local name="${url##*/}"
    [ "$(gh api "repos/gogoymh/$name" --jq .visibility)" = public ] || { echo "not public: $url" >&2; return 1; }
  done
  [ "$(gh api "repos/preconquer/preconquer" --jq .visibility)" = public ] \
    || { echo "not public: https://github.com/preconquer/preconquer" >&2; return 1; }
  for s in scholar-monster sentence-monster; do
    grep -E "^\| \*\*$s\*\* .*🔒 Private \|$" "$GOGOYMH_SRC" >/dev/null || { echo "$s not shown as unlinked private" >&2; return 1; }
  done
  awk '/^### Preconquer$/ { in_sec=1; next } /^### / { in_sec=0 } in_sec' "$GOGOYMH_SRC" \
    | grep -qF 'https://goyodrive.com/product/preconquer/' \
    || { echo "Preconquer product link missing from ### Preconquer in $GOGOYMH_SRC" >&2; return 1; }
  awk '/^### Preconquer$/ { in_sec=1; next } /^### / { in_sec=0 } in_sec' "$GOGOYMH_SRC" \
    | grep -qF 'https://github.com/preconquer' \
    || { echo "Preconquer GitHub link missing from ### Preconquer in $GOGOYMH_SRC" >&2; return 1; }
  ! awk '/^### Also in the universe$/ { in_sec=1; next } /^### / { in_sec=0 } in_sec' "$GOGOYMH_SRC" \
    | grep -qi 'preconquer' \
    || { echo "Preconquer should not be duplicated under Also in the universe in $GOGOYMH_SRC" >&2; return 1; }
  echo "ok links ($(echo "$repos" | wc -l | tr -d ' ') public gogoymh repos + preconquer/preconquer)"
}

check_live() {
  bash scripts/publish-profile.sh --check
  echo "ok live (gogoymh + preconquer)"
}

check_publish() {
  local g_before p_before g_after p_after out
  g_before="$(gh api repos/gogoymh/gogoymh/commits --jq '.[0].sha')"
  p_before="$(gh api repos/preconquer/preconquer/commits --jq '.[0].sha')"
  out="$(bash scripts/publish-profile.sh)"
  g_after="$(gh api repos/gogoymh/gogoymh/commits --jq '.[0].sha')"
  p_after="$(gh api repos/preconquer/preconquer/commits --jq '.[0].sha')"
  echo "$out" | grep -q 'unchanged: gogoymh/gogoymh' \
    && echo "$out" | grep -q 'unchanged: preconquer/preconquer' \
    && [ "$g_before" = "$g_after" ] \
    && [ "$p_before" = "$p_after" ] \
    || { echo "publish was not a no-op: $out" >&2; return 1; }
  echo "ok publish (no new commits on gogoymh or preconquer)"
}

case "${1:-all}" in
  content) check_content ;; links) check_links ;; live) check_live ;; publish) check_publish ;;
  all) check_content; check_links; check_live; check_publish ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
