#!/usr/bin/env bash
# Checks that composing-mcp is integrated into Yuniverse hub READMEs, profile READMEs, and the remote composing-mcp repo.
# Usage: tests/check_composing_mcp.sh hub|profile|remote|all
set -euo pipefail
cd "$(dirname "$0")/.."

BANNER_URL="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg"
HUB_URL="https://github.com/gogoymh/yuniverse"
REPO_URL="https://github.com/gogoymh/composing-mcp"

check_hub() {
  grep -q '^## The 4 Constellations & 11 Services$' README.md
  grep -q '^## 4개 영역(성좌)과 11개 서비스$' README.ko.md
  for f in README.md README.ko.md; do
    # Present in Universe Map Mermaid diagram
    grep -q 'CMP\["composing-mcp' "$f" || { echo "missing CMP node in $f" >&2; return 1; }
    # Present in catalog table with public repo link
    grep -qF "[**composing-mcp**]($REPO_URL)" "$f" || { echo "missing catalog entry in $f" >&2; return 1; }
    grep -qF "[Public Repo ↗]($REPO_URL)" "$f" || { echo "missing public repo badge link in $f" >&2; return 1; }
    # Present in Connected Workflows
    grep -q 'D\["composing-mcp"\]' "$f" || { echo "missing workflow node in $f" >&2; return 1; }
    # All 11 services mentioned
    for s in preconquer meta-agentic-mcp auto-ontology-mcp ontology-anything meta-ontology-lean git-ontology-agent drawing-mcp composing-mcp fewshot-ai-photo-sorter sentence-monster scholar-monster; do
      grep -q -- "$s" "$f" || { echo "missing service $s in $f" >&2; return 1; }
    done
  done
  [ "$(grep -c '^## ' README.md)" -eq "$(grep -c '^## ' README.ko.md)" ]
  echo "ok hub"
}

check_profile() {
  local src="profile/README.md"
  grep -q 'composing-mcp' "$src" || { echo "missing composing-mcp in $src" >&2; return 1; }
  awk '/^### Open projects$/ { in_sec=1; next } /^### / { in_sec=0 } in_sec' "$src" \
    | grep -qF "| [**composing-mcp**]($REPO_URL) |" \
    || { echo "composing-mcp missing from Open projects in $src" >&2; return 1; }
  grep -qF "[**composing-mcp**]($REPO_URL)" profile/preconquer/README.md \
    || { echo "composing-mcp missing from profile/preconquer/README.md" >&2; return 1; }
  echo "ok profile"
}

check_remote() {
  local readme topics homepage
  readme="$(gh api repos/gogoymh/composing-mcp/contents/README.md --jq '.content' | base64 --decode)"
  printf '%s\n' "$readme" | grep -qF '<!-- yuniverse:start -->' || { echo "missing yuniverse:start in composing-mcp README" >&2; return 1; }
  printf '%s\n' "$readme" | grep -qF '<!-- yuniverse:end -->' || { echo "missing yuniverse:end in composing-mcp README" >&2; return 1; }
  printf '%s\n' "$readme" | grep -qF "href=\"$HUB_URL\"" || { echo "missing Yuniverse hub link in composing-mcp README" >&2; return 1; }
  printf '%s\n' "$readme" | grep -qF "src=\"$BANNER_URL\"" || { echo "missing Yuniverse banner image in composing-mcp README" >&2; return 1; }
  topics="$(gh api repos/gogoymh/composing-mcp --jq '.topics[]')"
  printf '%s\n' "$topics" | grep -qx 'yuniverse' || { echo "missing yuniverse topic on gogoymh/composing-mcp" >&2; return 1; }
  homepage="$(gh api repos/gogoymh/composing-mcp --jq '.homepage')"
  [ "$homepage" = "https://goyodrive.com/" ] || { echo "unexpected homepage on gogoymh/composing-mcp: $homepage" >&2; return 1; }
  echo "ok remote"
}

case "${1:-all}" in
  hub) check_hub ;;
  profile) check_profile ;;
  remote) check_remote ;;
  all) check_hub; check_profile; check_remote ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
