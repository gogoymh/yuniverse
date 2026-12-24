#!/usr/bin/env bash
# `universe.py try` on a real Linux: it may write in its own folder only and never reads the real home.
#
# Usage: tests/check_linux.sh            # makes or starts the VM, checks, and stops it
#        tests/check_linux.sh --delete   # removes that VM
#
# Everything runs in a Lima VM of its own, yuniverse-linux (Ubuntu 24.04, 2 CPUs, 2 GB, no folder of this computer
# mounted). A copy of the repo goes in through a pipe. No other VM is started, changed or stopped.
set -euo pipefail
cd "$(dirname "$0")/.."

VM=yuniverse-linux
NODE=v24.24.0   # for the hub, which runs on npx; its checksum is checked against nodejs.org
say() { printf '[yuniverse-linux] %s\n' "$*"; }
fail() { say "FAIL: $*" >&2; exit 1; }
inside() { limactl shell --workdir / "$VM" -- "$@"; }

command -v limactl > /dev/null || fail "limactl is not on PATH, so there is no Linux to check on; install it with: brew install lima"
exists() { limactl list --format '{{.Name}}' 2> /dev/null | grep -qxF "$VM"; }

if [ "${1:-}" = --delete ]; then
  if exists; then limactl delete --force "$VM" > /dev/null 2>&1 || fail "$VM could not be deleted"; fi
  say "$VM is gone"
  exit 0
fi
[ $# -eq 0 ] || fail "unknown argument $1; see the top of this file"

LOG="$(mktemp)"
trap 'limactl stop "$VM" > /dev/null 2>&1 || true; rm -f "$LOG"' EXIT
if ! exists; then
  say "making $VM"
  limactl create --name "$VM" --cpus 2 --memory 2 --disk 12 --mount-none --containerd none --tty=false template:ubuntu-24.04 \
    > "$LOG" 2>&1 || { tail -5 "$LOG" >&2; fail "$VM could not be made"; }
fi
limactl start --tty=false "$VM" > "$LOG" 2>&1 || { tail -5 "$LOG" >&2; fail "$VM did not start"; }

inside bash -s "$NODE" > "$LOG" 2>&1 <<'SETUP' || { tail -15 "$LOG" >&2; fail "bubblewrap, git, python3 or node could not be installed"; }
set -euo pipefail
if ! command -v bwrap || ! command -v git || ! command -v python3; then
  sudo apt-get update -qq
  sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y -qq bubblewrap git python3
fi
if ! [ -x /usr/local/bin/npx ]; then
  case "$(uname -m)" in aarch64) arch=arm64 ;; x86_64) arch=x64 ;; *) echo "no node for $(uname -m)"; exit 1 ;; esac
  name="node-$1-linux-$arch"; cd "$(mktemp -d)"
  curl -fsSO "https://nodejs.org/dist/$1/$name.tar.gz"
  curl -fsS "https://nodejs.org/dist/$1/SHASUMS256.txt" | grep " $name.tar.gz\$" | sha256sum -c
  sudo mkdir -p /opt/node && sudo tar -xzf "$name.tar.gz" -C /opt/node --strip-components 1
  sudo ln -sf /opt/node/bin/node /opt/node/bin/npm /opt/node/bin/npx /usr/local/bin/
fi
SETUP

git ls-files -co --exclude-standard -z | while IFS= read -r -d '' f; do [ -f "$f" ] && printf '%s\0' "$f"; done \
  | COPYFILE_DISABLE=1 tar --no-xattrs --null -T - -cf - | inside bash -c 'rm -rf ~/yuniverse && mkdir ~/yuniverse && tar -xf - -C ~/yuniverse'

say "$(inside sh -c '. /etc/os-release; echo "$PRETTY_NAME, Linux $(uname -r), $(bwrap --version), $(python3 -V)"')"

inside bash -s <<'CHECK' || fail "see above"
set -euo pipefail
cd ~/yuniverse
profile=/etc/apparmor.d/bwrap-yuniverse
universe() { python3 -I scripts/universe.py "$@"; }

# 1. As Ubuntu comes, AppArmor denies bwrap its namespace: nothing may run, and the reason is told.
if [ "$(sysctl -n kernel.apparmor_restrict_unprivileged_userns 2> /dev/null || echo 0)" = 1 ]; then
  if [ -e "$profile" ]; then sudo apparmor_parser -R "$profile"; sudo rm "$profile"; fi
  if out="$(universe try --no-record git-ontology-agent 2>&1)"; then echo "try ran without isolation: $out"; exit 1; fi
  grep -q 'try: FAIL bwrap cannot isolate here .*nothing was run' <<< "$out" || { echo "no reason given: $out"; exit 1; }
  echo "ok bwrap denied by AppArmor: nothing runs, and the reason is told"
  printf 'abi <abi/4.0>,\ninclude <tunables/global>\nprofile bwrap-yuniverse /usr/bin/bwrap flags=(unconfined) {\n  userns,\n}\n' | sudo tee "$profile" > /dev/null
  sudo apparmor_parser -r "$profile"
fi

# 2. With bwrap allowed, two checks at once. Bait files in a made-up home and beside the work folder:
python3 -I tests/check_regressions.py TryTests > /tmp/tests.out 2>&1 & tests=$!
# and real items: one that needs git and python3, then the hub, whose daemon leaves a pid file for the next command.
echo keep > ~/bait
home() { find ~ -path ~/yuniverse -prune -o -type f -printf '%p %s %T@\n' | sort; }
home > /tmp/home.before
status=0
universe try --no-record git-ontology-agent goa review-before-merge > /tmp/items.out 2>&1 || status=1
wait "$tests" || { cat /tmp/tests.out; exit 1; }
[ "$status" = 0 ] && grep -q ' ok, 0 failed, 0 skipped' /tmp/items.out || { cat /tmp/items.out; exit 1; }
grep -q 'test_try_on_real_linux_keeps_to_its_folder.*ok$' /tmp/tests.out || { echo "the test for a real Linux did not run"; cat /tmp/tests.out; exit 1; }
echo "ok TryTests: $(grep -E '^(Ran|OK)' /tmp/tests.out | tr '\n' ' ')"
sed -n 's/^\[yuniverse-hub\] try/ok try/p' /tmp/items.out
home | diff /tmp/home.before - || { echo "the real home changed"; exit 1; }
if ls -d /tmp/yuniverse-try-* 2> /dev/null; then echo "a work folder was left"; exit 1; fi
echo "ok the real home is as it was, and no work folder is left"
CHECK
say "ok"
