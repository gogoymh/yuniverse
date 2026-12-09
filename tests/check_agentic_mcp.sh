#!/usr/bin/env bash
# Checks that agentic-mcp is integrated into Yuniverse hub READMEs and the remote agentic-mcp repo.
# Usage: tests/check_agentic_mcp.sh hub|remote|all
set -euo pipefail
cd "$(dirname "$0")/.."

BANNER_URL="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg"
HUB_URL="https://github.com/gogoymh/yuniverse"
REPO_URL="https://github.com/gogoymh/agentic-mcp"

check_hub() {
  grep -q '^## The 4 Constellations & 9 Services$' README.md
  grep -q '^## 4개 영역(성좌)과 9개 서비스$' README.ko.md
  for f in README.md README.ko.md; do
    # Present in Universe Map Mermaid diagram
    grep -q 'AMC\["agentic-mcp' "$f" || { echo "missing AMC node in $f" >&2; return 1; }
    # Present in catalog table with public repo link
    grep -qF "[**agentic-mcp**]($REPO_URL)" "$f" || { echo "missing catalog entry in $f" >&2; return 1; }
    grep -qF "[Public Repo ↗]($REPO_URL)" "$f" || { echo "missing public repo badge link in $f" >&2; return 1; }
    # Present in Connected Workflows
    grep -q 'M\["agentic-mcp"\]' "$f" || { echo "missing workflow node in $f" >&2; return 1; }
    # All 9 services mentioned
    for s in preconquer agentic-mcp auto-ontology-mcp ontology-anything git-ontology-agent drawing-mcp fewshot-ai-photo-sorter sentence-monster scholar-monster; do
      grep -q -- "$s" "$f" || { echo "missing service $s in $f" >&2; return 1; }
    done
  done
  [ "$(grep -c '^## ' README.md)" -eq "$(grep -c '^## ' README.ko.md)" ]
  echo "ok hub"
}

check_remote() {
  local readme topics
  readme="$(gh api repos/gogoymh/agentic-mcp/contents/README.md --jq '.content' | base64 --decode)"
  printf '%s\n' "$readme" | grep -qF '<!-- yuniverse:start -->' || { echo "missing yuniverse:start in agentic-mcp README" >&2; return 1; }
  printf '%s\n' "$readme" | grep -qF '<!-- yuniverse:end -->' || { echo "missing yuniverse:end in agentic-mcp README" >&2; return 1; }
  printf '%s\n' "$readme" | grep -qF "href=\"$HUB_URL\"" || { echo "missing Yuniverse hub link in agentic-mcp README" >&2; return 1; }
  printf '%s\n' "$readme" | grep -qF "src=\"$BANNER_URL\"" || { echo "missing Yuniverse banner image in agentic-mcp README" >&2; return 1; }
  topics="$(gh api repos/gogoymh/agentic-mcp --jq '.topics[]')"
  printf '%s\n' "$topics" | grep -qx 'yuniverse' || { echo "missing yuniverse topic on gogoymh/agentic-mcp" >&2; return 1; }
  echo "ok remote"
}

case "${1:-all}" in
  hub) check_hub ;;
  remote) check_remote ;;
  all) check_hub; check_remote ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
