#!/usr/bin/env bash
# Checks for the GitHub profile READMEs (gogoymh/gogoymh and preconquer/preconquer).
# Usage: tests/check_profile.sh content|wording|branding [README ...]|links|live|publish|all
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

check_branding() {
  if [ "$#" -eq 0 ]; then
    set -- "$GOGOYMH_SRC" README.md README.ko.md
  fi
  python3 -I - "$@" <<'PY'
from pathlib import Path
import re
import sys

title = "Preconquer: End to end workplace for AI Agents"
icon = "https://raw.githubusercontent.com/preconquer/preconquer/main/assets/icon.png"
for filename in sys.argv[1:]:
    page = Path(filename).read_text(encoding="utf-8")
    headings = list(re.finditer(r"^(#{2,3}) " + re.escape(title) + r"$", page, re.M))
    assert len(headings) == 1, f"{filename}: expected one Preconquer heading with the complete title"
    heading = headings[0]
    section = re.split(r"^#{1,3} ", page[heading.end():], maxsplit=1, flags=re.M)[0]
    blocks = section.strip().split("\n\n")
    assert re.fullmatch(r'<img src="' + re.escape(icon) + r'" width="96" height="96" alt="[^"]+">', blocks[0]), (
        f"{filename}: expected the Preconquer helm directly below the heading"
    )
    assert len(blocks) > 1, f"{filename}: missing product description"
    description = blocks[1]
    for detail in ("https://goyodrive.com/product/preconquer/", "https://github.com/preconquer", "macOS", "Windows", "Linux"):
        assert detail in description, f"{filename}: missing {detail} in the product description below the helm"
    assert "**End to end workplace for AI Agents.**" not in section, f"{filename}: repeated Preconquer tagline"
print("ok branding (" + ", ".join(sys.argv[1:]) + ")")
PY
}

check_wording() {
  # Preconquer's symbol is a helm ('투구' in Korean). Block the old wording in every file.
  # The pattern is split so this file does not match itself; no bracket classes, which
  # split Korean into bytes in the C locale and would catch unrelated words.
  local pat="helme""t|헬""멧" hits
  if hits="$(grep -rnIiE --exclude-dir=.git "$pat" .)"; then
    echo "use 'helm' (English) or '투구' (Korean) for the Preconquer symbol:" >&2
    echo "$hits" >&2
    return 1
  fi
  echo "ok wording"
}

check_content() {
  check_wording
  # Services, links and private marks come from data/universe.json.
  python3 -I scripts/universe.py check

  # --- gogoymh/gogoymh ---
  head -1 "$GOGOYMH_SRC" | grep -qF "src=\"$BANNER\""
  grep -qF 'href="https://github.com/gogoymh/yuniverse"' "$GOGOYMH_SRC"
  grep -qF 'https://github.com/preconquer' "$GOGOYMH_SRC"
  grep -q '^```mermaid$' "$GOGOYMH_SRC"
  check_no_relative_links "$GOGOYMH_SRC"
  ! grep -q 'd-means\*\*\]' "$GOGOYMH_SRC"   # algorithm names are capitalized (D-means)

  # --- preconquer/preconquer ---
  [ -f "$PRECONQUER_SRC" ] || { echo "missing $PRECONQUER_SRC" >&2; return 1; }
  grep -qF "src=\"$BANNER\"" "$PRECONQUER_SRC" || { echo "missing Yuniverse banner in $PRECONQUER_SRC" >&2; return 1; }
  grep -qF 'https://github.com/gogoymh/yuniverse' "$PRECONQUER_SRC" || { echo "missing Yuniverse link in $PRECONQUER_SRC" >&2; return 1; }
  local ecosystem repo
  ecosystem="$(awk '/^## / { show = ($0 == "## Part of Yuniverse") } show' "$PRECONQUER_SRC")"
  for repo in meta-agentic-mcp auto-ontology-mcp ontology-anything git-ontology-agent drawing-mcp composing-mcp meta-ontology-lean; do
    grep -qF "| [**$repo**](https://github.com/gogoymh/$repo) |" <<< "$ecosystem" \
      || { echo "missing $repo link in Part of Yuniverse" >&2; return 1; }
  done
  grep -qF 'https://goyodrive.com/product/preconquer/' "$PRECONQUER_SRC" || { echo "missing product link in $PRECONQUER_SRC" >&2; return 1; }
  grep -q '^```mermaid$' "$PRECONQUER_SRC" || { echo "missing mermaid diagram in $PRECONQUER_SRC" >&2; return 1; }
  for tool in "Agent orchestrator" "Browser use" "Computer use" "Messenger" "Notes" "Issue tracker"; do
    grep -qF "$tool" "$PRECONQUER_SRC" || { echo "missing tool in $PRECONQUER_SRC: $tool" >&2; return 1; }
  done
  for os in macOS Windows Linux; do
    grep -qF "$os" "$PRECONQUER_SRC" || { echo "missing platform in $PRECONQUER_SRC: $os" >&2; return 1; }
  done
  check_no_relative_links "$PRECONQUER_SRC"
  ! grep -Eiq '(merges it|main branch|\$[0-9]+)' "$PRECONQUER_SRC" \
    || { echo "disallowed phrasing or pricing found in $PRECONQUER_SRC" >&2; return 1; }

  echo "ok content (gogoymh + preconquer)"
}

check_public_repo() {
  local url="$1" errors="$2" visibility attempt
  local transient='\(HTTP (500|502|503|504)\)'
  for attempt in 1 2 3; do
    if visibility=$(gh api "repos/${url#https://github.com/}" --jq .visibility 2>"$errors"); then
      case "$visibility" in
        public) return 0 ;;
        private|internal) echo "not public: $url" >&2 ;;
        *) echo "unexpected visibility for $url: '$visibility'" >&2 ;;
      esac
      return 1
    fi
    if (( attempt == 3 )) || ! grep -Eq "$transient" "$errors"; then
      echo "lookup failed: $url" >&2
      cat "$errors" >&2
      return 1
    fi
    sleep "$attempt"
  done
}

check_links() (
  local repos url errors
  errors=$(mktemp)
  trap 'rm -f "$errors"' EXIT
  repos="$(grep -ohE 'https://github\.com/gogoymh/[A-Za-z0-9._-]+' "$GOGOYMH_SRC" "$PRECONQUER_SRC" | sort -u)"
  [ -n "$repos" ]
  for url in $repos; do
    check_public_repo "$url" "$errors"
  done
  check_public_repo "https://github.com/preconquer/preconquer" "$errors"
  check_branding
  ! awk '/^### Also in the universe$/ { in_sec=1; next } /^### / { in_sec=0 } in_sec' "$GOGOYMH_SRC" \
    | grep -qi 'preconquer' \
    || { echo "Preconquer should not be duplicated under Also in the universe in $GOGOYMH_SRC" >&2; return 1; }
  echo "ok links ($(echo "$repos" | wc -l | tr -d ' ') public gogoymh repos + preconquer/preconquer)"
)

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
  content) check_content ;; wording) check_wording ;; links) check_links ;; live) check_live ;; publish) check_publish ;;
  branding) shift; check_branding "$@" ;;
  all) check_content; check_links; check_live; check_publish ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
