#!/usr/bin/env bash
# Checks for data/universe.json and what is built on it. Offline: temporary copies, a fake gh, a fake
# registry and stand-ins for the tools only.
# Usage: tests/check_universe.sh add|faults|diagrams|try|tried-gate|registry|publish-gate|banner-safe|baseline|audit|pending|jobs|catalog|plan|doctor|all
#   add           a service added to the data alone reaches all four pages, llms.txt, and data/catalog.json
#   faults        universe.py check catches 43 faults injected one at a time
#   diagrams      check names the line of an arrow between services that the data does not back
#   try           universe.py try runs commands in a throwaway HOME and leaves nothing behind
#   tried-gate    a command without a recorded pass is neither accepted nor published
#   registry      universe.py audit fails when an npx package is gone or comes from another repo
#   publish-gate  publish-profile.sh sends nothing when the check, a source or the live read fails
#   banner-safe   add-yuniverse-icon.sh never touches a README with unpaired markers
#   baseline      a commit that lands after a report is still reported next time
#   audit         universe.py audit fails on definite faults and stale passes, and only warns on the rest
#   pending       a quote gone in commits of the last 3 days that the repo watch has not recorded only warns
#   jobs          proved paths match a recount, and a command tried at another commit leaves the current list
#   catalog       data/catalog.json holds services, edges, recipes, jobs and fails check when stale
#   plan          universe.py plan outputs shortest/all proved paths, needs, commands, asks and exit codes
#   doctor        universe.py doctor checks local runtimes via shutil.which and ranks missing runtimes
#   all           every section at once, each in its own temporary folder; output in the order above
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$PWD"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
export PYTHONDONTWRITEBYTECODE=1
unset YUNIVERSE_NPM YUNIVERSE_PYPI YUNIVERSE_TRY_LIMIT YUNIVERSE_ROOT YUNIVERSE_STATE YUNIVERSE_APP_STORE YUNIVERSE_GH YUNIVERSE_OWNER PROFILE_REPO PRECONQUER_PROFILE_REPO
export YUNIVERSE_TODAY=2026-12-20  # audit counts the age of a pass from here, so no check depends on the calendar
SECTIONS="add faults diagrams try tried-gate registry publish-gate banner-safe baseline audit pending jobs catalog plan doctor"

fail() { echo "FAIL: $*" >&2; exit 1; }

copy() { # fresh copy of the repo in $1
  rm -rf "$1"; mkdir -p "$1"
  cp -R README.md README.ko.md llms.txt assets data docs profile scripts tests "$1/"
  # A pass recorded after the fixed YUNIVERSE_TODAY would read as one from the future: date it that day.
  python3 -I -c 'import json, os, sys
day = os.environ["YUNIVERSE_TODAY"]
for p in sys.argv[1:]:
    t = json.load(open(p, encoding="utf-8"))
    for r in (r for e in t.values() for r in ([e] if "date" in e or p.endswith("tried.json") else e.values())): r["date"] = min(r.get("date") or day, day)
    json.dump(t, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)' "$1/data/tried.json" "$1/data/asked.json"
  # The jobs table shows those days. Whether the pages of the repo itself are current is what `check` says there.
  python3 -I "$1/scripts/universe.py" build 2>/dev/null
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

pass() { # root item: record the text of this item as run with a 40-char hex SHA
  python3 -I - "$@" <<'PY'
import json, sys
root, name = sys.argv[1:]
sys.dont_write_bytecode = True
sys.path.insert(0, root + "/scripts")
import universe
data = json.load(open(root + "/data/universe.json", encoding="utf-8"))
item = next(i for i in universe.items(data) if i["id"] == name)
sha = "c0" * 20
tried = json.load(open(root + "/data/tried.json", encoding="utf-8"))
tried[name] = {"command": item["text"], "ran": universe.fingerprints(data)[name], "commits": {s: sha for s in item["services"]}, "date": "2026-12-16"}
if universe.npm_packages(item):
    tried[name]["packages"] = {package: "1.0.0" for package in universe.npm_packages(item)}
json.dump(tried, open(root + "/data/tried.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(root + "/data/tried.json", "a", encoding="utf-8").write("\n")
PY
}

asked() { # root item...: record that an agent did these requests as they are now
  python3 -I - "$@" <<'PY'
import json, sys
root, *names = sys.argv[1:]
sys.dont_write_bytecode = True
sys.path.insert(0, root + "/scripts")
import universe
data = json.load(open(root + "/data/universe.json", encoding="utf-8"))
asked = json.load(open(root + "/data/asked.json", encoding="utf-8"))
for r in data["recipes"]:
    if r["id"] in names:
        for record in asked[r["id"]].values():
            record["ran"] = universe.ask_print(data, r)
json.dump(asked, open(root + "/data/asked.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
PY
}

# Fake gh. $FAKE holds: repos/<owner>/<name>.json (its REST answer), readme/<name>, live/<owner> (the live
# profile README), fail (stderr of every read), compare/<name>.json (its compare answer, else one undated
# commit), and gets puts.log with each PUT.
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
    ref = re.search(r"[?&]ref=([^&]+)", a[1])  # readme/<name>@<sha> is the README at that commit, if given
    body = (ref and load("readme", part[2] + "@" + ref.group(1))) or load("readme", part[2])
    if body is None: die("gh: Not Found (HTTP 404)")
    sys.stdout.write(body)
elif "/compare/" in path and load("compare", part[2] + ".json") is not None:
    sys.stdout.write(load("compare", part[2] + ".json"))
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
  for f in README.md README.ko.md profile/README.md profile/preconquer/README.md llms.txt data/catalog.json; do
    grep -qF 'https://github.com/gogoymh/made-up-mcp' "$t/$f" || fail "the new service is not in $f"
  done
  for f in README.md README.ko.md profile/README.md; do
    grep -qF 'MUP["made-up-mcp<br/>' "$t/$f" && grep -qE '^  AMC -\.->\|"[^"]+"\| MUP$' "$t/$f" || fail "the new service is not on the map of $f"
  done
  after=$((before + 1))
  grep -qx "## The 4 Constellations & $after Services" "$t/README.md" || fail "README.md does not count $after services"
  grep -qx "## 4개 영역(성좌)과 ${after}개 서비스" "$t/README.ko.md" || fail "README.ko.md does not count $after services"
  ! universe "$t" check > "$TMP/out" 2>&1 || fail "check passes although the new command was never run"
  grep -qF 'universe.py try made-up-mcp' "$TMP/out" || fail "check does not name the command to run: $(cat "$TMP/out")"
  pass "$t" made-up-mcp
  universe "$t" build 2>/dev/null
  universe "$t" check || fail "check fails after build"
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
  local t="$TMP/fault" clean="$TMP/clean" caught=0 total=0 token rlo phone prd
  copy "$clean"
  universe "$clean" check || fail "the unmodified copy does not pass"
  # Built here so that no token-like text is committed.
  token="ghp_$(printf 'a1B2%.0s' 1 2 3 4 5 6 7 8 9)"
  rlo="$(printf '\342\200\256')"; phone="$(printf '010-%s-%s' 1234 5678)"

  inject() { # name page-the-message-must-name file old new
    copy "$t"
    replace "$t/$3" "$4" "$5" || fail "could not inject: $1"
    judge "$1" "$2"
  }
  inject_both() { # name expected-message en_old en_new ko_old ko_new: caught by rule, NOT by links differ
    local out
    copy "$t"
    replace "$t/README.md" "$3" "$4" || fail "could not inject README.md: $1"
    replace "$t/README.ko.md" "$5" "$6" || fail "could not inject README.ko.md: $1"
    total=$((total + 1))
    if out="$(universe "$t" check 2>&1)"; then echo "missed: $1"
    elif grep -qF -- "links differ" <<< "$out"; then echo "missed: $1 (only caught via links differ: $out)"
    elif grep -qF -- "$2" <<< "$out"; then caught=$((caught + 1)); echo "caught: $1"
    else echo "missed: $1 (failed without naming $2: $out)"; fi
  }
  inject_data() { # name text-the-message-must-hold old new: everywhere in the data, and the pages built from it
    copy "$t"
    python3 -I - "$t/data/universe.json" "$3" "$4" <<'PY' || fail "could not inject: $1"
import sys
path, old, new = sys.argv[1:]
text = open(path, encoding="utf-8").read()
assert old in text, old
open(path, "w", encoding="utf-8").write(text.replace(old, new))
PY
    universe "$t" build > /dev/null 2>&1 || true  # it refuses some of them, as it should
    judge "$1" "$2"
  }
  judge() {
    local out
    total=$((total + 1))
    if out="$(universe "$t" check 2>&1)"; then echo "missed: $1"
    elif grep -qF -- "$2" <<< "$out"; then caught=$((caught + 1)); echo "caught: $1"
    else echo "missed: $1 (failed without naming $2: $out)"; fi
  }
  line() { grep -m1 -E "$2" "$clean/$1"; }
  block() { python3 -I -c 'import re,sys; print(re.search(sys.argv[2], open(sys.argv[1], encoding="utf-8").read(), re.S).group(0), end="")' "$clean/$1" "$2"; }

  inject "Korean page drops the drawing-mcp row" README.ko.md README.ko.md "$(line README.ko.md '^\| \*\*Creative.*drawing-mcp')" ""
  inject "Korean map loses the fewshot edge" README.ko.md README.ko.md "$(line README.ko.md '^  FPS -')" ""
  inject "profile map differs from the hub map" profile/README.md profile/README.md 'Insights & citations' 'Papers'
  inject "a map edge points to an undefined node" "undefined node XYZ" README.md '"Insights & citations"| AOM' '"Insights & citations"| XYZ'
  inject "English page links private scholar-monster" "private repo scholar-monster" README.md '| [**scholar-monster**](https://scholarmonster.com/) |' '| [**scholar-monster**](https://github.com/gogoymh/scholar-monster) |'
  inject "Korean page marks git-ontology-agent private" README.ko.md README.ko.md '[Public Repo ↗](https://github.com/gogoymh/git-ontology-agent)' '🔒 Private'
  inject "wrong Google Scholar id in the Korean page" "not the creator link" README.ko.md 'user=JtqCb5kAAAAJ' 'user=JtqCb5kBBBBJ'
  inject "wrong service count in the English heading" README.md README.md "$(line README.md '^## The .* Services$')" '## The 4 Constellations & 9 Services'
  inject "unbalanced mermaid bracket" "unbalanced bracket" README.md 'DRW["drawing-mcp"]' 'DRW["drawing-mcp"'
  inject "wrong arXiv id in the profile" "not a paper" profile/README.md '2509.14860' '2509.14861'
  inject "workflow 3 removed from the Korean page" "workflows differ" README.ko.md "$(block README.ko.md '### 3\. .*?(?=\n\n<!-- universe:flows:end)')" ""
  inject "a GitHub token in the English page" "secret-like token" README.md '## Creator' "## Creator $token"

  inject_data "a mistyped npx package" "fetches meta-agentic-mpc" 'npx meta-agentic-mcp' 'npx meta-agentic-mpc'
  inject_data "cargo install from another owner" "gogoymhh/ontology-anything, which is not" '--git https://github.com/gogoymh/' '--git https://github.com/gogoymhh/'
  inject_data "edge evidence one letter long" "evidence needs the sentence" 'A schema exported from auto-ontology-mcp or Meta Ontology Lean' 'a'
  inject_data "a start command that pipes a download into sh" "one line without |" '"command": "npx meta-agentic-mcp init"' '"command": "curl -fsSL https://goyodrive.com/x | sh"'
  inject "an image without alt" "README.md:10: an image without alt" README.md ' alt="GitHub"' ''
  inject "a workflow diagram names an unknown service" "names meta-agent-mcp" README.md 'AMC["meta-agentic-mcp"]' 'AMC["meta-agent-mcp"]'
  inject "a Korean diagram label differs" "services in the diagrams differ" README.ko.md 'DRW["drawing-mcp"]' 'DRW["composing-mcp"]'
  inject "an unclosed details block" "<details> is never closed" profile/preconquer/README.md '</details>' ''
  inject "an unclosed code fence" "code fence is never closed" README.md "../auto-ontology-mcp
\`\`\`" "../auto-ontology-mcp"
  inject "a bidi character inside a word" "U+202E" README.md 'one coherent loop' "one cohe${rlo}rent loop"
  inject "a script tag" "<script> does not belong" README.md '## Creator' '<script>alert(1)</script>

## Creator'
  inject "a mobile phone number" "a phone number" README.ko.md '## 창작자 (Creator)' "## 창작자 (Creator) $phone"
  inject "a GitHub token in a script" "scripts/build-banner.py:2: a secret-like token" scripts/build-banner.py '
' "
# $token
"
  prd="$(cd "$clean" && ls docs/prd/*.md | head -1)"
  inject "a GitHub token in the PRD" "a secret-like token" "$prd" '## ' "$token
## "
  inject "a script inside the banner" "assets/yuniverse-banner.svg" assets/yuniverse-banner.svg '</svg>' '<script>alert(1)</script></svg>'
  inject "a link that runs code" "a link that runs code" profile/README.md '](https://goyodrive.com)' '](javascript:alert(1))'
  inject_both "plain http link on both hub pages" "uses plain http://" \
    '(https://goyodrive.com)' '(http://goyodrive.com)' '(https://goyodrive.com)' '(http://goyodrive.com)'
  inject_both "look-alike domain on both hub pages" "uses a look-alike domain" \
    '(https://goyodrive.com)' '(https://goyodrlve.com)' '(https://goyodrive.com)' '(https://goyodrlve.com)'
  inject_both "broken heading anchor on both hub pages" "broken anchor #nowhere" \
    '## Creator' '## Creator [more](#nowhere)' '## 창작자 (Creator)' '## 창작자 (Creator) [more](#nowhere)'
  inject_both "private IPv4 address on both hub pages" "points to a private or loopback address" \
    '## Creator' '## Creator [more](https://192.168.0.10/)' '## 창작자 (Creator)' '## 창작자 (Creator) [more](https://192.168.0.10/)'
  inject "IPv6 loopback address in profile" "points to a private or loopback address" profile/README.md \
    '### Research code' '### Research code [local](https://[::1]:8080/)'
  inject "punycode host in profile" "uses a punycode host" profile/README.md \
    'https://goyodrive.com)' 'https://xn--goyodrive-99a.com)'
  inject_data "a recipe command with command substitution" "a recipe command is one line without |" \
    'npx meta-agentic-mcp add drawing --command node' 'npx meta-agentic-mcp add $(id) --command node'
  copy "$t"; echo '["not-an-object"]' > "$t/data/tried.json"; judge "corrupted non-object tried.json" "data/tried.json: must be a JSON object"
  copy "$t"
  python3 -I -c 'import json,sys; p=sys.argv[1]; d=json.load(open(p)); d["meta-agentic-mcp"]["date"]="2026-12-25"; json.dump(d,open(p,"w"))' "$t/data/tried.json"
  judge "future date in tried.json" "is in the future"
  copy "$t"
  python3 -I -c 'import json,sys; p=sys.argv[1]; d=json.load(open(p)); d["meta-agentic-mcp"]["commits"]["meta-agentic-mcp"]="deadbeef"; json.dump(d,open(p,"w"))' "$t/data/tried.json"
  judge "non-40-char commit SHA in tried.json" "must be a 40-char hex SHA"
  copy "$t"; echo '{}' > "$t/data/catalog.json"; judge "stale data/catalog.json" "data/catalog.json: differs from data/universe.json"
  copy "$t"; rm "$t/data/tools.json"; universe "$t" build 2>/dev/null; judge "no list of the servers' tools" "data/tools.json: missing or not readable"
  inject "a recipe calls a tool its server does not list" "calls draw_text of drawing, which its server does not list" data/tools.json '"name": "draw_text"' '"name": "drew_text"'
  inject_data "an App Store link with a country code" "app_store must be https://apps.apple.com/app/" \
    'apps.apple.com/app/sentence-monster/' 'apps.apple.com/us/app/sentence-monster/'
  inject_data "an App Store start link that app_store does not match" "app_store must be that same address" \
    '"app_store": "https://apps.apple.com/app/fewshot-ai-photo-sorter/id6824167683"' '"app_store": "https://apps.apple.com/app/fewshot/id6824167683"'
  # A closed-source service with neither a website nor an App Store page stays marked private on every page.
  copy "$t"
  python3 -I - "$t/data/universe.json" <<'PY' || fail "could not add secret-monster"
import json, sys
path = sys.argv[1]
data = json.load(open(path, encoding="utf-8"))
data["services"].append({"id": "secret-monster", "constellation": "SCH", "visibility": "private", "node": "SEC",
                         "label": {"en": "Secret", "ko": "비밀"}, "role": {"en": "Keeps a secret", "ko": "비밀을 지킨다"},
                         "profile": "Keeps a secret"})
json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
PY
  universe "$t" build > /dev/null 2>&1 || fail "secret-monster does not build"
  grep -qF '| **secret-monster** | Keeps a secret | 🔒 Private |' "$t/profile/README.md" || fail "secret-monster is not private in the profile"
  grep -qF '| **secret-monster** | Keeps a secret | 🔒 Private |' "$t/README.md" || fail "secret-monster is not private in the catalog"
  grep -qF 'secret-monster<br/>(Secret · 🔒 Private)' "$t/README.md" || fail "secret-monster is not private on the map"
  grep -qF -- '- secret-monster: Keeps a secret. Private, no public repo.' "$t/llms.txt" || fail "secret-monster is not private in llms.txt"
  echo "caught $caught/$total"
  [ "$caught" -eq 43 ] && [ "$total" -eq 43 ]
}

check_diagrams() {
  local t="$TMP/diagram" clean="$TMP/diagram-clean" caught=0
  copy "$clean"
  universe "$clean" check > "$TMP/out" 2>&1 || fail "the unmodified copy does not pass: $(cat "$TMP/out")"
  wrong() { # what file old new expected [text-of-the-arrow-line]: check names file:line of that arrow and what is wrong
    local n out
    copy "$t"; replace "$t/$2" "$3" "$4"
    n="$(grep -nF -- "${6:-$4}" "$t/$2" | head -1 | cut -d: -f1)"
    ! out="$(universe "$t" check 2>&1)" || fail "check passes: $1"
    grep -qF -- "$2:$n: the diagram draws $5" <<< "$out" || fail "$1: no '$2:$n: the diagram draws $5' in: $out"
    caught=$((caught + 1)); echo "caught: $1"
  }
  local none='an arrow data/universe.json has no edge for'
  wrong "an arrow with no edge" README.md '"Insights & citations"| AOM' '"Insights & citations"| DRW' "scholar-monster -> drawing-mcp, $none"
  wrong "an arrow drawn the wrong way" README.md '  OAN -->|"property_graph"| MOL' '  MOL -->|"property_graph"| OAN' \
    "meta-ontology-lean -> ontology-anything, $none"
  wrong "a one-way arrow for a two-way edge" README.md '  PRE <-->|"Single MCP entrypoint"| AMC' '  PRE -->|"Single MCP entrypoint"| AMC' \
    "preconquer -> meta-agentic-mcp, $none"
  wrong "an unproved edge drawn solid" README.md '  FPS -.->|"Sorted visual datasets"| OAN' '  FPS -->|"Sorted visual datasets"| OAN' \
    "fewshot-ai-photo-sorter -> ontology-anything solid (-->), but the edge has no evidence or passing recipe; draw it dotted"
  wrong "a proved edge drawn dotted" profile/README.md '  MOL -->|' '  MOL -.->|' \
    "meta-ontology-lean -> auto-ontology-mcp dotted (-.->), but the edge is proved; draw it solid"
  wrong "a trilogy chapter node drawn dotted" README.ko.md '  II -->|' '  II -.->|' "meta-ontology-lean -> auto-ontology-mcp dotted"
  # The hand-written diagram this gate was made for: a node that names two services, and an unproved edge drawn solid.
  local old='  A["scholar-monster / sentence-monster"] --> B["ontology-anything"]'
  wrong "a hand-written node of two services, no edge" README.md '## Brand Banner & Icon' "\`\`\`mermaid
flowchart LR
$old
\`\`\`

## Brand Banner & Icon" "scholar-monster -> ontology-anything, $none" "$old"
  local said; said="$(universe "$t" check 2>&1 || true)"
  grep -qF -- "sentence-monster -> ontology-anything solid (-->)" <<< "$said" || fail "the unproved half of the node is not named: $said"
  echo "ok diagrams ($caught wrong arrows named with file:line; the clean pages, the trilogy and non-service diagrams pass)"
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

member_repos() { # root fake: every member README, built from what the data quotes
  # No link leaves this Mac: the proxy refuses them all.
  export https_proxy=http://127.0.0.1:9 http_proxy=http://127.0.0.1:9
  python3 -I - "$1" "$2" <<'PY'
import json, sys
root, fake = sys.argv[1:]
sys.dont_write_bytecode = True
sys.path.insert(0, root + "/scripts")
import universe
data = json.load(open(root + "/data/universe.json", encoding="utf-8"))
tried = json.load(open(root + "/data/tried.json", encoding="utf-8"))
for name in tried:  # fresh passes, as of the fixed YUNIVERSE_TODAY
    tried[name]["date"] = "2026-12-16"
json.dump(tried, open(root + "/data/tried.json", "w", encoding="utf-8"), indent=2)
raw = data["hub"].replace("github.com", "raw.githubusercontent.com") + "/main/assets/yuniverse-banner.svg"
for name in universe.repos(data)[0]:
    quotes = "\n".join(q.split(": ", 1)[1] for q in universe.missing_quotes(data, name, ""))
    open(f"{fake}/readme/{name}", "w").write(f"{quotes}\n<!-- yuniverse:start -->\n{data['hub']} {raw}\n<!-- yuniverse:end -->\n")
    json.dump({"visibility": "public", "topics": ["yuniverse"], "homepage": ""}, open(f"{fake}/repos/{name}.json", "w"))
PY
}

check_registry() {
  local t="$TMP/registry" f="$TMP/registry-gh"
  fake_gh "$f"; copy "$t"; member_repos "$t" "$f"
  answer() { printf '%s\n%s\n' "$1" "${2:-}" > "$TMP/answer"; }  # status body
  python3 -I - "$TMP" <<'PY' &
import http.server, sys
tmp = sys.argv[1]
class Registry(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        with open(tmp + "/asked", "a") as f: f.write(self.path + "\n")
        status, body = open(tmp + "/answer").read().split("\n")[:2]
        self.send_response(int(status)); self.end_headers(); self.wfile.write(body.encode())
    def log_message(self, *_): pass
server = http.server.HTTPServer(("127.0.0.1", 0), Registry)
with open(tmp + "/port.new", "w") as f: f.write(str(server.server_port))
import os; os.rename(tmp + "/port.new", tmp + "/port")
server.serve_forever()
PY
  server=$!; disown
  trap 'kill "$server" 2>/dev/null || true; rm -rf "$TMP"' EXIT
  for _ in $(seq 300); do [ -e "$TMP/port" ] && break; sleep 0.1; done
  export YUNIVERSE_NPM="http://127.0.0.1:$(cat "$TMP/port")" no_proxy=127.0.0.1
  audit() { universe "$t" audit > "$TMP/out" 2>&1; }
  refused() { ! audit || fail "audit missed: $1"; grep -q "npx meta-agentic-mcp: $1" "$TMP/out" || fail "audit does not say '$1': $(cat "$TMP/out")"; }
  answer 200 '{"repository":{"type":"git","url":"git+https://github.com/gogoymh/meta-agentic-mcp.git"}}'
  audit || fail "the owner's package is refused: $(cat "$TMP/out")"
  ! grep -q 'npx meta-agentic-mcp:' "$TMP/out" || fail "a healthy package is mentioned: $(cat "$TMP/out")"
  [ "$(sort -u "$TMP/asked")" = /meta-agentic-mcp/latest ] || fail "more than the package name was sent: $(cat "$TMP/asked")"
  answer 200 '{"repository":{"url":"git+https://github.com/someone/meta-agentic-mcp.git"}}'; refused 'the registry says it comes from'
  answer 200 '{"repository":"https://evil.example/github.com/gogoymh/meta-agentic-mcp"}'; refused 'the registry says it comes from'
  answer 200 '{}'; refused 'the registry says it comes from no repository'
  answer 404; refused 'the registry has no such package'
  answer 429; audit || fail "a rate limit must only warn: $(cat "$TMP/out")"
  grep -q 'warning: npx meta-agentic-mcp: the registry answered HTTP 429' "$TMP/out" || fail "a rate limit is not mentioned: $(cat "$TMP/out")"
  unset https_proxy http_proxy no_proxy YUNIVERSE_NPM
  kill "$server"
  echo "ok registry (foreign, look-alike and missing repository and 404 fail, 429 warns)"
}

check_tried_gate() {
  local t="$TMP/tried" f="$TMP/tried-gh"
  fake_gh "$f"; copy "$t"; echo old > "$f/live/gogoymh"; echo old > "$f/live/preconquer"
  publish() { bash "$t/scripts/publish-profile.sh" all > "$TMP/out" 2>&1; }
  refused() { # item what
    universe "$t" build 2>/dev/null || fail "$2: build fails"
    ! universe "$t" check > "$TMP/out" 2>&1 || fail "$2: check passes"
    grep -q "data/tried.json: no pass for exactly .*universe.py try $1\$" "$TMP/out" || fail "$2: the command to run is not named: $(cat "$TMP/out")"
    ! publish || fail "$2: publish exits 0"
    [ ! -e "$f/puts.log" ] || fail "$2: something was published"
  }
  python3 -I -c 'import sys; p=sys.argv[1]; s=open(p, encoding="utf-8").read(); old="git clone https://github.com/gogoymh/git-ontology-agent"
assert old in s; open(p, "w", encoding="utf-8").write(s.replace(old, old.replace("clone", "clone --depth 1")))' "$t/data/universe.json"
  refused git-ontology-agent "a changed start command"
  pass "$t" git-ontology-agent
  universe "$t" build 2>/dev/null
  ! universe "$t" check > "$TMP/out" 2>&1 || fail "the recipes after a changed command still count as run"
  grep -q 'what goa runs, or an item before it, is not what passed; run .*universe.py try goa$' "$TMP/out" || fail "a recipe after a changed command is not named: $(cat "$TMP/out")"
  for item in $(sed -n 's/.*tried.json: what \([a-z-]*\) runs, or.*/\1/p' "$TMP/out"); do pass "$t" "$item"; done
  universe "$t" build 2>/dev/null
  ! universe "$t" check > "$TMP/out" 2>&1 || fail "the requests an agent did with the old command still count"
  ! grep -q 'data/tried.json' "$TMP/out" || fail "check fails although the new command passed: $(cat "$TMP/out")"
  grep -q 'run .*universe.py ask knowledge-to-goa$' "$TMP/out" || fail "a request on a changed server is not named: $(cat "$TMP/out")"
  asked "$t" $(sed -n 's/.*data\/asked.json: what \([a-z-]*\) asks.*/\1/p' "$TMP/out")
  universe "$t" build 2>/dev/null
  universe "$t" check || fail "check fails although an agent did it with the new command"
  publish || fail "a proved command is not published: $(cat "$TMP/out")"
  copy "$t"; rm -f "$f/puts.log"
  grep -qE '^  AMC -->.* DRW$' "$t/README.md" || fail "a proved recipe is not solid"
  python3 -I -c 'import sys; p=sys.argv[1]; s=open(p).read(); open(p,"w").write(s.replace("drawing-mcp/src/server.js", "drawing-mcp/./src/server.js"))' "$t/data/universe.json"
  refused drawing "a changed recipe"
  grep -qE '^  AMC -\.->.* DRW$' "$t/README.md" || fail "a recipe without a pass is still drawn solid"
  copy "$t"; rm "$t/data/tried.json"; refused goa "no record at all"
  echo "ok tried-gate (changed command, changed recipe and a missing record are named and publish nothing)"
}

check_try() {
  local t="$TMP/try" w="$TMP/seen" daemon
  mkdir -p "$t/data" "$t/profile/preconquer" "$w" "$TMP/tools" "$TMP/user/.elan/toolchains/lean-x"; cp -R scripts "$t/"
  # Stand-ins. Each notes in $w what it saw.
  tool() { printf '#!/bin/sh\nw="%s"\n' "$w" > "$TMP/tools/$1"; cat >> "$TMP/tools/$1"; chmod +x "$TMP/tools/$1"; }
  tool git <<'SH'
case "$1 $2" in
  *offline*) echo "fatal: unable to access: Could not resolve host: github.com" >&2; exit 128 ;;
  ls-remote*) printf 'c0ffee\tHEAD\n' ;;
esac
SH
  tool goodtool <<'SH'
env > "$w/env"; pwd > "$w/pwd"; ls "$HOME/.elan/toolchains" > "$w/lean"
mkdir -p "$HOME/.local/bin"; touch "$HOME/.local/bin/goodtool"
# A daemon that leaves the process group, as the hub's does.
python3 -c 'import os, sys, time
if os.fork(): sys.exit()
os.setsid(); open(sys.argv[1], "w").write(str(os.getpid())); time.sleep(600)' "$w/daemon" "$HOME/daemon" > /dev/null 2>&1
while [ ! -s "$w/daemon" ]; do sleep 0.1; done  # it has left the group, however slow the computer is
SH
  tool badtool <<'SH'
echo "boom: no such feature"; exit 3
SH
  tool idletool < /dev/null
  tool hangtool <<'SH'
trap '' TERM
echo $$ > "$w/hang"; pwd > "$w/hang-pwd"; sleep 600 & echo $! > "$w/hang-child"; wait
SH
  cat > "$TMP/tools/mcptool" <<'PY'
#!/usr/bin/env python3
import json, sys
for line in sys.stdin:
    m = json.loads(line)
    if "id" not in m: continue
    r = {"initialize": {"protocolVersion": "2025-06-18", "capabilities": {}, "serverInfo": {"name": "x", "version": "1"}},
         "tools/list": {"tools": [{"name": "echo", "inputSchema": {}}] if sys.argv[1:] != ["none"] else []},
         "tools/call": {"content": [{"type": "text", "text": json.dumps(m["params"])}], "isError": m["params"].get("name") != "echo"}}[m["method"]]
    print(json.dumps({"jsonrpc": "2.0", "id": m["id"], "result": r}), flush=True)
PY
  chmod +x "$TMP/tools/mcptool"
  python3 -I - "$t/data/universe.json" <<'PY'
import json, sys
def both(text): return {"en": text, "ko": text}
services = []
def add(name, command, **how):
    services.append({"id": name, "constellation": "C", "url": "https://github.com/gogoymh/" + name, "visibility": "public", "node": f"N{len(services)}",
                     "label": both("x"), "role": both("x"), "task": both("x"), "start": {"command": command, "try": how}})
add("good-cli", "goodtool install", creates=["~/.local/bin/goodtool"])
add("good-mcp", "claude mcp add x -- mcptool", mcp="mcptool")
add("no-tools", "mcptool none", mcp="mcptool none")
add("bad-cli", "badtool")
add("no-file", "idletool", creates=["made.txt"])
add("lost-tool", "no-such-tool", needs=["no-such-tool"])
add("offline", "goodtool")
add("slow-cli", "idletool slow", slow=True)
add("hanging", "hangtool")
recipes = [
    {"id": "wired", "services": ["good-mcp"], "command": "idletool /path/to/x",
     "try": {"after": ["good-mcp"], "run": ["idletool /path/to/x"], "mcp": "mcptool", "calls": [{"tool": "echo", "arguments": {"p": "/path/to/x"}, "expect": "/work/x"}]}},
    {"id": "refused", "services": ["good-mcp"], "command": "idletool y",
     "try": {"run": ["idletool y"], "mcp": "mcptool", "calls": [{"tool": "other", "expect": "other"}]}},
    {"id": "behind", "services": ["bad-cli"], "command": "idletool z", "try": {"after": ["bad-cli"]}}]
json.dump({"hub": "https://github.com/gogoymh/yuniverse", "constellations": [{"id": "C", "name": "C"}], "services": services, "recipes": recipes, "edges": []},
          open(sys.argv[1], "w"))
PY
  echo '{"bad-cli": {"command": "badtool", "commits": {}, "date": "2026-01-01"}, "slow-cli": {"command": "idletool slow", "commits": {}, "date": "2026-01-01"}}' > "$t/data/tried.json"
  cp "$t/data/tried.json" "$t/before.json"
  find "$TMP/user" > "$TMP/user.before"
  # The stand-ins note what they saw outside the throwaway folder, which isolation forbids, so they run without it.
  # tests/check_regressions.py checks the isolation itself.
  attempt() { # arguments of try
    YUNIVERSE_PLATFORM=win32 HOME="$TMP/user" PATH="$TMP/tools:$PATH" GH_TOKEN=leaked ANTHROPIC_API_KEY=leaked SSH_AUTH_SOCK=/x https_proxy=http://127.0.0.1:9 \
      python3 -I "$t/scripts/universe.py" try --unsafe "$@" > "$TMP/out" 2>&1
  }
  says() { grep -qE "$1" "$TMP/out" || fail "try does not say '$1': $(cat "$TMP/out")"; }
  gone() { # file with a pid, what it is
    for _ in $(seq 50); do kill -0 "$(cat "$w/$1")" 2>/dev/null || return 0; sleep 0.1; done
    fail "$2 is still running"
  }

  attempt --no-record good-cli || fail "a working command fails: $(cat "$TMP/out")"
  cmp -s "$t/data/tried.json" "$t/before.json" || fail "--no-record changed the record"
  ! attempt --quick good-cli good-mcp no-tools bad-cli no-file lost-tool offline slow-cli wired refused behind || fail "exits 0 although commands fail"
  says 'try good-cli: ok'; says 'try good-mcp: ok \(1 tools'; says 'try wired: ok \(1 tools, 1 calls'
  says 'try no-tools: FAIL .*lists no tool'; says 'try bad-cli: FAIL .*status 3'; says 'boom: no such feature'
  says 'try no-file: FAIL .*made.txt is not there'; says 'try refused: FAIL'; says 'try behind: FAIL .*bad-cli'
  says 'try lost-tool: skipped \(no-such-tool'; says 'try offline: skipped .*resolve host'; says 'try slow-cli: skipped'
  says 'try: 3 ok, 5 failed, 3 skipped'
  python3 -I - "$t/data/tried.json" "$TMP" <<'PY' || fail "wrong record: $(cat "$t/data/tried.json")"
import json, sys
text = open(sys.argv[1]).read()
tried = json.loads(text)
assert list(tried) == ["good-cli", "good-mcp", "slow-cli", "wired"], list(tried)
assert tried["good-mcp"]["command"] == "claude mcp add x -- mcptool" and tried["good-mcp"]["commits"] == {"good-mcp": "c0ffee"}
assert set(tried["good-cli"]) == {"command", "ran", "commits", "date"} and sys.argv[2] not in text and "yuniverse-try" not in text
PY
  attempt lost-tool offline || fail "items that are only skipped fail: $(cat "$TMP/out")"

  # The child saw its own HOME and none of the user's variables.
  ! grep -qE 'leaked|GH_TOKEN|ANTHROPIC|SSH_AUTH' "$w/env" || fail "a user variable reaches the command: $(cat "$w/env")"
  grep -q '^https_proxy=' "$w/env" && grep -qE '^HOME=.*/yuniverse-try-[^/]+/home$' "$w/env" || fail "wrong environment: $(cat "$w/env")"
  grep -qx lean-x "$w/lean" || fail "the user's toolchains are not offered"
  [ ! -e "$(cat "$w/pwd")" ] && [ ! -e "$(dirname "$(cat "$w/pwd")")" ] || fail "the throwaway folder is still there"
  gone daemon "the daemon that left its process group"

  # A command that never ends is ended with its children, also when they ignore TERM. The limit leaves room for
  # a slow start while every section runs at once under a low-priority gate.
  ! YUNIVERSE_TRY_LIMIT=10 attempt hanging || fail "a hanging command passes"
  says 'try hanging: FAIL .*not finished within 10 s'
  [ -s "$w/hang" ] && [ -s "$w/hang-pwd" ] || fail "hangtool did not start within limit"
  gone hang "the hanging command"; gone hang-child "the child of the hanging command"
  [ ! -e "$(dirname "$(cat "$w/hang-pwd")")" ] || fail "the folder of the hanging command is still there"
  ! grep -q hanging "$t/data/tried.json" || fail "a hanging command is recorded"

  # Stopped from outside, it cleans up as well.
  rm "$w/hang"
  YUNIVERSE_PLATFORM=win32 HOME="$TMP/user" PATH="$TMP/tools:$PATH" python3 -I "$t/scripts/universe.py" try --unsafe hanging > /dev/null 2>&1 &
  daemon=$!
  for _ in $(seq 300); do [ -s "$w/hang" ] && [ -s "$w/hang-pwd" ] && break; sleep 0.1; done
  kill "$daemon"; wait "$daemon" || true
  gone hang "the command of a stopped try"; [ ! -e "$(dirname "$(cat "$w/hang-pwd")")" ] || fail "a stopped try leaves its folder"

  find "$TMP/user" > "$TMP/user.after"
  cmp -s "$TMP/user.before" "$TMP/user.after" || fail "the user's HOME changed: $(diff "$TMP/user.before" "$TMP/user.after")"
  set +e; attempt nothing-like-it; local code=$?; set -e
  [ "$code" -eq 2 ] || fail "an unknown name must exit 2, got $code"
  echo "ok try (passes, failures, hangs and skips told apart; no user variable, file or process touched)"
}

check_audit() {
  local t="$TMP/audit" f="$TMP/audit-gh" name
  fake_gh "$f"; copy "$t"
  member_repos "$t" "$f"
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
  echo 'cargo install --git https://github.com/gogoymh/ontology-anything ontology-anything' >> "$f/readme/ontology-anything"
  audit && grep -q 'warning: .*remove `readme` from its start' "$TMP/out" || fail "a README that caught up is not mentioned: $(cat "$TMP/out")"; again
  repo drawing-mcp d1 private; broken 'is private on GitHub'; again
  repo drawing-mcp d1 public '[]'; broken 'no `yuniverse` topic'; again
  rm "$f/repos/maric.json"; broken 'HTTP 404'; again
  repo scholar-monster s1 public; broken 'scholar-monster: is public on GitHub'; again
  # A pass more than 14 days old: the weekly run stopped. check stays offline and blind to the calendar.
  dated() { python3 -I -c 'import json, sys; p, d = sys.argv[1:]; t = json.load(open(p)); t["meta-agentic-mcp"]["date"] = d; json.dump(t, open(p, "w"))' "$t/data/tried.json" "$1"; }
  dated 2026-12-06; audit || fail "a pass 14 days old must still pass: $(cat "$TMP/out")"
  dated 2026-12-05; broken 'the pass of meta-agentic-mcp is 15 days old (2026-12-05), more than 14; run python3 -I scripts/universe.py try meta-agentic-mcp'
  universe "$t" build 2>/dev/null  # the jobs table shows the days member_repos wrote
  universe "$t" check > "$TMP/out" 2>&1 || fail "check depends on the date of a pass: $(cat "$TMP/out")"
  YUNIVERSE_TODAY=2026-12-19 audit || fail "YUNIVERSE_TODAY does not set the day audit counts from: $(cat "$TMP/out")"
  dated 2026-12-16
  echo 'gh: API rate limit exceeded (HTTP 403)' > "$f/fail"
  audit || fail "a rate limit must only warn: $(cat "$TMP/out")"
  unset https_proxy http_proxy
  echo "ok audit (8 definite faults fail, a stale pass among them; rate limits and unreachable links warn)"
}

check_pending() { # the README changed after the last record of the repo watch (data/repo-state.json)
  local t="$TMP/pending" f="$TMP/pending-gh"
  fake_gh "$f"; copy "$t"
  member_repos "$t" "$f"
  mkdir -p "$f/compare"
  # The README at the recorded head still quoted the evidence; the current one lost it.
  local head; head="$(python3 -I -c 'import json, sys; print(json.load(open(sys.argv[1]))["repos"]["ontology-anything"]["sha"])' "$t/data/repo-state.json")"
  cp "$f/readme/ontology-anything" "$f/readme/ontology-anything@$head"
  replace "$f/readme/ontology-anything" 'every key' 'x'
  audit() { universe "$t" audit > "$TMP/out" 2>&1; }
  since() { # dates of the commits since the recorded head, oldest first
    python3 -I -c 'import json, sys
print(json.dumps({"total_commits": len(sys.argv) - 1, "commits": [{"sha": "f%039d" % i, "commit": {"committer": {"date": d + "T06:24:52Z"}}}
                                                         for i, d in enumerate(sys.argv[1:])]}))' "$@" > "$f/compare/ontology-anything.json"
  }
  broken() { # expected-text
    ! audit || fail "audit passes: $1: $(cat "$TMP/out")"
    grep -q "$1" "$TMP/out" || fail "audit does not say '$1': $(cat "$TMP/out")"
  }
  since 2026-12-19
  audit || fail "a quote gone in a commit not recorded yet must only warn: $(cat "$TMP/out")"
  grep 'warning: gogoymh/ontology-anything: ' "$TMP/out" | grep 'no longer contains the evidence' | grep "$(cut -c1-7 <<< "$head")" \
    | grep -q 'python3 scripts/yuniverse-repos.py report' || fail "the warning lacks the quote, the recorded head or the report: $(cat "$TMP/out")"
  since 2026-12-16 2026-12-19; broken 'no longer contains the evidence.*2026-12-16'
  since; broken 'no longer contains the evidence.*update data/universe.json'
  since 2026-12-19
  python3 -I -c 'import json, sys; p = sys.argv[1]; s = json.load(open(p)); del s["repos"]["ontology-anything"]; json.dump(s, open(p, "w"))' "$t/data/repo-state.json"
  broken 'no longer contains the evidence.*update data/universe.json'
  unset https_proxy http_proxy
  echo "ok pending (a quote gone in unrecorded commits of the last 3 days warns; older, recorded or unknown heads fail)"
}

check_jobs() {
  local t="$TMP/jobs" a="$TMP/jobs-a" b="$TMP/jobs-b" tried_short head_short
  copy "$t"
  universe "$t" jobs > "$TMP/jobs-out"
  python3 -I - "$t" "$TMP/jobs-out" <<'PY' || fail "jobs output is not the paths recounted from the data"
import collections, json, sys
root, out_path = sys.argv[1:]
data = json.load(open(root + "/data/universe.json", encoding="utf-8"))
tried = json.load(open(root + "/data/tried.json", encoding="utf-8"))
recipes = {r["id"]: r for r in data.get("recipes", [])}

def passed(name):
    recipe = recipes.get(name)
    if not recipe:
        return False
    text = recipe.get("command") or recipe["ask"]["en"]
    return (tried.get(name) or {}).get("command") == text

def proved(edge):
    return bool(edge.get("evidence") or (edge.get("recipe") and passed(edge["recipe"])))

graph = collections.defaultdict(set)
for edge in data["edges"]:
    if not proved(edge):
        continue
    graph[edge["from"]].add(edge["to"])
    if edge["arrow"] == "<->":
        graph[edge["to"]].add(edge["from"])
nodes = sorted(set(graph) | {name for ends in graph.values() for name in ends})
found = set()

def walk(path):
    if 2 <= len(path) <= 4:
        found.add(" -> ".join(path))
    if len(path) == 4:
        return
    for nxt in graph.get(path[-1], ()):
        if nxt not in path:
            walk(path + (nxt,))

for start in nodes:
    walk((start,))
out = [line for line in open(out_path, encoding="utf-8").read().splitlines() if line]
if out != sorted(found):
    missing, extra = sorted(found - set(out)), sorted(set(out) - found)
    raise SystemExit(f"recount {len(found)} printed {len(out)} missing {missing[:3]} extra {extra[:3]}")
if len(out) < 40:
    raise SystemExit(f"only {len(out)} paths")
PY
  grep -qF 'scholar-monster' "$TMP/jobs-out" && fail "a job names scholar-monster"
  grep -qF 'sentence-monster' "$TMP/jobs-out" && fail "a job names sentence-monster"
  grep -qF 'fewshot-ai-photo-sorter -> ontology-anything' "$TMP/jobs-out" && fail "an unproved photo edge is a job"
  grep -qxF 'auto-ontology-mcp -> git-ontology-agent' "$TMP/jobs-out" || fail "the proved one-hop to git-ontology-agent is missing"
  grep -qxF 'auto-ontology-mcp -> composing-mcp' "$TMP/jobs-out" || fail "the proved one-hop to composing-mcp is missing"
  grep -qxF 'auto-ontology-mcp -> meta-agentic-mcp -> git-ontology-agent' "$TMP/jobs-out" \
    || fail "the proved path through the hub is missing"
  # Every --current line is one of those paths.
  universe "$t" jobs --current > "$TMP/jobs-current"
  python3 -I - "$TMP/jobs-out" "$TMP/jobs-current" <<'PY' || fail "--current is not a subset of jobs"
import sys
all_paths = set(open(sys.argv[1], encoding="utf-8").read().splitlines())
current = [line for line in open(sys.argv[2], encoding="utf-8").read().splitlines() if line]
assert current == sorted(current) and set(current) <= all_paths
PY

  universe "$t" build 2>/dev/null
  universe "$t" check || fail "the unmodified copy does not pass"
  cp -R "$t" "$a"
  universe "$a" build 2>/dev/null
  diff -r "$t" "$a" > /dev/null || fail "a second build changed something"
  ! grep -q 'universe:jobs' "$t/profile/README.md" "$t/profile/preconquer/README.md" || fail "a profile page gained a jobs block"
  ! grep -qF 'not run yet' "$t/data/universe.json" || fail "a flow sentence in the data was edited"
  ! grep -q '아직 실행으로 확인하지 않음' "$t/data/universe.json" || fail "a flow sentence in the data was edited"
  grep -qF 'not run yet' "$t/README.md" || fail "an unproved flow step does not say it was not run"
  grep -q '아직 실행으로 확인하지 않음' "$t/README.ko.md" || fail "an unproved Korean flow step does not say it was not run"
  grep -qF 'Jobs you can run now' "$t/llms.txt" || fail "llms.txt has no current jobs"
  python3 -I - "$t" "$TMP/jobs-out" "$TMP/jobs-current" <<'PY' || fail "llms.txt or the jobs tables do not show what was run"
import json, re, sys
root, every, current = sys.argv[1:]
read = lambda p: open(p, encoding="utf-8").read()
llms, data, tried = read(root + "/llms.txt"), json.loads(read(root + "/data/universe.json")), json.loads(read(root + "/data/tried.json"))
heads = {n: r["sha"] for n, r in json.loads(read(root + "/data/repo-state.json"))["repos"].items()}
asked = json.loads(read(root + "/data/asked.json"))
did = lambda r: all(run["ok"] for run in asked.get(r["id"], {}).get("claude", {}).get("runs", [{"ok": False}])[-(len(r.get("fill", [])) or 2):])  # an agent, each way
now = re.search(r"^## Jobs you can run now$(.*?)^## ", llms, re.M | re.S).group(1)
assert re.findall(r"^- (\S+(?: -> \S+)+)$", now, re.M) == read(current).split("\n")[:-1], "current paths"
assert all(f"- {path}\n" in llms for path in read(every).split("\n")[:-1]), "a proved path is missing"
assert len(llms) <= 15000, len(llms)
for page, lang in (("README.md", "en"), ("README.ko.md", "ko")):
    block = re.search(r"<!-- universe:jobs:start\b.*?-->(.*)<!-- universe:jobs:end -->", read(f"{root}/{page}"), re.S).group(1)
    fresh = []
    for r in sorted((r for r in data["recipes"] if r.get("ask") and did(r)), key=lambda r: "fill" not in r):  # those to fill in first
        record = tried.get(r["id"]) or {}
        if record.get("command") == r["ask"]["en"] and all(heads.get(n) == sha for n, sha in record["commits"].items()):
            fresh.append((r["ask"][lang], asked[r["id"]]["claude"]["date"]))
    rows = [x.strip("| ").split(" | ") for x in block.splitlines() if x.startswith("| ")][2:]
    # The README marks the drawing server as code. Compare its plain text with the recorded prompt.
    assert [(row[0].replace("`drawing`", "drawing"), row[-1]) for row in rows] == fresh[:10], (page, rows)  # the first ten, in the order of the data
    assert (f"did {len(fresh) - 10} more the same way" in block or f"부탁이 {len(fresh) - 10}개 더" in block) == (len(fresh) > 10), page
    commands = re.search(r"<!-- universe:recipes:start\b.*?-->(.*)<!-- universe:recipes:end -->", read(f"{root}/{page}"), re.S).group(1)
    assert sum(1 for r in data["recipes"] if r.get("ask") and r["ask"][lang] in commands) <= 2, page  # the table has them already
PY
  for secret in github.com/gogoymh/scholar-monster github.com/gogoymh/sentence-monster github.com/gogoymh/preconquer; do
    grep -R -qF "$secret" "$t/README.md" "$t/README.ko.md" "$t/llms.txt" "$t/profile" && fail "private GitHub URL $secret"
  done

  copy "$b"
  python3 -I - "$b" "$TMP/jobs-hashes" <<'PY'
import json, sys
root, dest = sys.argv[1:]
state = json.load(open(root + "/data/repo-state.json", encoding="utf-8"))
tried = json.load(open(root + "/data/tried.json", encoding="utf-8"))
new = "fedcba9876543210fedcba9876543210fedcba98"
assert len(new) == 40 and new != state["repos"]["meta-agentic-mcp"]["sha"]
state["repos"]["meta-agentic-mcp"]["sha"] = new
json.dump(state, open(root + "/data/repo-state.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(root + "/data/repo-state.json", "a", encoding="utf-8").write("\n")
open(dest, "w", encoding="utf-8").write(tried["meta-agentic-mcp"]["commits"]["meta-agentic-mcp"][:7] + "\n" + new[:7] + "\n")
PY
  tried_short="$(sed -n 1p "$TMP/jobs-hashes")"
  head_short="$(sed -n 2p "$TMP/jobs-hashes")"
  universe "$b" build 2>/dev/null
  universe "$b" check || fail "check fails after the head moves: a current job still depends on the old commit"
  python3 -I - "$b" "$tried_short" "$head_short" <<'PY' || fail "a command of the moved repo stayed in the current jobs, or a short hash is missing"
import re, sys
root, tried_short, head_short = sys.argv[1:]
for page in ("README.md", "README.ko.md"):
    text = open(f"{root}/{page}", encoding="utf-8").read()
    assert tried_short in text and head_short in text, page
    block = re.search(r"<!-- universe:jobs:start\b.*?-->(.*)<!-- universe:jobs:end -->", text, re.S).group(1)
    assert "| --- |" not in block, f"{page}: every request runs the hub, so none is current"
llms = open(f"{root}/llms.txt", encoding="utf-8").read()
now = re.search(r"^## Jobs you can run now$(.*?)^## ", llms, re.M | re.S).group(1)
assert not re.search(r"^- .*meta-agentic-mcp", now, re.M), "a path through the moved hub is still current"
older = llms.split("## Tried at an older commit", 1)[1]
assert tried_short in older and head_short in older and "- auto-ontology-mcp -> meta-agentic-mcp\n" in older
PY
  # Neither a made-up line nor one tried at an older commit gets in by hand.
  local ask; ask="$(python3 -I -c 'import json, sys; print(next(r["ask"]["en"] for r in json.load(open(sys.argv[1], encoding="utf-8"))["recipes"] if r.get("ask")))' "$b/data/universe.json")"
  replace "$b/README.md" '<!-- universe:jobs:end -->' "| Ask your agent | Tools it uses | Last run |
| --- | --- | --- |
| Make up a job. | drawing-mcp | 2026-12-20 |
| $ask | drawing-mcp | 2026-12-20 |
<!-- universe:jobs:end -->"
  replace "$b/llms.txt" '### Paths whose links' '- made-up -> drawing-mcp
### Paths whose links'
  ! universe "$b" check > "$TMP/out" 2>&1 || fail "check passes with a job that was not generated"
  grep -qF "README.md: current jobs include 'Make up a job.'" "$TMP/out" || fail "check does not name the made-up request: $(cat "$TMP/out")"
  grep -qF "README.md: current jobs include '$ask'" "$TMP/out" || fail "check does not name the request tried at an older commit: $(cat "$TMP/out")"
  grep -qF 'llms.txt: current jobs include made-up -> drawing-mcp' "$TMP/out" || fail "check does not name the made-up path: $(cat "$TMP/out")"
  echo "ok jobs (paths match a recount, a moved head leaves the current list, made-up and older lines fail check)"
}

check_catalog() {
  local t="$TMP/catalog"
  copy "$t"
  universe "$t" build 2>/dev/null
  [ -s "$t/data/catalog.json" ] || fail "catalog.json was not written"
  python3 -I - "$t" <<'PY' || fail "catalog.json schema or contents invalid"
import json, sys
root = sys.argv[1]
cat = json.load(open(root + "/data/catalog.json", encoding="utf-8"))
for key in ("hub", "owner", "constellations", "services", "edges", "recipes", "jobs", "stale_commands"):
    assert key in cat, f"missing {key}"
assert cat["owner"] == "gogoymh" and len(cat["constellations"]) == 4 and len(cat["services"]) >= 11
by_svc = {s["id"]: s for s in cat["services"]}
assert by_svc["auto-ontology-mcp"]["visibility"] == "public" and "uvx" in by_svc["auto-ontology-mcp"]["needs"]
assert by_svc["auto-ontology-mcp"]["tried"]["passed"] is True
assert by_svc["scholar-monster"]["visibility"] == "private" and by_svc["scholar-monster"]["url"] == "https://scholarmonster.com/"
assert by_svc["sentence-monster"]["app_store"] == "https://apps.apple.com/app/sentence-monster/id6769966713"
by_rec = {r["id"]: r for r in cat["recipes"]}
assert {"knowledge-to-goa", "concept-to-music"} <= set(by_rec)
assert by_rec["knowledge-to-goa"]["passed"] is True and by_rec["concept-to-music"]["passed"] is True
jobs = cat["jobs"]
assert jobs["total"] == jobs["current_count"] + jobs["stale_count"] and jobs["total"] == len(jobs["paths"])
assert jobs["total"] > 52
assert all("path" in p and isinstance(p["current"], bool) and isinstance(p["commands"], list) for p in jobs["paths"])
raw = open(root + "/data/catalog.json", encoding="utf-8").read()
for secret in ("github.com/gogoymh/scholar-monster", "github.com/gogoymh/sentence-monster", "github.com/gogoymh/preconquer"):
    assert secret not in raw, secret
PY
  cp "$t/data/catalog.json" "$TMP/catalog-once.json"
  universe "$t" build 2>/dev/null
  cmp -s "$t/data/catalog.json" "$TMP/catalog-once.json" || fail "catalog.json is not deterministic"
  rm "$t/data/catalog.json"
  ! universe "$t" check > "$TMP/out" 2>&1 || fail "check passed when catalog.json was missing"
  grep -qF 'data/catalog.json: missing' "$TMP/out" || fail "missing catalog not named: $(cat "$TMP/out")"
  echo " " >> "$TMP/catalog-once.json"; cp "$TMP/catalog-once.json" "$t/data/catalog.json"
  ! universe "$t" check > "$TMP/out" 2>&1 || fail "check passed when catalog.json differed by one byte"
  grep -qF 'data/catalog.json: differs' "$TMP/out" || fail "byte mismatch not named: $(cat "$TMP/out")"
  echo "ok catalog (deterministic schema verified, missing and 1-byte drift caught)"
}

check_plan() {
  local t="$TMP/plan" code
  copy "$t"
  # ontology-anything passed at an older commit than the recorded head, whatever the real record says today.
  python3 -I -c 'import json, sys; p = sys.argv[1]; d = json.load(open(p)); d["ontology-anything"]["commits"]["ontology-anything"] = "0" * 40; json.dump(d, open(p, "w"), indent=2)' "$t/data/tried.json"
  universe "$t" plan auto-ontology-mcp drawing-mcp > "$TMP/plan-txt"
  grep -qF 'Path: auto-ontology-mcp -> drawing-mcp' "$TMP/plan-txt" || fail "text plan missing path: $(cat "$TMP/plan-txt")"
  grep -qF 'meta-agentic-mcp add' "$TMP/plan-txt" || fail "text plan missing hub add commands: $(cat "$TMP/plan-txt")"
  grep -qF 'Orbit' "$TMP/plan-txt" || fail "text plan missing verified ask: $(cat "$TMP/plan-txt")"

  universe "$t" plan auto-ontology-mcp drawing-mcp --json > "$TMP/plan.json"
  universe "$t" plan auto-ontology-mcp drawing-mcp --all --json > "$TMP/plan-all.json"
  universe "$t" plan auto-ontology-mcp git-ontology-agent --json > "$TMP/plan-goa.json"
  universe "$t" plan auto-ontology-mcp composing-mcp --json > "$TMP/plan-music.json"
  universe "$t" plan --service ontology-anything --json > "$TMP/plan-svc.json"
  python3 -I - "$TMP/plan.json" "$TMP/plan-all.json" "$TMP/plan-goa.json" "$TMP/plan-music.json" "$TMP/plan-svc.json" <<'PY' || fail "plan JSON checks failed"
import json, sys
one, many, goa, music, svc = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:])
assert one["ok"] and len(one["paths"]) == 1 and one["paths"][0]["path"] == "auto-ontology-mcp -> drawing-mcp"
assert one["steps"] and set(one["needs"]) >= {"git", "node", "npx", "uvx"}
assert len(one["needs"]) == len(set(one["needs"]))
assert any("meta-agentic-mcp add drawing" in c for c in one["connect_commands"])
assert any("Orbit" in a for a in one["asks"])
assert len(many["paths"]) > 1 and all(p["hops"] <= 4 for p in many["paths"])
assert goa["paths"][0]["path"] == "auto-ontology-mcp -> git-ontology-agent" and goa["asks"]
assert music["paths"][0]["path"] == "auto-ontology-mcp -> composing-mcp" and music["asks"]
assert svc["ok"] and svc["service"] == "ontology-anything" and svc["current"] is False and svc["stale"]
PY
  set +e; universe "$t" plan --service ontology-anything --current > /dev/null 2>&1; code=$?; set -e
  [ "$code" -eq 1 ] || fail "stale service with --current must exit 1, got $code"
  set +e; universe "$t" plan scholar-monster drawing-mcp > /dev/null 2>&1; code=$?; set -e
  [ "$code" -eq 1 ] || fail "unproved path must exit 1, got $code"
  set +e; universe "$t" plan unknown-svc drawing-mcp > /dev/null 2>&1; code=$?; set -e
  [ "$code" -eq 2 ] || fail "unknown service must exit 2, got $code"
  set +e; universe "$t" plan --bogus > /dev/null 2>&1; code=$?; set -e
  [ "$code" -eq 2 ] || fail "bad flag must exit 2, got $code"
  echo "ok plan (shortest/all/service plans, after ordering, stale commits and exit codes 0/1/2 verified)"
}

check_doctor() {
  local t="$TMP/doctor" bare="$TMP/bare-bin"
  copy "$t"
  universe "$t" doctor > "$TMP/doc-txt"
  grep -qF 'Runnable services:' "$TMP/doc-txt" && grep -qF 'Runnable jobs:' "$TMP/doc-txt" || fail "doctor text output incomplete"
  universe "$t" doctor --json > "$TMP/doc-full.json"

  mkdir -p "$bare"
  ln -s "$(command -v git)" "$bare/git"
  ln -s "$(command -v python3)" "$bare/python3"
  PATH="$bare" python3 -I "$t/scripts/universe.py" doctor --json > "$TMP/doc-bare.json"
  PATH="$bare" python3 -I "$t/scripts/universe.py" doctor > "$TMP/doc-bare.txt"
  grep -qF 'Install priority:' "$TMP/doc-bare.txt" || fail "doctor with missing runtimes showed no install priority"

  python3 -I - "$TMP/doc-full.json" "$TMP/doc-bare.json" <<'PY' || fail "doctor JSON checks failed"
import json, sys
full, bare = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:])
expected = {"git", "node", "npx", "python3", "uv", "uvx", "cargo", "lake", "gh"}
assert expected <= set(full["runtimes"]) and expected <= set(bare["runtimes"])
assert isinstance(full["runnable_jobs"], int) and isinstance(full["runnable_current_jobs"], int)
assert bare["runtimes"]["git"]["installed"] is True and bare["runtimes"]["python3"]["installed"] is True
assert bare["runtimes"]["cargo"]["installed"] is False and bare["runtimes"]["gh"]["installed"] is False
assert "git-ontology-agent" in bare["runnable_services"] and "ontology-anything" in bare["blocked_services"]
assert bare["runnable_jobs"] < full["runnable_jobs"]
missing = bare["missing_runtimes"]
names = [m["runtime"] for m in missing]
assert "gh" in names and names[-1] == "gh", f"gh should rank after job-unlocking runtimes: {missing}"
assert missing[0]["unlocks_jobs"] > 0 or missing[0]["needed_by_jobs"] > 0
PY
  echo "ok doctor (runtimes checked via shutil.which, runnable counts and missing priority verified)"
}

check_all() { # every section in its own process and temporary folder; their output in section order
  local s failed="" i=0 self="$REPO/tests/check_universe.sh"
  PIDS=()  # global: the trap reads it after this function returned
  trap 'kill ${PIDS[@]+"${PIDS[@]}"} 2>/dev/null || true; rm -rf "$TMP"' EXIT
  for s in $SECTIONS; do bash "$self" "$s" > "$TMP/$s.log" 2>&1 & PIDS+=($!); done
  for s in $SECTIONS; do
    if wait "${PIDS[$i]}"; then cat "$TMP/$s.log"
    else echo "FAIL: section $s:" >&2; sed 's/^/  /' "$TMP/$s.log" >&2; failed="$failed $s"; fi
    i=$((i + 1))
  done
  [ -z "$failed" ] || fail "section(s)$failed"
  echo "ok all ($(echo $SECTIONS | wc -w | tr -d ' ') sections)"
}

case "${1:-all}" in
  add) check_add ;; faults) check_faults ;; diagrams) check_diagrams ;; try) check_try ;; tried-gate) check_tried_gate ;; registry) check_registry ;;
  publish-gate) check_publish_gate ;; banner-safe) check_banner_safe ;; baseline) check_baseline ;; audit) check_audit ;; pending) check_pending ;;
  jobs) check_jobs ;; catalog) check_catalog ;; plan) check_plan ;; doctor) check_doctor ;;
  all) check_all ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
