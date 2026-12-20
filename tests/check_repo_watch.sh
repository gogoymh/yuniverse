#!/usr/bin/env bash
# Checks for the daily Yuniverse repo watch (scripts/yuniverse-repos.py and its Preconquer workflow).
# Usage: tests/check_repo_watch.sh unit|live|workflow|all
#   unit      offline: a fake gh drives probe/report/record through every kind of change
#   live      the recorded baseline matches GitHub now (probe exits 0)
#   workflow  the daily workflow is registered in Preconquer and skips the model on a quiet day
set -euo pipefail
cd "$(dirname "$0")/.."
SCRIPT="$PWD/scripts/yuniverse-repos.py"
WORKFLOW_NAME="Yuniverse 레포 변경 반영"

fail() { echo "FAIL: $*" >&2; exit 1; }

check_unit() {
  local t; t="$(mktemp -d)"
  trap 'rm -rf "$t"' RETURN
  mkdir -p "$t/root/data" "$t/fake"
  cat > "$t/root/data/universe.json" <<'JSON'
{"services": [{"id": "alpha", "url": "https://github.com/gogoymh/alpha", "visibility": "public", "start": {"command": "npx alpha init"}},
              {"id": "secret-monster", "visibility": "private"}],
 "recipes": [{"id": "alpha-hub", "services": ["alpha"], "command": "npx alpha add hub"},
             {"id": "alpha-slow", "services": ["alpha"], "command": "npx alpha build", "try": {"slow": true}},
             {"id": "alpha-hidden", "services": ["alpha"], "command": "npx alpha x", "shown": false}],
 "projects": [{"id": "beta", "url": "https://github.com/gogoymh/beta"}]}
JSON

  # Fake gh: answers graphql from fake/graphql.json, compare from fake/compare.json,
  # commits?until from fake/until.json, and readme of <name> from fake/readme-<name>.
  cat > "$t/gh" <<'PY'
#!/usr/bin/env python3
import os, re, sys
d = os.environ["FAKE_DIR"]
a = sys.argv[1:]
def out(name):
    p = os.path.join(d, name)
    if not os.path.exists(p):
        sys.stderr.write("gh: Not Found (HTTP 404)\n"); sys.exit(1)
    sys.stdout.write(open(p).read())
if a[:2] == ["api", "graphql"]:
    if os.path.exists(os.path.join(d, "down")):
        sys.stderr.write("error connecting to api.github.com\n"); sys.exit(1)
    out("graphql.json")
elif "/compare/" in a[1]: out("compare.json")
elif "/commits?until=" in a[1]: out("until.json")
elif a[1].endswith("/readme"): out("readme-" + a[1].split("/")[2])
else: sys.exit(1)
PY
  chmod +x "$t/gh"

  node() { # name sha description visibility topics(comma)
    local topics=""
    local IFS=,; for x in $5; do topics="$topics{\"topic\":{\"name\":\"$x\"}},"; done
    printf '{"name":"%s","description":"%s","visibility":"%s","isArchived":false,"isFork":false,"pushedAt":"%s","homepageUrl":"","defaultBranchRef":{"target":{"oid":"%s"}},"repositoryTopics":{"nodes":[%s]}}' \
      "$1" "$3" "$4" "${6:-2026-12-01T00:00:00Z}" "$2" "${topics%,}"
  }
  graphql() { # alpha-sha beta-sha beta-desc secret-node extra-public-nodes
    local a b; a="$(node alpha "$1" 'Alpha tool' PUBLIC yuniverse)"; b="$(node beta "$2" "$3" PUBLIC yuniverse)"
    printf '{"data":{"r0":%s,"r1":%s,"r2":%s,"owner":{"repositories":{"nodes":[%s,%s%s]}}}}' \
      "$a" "$b" "$4" "$a" "$b" "$5" > "$t/fake/graphql.json"
  }
  run() { YUNIVERSE_GH="$t/gh" FAKE_DIR="$t/fake" YUNIVERSE_ROOT="$t/root" python3 -I "$SCRIPT" "$@"; }

  [ "$(run list | tr '\n' ' ')" = "alpha beta secret-monster (private service) " ] || fail "list: $(run list)"

  graphql a1 b1 'Beta tool' null ''
  run record 2>/dev/null
  [ -f "$t/root/data/repo-state.json" ] || fail "record wrote no state"
  run probe > "$t/out" 2>/dev/null || fail "probe after record: $(cat "$t/out")"
  grep -q 'no change in 2 Yuniverse repos' "$t/out" || fail "quiet probe output: $(cat "$t/out")"
  ! grep -q 'universe.py try' "$t/out" || fail "a quiet probe prints a try command"

  # New commits on alpha, new description on beta.
  graphql a2 b1 'Beta tool, now faster' null ''
  echo '{"total_commits":1,"commits":[{"sha":"a2a2a2a2a2","commit":{"message":"feat: add the faster mode\n\nbody"}}],"files":[{"filename":"README.md"},{"filename":"src/x.rs"}]}' > "$t/fake/compare.json"
  if run probe > "$t/out" 2>/dev/null; then fail "probe missed changes"; fi
  grep -q '^### alpha$' "$t/out" && grep -q 'feat: add the faster mode' "$t/out" && grep -q 'docs touched: README.md' "$t/out" \
    || fail "commit report: $(cat "$t/out")"
  grep -q "^### beta$" "$t/out" && grep -q "description: 'Beta tool' -> 'Beta tool, now faster'" "$t/out" \
    || fail "description report: $(cat "$t/out")"
  # Right before the record line: run again the published, quick items of the changed repo, then slow/hidden ones.
  [ "$(tail -3 "$t/out" | head -1)" = "python3 -I scripts/universe.py try alpha alpha-hub" ] \
    || fail "the quick try line is wrong: $(tail -3 "$t/out")"
  [ "$(tail -2 "$t/out" | head -1)" = "# slow: python3 -I scripts/universe.py try alpha-slow alpha-hidden" ] \
    || fail "the slow try comment line is wrong: $(tail -3 "$t/out")"
  tail -1 "$t/out" | grep -q '^python3 scripts/yuniverse-repos.py record --at ' || fail "the record line is not last: $(tail -1 "$t/out")"
  run report > /dev/null 2>&1 || fail "report must exit 0"
  run record 2>/dev/null
  run probe > /dev/null 2>&1 || fail "probe after second record"

  # A repo with only a slow start command still prints `# slow:` right before `record --at`.
  cat > "$t/root/data/universe.json" <<'JSON'
{"services": [{"id": "alpha", "url": "https://github.com/gogoymh/alpha", "visibility": "public",
               "start": {"command": "cargo install --git https://github.com/gogoymh/alpha", "try": {"slow": true}}},
              {"id": "secret-monster", "visibility": "private"}],
 "recipes": [{"id": "alpha-hidden", "services": ["alpha"], "command": "sh alpha.sh", "shown": false}],
 "projects": [{"id": "beta", "url": "https://github.com/gogoymh/beta"}]}
JSON
  graphql a3 b1 'Beta tool, now faster' null ''
  if run probe > "$t/out" 2>/dev/null; then fail "probe missed slow repo commit"; fi
  ! grep -q '^python3 -I scripts/universe.py try' "$t/out" || fail "slow-only repo printed an uncommented quick try line: $(cat "$t/out")"
  [ "$(tail -2 "$t/out" | head -1)" = "# slow: python3 -I scripts/universe.py try alpha alpha-hidden" ] \
    || fail "slow-only repo missing # slow: line before record: $(tail -2 "$t/out")"
  tail -1 "$t/out" | grep -q '^python3 scripts/yuniverse-repos.py record --at alpha=a3$' \
    || fail "record --at must stay last for slow-only repo: $(tail -1 "$t/out")"
  cat > "$t/root/data/universe.json" <<'JSON'
{"services": [{"id": "alpha", "url": "https://github.com/gogoymh/alpha", "visibility": "public", "start": {"command": "npx alpha init"}},
              {"id": "secret-monster", "visibility": "private"}],
 "recipes": [{"id": "alpha-hub", "services": ["alpha"], "command": "npx alpha add hub"},
             {"id": "alpha-slow", "services": ["alpha"], "command": "npx alpha build", "try": {"slow": true}},
             {"id": "alpha-hidden", "services": ["alpha"], "command": "npx alpha x", "shown": false}],
 "projects": [{"id": "beta", "url": "https://github.com/gogoymh/beta"}]}
JSON
  graphql a2 b1 'Beta tool, now faster' null ''
  run record 2>/dev/null

  # A private service goes public, and a new repo joins by topic and another by banner.
  local secret gamma delta
  secret="$(node secret-monster s1 'Scholar' PUBLIC '')"
  gamma="$(node gamma g1 'Gamma' PUBLIC yuniverse)"
  delta="$(node delta d1 'Delta' PUBLIC '' 2030-01-01T00:00:00Z)"
  graphql a2 b1 'Beta tool, now faster' "$secret" ",$gamma,$delta"
  echo 'see https://github.com/gogoymh/yuniverse' > "$t/fake/readme-delta"
  if run probe > "$t/out" 2>/dev/null; then fail "probe missed new members"; fi
  grep -q 'secret-monster' "$t/out" && grep -q 'is now public' "$t/out" || fail "private->public: $(cat "$t/out")"
  grep -q 'gamma' "$t/out" && grep -q 'has the `yuniverse` topic' "$t/out" || fail "topic member: $(cat "$t/out")"
  grep -q 'delta' "$t/out" && grep -q 'Yuniverse banner' "$t/out" || fail "banner member: $(cat "$t/out")"
  ! grep -q 'universe.py try' "$t/out" || fail "a try command for repos with nothing published: $(cat "$t/out")"

  # A linked repo that disappears, and GitHub being down.
  printf '{"data":{"r0":null,"r1":%s,"r2":null,"owner":{"repositories":{"nodes":[]}}}}' "$(node beta b1 'Beta tool, now faster' PUBLIC yuniverse)" > "$t/fake/graphql.json"
  if run probe > "$t/out" 2>/dev/null; then fail "probe missed a missing repo"; fi
  grep -q 'alpha' "$t/out" && grep -q 'not found on GitHub' "$t/out" || fail "missing repo: $(cat "$t/out")"
  touch "$t/fake/down"
  set +e; run probe > /dev/null 2>&1; local code=$?; set -e
  [ "$code" -eq 2 ] || fail "GitHub error must exit 2, got $code"
  echo "ok unit (record, quiet probe, commits, try line, description, private->public, new members, missing repo, GitHub error)"
}

check_live() {
  [ -f data/repo-state.json ] || fail "missing data/repo-state.json"
  python3 -I "$SCRIPT" probe || fail "Yuniverse pages are behind GitHub (see report above)"
  echo "ok live"
}

check_workflow() {
  local home="${PRECONQUER_HOME:-$HOME/.preconquer}"
  python3 -I - "$home" "$WORKFLOW_NAME" <<'PY' || fail "workflow '$WORKFLOW_NAME' is not registered as expected"
import glob, json, os, re, sys
home, name = sys.argv[1], sys.argv[2]
found = []
for path in glob.glob(os.path.join(home, "workflows", "yuniverse-*", "*.json")):
    try:
        w = json.load(open(path, encoding="utf-8"))
    except (ValueError, OSError):
        continue
    if isinstance(w, dict) and w.get("name") == name:
        found.append((path, w))
assert len(found) == 1, f"expected one workflow named {name}, found {len(found)}"
path, w = found[0]
routine = w.get("routine") or {}
assert routine.get("kind") == "daily", f"routine is not daily: {routine}"
steps = w.get("steps") or []
agent = [s for s in steps if s.get("kind") == "agent"]
assert agent, "no agent step"
first = agent[0]
assert "scripts/yuniverse-repos.py probe" in (first.get("unless") or ""), "agent step is not skipped by the probe"
prompt = first.get("prompt") or ""
for word in ("README.md", "README.ko.md", "profile/README.md", "yuniverse-repos.py record", "mission_create"):
    assert word in prompt, f"prompt does not mention {word}"
# "all", or no target at all, publishes the gogoymh profile too.
assert any(re.search(r"publish-profile\.sh(?= +(?:all|gogoymh)\b| *(?:$|[;&|\n]))", s.get("command") or "")
           for s in steps if s.get("kind") == "shell"), "no step publishes the gogoymh profile"
print(f"ok workflow ({os.path.basename(path)}: daily {routine.get('hour')}:{routine.get('minute', 0):02d}, {len(steps)} steps)")
PY
}

case "${1:-all}" in
  unit) check_unit ;; live) check_live ;; workflow) check_workflow ;;
  all) check_unit; check_live; check_workflow ;;
  *) echo "unknown check: $1" >&2; exit 2 ;;
esac
