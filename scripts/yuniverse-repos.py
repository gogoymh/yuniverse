#!/usr/bin/env python3
"""Watch the GitHub repos of Yuniverse and report what changed since the last recorded check.

The repos are the ones the hub (README.md, README.ko.md) and the gogoymh profile (profile/README.md)
link to as https://github.com/gogoymh/<name>, plus the private services the hub lists, so a service
that goes public is noticed. A public repo that carries the `yuniverse` topic or the Yuniverse banner
but is not linked yet is reported as a new member. The last seen state lives in data/repo-state.json.

Usage:
  scripts/yuniverse-repos.py probe    # exit 0 when nothing changed; else print the report, exit 1
  scripts/yuniverse-repos.py report   # print the report (exit 0)
  scripts/yuniverse-repos.py record   # save the current GitHub state as the new baseline
  scripts/yuniverse-repos.py record --as-of 2026-12-10T10:25:00Z   # baseline at an earlier time
  scripts/yuniverse-repos.py list     # print the watched repo names

Exit 2 on a GitHub error. Environment: YUNIVERSE_GH (gh binary), YUNIVERSE_ROOT (repo folder),
YUNIVERSE_STATE (state file), YUNIVERSE_OWNER (default gogoymh).
"""
import datetime
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.environ.get("YUNIVERSE_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.environ.get("YUNIVERSE_STATE") or os.path.join(ROOT, "data", "repo-state.json")
# A routine may run with a bare PATH, so look where gh is usually installed too.
GH = os.environ.get("YUNIVERSE_GH") or shutil.which("gh") or next(
    (p for p in ("/opt/homebrew/bin/gh", "/usr/local/bin/gh", "/usr/bin/gh") if os.path.exists(p)), "gh")
OWNER = os.environ.get("YUNIVERSE_OWNER", "gogoymh")
PAGES = ["README.md", "README.ko.md", "profile/README.md"]
SKIP = {"yuniverse", OWNER}  # the hub itself and the profile repo are not services
TOPIC = "yuniverse"
MOST_COMMITS = 20
MOST_FILES = 15
MOST_README_LOOKS = 10  # README reads for the banner check in one run
FIELDS = """name description visibility isArchived isFork pushedAt homepageUrl
  defaultBranchRef { target { oid } }
  repositoryTopics(first: 30) { nodes { topic { name } } }"""


class GitHubError(Exception):
    pass


def log(message):
    print(f"[yuniverse-repos] {message}", file=sys.stderr)


def gh(*args):
    run = subprocess.run([GH, *args], capture_output=True, text=True)
    return run.returncode, run.stdout, run.stderr


def gh_json(*args):
    code, out, err = gh("api", *args)
    if code != 0:
        raise GitHubError(f"gh api {' '.join(args[:1])} failed: {(err or out).strip()[:300]}")
    return json.loads(out)


def read(path):
    try:
        with open(os.path.join(ROOT, path), encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""


def watched():
    """(public repos linked from the pages, private services the hub lists)."""
    linked, private = set(), set()
    link = re.compile(rf"https://github\.com/{re.escape(OWNER)}/([A-Za-z0-9._-]+)")
    for page in PAGES:
        text = read(page)
        for name in link.findall(text):
            name = name.removesuffix(".git").rstrip(".")
            if name.lower() not in SKIP:
                linked.add(name)
        # Unlinked hub rows such as "| **Language & Scholar** | **scholar-monster** | ... | 🔒 Private |".
        for row in re.findall(r"^\|.*🔒 Private \|$", text, re.M):
            for name in re.findall(r"\| \*\*([a-z0-9][a-z0-9-]*)\*\* \|", row):
                private.add(name)
    return sorted(linked), sorted(private - linked)


def snapshot(node):
    return {
        "sha": ((node.get("defaultBranchRef") or {}).get("target") or {}).get("oid", ""),
        "description": node.get("description") or "",
        "visibility": (node.get("visibility") or "").lower(),
        "archived": bool(node.get("isArchived")),
        "homepage": node.get("homepageUrl") or "",
        "topics": sorted(t["topic"]["name"] for t in (node.get("repositoryTopics") or {}).get("nodes", [])),
    }


def fetch(names):
    """Current state of each named repo (None when missing or not visible) and the owner's public repos."""
    parts = [f'r{i}: repository(owner: "{OWNER}", name: "{n}") {{ {FIELDS} }}' for i, n in enumerate(names)]
    parts.append(
        f'owner: repositoryOwner(login: "{OWNER}") {{ repositories(first: 100, privacy: PUBLIC, '
        f"isFork: false, orderBy: {{field: PUSHED_AT, direction: DESC}}) {{ nodes {{ {FIELDS} }} }} }}"
    )
    code, out, err = gh("api", "graphql", "-f", "query=query { " + " ".join(parts) + " }")
    try:
        data = json.loads(out).get("data") or {}
    except json.JSONDecodeError:
        data = {}
    if code != 0 and not data:
        raise GitHubError(f"gh api graphql failed: {(err or out).strip()[:300]}")
    if not data.get("owner"):
        raise GitHubError(f"no repositories returned for {OWNER}: {(err or out).strip()[:300]}")
    current = {}
    for i, name in enumerate(names):
        node = data.get(f"r{i}")
        current[name] = snapshot(node) if node else None
    public = [n for n in data["owner"]["repositories"]["nodes"] if n]
    return current, public


def load_state():
    try:
        with open(STATE, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"checked_at": "", "repos": {}}


def mentions_hub(name):
    code, out, _ = gh("api", f"repos/{OWNER}/{name}/readme", "-H", "Accept: application/vnd.github.raw")
    return code == 0 and f"github.com/{OWNER}/yuniverse" in out


def new_members(public, known, since):
    """Public repos that joined Yuniverse (topic or banner) but are not on the pages yet."""
    found, looks = [], 0
    for node in public:
        name = node["name"]
        if name in known or name.lower() in SKIP:
            continue
        topics = snapshot(node)["topics"]
        if TOPIC in topics:
            found.append((name, f"has the `{TOPIC}` topic"))
        elif since and (node.get("pushedAt") or "") > since and looks < MOST_README_LOOKS:
            looks += 1
            if mentions_hub(name):
                found.append((name, "its README shows the Yuniverse banner"))
    return found


def commits_between(name, old, new):
    try:
        data = gh_json(f"repos/{OWNER}/{name}/compare/{old}...{new}")
    except GitHubError as error:
        return None, [], str(error)
    commits = data.get("commits") or []
    lines = [
        f"{c['sha'][:7]} {(c.get('commit') or {}).get('message', '').splitlines()[0] if (c.get('commit') or {}).get('message') else ''}"
        for c in commits
    ]
    files = [f["filename"] for f in (data.get("files") or [])]
    return data.get("total_commits", len(commits)), lines, files


def changes(linked, private):
    state = load_state()
    known = state.get("repos", {})
    current, public = fetch(linked + private)
    report = []
    for name in linked:
        now, before = current[name], known.get(name)
        url = f"https://github.com/{OWNER}/{name}"
        if now is None:
            report.append((name, [f"not found on GitHub ({url}): renamed, deleted or made private"]))
            continue
        if now["visibility"] != "public":
            report.append((name, [f"is now {now['visibility']}: the pages must not link to it"]))
            continue
        if before is None:
            report.append((name, ["not recorded yet: review how the pages describe it", f"description: {now['description']}"]))
            continue
        notes = []
        if now["sha"] != before.get("sha"):
            total, lines, files = commits_between(name, before.get("sha", ""), now["sha"])
            if total is None:
                notes.append(f"new commits {before.get('sha', '')[:7]}..{now['sha'][:7]} (compare failed: {files})")
            else:
                notes.append(f"{total} new commit(s) {before['sha'][:7]}..{now['sha'][:7]}:")
                notes += [f"  - {line}" for line in lines[-MOST_COMMITS:]]
                if total > len(lines[-MOST_COMMITS:]):
                    notes.append(f"  - ... and {total - len(lines[-MOST_COMMITS:])} older")
                docs = [f for f in files if re.search(r"(^|/)(README[^/]*|docs/.*|CHANGELOG[^/]*)$", f, re.I)]
                if docs:
                    notes.append("  docs touched: " + ", ".join(docs[:MOST_FILES]))
        for field in ("description", "homepage", "archived"):
            if now[field] != before.get(field):
                notes.append(f"{field}: {before.get(field)!r} -> {now[field]!r}")
        if now["topics"] != before.get("topics"):
            notes.append(f"topics: {', '.join(before.get('topics', []))} -> {', '.join(now['topics'])}")
        if notes:
            report.append((name, [f"description now: {now['description']}"] + notes if now["sha"] != before.get("sha") else notes))
    for name in private:
        now = current[name]
        if now is not None and now["visibility"] == "public":
            report.append((name, [f"is now public at https://github.com/{OWNER}/{name}: link it instead of 🔒 Private",
                                  f"description: {now['description']}"]))
    for name, why in new_members(public, set(linked) | set(private), state.get("checked_at", "")):
        node = next(n for n in public if n["name"] == name)
        report.append((name, [f"new Yuniverse repo not on the pages yet ({why}): https://github.com/{OWNER}/{name}",
                              f"description: {node.get('description') or ''}"]))
    return report, current, public


def render(report, count):
    if not report:
        return f"no change in {count} Yuniverse repos since the last check"
    out = [f"## Yuniverse repos changed ({len(report)} of {count})", ""]
    for name, notes in report:
        out.append(f"### {name}")
        out += [n if n.startswith("  ") else f"- {n}" for n in notes]
        out.append("")
    return "\n".join(out).rstrip()


def record(linked, private, as_of=""):
    current, public = fetch(linked + private)
    repos = {n: s for n, s in current.items() if s is not None and n in linked}
    if as_of:
        # Baseline at an earlier time: the last commit of each repo before it, so the next report covers the gap.
        for name, snap in repos.items():
            older = gh_json(f"repos/{OWNER}/{name}/commits?until={as_of}&per_page=1")
            snap["sha"] = older[0]["sha"] if older else ""
    state = {
        "checked_at": as_of or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repos": dict(sorted(repos.items())),
    }
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
        f.write("\n")
    log(f"recorded {len(repos)} repos in {os.path.relpath(STATE, ROOT)}" + (f" as of {as_of}" if as_of else ""))


def main(argv):
    command = argv[1] if len(argv) > 1 else "report"
    linked, private = watched()
    if not linked:
        log("no Yuniverse repo links found in " + ", ".join(PAGES))
        return 2
    try:
        if command == "list":
            print("\n".join(linked + [f"{n} (private service)" for n in private]))
            return 0
        if command == "record":
            as_of = argv[3] if len(argv) > 3 and argv[2] == "--as-of" else ""
            record(linked, private, as_of)
            return 0
        if command in ("probe", "report"):
            report, _, _ = changes(linked, private)
            print(render(report, len(linked)))
            log(f"{command}: {len(report)} change(s) across {len(linked)} repos")
            return 1 if command == "probe" and report else 0
    except GitHubError as error:
        log(str(error))
        return 2
    print(__doc__.strip(), file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
