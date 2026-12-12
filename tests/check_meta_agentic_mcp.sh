#!/usr/bin/env bash
# Checks that meta-agentic-mcp is integrated into Yuniverse hub READMEs and the remote meta-agentic-mcp repo.
# Usage: tests/check_meta_agentic_mcp.sh hub|remote|all
set -euo pipefail
cd "$(dirname "$0")/.."

BANNER_URL="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg"
HUB_URL="https://github.com/gogoymh/yuniverse"
REPO_URL="https://github.com/gogoymh/meta-agentic-mcp"

check_hub() {
  grep -q '^## The 4 Constellations & 11 Services$' README.md
  grep -q '^## 4개 영역(성좌)과 11개 서비스$' README.ko.md
  for f in README.md README.ko.md; do
    # Present in Universe Map Mermaid diagram
    grep -q 'AMC\["meta-agentic-mcp' "$f" || { echo "missing AMC node in $f" >&2; return 1; }
    # Present in catalog table with public repo link
    grep -qF "[**meta-agentic-mcp**]($REPO_URL)" "$f" || { echo "missing catalog entry in $f" >&2; return 1; }
    grep -qF "[Public Repo ↗]($REPO_URL)" "$f" || { echo "missing public repo badge link in $f" >&2; return 1; }
    # Present in Connected Workflows
    grep -q 'M\["meta-agentic-mcp"\]' "$f" || { echo "missing workflow node in $f" >&2; return 1; }
    # No stale agentic-mcp references remain
    ! grep -Eq '(^|[^-])agentic-mcp' "$f" || { echo "stale agentic-mcp reference in $f" >&2; return 1; }
    # All 11 services mentioned
    for s in preconquer meta-agentic-mcp auto-ontology-mcp ontology-anything meta-ontology-lean git-ontology-agent drawing-mcp composing-mcp fewshot-ai-photo-sorter sentence-monster scholar-monster; do
      grep -q -- "$s" "$f" || { echo "missing service $s in $f" >&2; return 1; }
    done
  done
  [ "$(grep -c '^## ' README.md)" -eq "$(grep -c '^## ' README.ko.md)" ]
  echo "ok hub"
}

check_remote() {
  local readme topics
  readme="$(gh api repos/gogoymh/meta-agentic-mcp/contents/README.md --jq '.content' | base64 --decode)"
  printf '%s\n' "$readme" | grep -qF '<!-- yuniverse:start -->' || { echo "missing yuniverse:start in meta-agentic-mcp README" >&2; return 1; }
  printf '%s\n' "$readme" | grep -qF '<!-- yuniverse:end -->' || { echo "missing yuniverse:end in meta-agentic-mcp README" >&2; return 1; }
  printf '%s\n' "$readme" | grep -qF "href=\"$HUB_URL\"" || { echo "missing Yuniverse hub link in meta-agentic-mcp README" >&2; return 1; }
  printf '%s\n' "$readme" | grep -qF "src=\"$BANNER_URL\"" || { echo "missing Yuniverse banner image in meta-agentic-mcp README" >&2; return 1; }
  topics="$(gh api repos/gogoymh/meta-agentic-mcp --jq '.topics[]')"
  printf '%s\n' "$topics" | grep -qx 'yuniverse' || { echo "missing yuniverse topic on gogoymh/meta-agentic-mcp" >&2; return 1; }
  echo "ok remote"
}

case "${1:-all}" in
  hub) check_hub ;;
  remote) check_remote ;;
  all) check_hub; check_remote ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
