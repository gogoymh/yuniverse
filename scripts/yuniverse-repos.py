#!/usr/bin/env python3
"""Watch the GitHub repos of Yuniverse and report what changed since the last recorded check.

The repos are the public ones in data/universe.json, plus its private services, so a service that goes
public is noticed. A public repo that carries the `yuniverse` topic or the Yuniverse banner but is not
in the data yet is reported as a new member. The last seen state lives in data/repo-state.json.

When something changed, the last line of probe and report is the command that records exactly the
heads just reported. A commit that lands after the report is then reported by the next one. The line
before it runs again, with scripts/universe.py try, the published start commands and recipes (not the
slow ones) of the repos that changed, so a pass recorded at an older commit is checked at the new head.

Usage:
  scripts/yuniverse-repos.py probe    # exit 0 when nothing changed; else print the report, exit 1
  scripts/yuniverse-repos.py report   # print the report (exit 0)
  scripts/yuniverse-repos.py record   # save the current GitHub state as the new baseline
  scripts/yuniverse-repos.py record --as-of 2026-12-10T10:25:00Z   # baseline at an earlier time
  scripts/yuniverse-repos.py record --at name=sha,name=sha     # these heads only; other repos keep theirs
  scripts/yuniverse-repos.py recorded --at name=sha,name=sha   # exit 0 when the saved state holds them
  scripts/yuniverse-repos.py list     # print the watched repo names

Exit 2 on a GitHub error. Environment: YUNIVERSE_GH (gh binary), YUNIVERSE_ROOT (repo folder),
YUNIVERSE_STATE (state file), YUNIVERSE_OWNER (default gogoymh).
"""
import datetime
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python3 -I leaves it out
import universe  # noqa: E402
from universe import ROOT, gh  # noqa: E402

STATE = os.path.join(ROOT, universe.STATE)  # YUNIVERSE_STATE, else data/repo-state.json
OWNER = os.environ.get("YUNIVERSE_OWNER", "gogoymh")
SKIP = {"yuniverse", OWNER}  # the hub itself and the profile repo are not services
RECORD = "python3 scripts/yuniverse-repos.py record"
TOPIC = "yuniverse"
MOST_COMMITS = 20
MOST_FILES = 15
MOST_README_LOOKS = 10  # README reads for the banner check in one run
INTERNAL = re.compile(r"Merge mission|Merge branch|Merge pull request|^(?:\[[\w-]+\]\s*)?chore\b", re.I)
FIELDS = """name description visibility isArchived isFork pushedAt homepageUrl
  defaultBranchRef { target { oid } }
  repositoryTopics(first: 30) { nodes { topic { name } } }"""


class GitHubError(Exception):
    pass


def log(message):
    print(f"[yuniverse-repos] {message}", file=sys.stderr)


def gh_json(*args):
    code, out, err = gh("api", *args)
    if code != 0:
        raise GitHubError(f"gh api {' '.join(args[:1])} failed: {(err or out).strip()[:300]}")
    return json.loads(out)


def watched(data):
    """(public member repos, private services), sorted."""
    public, private = universe.repos(data)
    return sorted(public), sorted(private)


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


def stale_quotes(data, name, sha):
    """Notes on what the data quotes from a README that the README at this commit no longer contains."""
    if not universe.missing_quotes(data, name, ""):
        return []
    code, readme, err = gh("api", f"repos/{OWNER}/{name}/readme?ref={sha}", "-H", "Accept: application/vnd.github.raw")
    if code != 0 and not universe.gone(err):
        return [f"README could not be read to check the text quoted from it: {err.strip()[:200]}"]
    return [f"README no longer contains the {quote} (quoted in {universe.DATA})"
            for quote in universe.missing_quotes(data, name, readme if code == 0 else "")]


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


def changes(data, linked, private):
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
                # Merges and chores change nothing a reader sees: count them, list the rest.
                shown = [line for line in lines if not INTERNAL.search(line.partition(" ")[2])]
                internal = len(lines) - len(shown)
                notes += [f"  - {line}" for line in shown[-MOST_COMMITS:]]
                older = total - internal - len(shown[-MOST_COMMITS:])
                if older > 0:
                    notes.append(f"  - ... and {older} older")
                if internal:
                    notes.append(f"  + {internal} internal commit{'s' if internal != 1 else ''}")
                docs = [f for f in files if re.search(r"(^|/)(README[^/]*|docs/.*|CHANGELOG[^/]*)$", f, re.I)]
                if docs:
                    notes.append("  docs touched: " + ", ".join(docs[:MOST_FILES]))
            notes += stale_quotes(data, name, now["sha"])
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
        current[name] = snapshot(node)
        report.append((name, [f"new Yuniverse repo not on the pages yet ({why}): https://github.com/{OWNER}/{name}",
                              f"description: {node.get('description') or ''}"]))
    return report, current


def record_command(report, current):
    """The command that records the heads this report was made from."""
    def heads(names):
        return [f"{n}={current[n]['sha']}" for n in names
                if current.get(n) and current[n]["visibility"] == "public" and current[n]["sha"]]

    pairs = heads(name for name, _ in report) or heads(current)  # only a repo that is gone: the others still record
    return f"{RECORD} --at {','.join(pairs)}" if pairs else RECORD


def try_command(data, report):
    """The command that runs again the published items of the reported repos, or ''."""
    changed = {name for name, _ in report}
    repo_of = {s["id"]: universe.repo_name(data, s.get("url")) for s in data["services"]}
    names = [i["id"] for i in universe.items(data)
             if i["shown"] and not i.get("slow") and any(repo_of.get(s) in changed for s in i["services"])]
    return f"{universe.TRY} {' '.join(names)}" if names else ""


def slow_try_command(data, report):
    """The commented command for slow or hidden items of the reported repos, or ''."""
    changed = {name for name, _ in report}
    repo_of = {s["id"]: universe.repo_name(data, s.get("url")) for s in data["services"]}
    names = [i["id"] for i in universe.items(data)
             if (not i["shown"] or i.get("slow")) and any(repo_of.get(s) in changed for s in i["services"])]
    return f"# slow: {universe.TRY} {' '.join(names)}" if names else ""


def render(data, report, current, count):
    if not report:
        return f"no change in {count} Yuniverse repos since the last check"
    out = [f"## Yuniverse repos changed ({len(report)} of {count})", ""]
    for name, notes in report:
        out.append(f"### {name}")
        out += [n if n.startswith("  ") else f"- {n}" for n in notes]
        out.append("")
    again = try_command(data, report)
    slow = slow_try_command(data, report)
    tail = [line for line in (again, slow, record_command(report, current)) if line]
    return "\n".join(out + tail)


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
    save(state)
    log(f"recorded {len(repos)} repos in {os.path.relpath(STATE, ROOT)}" + (f" as of {as_of}" if as_of else ""))


def record_at(linked, heads):
    """Save these heads. Any other repo keeps its saved state, so what changed there since is still reported."""
    before = load_state()
    current, _ = fetch(sorted(heads))
    repos = {n: s for n, s in before["repos"].items() if n in linked}
    dates = [before.get("checked_at", "")]
    for name, sha in heads.items():
        dates.append(gh_json(f"repos/{OWNER}/{name}/commits/{sha}")["commit"]["committer"]["date"])
        now = current[name]
        public = now is not None and now["visibility"] == "public"
        repos[name] = {**(now if public else repos.get(name, {})), "sha": sha}
    # Not the time of this call: a repo that joined after the report must still count as pushed since.
    save({"checked_at": max(dates), "repos": dict(sorted(repos.items()))})
    log(f"recorded {len(heads)} reported head(s) in {os.path.relpath(STATE, ROOT)}")


def contains(name, sha, saved):
    """True when the saved head is sha or a later commit on top of it (a newer report was recorded since)."""
    if not saved:
        return False
    try:
        status = gh_json(f"repos/{OWNER}/{name}/compare/{sha}...{saved}").get("status")
    except (GitHubError, ValueError):
        return False
    if status in ("ahead", "identical"):
        log(f"{name}: the saved state holds {saved[:7]}, which comes after {sha[:7]}")
        return True
    return False


def recorded(heads):
    saved = load_state()["repos"]
    wrong = [n for n, sha in heads.items() if (saved.get(n) or {}).get("sha") != sha
             and not contains(n, sha, (saved.get(n) or {}).get("sha"))]
    for name in wrong:
        log(f"{name}: the saved state holds {(saved.get(name) or {}).get('sha') or 'nothing'}, not {heads[name]}")
    if not wrong:
        log(f"the saved state holds all {len(heads)} head(s)")
    return 1 if wrong else 0


def parse_heads(text):
    """{name: sha} of "name=sha,name=sha", or {} when it is not that."""
    pairs = [p.partition("=") for p in text.split(",")]
    good = all(re.fullmatch(r"[\w.-]+", n) and re.fullmatch(r"[0-9a-zA-Z]+", sha) for n, _, sha in pairs)
    return {n: sha for n, _, sha in pairs} if good else {}


def save(state):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
        f.write("\n")


def main(argv):
    command = argv[1] if len(argv) > 1 else "report"
    option, value = (argv[2:4] + ["", ""])[:2]
    heads = parse_heads(value) if option == "--at" else {}
    if len(argv) > 4 or (option, command) not in ((("", command)), ("--as-of", "record"), ("--at", "record"), ("--at", "recorded")) \
            or (option and not value) or (option == "--at" and not heads) or (command == "recorded" and not heads):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        data = universe.load()
        linked, private = watched(data)
    except (OSError, ValueError, KeyError) as error:
        log(f"cannot read the repo list from {universe.DATA}: {error}")
        return 2
    if not linked:
        log(f"no public repo in {universe.DATA}")
        return 2
    try:
        if command == "list":
            print("\n".join(linked + [f"{n} (private service)" for n in private]))
            return 0
        if command == "record":
            if heads:
                record_at(linked, heads)
            else:
                record(linked, private, value)
            return 0
        if command == "recorded":
            return recorded(heads)
        if command in ("probe", "report"):
            report, current = changes(data, linked, private)
            log(f"{command}: {len(report)} change(s) across {len(linked)} repos")
            print(render(data, report, current, len(linked)))  # last, so it ends with the record command
            return 1 if command == "probe" and report else 0
    except GitHubError as error:
        log(str(error))
        return 2
    print(__doc__.strip(), file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
