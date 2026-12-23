#!/usr/bin/env bash
# Checks for the GitHub profile READMEs (gogoymh/gogoymh and preconquer/preconquer).
# Usage: tests/check_profile.sh content|wording|branding [README ...]|homepage [DIR]|links|live|publish|all
#   homepage crawls ${HOMEPAGE_URL:-https://goyodrive.com} (or checks DIR) for the old symbol wording: the sitemap,
#   every same-origin page they link, and the scripts, styles (with their @import) and texts they load, query kept.
set -euo pipefail
cd "$(dirname "$0")/.."
GOGOYMH_SRC="${GOGOYMH_SRC:-profile/README.md}"
PRECONQUER_SRC=profile/preconquer/README.md
BANNER="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg"
# Preconquer's symbol is a helm ('투구' in Korean); this pattern catches the old wording.
# It is split so this file does not match itself; no bracket classes, which split Korean
# into bytes in the C locale and would catch unrelated words.
OLD_SYMBOL_WORDING="helme""t|헬""멧"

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
  # Block the old symbol wording in every file of this repo.
  local hits
  if hits="$(grep -rnIiE --exclude-dir=.git "$OLD_SYMBOL_WORDING" .)"; then
    echo "use 'helm' (English) or '투구' (Korean) for the Preconquer symbol:" >&2
    echo "$hits" >&2
    return 1
  fi
  echo "ok wording"
}

check_homepage() (
  # Checks every goyodrive.com page plus its same-origin scripts, styles, icons and texts.
  # With DIR, checks that folder instead of crawling (used to test the check itself).
  local dir="${1:-}" base="${HOMEPAGE_URL:-https://goyodrive.com}" work hits pages assets label="${1:-}"
  if [ -n "$dir" ]; then
    [ -d "$dir" ] || { echo "homepage: no such folder $dir" >&2; return 1; }
    pages="$(find "$dir" -type f \( -name '*.html' -o -name '*.htm' \) | wc -l | tr -d ' ')"
    assets="$(( $(find "$dir" -type f | wc -l) - pages ))"
  else
    label="$base"
    work="$(mktemp -d)"
    trap 'rm -rf "$work"' EXIT
    dir="$work/site"
    # bash 3.2 cannot parse a heredoc inside $(...), so the counts go to a file.
    python3 -I - "$base" "$dir" > "$work/counts" <<'PY' || return 1
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

base, out = sys.argv[1].rstrip("/"), Path(sys.argv[2])
origin = urllib.parse.urlsplit(base).netloc
ASSET_EXT = (".js", ".mjs", ".css", ".svg", ".txt", ".json", ".webmanifest", ".preconquer")
PAGE_EXT = ("", ".html", ".htm")
MOST_PAGES = 400  # links outside the sitemap are followed too, up to this many pages
CSS_REF = re.compile(r"""url\(\s*["']?([^"')#\s]+)|@import\s+["']([^"'#]+)""", re.I)


def css_refs(text):
    return [one or two for one, two in CSS_REF.findall(text)]


class Refs(HTMLParser):
    """Every address an HTML or SVG page links or loads: quoted or not, with entities such as &amp; decoded."""

    def __init__(self, text):
        super().__init__()
        self.found, self.style = [], False
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.style = tag == "style"
        for name, value in attrs:
            if name in ("href", "src", "xlink:href") and value:
                self.found.append(value.strip())
            elif value:  # style="..." and SVG attributes such as fill="url(/palette.svg#paint)"
                self.found += css_refs(value)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.style = False

    def handle_endtag(self, tag):
        self.style = False

    def handle_data(self, data):
        if self.style:
            self.found += css_refs(data)


def fetch(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "yuniverse-homepage-check"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.read()
    except Exception as exc:
        print(f"homepage: cannot fetch {url} ({exc})", file=sys.stderr)
        sys.exit(1)


def save(url, body):
    parts = urllib.parse.urlsplit(url)
    path = parts.path or "/"
    if path.endswith("/"):
        path += "index.html"
    if parts.query:  # /app.js?variant=legacy is its own file: the query can change the answer
        path += "?" + parts.query.replace("/", "%2F")
    target = out / path.lstrip("/")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(body)


def kind(url):
    """'page', 'asset' or '' for a same-origin URL; the query is kept, the fragment dropped."""
    parts = urllib.parse.urlsplit(url)
    if parts.netloc != origin or parts.scheme not in ("http", "https"):
        return ""
    ext = Path(parts.path).suffix.lower()
    return "asset" if ext in ASSET_EXT else "page" if ext in PAGE_EXT else ""


sitemap = f"{base}/sitemap.xml"
locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", fetch(sitemap).decode("utf-8", "replace"))
if len(locs) < 10:
    print(f"homepage: cannot fetch {sitemap} (only {len(locs)} pages listed)", file=sys.stderr)
    sys.exit(1)
queue = list(dict.fromkeys(locs + [f"{base}/invite/", f"{base}/llms.txt"]))
seen, pages, assets = set(queue), [], []
while queue:
    url = queue.pop(0)
    body = fetch(url)
    save(url, body)
    (assets if kind(url) == "asset" and url not in locs and not url.endswith("/llms.txt") else pages).append(url)
    if not re.search(r"\.(?:html?|css|svg)$|/$|/[^./]*$", urllib.parse.urlsplit(url).path, re.I):
        continue  # scripts and texts are checked, not parsed for links
    text = body.decode("utf-8", "replace")
    for ref in css_refs(text) if urllib.parse.urlsplit(url).path.lower().endswith(".css") else Refs(text).found:
        try:
            full = urllib.parse.urldefrag(urllib.parse.urljoin(url, ref))[0]
        except ValueError:  # not an address
            continue
        found = kind(full)
        if not found or full in seen or (found == "page" and len(pages) + len(queue) >= MOST_PAGES):
            continue
        seen.add(full)
        queue.append(full)
print(len(pages), len(assets))
PY
    read -r pages assets < "$work/counts"
  fi
  if hits="$(cd "$dir" && grep -rnIiE "$OLD_SYMBOL_WORDING" .)"; then
    echo "homepage: use 'helm' (English) or '투구' (Korean) for the Preconquer symbol in $label:" >&2
    echo "$hits" | sed 's#^\./#/#' >&2
    return 1
  fi
  echo "ok homepage ($pages pages, $assets assets)"
)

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
  homepage) shift; check_homepage "$@" ;;
  all) check_content; check_homepage; check_links; check_live; check_publish ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
