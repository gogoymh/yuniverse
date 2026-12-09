#!/usr/bin/env bash
# Checks that ontology-anything is marked public in Yuniverse hub READMEs and profile/README.md.
# Usage: tests/check_ontology_anything.sh hub|profile|all
set -euo pipefail
cd "$(dirname "$0")/.."

REPO_URL="https://github.com/gogoymh/ontology-anything"

check_hub() {
  for f in README.md README.ko.md; do
    # Mermaid node shows Public, not Private
    grep -q 'OAN\["ontology-anything<br/>(.*Public)"\]' "$f" || { echo "OAN node not marked Public in $f" >&2; return 1; }
    ! grep -q 'OAN\["ontology-anything.*Private' "$f" || { echo "stale Private marker on OAN node in $f" >&2; return 1; }
    # Catalog table links to the public repo
    grep -qF "[**ontology-anything**]($REPO_URL)" "$f" || { echo "missing public catalog link in $f" >&2; return 1; }
    grep -qF "[Public Repo ↗]($REPO_URL)" "$f" || { echo "missing Public Repo link in $f" >&2; return 1; }
    ! grep -Eq '^\| \*\*Ontology & Agent Core\*\* \| \*\*ontology-anything\*\* .*Private' "$f" || { echo "stale Private catalog row in $f" >&2; return 1; }
  done
  [ "$(grep -c '^## ' README.md)" -eq "$(grep -c '^## ' README.ko.md)" ]
  echo "ok hub"
}

check_profile() {
  local src="profile/README.md"
  # Listed under Open projects with public repo URL
  awk '/^### Open projects$/ { in_sec=1; next } /^### / { in_sec=0 } in_sec' "$src" \
    | grep -qF "| [**ontology-anything**]($REPO_URL) |" \
    || { echo "ontology-anything missing from Open projects in $src" >&2; return 1; }
  # Not listed under Also in the universe / Private
  ! awk '/^### Also in the universe$/ { in_sec=1; next } /^### / { in_sec=0 } in_sec' "$src" \
    | grep -q 'ontology-anything' \
    || { echo "ontology-anything still listed under Also in the universe in $src" >&2; return 1; }
  echo "ok profile"
}

case "${1:-all}" in
  hub) check_hub ;;
  profile) check_profile ;;
  all) check_hub; check_profile ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
