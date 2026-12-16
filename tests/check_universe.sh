#!/usr/bin/env bash
# Checks for data/universe.json and what is built on it. Offline: temporary copies and a fake gh only.
# Usage: tests/check_universe.sh add|faults|publish-gate|banner-safe|baseline|audit|all
#   add           a service added to the data alone reaches all four pages and llms.txt
#   faults        universe.py check catches 12 faults injected one at a time
#   publish-gate  publish-profile.sh sends nothing when the check, a source or the live read fails
#   banner-safe   add-yuniverse-icon.sh never touches a README with unpaired markers
#   baseline      a commit that lands after a report is still reported next time
#   audit         universe.py audit fails on definite faults and only warns on the rest
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$PWD"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
export PYTHONDONTWRITEBYTECODE=1
unset YUNIVERSE_ROOT YUNIVERSE_STATE YUNIVERSE_GH YUNIVERSE_OWNER PROFILE_REPO PRECONQUER_PROFILE_REPO

fail() { echo "FAIL: $*" >&2; exit 1; }

copy() { # fresh copy of the repo in $1
  rm -rf "$1"; mkdir -p "$1"
  cp -R README.md README.ko.md llms.txt assets data profile scripts "$1/"
}

universe() { local root="$1"; shift; python3 -I "$root/scripts/universe.py" "$@"; }

replace() { # file old new: the old text must be there, so a fault can never be a no-op
  python3 -I - "$@" <<'PY'
import sys
path, old, new = sys.argv[1:]
text = open(path, encoding="utf-8").read()
assert old in text, f"not in {path}: {old}"
open(path, "w", encoding="utf-8").write(text.replace(old, new, 1))
PY
}

# Fake gh. $FAKE holds: repos/<owner>/<name>.json (its REST answer), readme/<name>, live/<owner> (the live
# profile README), fail (stderr of every read), commits.json (compare), and gets puts.log with each PUT.
fake_gh() {
  mkdir -p "$TMP/bin" "$1/repos" "$1/readme" "$1/live"
  cat > "$TMP/bin/gh" <<'PY'
#!/usr/bin/env python3
import base64, json, os, re, sys
d, a = os.environ["FAKE"], sys.argv[1:]
def load(*p):
    path = os.path.join(d, *p)
    return open(path, encoding="utf-8").read() if os.path.exists(path) else None
def die(text):
    sys.stderr.write(text + "\n"); sys.exit(1)
assert a[0] == "api", a
if "PUT" in a:
    path = next(x for x in a if x.startswith("repos/"))
    body = json.load(open(a[a.index("--input") + 1]))
    with open(os.path.join(d, "puts.log"), "a") as f: f.write(f"{path} sha={body.get('sha', 'none')}\n")
    open(os.path.join(d, "live", path.split("/")[1]), "wb").write(base64.b64decode(body["content"]))
    print("c0mm17"); sys.exit(0)
if load("fail"): die(load("fail").strip())
path = a[1].split("?")[0]
def node(name):
    r = json.loads(load("repos", name + ".json") or "null")
    return r and {"name": name, "description": r["description"], "visibility": r["visibility"].upper(), "isArchived": False,
                  "isFork": False, "pushedAt": "2026-12-01T00:00:00Z", "homepageUrl": "", "defaultBranchRef": {"target": {"oid": r["sha"]}},
                  "repositoryTopics": {"nodes": [{"topic": {"name": t}} for t in r["topics"]]}}
if path == "graphql":
    names = re.findall(r'(r\d+): repository\(owner: "\w+", name: "([^"]+)"\)', " ".join(a))
    data = {alias: node(name) for alias, name in names}
    data["owner"] = {"repositories": {"nodes": []}}
    print(json.dumps({"data": data})); sys.exit(0)
part = path.split("/")
if path.endswith("/contents/README.md"):
    live = load("live", part[1])
    if live is None: die("gh: Not Found (HTTP 404)")
    print(json.dumps({"sha": "live-sha", "content": base64.b64encode(live.encode()).decode()}))
elif path.endswith("/readme"):
    if load("readme", part[2]) is None: die("gh: Not Found (HTTP 404)")
    sys.stdout.write(load("readme", part[2]))
elif "/compare/" in path:
    print(json.dumps({"total_commits": 1, "commits": [{"sha": part[-1].split("...")[1], "commit": {"message": "feat: work"}}], "files": []}))
elif "/commits/" in path:
    print(json.dumps({"commit": {"committer": {"date": "2026-12-02T00:00:00Z"}}}))
else:
    r = load("repos", part[2] + ".json")
    if r is None: die("gh: Not Found (HTTP 404)")
    print(json.loads(r)["visibility"] if "--jq" in a else r)
PY
  chmod +x "$TMP/bin/gh"
  export FAKE="$1" YUNIVERSE_GH="$TMP/bin/gh" PATH="$TMP/bin:$PATH"
}

repo() { # name sha visibility [topics-json]
  printf '{"visibility":"%s","sha":"%s","description":"%s tool","homepage":"https://goyodrive.com/","topics":%s}' \
    "$3" "$2" "$1" "${4:-[\"yuniverse\"]}" > "$FAKE/repos/$1.json"
}

check_add() {
  local t="$TMP/add" f before after
  copy "$t"
  before="$(sed -nE 's/^## The [0-9]+ Constellations & ([0-9]+) Services$/\1/p' "$t/README.md")"
  python3 -I - "$t/data/universe.json" <<'PY'
import json, sys
data = json.load(open(sys.argv[1], encoding="utf-8"))
data["services"].append({
    "id": "made-up-mcp", "constellation": "CRE", "url": "https://github.com/gogoymh/made-up-mcp", "visibility": "public", "node": "MUP",
    "label": {"en": "Made-Up Studio", "ko": "가상 스튜디오"}, "role": {"en": "A made-up service", "ko": "가상의 서비스"},
    "profile": "A made-up profile line", "preconquer": "A made-up table line",
    "task": {"en": "Make something up", "ko": "무언가 지어내기"}, "start": {"command": "npx made-up-mcp"}})
data["edges"].append({"from": "meta-agentic-mcp", "to": "made-up-mcp", "arrow": "->", "label": {"en": "Made up", "ko": "가상"}, "evidence": None})
json.dump(data, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=2)
PY
  universe "$t" check > /dev/null 2>&1 && fail "check passes although the pages lack the new service"
  universe "$t" build 2>/dev/null
  for f in README.md README.ko.md profile/README.md profile/preconquer/README.md llms.txt; do
    grep -qF 'https://github.com/gogoymh/made-up-mcp' "$t/$f" || fail "the new service is not in $f"
  done
  for f in README.md README.ko.md profile/README.md; do
    grep -qF 'MUP["made-up-mcp<br/>' "$t/$f" && grep -qE '^  AMC -\.->\|"[^"]+"\| MUP$' "$t/$f" || fail "the new service is not on the map of $f"
  done
  after=$((before + 1))
  grep -qx "## The 4 Constellations & $after Services" "$t/README.md" || fail "README.md does not count $after services"
  grep -qx "## 4개 영역(성좌)과 ${after}개 서비스" "$t/README.ko.md" || fail "README.ko.md does not count $after services"
  universe "$t" check 2>/dev/null || fail "check fails after build"
  cp -R "$t" "$t-again"
  universe "$t-again" build 2>/dev/null
  diff -r "$t" "$t-again" > /dev/null || fail "a second build changed something"
  # Hand-written text stays byte for byte.
  python3 -I - "$REPO" "$t" <<'PY' || fail "build changed text outside the markers"
import re, sys
for page in ("README.md", "README.ko.md", "profile/README.md", "profile/preconquer/README.md"):
    a, b = (re.sub(r"(<!-- universe:(\w+):start).*?(<!-- universe:\2:end -->)", r"\1\3", open(f"{root}/{page}", encoding="utf-8").read(), flags=re.S)
            for root in sys.argv[1:])
    assert a == b and "universe:" in a, page
PY
  echo "ok add (data only, found in 4 pages and llms.txt, $before -> $after services)"
}

check_faults() {
  local t="$TMP/fault" clean="$TMP/clean" caught=0 total=0 token
  copy "$clean"
  universe "$clean" check || fail "the unmodified copy does not pass"
  # Built here so that no token-like text is committed.
  token="ghp_$(printf 'a1B2%.0s' 1 2 3 4 5 6 7 8 9)"

  inject() { # name page-the-message-must-name file old new
    local out
    copy "$t"
    replace "$t/$3" "$4" "$5" || fail "could not inject: $1"
    total=$((total + 1))
    if out="$(universe "$t" check 2>&1)"; then echo "missed: $1"
    elif printf '%s\n' "$out" | grep -qF "$2"; then caught=$((caught + 1)); echo "caught: $1"
    else echo "missed: $1 (failed without naming $2: $out)"; fi
  }
  line() { grep -m1 -E "$2" "$clean/$1"; }
  block() { python3 -I -c 'import re,sys; print(re.search(sys.argv[2], open(sys.argv[1], encoding="utf-8").read(), re.S).group(0), end="")' "$clean/$1" "$2"; }

  inject "Korean page drops the drawing-mcp row" README.ko.md README.ko.md "$(line README.ko.md '^\| \*\*Creative.*drawing-mcp')" ""
  inject "Korean map loses the fewshot edge" README.ko.md README.ko.md "$(line README.ko.md '^  FPS -')" ""
  inject "profile map differs from the hub map" profile/README.md profile/README.md 'Insights & citations' 'Papers'
  inject "a map edge points to an undefined node" "undefined node XYZ" README.md '"Insights & citations"| AOM' '"Insights & citations"| XYZ'
  inject "English page links private scholar-monster" "private repo scholar-monster" README.md '| **scholar-monster** |' '| [**scholar-monster**](https://github.com/gogoymh/scholar-monster) |'
  inject "Korean page marks git-ontology-agent private" README.ko.md README.ko.md '[Public Repo ↗](https://github.com/gogoymh/git-ontology-agent)' '🔒 Private'
  inject "wrong Google Scholar id in the Korean page" "not the creator link" README.ko.md 'user=JtqCb5kAAAAJ' 'user=JtqCb5kBBBBJ'
  inject "wrong service count in the English heading" README.md README.md "$(line README.md '^## The .* Services$')" '## The 4 Constellations & 9 Services'
  inject "unbalanced mermaid bracket" "unbalanced bracket" README.md 'C["drawing-mcp"]' 'C["drawing-mcp"'
  inject "wrong arXiv id in the profile" "not a paper" profile/README.md '2509.14860' '2509.14861'
  inject "workflow 3 removed from the Korean page" "workflows differ" README.ko.md "$(block README.ko.md '### 3\. .*?(?=\n---)')" ""
  inject "a GitHub token in the English page" "secret-like token" README.md '## Creator' "## Creator $token"
  echo "caught $caught/$total"
  [ "$caught" -eq 12 ] && [ "$total" -eq 12 ]
}

check_publish_gate() {
  local t="$TMP/gate" f="$TMP/gate-gh"
  fake_gh "$f"
  publish() { bash "$t/scripts/publish-profile.sh" "$@" > "$TMP/out" 2>&1; }
  reset() { copy "$t"; rm -f "$f/puts.log" "$f/fail"; echo old > "$f/live/gogoymh"; echo old > "$f/live/preconquer"; }
  refused() { # what
    ! publish all || fail "$1: publish exits 0"
    [ ! -e "$f/puts.log" ] || fail "$1: something was published: $(cat "$f/puts.log")"
  }

  reset; replace "$t/README.ko.md" 'user=JtqCb5kAAAAJ' 'user=wrong'
  refused "a fault on a hub page"; grep -q 'refusing to publish' "$TMP/out" || fail "no reason given: $(cat "$TMP/out")"
  reset; replace "$t/profile/README.md" '2509.14860' '2509.14861'; refused "a fault in the gogoymh profile"
  reset; printf '\n \n' > "$t/profile/preconquer/README.md"; refused "an empty source"
  grep -q 'empty' "$TMP/out" || fail "empty source not named: $(cat "$TMP/out")"
  reset; echo 'gh: Server Error (HTTP 502)' > "$f/fail"; refused "an unreadable live README"
  reset; echo 'error connecting to api.github.com' > "$f/fail"; refused "no network"

  reset; ! publish --check || fail "--check passes although the live READMEs differ"
  [ ! -e "$f/puts.log" ] || fail "--check published"
  publish all || fail "a clean copy is not published: $(cat "$TMP/out")"
  [ "$(grep -c 'sha=live-sha' "$f/puts.log")" -eq 2 ] || fail "both profiles must be updated: $(cat "$f/puts.log")"
  cmp -s "$t/profile/README.md" "$f/live/gogoymh" || fail "the published text differs from the source"
  publish --check || fail "--check fails right after publishing: $(cat "$TMP/out")"
  rm "$f/puts.log"; publish all && [ ! -e "$f/puts.log" ] || fail "publishing twice is not a no-op"
  reset; rm "$f/live/gogoymh"; publish gogoymh && grep -q 'gogoymh/gogoymh.* sha=none' "$f/puts.log" || fail "a missing live README (404) is not created"
  echo "ok publish-gate (4 kinds of failure publish nothing; clean, --check, no-op and 404 work)"
}

check_banner_safe() {
  local t="$TMP/banner" s='<!-- yuniverse:start -->' e='<!-- yuniverse:end -->' n
  mkdir -p "$t"
  bad() { mkdir -p "$t/$1"; printf "$2" > "$t/$1/README.md"; cp "$t/$1/README.md" "$t/$1.before"; }
  bad 1-no-end "# A\n\n$s\nbanner\n\n## Usage\n\nrun it\n"
  bad 2-no-start "# A\n\nbanner\n$e\n\n## Usage\n"
  bad 3-reversed "# A\n$e\ntext\n$s\n\n## Usage"
  bad 4-two-starts "# A\n$s\n$s\nbanner\n$e\n## Usage\n"
  bad 5-crlf "# A\r\n$s\r\nbanner\r\n## Usage\r\n"
  mkdir -p "$t/6-good"; printf '# Good\n\n## Usage\n\nrun it\n' > "$t/6-good/README.md"
  if bash scripts/add-yuniverse-icon.sh "$t"/[1-6]-* > "$TMP/out" 2>&1; then fail "exits 0 although READMEs were left unchanged"; fi
  for n in 1-no-end 2-no-start 3-reversed 4-two-starts 5-crlf; do
    cmp -s "$t/$n/README.md" "$t/$n.before" || fail "$n: the README changed"
    grep -q "left unchanged.*$n" "$TMP/out" || fail "$n: nothing said: $(cat "$TMP/out")"
  done
  grep -qx -- "$s" "$t/6-good/README.md" && grep -q '^run it$' "$t/6-good/README.md" || fail "the healthy repo after the broken ones got no banner"
  cp "$t/6-good/README.md" "$t/once"
  bash scripts/add-yuniverse-icon.sh "$t/6-good" > /dev/null || fail "a healthy README exits non-zero"
  cmp -s "$t/6-good/README.md" "$t/once" || fail "a second run changed a healthy README"
  echo "ok banner-safe (5 broken READMEs untouched, healthy one idempotent)"
}

check_baseline() {
  local t="$TMP/base" f="$TMP/base-gh" cmd
  fake_gh "$f"
  mkdir -p "$t/data"; cp -R scripts "$t/"
  cat > "$t/data/universe.json" <<'JSON'
{"services": [
  {"id": "alpha", "url": "https://github.com/gogoymh/alpha", "visibility": "public", "start": {"command": "npx alpha init"}},
  {"id": "beta", "url": "https://github.com/gogoymh/beta", "visibility": "public"},
  {"id": "secret-monster", "visibility": "private"}],
 "edges": [{"from": "alpha", "to": "beta", "arrow": "->", "evidence": {"repo": "alpha", "text": "feeds beta directly"}}]}
JSON
  repos() { (cd "$t" && python3 scripts/yuniverse-repos.py "$@"); }
  repo alpha a1 public; repo beta b1 public
  echo 'Run npx alpha init. It feeds beta directly.' > "$f/readme/alpha"
  repos record 2>/dev/null; repos probe > "$TMP/out" 2>&1 || fail "probe after record: $(cat "$TMP/out")"
  ! grep -q 'record --at' "$TMP/out" || fail "a quiet probe prints a record command"

  repo alpha a2 public; echo 'Run npx alpha start. It feeds beta directly.' > "$f/readme/alpha"
  ! repos probe > "$TMP/out" 2>&1 || fail "probe missed the commit"
  cmd="$(tail -1 "$TMP/out")"
  [ "$cmd" = "python3 scripts/yuniverse-repos.py record --at alpha=a2" ] || fail "last line of probe: $cmd"
  repos report 2>/dev/null | tail -1 | grep -qxF "$cmd" || fail "report does not end with the same command"
  grep -q 'no longer contains the start command: npx alpha init' "$TMP/out" || fail "lost start command not named: $(cat "$TMP/out")"
  ! grep -q 'feeds beta directly' "$TMP/out" || fail "evidence that is still there is reported as lost"
  ! repos recorded --at alpha=a2 2>/dev/null || fail "recorded holds before record"

  # Both repos move on between the report and the record.
  repo alpha a3 public; repo beta b2 public; echo 'Nothing left.' > "$f/readme/alpha"
  (cd "$t" && sh -c "$cmd") 2>/dev/null || fail "the printed command fails"
  repos recorded --at alpha=a2 2>/dev/null || fail "recorded does not hold the reported head"
  ! repos recorded --at alpha=a3 2>/dev/null || fail "recorded holds a head that was never reported"
  ! repos recorded --at alpha=a2,beta=b2 2>/dev/null || fail "recorded ignores the second head"
  ! repos probe > "$TMP/out" 2>&1 || fail "the commits after the report are lost"
  grep -q 'new commit(s) a2..a3' "$TMP/out" && grep -q 'new commit(s) b1..b2' "$TMP/out" || fail "late commits not reported: $(cat "$TMP/out")"
  grep -q 'evidence for alpha -> beta: feeds beta directly' "$TMP/out" || fail "lost evidence not named: $(cat "$TMP/out")"
  (cd "$t" && sh -c "$(tail -1 "$TMP/out")") 2>/dev/null
  repos probe > /dev/null 2>&1 || fail "not quiet after recording the second report"

  repos record --at alpha 2>/dev/null && fail "a malformed --at is accepted"
  repo alpha a4 public; repos record 2>/dev/null
  repos recorded --at alpha=a4,beta=b2 2>/dev/null || fail "plain record does not save the current heads"
  echo "ok baseline (late commits are reported, --at and plain record, lost quotes named)"
}

check_audit() {
  local t="$TMP/audit" f="$TMP/audit-gh" name
  fake_gh "$f"; copy "$t"
  # Every member README, built from what the data quotes. No link leaves this Mac: the proxy refuses them all.
  export https_proxy=http://127.0.0.1:9 http_proxy=http://127.0.0.1:9
  python3 -I - "$t" "$f" <<'PY'
import json, sys
root, fake = sys.argv[1:]
sys.dont_write_bytecode = True
sys.path.insert(0, root + "/scripts")
import universe
data = json.load(open(root + "/data/universe.json", encoding="utf-8"))
raw = data["hub"].replace("github.com", "raw.githubusercontent.com") + "/main/assets/yuniverse-banner.svg"
for name in universe.repos(data)[0]:
    quotes = "\n".join(q.split(": ", 1)[1] for q in universe.missing_quotes(data, name, ""))
    open(f"{fake}/readme/{name}", "w").write(f"{quotes}\n<!-- yuniverse:start -->\n{data['hub']} {raw}\n<!-- yuniverse:end -->\n")
    json.dump({"visibility": "public", "topics": ["yuniverse"], "homepage": ""}, open(f"{fake}/repos/{name}.json", "w"))
PY
  audit() { universe "$t" audit > "$TMP/out" 2>&1; }
  audit || fail "unreachable links must only warn: $(cat "$TMP/out")"
  grep -q 'warning: https://' "$TMP/out" || fail "unreachable links are not mentioned"
  broken() { # expected-text
    ! audit || fail "audit missed: $1"
    grep -q "$1" "$TMP/out" || fail "audit does not say '$1': $(cat "$TMP/out")"
  }
  cp -R "$f" "$f.ok"
  again() { rm -rf "$f"; cp -R "$f.ok" "$f"; }
  replace "$f/readme/meta-agentic-mcp" 'meta-agentic-mcp init' 'x'; broken 'no longer contains the start command'; again
  replace "$f/readme/ontology-anything" 'every key' 'x'; broken 'no longer contains the evidence'; again
  replace "$f/readme/d-means" 'yuniverse:end' 'x'; broken 'no Yuniverse banner block'; again
  repo drawing-mcp d1 private; broken 'is private on GitHub'; again
  repo drawing-mcp d1 public '[]'; broken 'no `yuniverse` topic'; again
  rm "$f/repos/maric.json"; broken 'HTTP 404'; again
  repo scholar-monster s1 public; broken 'scholar-monster: is public on GitHub'; again
  echo 'gh: API rate limit exceeded (HTTP 403)' > "$f/fail"
  audit || fail "a rate limit must only warn: $(cat "$TMP/out")"
  unset https_proxy http_proxy
  echo "ok audit (7 definite faults fail, rate limits and unreachable links warn)"
}

case "${1:-all}" in
  add) check_add ;; faults) check_faults ;; publish-gate) check_publish_gate ;;
  banner-safe) check_banner_safe ;; baseline) check_baseline ;; audit) check_audit ;;
  all) check_add; check_faults; check_publish_gate; check_banner_safe; check_baseline; check_audit ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
