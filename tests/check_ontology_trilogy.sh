#!/usr/bin/env bash
# Checks that the Ontology Trilogy (ontology-anything -> meta-ontology-lean -> auto-ontology-mcp)
# is shown in the Yuniverse hub READMEs, the gogoymh profile, the repo watch, and on the new repo itself.
# Usage: tests/check_ontology_trilogy.sh hub|profile|watch|remote|all
set -euo pipefail
cd "$(dirname "$0")/.."

GH_URL="https://github.com/gogoymh"
MOL_URL="$GH_URL/meta-ontology-lean"
BANNER_URL="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg"
TRILOGY=(ontology-anything meta-ontology-lean auto-ontology-mcp)

fail() { echo "FAIL: $*" >&2; exit 1; }

# Print the lines of a "## " or "### " section (heading given as a regex, without the hashes).
section() { # file level heading-regex
  H="$3" awk -v lvl="$2" '
    BEGIN { h = ENVIRON["H"]; pre = sprintf("%" lvl "s", ""); gsub(/ /, "#", pre) }
    $0 ~ "^" pre " " h "$" { on = 1; next }
    on && $0 ~ "^#{1," lvl "} " { exit }
    on' "$1"
}

# The three projects appear in trilogy order (I, II, III), each linked, in the given text.
in_order() { # label text
  local text="$2" last=0 n
  for i in 0 1 2; do
    n="$(printf '%s\n' "$text" | grep -nF "[**${TRILOGY[$i]}**]($GH_URL/${TRILOGY[$i]})" | head -1 | cut -d: -f1)"
    [ -n "$n" ] || fail "$1: ${TRILOGY[$i]} is not linked"
    [ "$n" -gt "$last" ] || fail "$1: ${TRILOGY[$i]} is out of trilogy order"
    last="$n"
  done
}

check_hub() {
  local f sec
  for f in README.md README.ko.md; do
    grep -q 'MOL\["meta-ontology-lean<br/>(.*Public)"\]' "$f" || fail "no Public meta-ontology-lean node in the universe map of $f"
    grep -q 'subgraph TRI\["Ontology Trilogy"\]' "$f" || fail "no Ontology Trilogy group in the universe map of $f"
    grep -Eq 'OAN -->\|"property_graph"\| MOL' "$f" && grep -Eq 'MOL -->\|".*"\| AOM' "$f" \
      || fail "universe map of $f does not wire ontology-anything -> meta-ontology-lean -> auto-ontology-mcp"
    grep -qF "| **Ontology & Agent Core** | [**meta-ontology-lean**]($MOL_URL) |" "$f" || fail "no catalog row for meta-ontology-lean in $f"
    grep -qF "[Public Repo ↗]($MOL_URL)" "$f" || fail "no Public Repo link for meta-ontology-lean in $f"
    sec="$(section "$f" 2 'The Ontology Trilogy|온톨로지 트릴로지 \(The Ontology Trilogy\)')"
    [ -n "$sec" ] || fail "no Ontology Trilogy section in $f"
    in_order "$f trilogy section" "$sec"
    for roman in I II III; do
      printf '%s\n' "$sec" | grep -q "^| $roman | " || fail "$f trilogy table has no chapter $roman"
    done
    printf '%s\n' "$sec" | grep -q '^```mermaid$' || fail "$f trilogy section has no loop diagram"
    printf '%s\n' "$sec" | grep -q 'Lean 4' || fail "$f trilogy section does not say Lean 4 is the judge"
    section "$f" 3 '1\. .*' | grep -q '^  MOL\["meta-ontology-lean"\]$' || fail "research workflow of $f skips meta-ontology-lean"
  done
  [ "$(grep -c '^## ' README.md)" -eq "$(grep -c '^## ' README.ko.md)" ] || fail "hub READMEs have different sections"
  echo "ok hub"
}

check_profile() {
  local src=profile/README.md sec
  sec="$(section "$src" 3 'The Ontology Trilogy')"
  [ -n "$sec" ] || fail "no Ontology Trilogy section in $src"
  in_order "$src trilogy section" "$sec"
  printf '%s\n' "$sec" | grep -qF 'https://github.com/gogoymh/yuniverse#the-ontology-trilogy' || fail "$src trilogy section does not link the hub section"
  section "$src" 3 'Open projects' | grep -qF "| [**meta-ontology-lean**]($MOL_URL) |" || fail "meta-ontology-lean missing from Open projects in $src"
  grep -q 'meta-ontology-lean' <(sed -n '/^```mermaid$/,/^```$/p' "$src") || fail "meta-ontology-lean missing from the profile diagram"
  echo "ok profile"
}

check_watch() {
  python3 -I scripts/yuniverse-repos.py list 2>/dev/null | grep -qx meta-ontology-lean || fail "repo watch does not list meta-ontology-lean"
  python3 -I - <<'PY' || fail "data/repo-state.json has no current baseline for meta-ontology-lean"
import json
r = json.load(open("data/repo-state.json"))["repos"]["meta-ontology-lean"]
assert r["visibility"] == "public" and r["sha"] and "yuniverse" in r["topics"], r
PY
  echo "ok watch"
}

check_remote() {
  local readme
  [ "$(gh api repos/gogoymh/meta-ontology-lean --jq .visibility)" = public ] || fail "meta-ontology-lean is not public"
  gh api repos/gogoymh/meta-ontology-lean --jq '.topics[]' | grep -qx yuniverse || fail "no yuniverse topic on gogoymh/meta-ontology-lean"
  [ "$(gh api repos/gogoymh/meta-ontology-lean --jq .homepage)" = "https://goyodrive.com/" ] || fail "homepage of gogoymh/meta-ontology-lean is not https://goyodrive.com/"
  readme="$(gh api repos/gogoymh/meta-ontology-lean/readme -H 'Accept: application/vnd.github.raw')"
  # Here-strings, not `printf | grep -q`: under pipefail, grep -q quitting early kills printf with SIGPIPE.
  grep -qF '<!-- yuniverse:start -->' <<< "$readme" && grep -qF "src=\"$BANNER_URL\"" <<< "$readme" \
    || fail "meta-ontology-lean README has no Yuniverse banner block"
  grep -qF '<!-- ontology-trilogy:start -->' <<< "$readme" || fail "meta-ontology-lean README lost its trilogy block"
  echo "ok remote"
}

case "${1:-all}" in
  hub) check_hub ;; profile) check_profile ;; watch) check_watch ;; remote) check_remote ;;
  all) check_hub; check_profile; check_watch; check_remote ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
