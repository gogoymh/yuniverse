#!/usr/bin/env python3
"""Build and check the Yuniverse pages from data/universe.json, the only place facts about services live.

Usage:
  scripts/universe.py build   # write the generated blocks of the four pages, and llms.txt
  scripts/universe.py check   # offline: one line per problem on the pages, exit 1 when there is any
  scripts/universe.py audit   # online: the data still matches GitHub, the member READMEs and the web

To add or change a service, edit data/universe.json and run build. Text outside the
`<!-- universe:<block>:start ... -->` / `<!-- universe:<block>:end -->` markers is written by hand and kept.
An edge with `evidence` (text quoted from a member README) is drawn solid, one without it dotted.
Optional fields: catalog_order and preconquer_order (smaller first, none last), homepage, formerly
(old names that must not come back), workflows (the hub workflows that must name the service).
Environment: YUNIVERSE_GH (gh binary), YUNIVERSE_ROOT (repo folder).
"""
import collections
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = os.environ.get("YUNIVERSE_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# A routine may run with a bare PATH, so look where gh is usually installed too.
GH = os.environ.get("YUNIVERSE_GH") or shutil.which("gh") or next(
    (p for p in ("/opt/homebrew/bin/gh", "/usr/local/bin/gh", "/usr/bin/gh") if os.path.exists(p)), "gh")
DATA = "data/universe.json"
BUILD = "python3 scripts/universe.py build"
HUBS = {"README.md": "en", "README.ko.md": "ko"}
PROFILE, PRECONQUER, LLMS = "profile/README.md", "profile/preconquer/README.md", "llms.txt"
PAGES = [*HUBS, PROFILE, PRECONQUER]
LANGS = ("en", "ko")
LAST = 10**6
TEXT = {
    "en": {
        "legend": "Solid links are documented in the projects' own READMEs. Dotted links are combinations you set up yourself.",
        "trilogy": "| | Project | What it does | Passes on |",
        "tasks": "| I want to | Project | Start with |",
        "catalog": "| Constellation | Service | Role | Visibility |",
        "count": "## The {c} Constellations & {s} Services",
    },
    "ko": {
        "legend": "실선은 프로젝트 README에 적혀 있는 연결이고, 점선은 직접 설정해서 쓰는 조합입니다.",
        "trilogy": "| | 프로젝트 | 하는 일 | 넘겨주는 것 |",
        "tasks": "| 하려는 일 | 프로젝트 | 시작 |",
        "catalog": "| 영역 (Constellation) | 서비스 | 역할 | 공개 상태 |",
        "count": "## {c}개 영역(성좌)과 {s}개 서비스",
    },
}
SECRETS = re.compile(
    r"gh[pousr]_\w{20,}|github_pat_\w{20,}|\bsk-[\w-]{20,}|\b(?:AKIA|ASIA)[0-9A-Z]{16}\b|\bAIza[\w-]{30,}"
    r"|\bxox[abprs]-[\w-]{10,}|\bnpm_\w{30,}|\bglpat-[\w-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----")
EMAIL = re.compile(r"\b(?!git@)[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b")
LOCAL_PATH = re.compile(r"(?:/Users|/home)/[\w.-]+|\b[A-Za-z]:\\Users\\")
URL = re.compile(r"https?://[^\s<>\"'`)\]|]+")


def log(message):
    print(f"[yuniverse-hub] {message}", file=sys.stderr)


def gh(*args):
    run = subprocess.run([GH, *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return run.returncode, run.stdout, run.stderr


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8", newline="") as f:
        return f.read()


# --- data ---------------------------------------------------------------------------------------

def load():
    return json.loads(read(DATA))


def owner(data):
    return data.get("owner", "gogoymh")


def repo_name(data, url):
    """The owner's repo a URL points to, or ''."""
    found = re.match(rf"https://github\.com/{re.escape(owner(data))}/([\w.-]+)", url or "", re.I)
    return re.sub(r"\.git$", "", found.group(1).rstrip(".")) if found else ""


def repos(data):
    """(public member repos by name, ids of the private services)."""
    items = data["services"] + data.get("projects", []) + data.get("papers", [])
    public = {repo_name(data, i.get("url")): i for i in items if i.get("visibility", "public") == "public"}
    public.pop("", None)
    return public, [s["id"] for s in data["services"] if s["visibility"] == "private"]


def missing_quotes(data, repo, readme):
    """What the data quotes from this repo's README that the README no longer contains."""
    quotes = []
    start = repos(data)[0].get(repo, {}).get("start") or {}
    for key in ("command", "link"):
        if start.get(key):
            quotes.append((f"start {key}", start[key]))
    for edge in data.get("edges", []):
        if (edge.get("evidence") or {}).get("repo") == repo:
            quotes.append((f"evidence for {edge['from']} {edge['arrow']} {edge['to']}", edge["evidence"]["text"]))
    return [f"{kind}: {text}" for kind, text in quotes if text not in readme]


def data_problems(data):
    out = []
    services, constellations = data["services"], {c["id"] for c in data["constellations"]}
    ids = {s["id"] for s in services}
    for what, values in (("id", [s["id"] for s in services]), ("node", [s["node"] for s in services] + list(constellations))):
        out += [f"{what} {v!r} is used twice" for v, n in collections.Counter(values).items() if n > 1]

    def both(where, value):
        if not isinstance(value, dict) or not all(isinstance(value.get(lang), str) and value[lang].strip() for lang in LANGS):
            out.append(f"{where} needs text in en and ko")
            return
        if any(re.search(r"\n", value[lang]) for lang in LANGS):
            out.append(f"{where} must be one line")

    def label(where, value):
        both(where, value)
        if isinstance(value, dict) and re.search(r'["<>\[\]{}|]', "".join(map(str, value.values()))):
            out.append(f"{where} has a character that breaks the map (one of \" < > [ ] {{ }} |)")

    for s in services:
        name = s["id"]
        if s["constellation"] not in constellations:
            out.append(f"{name}: unknown constellation {s['constellation']!r}")
        if s["visibility"] not in ("public", "private"):
            out.append(f"{name}: visibility must be public or private")
        elif s["visibility"] == "public" and not repo_name(data, s.get("url")):
            out.append(f"{name}: a public service needs its GitHub repo as url")
        elif s["visibility"] == "private" and repo_name(data, s.get("url")):
            out.append(f"{name}: a private service must not link its GitHub repo")
        both(f"{name}: role", s.get("role"))
        label(f"{name}: label", s.get("label"))
        if "task" in s or "start" in s:
            both(f"{name}: task", s.get("task"))
            start = s.get("start") or {}
            if bool(start.get("command")) == bool(start.get("link")):
                out.append(f"{name}: start needs either a command or a link")
            elif start.get("command") and (s["visibility"] != "public" or re.search(r"[|`\n]", start["command"])):
                out.append(f"{name}: a start command is one line without | or `, of a public service")
            if start.get("link"):
                both(f"{name}: start label", start.get("label"))
            elif "note" in start:
                both(f"{name}: start note", start["note"])
    for e in data["edges"]:
        name = f"edge {e['from']} {e['arrow']} {e['to']}"
        out += [f"{name}: unknown service {end!r}" for end in (e["from"], e["to"]) if end not in ids]
        if e["arrow"] not in ("->", "<->"):
            out.append(f"{name}: arrow must be -> or <->")
        label(f"{name}: label", e.get("label"))
        proof = e.get("evidence")
        if proof and (proof.get("repo") not in repos(data)[0] or not (proof.get("text") or "").strip()):
            out.append(f"{name}: evidence needs the text and the public repo whose README it is quoted from")
    return [f"{DATA}: {p}" for p in out]


# --- generated blocks ---------------------------------------------------------------------------

def by(items, key):
    return sorted(items, key=lambda i: i.get(key, LAST))


def title(item):
    name = f"**{item.get('name', item['id'])}**"
    return f"[{name}]({item['url']})" if item.get("url") else name


def arrow(edge):
    line = "-->" if edge.get("evidence") else "-.->"
    return "<" + line if edge["arrow"] == "<->" else line


def chapters(data):
    return [s for s in data["services"] if s.get("trilogy")]


def table(header, rows, rule=None):
    rule = rule or "| " + " | ".join(["---"] * (header.count("|") - 1)) + " |"
    return "\n".join([header, rule, *("| " + " | ".join(cells) + " |" for cells in rows)])


def mermaid(lines):
    # Mermaid 12's default look draws a dotted edge solid where it hops over another edge; classic keeps the dots.
    return "\n".join(["```mermaid", '%%{init: {"look": "classic"}}%%', "flowchart LR", *lines, "```"])


def universe_map(data, lang):
    node_of = {s["id"]: s["node"] for s in data["services"]}

    def node(s, indent):
        mark = "Public" if s["visibility"] == "public" else "🔒 Private"
        return f'{indent}{s["node"]}["{s["id"]}<br/>({s["label"][lang]} · {mark})"]'

    lines = []
    for c in data["constellations"]:
        members = [s for s in data["services"] if s["constellation"] == c["id"]]
        if not members:
            continue
        lines.append(f'  subgraph {c["id"]}["{c["name"]}"]')
        trilogy = [s for s in members if s.get("trilogy")]
        if trilogy:
            lines += ['    subgraph TRI["Ontology Trilogy"]', *(node(s, "      ") for s in trilogy), "    end"]
        lines += [node(s, "    ") for s in members if not s.get("trilogy")] + ["  end", ""]
    lines += [f'  {node_of[e["from"]]} {arrow(e)}|"{e["label"][lang]}"| {node_of[e["to"]]}' for e in data["edges"]]
    return mermaid(lines) + "\n\n" + TEXT[lang]["legend"]


def trilogy_loop(data, lang):
    part = {s["id"]: s for s in chapters(data)}
    drawn = set()

    def node(name):
        t = part[name]["trilogy"]
        if name in drawn:
            return t["chapter"]
        drawn.add(name)
        return f'{t["chapter"]}["{t["chapter"]} · {name}<br/>{t["step"][lang]}"]'

    lines = []
    for e in data["edges"]:
        if e["from"] in part and e["to"] in part:
            text = e.get("trilogy_label", e["label"])[lang]
            lines.append(f'  {node(e["from"])} {arrow(e)}|"{text}"| {node(e["to"])}')
    rows = [(s["trilogy"]["chapter"], title(s), s["trilogy"]["does"][lang], s["trilogy"]["passes"][lang]) for s in part.values()]
    return mermaid(lines) + "\n\n" + table(TEXT[lang]["trilogy"], rows, "|:-:|---|---|---|")


def start_with(service, lang):
    start = service["start"]
    if start.get("link"):
        return f"[{start['label'][lang]}]({start['link']})"
    return f"`{start['command']}`" + (f"<br>({start['note'][lang]})" if start.get("note") else "")


def tasks(data, lang):
    return table(TEXT[lang]["tasks"], [(s["task"][lang], title(s), start_with(s, lang)) for s in data["services"] if s.get("task")])


def in_catalog_order(data):
    for c in by(data["constellations"], "catalog_order"):
        for s in by([s for s in data["services"] if s["constellation"] == c["id"]], "catalog_order"):
            yield c, s


def catalog(data, lang):
    return table(TEXT[lang]["catalog"], [
        (f"**{c['name']}**", title(s), s["role"][lang],
         f"[Public Repo ↗]({s['url']})" if s["visibility"] == "public" else "🔒 Private")
        for c, s in in_catalog_order(data)])


def count(data, lang):
    return TEXT[lang]["count"].format(c=len({s["constellation"] for s in data["services"]}), s=len(data["services"]))


def blocks(data, page):
    """The generated text of each block of a page, by block name."""
    services = data["services"]
    if page in HUBS:
        lang = HUBS[page]
        return {"map": universe_map(data, lang), "trilogy": trilogy_loop(data, lang), "tasks": tasks(data, lang),
                "count": count(data, lang), "catalog": catalog(data, lang)}
    if page == PROFILE:
        public = [s for s in services if s["visibility"] == "public"] + data.get("projects", [])
        private = [s for s in services if s["visibility"] == "private" and s.get("profile")]
        return {
            "map": universe_map(data, "en"),
            "trilogy": table("| | Project | Role |", [(s["trilogy"]["chapter"], title(s), s["trilogy"]["profile"]) for s in chapters(data)],
                             "| :-: | --- | --- |"),
            "projects": table("| Project | What it does |", [(title(s), s.get("profile") or s["role"]["en"]) for s in public]),
            "papers": table("| Paper | Code |", [(f"[{p['title']}]({p['arxiv']})", title(p)) for p in data["papers"]]),
            "private": table("| Service | What it does | Status |", [(title(s), s["profile"], "🔒 Private") for s in private]),
        }
    shown = [s for s in services if s.get("preconquer") and s["visibility"] == "public"]
    return {"ecosystem": table("| Open-source project | Role in the ecosystem |",
                               [(title(s), s["preconquer"]) for s in by(shown, "preconquer_order")])}


def llms(data):
    def start(s):
        begin = s.get("start") or {}
        if begin.get("link"):
            return f" Start: {begin['link']}"
        note = f" ({begin['note']['en']})" if begin.get("note") else ""
        return f" Start: `{begin['command']}`{note}" if begin else ""

    def link(item):
        return f"[{item.get('name', item['id'])}]({item['url']})" if item.get("url") else item["id"]

    out = ["# Yuniverse", "", f"> {data['summary']}", "",
           f"Hub: {data['hub']}", "",
           "Each start command is quoted from the project's own README; read that README before you run it.", "", "## Services"]
    last = None
    for c, s in in_catalog_order(data):
        if c is not last:
            out += ["", f"### {c['name']}", ""]
            last = c
        mark = "Public repo." if s["visibility"] == "public" else "Private, no public repo."
        out.append(f"- {link(s)}: {s['role']['en']}. {mark}{start(s)}")
    out += ["", "## Pick a tool by task", ""]
    out += [f"- {s['task']['en']}: {link(s)}" for s in data["services"] if s.get("task")]
    proved = [e for e in data["edges"] if e.get("evidence")]
    for heading, edges in (("Connections documented in the projects' READMEs", proved),
                           ("Combinations you set up yourself", [e for e in data["edges"] if not e.get("evidence")])):
        out += ["", f"## {heading}", "", *(f"- {e['from']} {e['arrow']} {e['to']}: {e['label']['en']}" for e in edges)]
    out += ["", "## Other open projects", "", *(f"- {link(p)}: {p['profile']}" for p in data.get("projects", []))]
    out += ["", "## Research papers", "", *(f"- [{p['title']}]({p['arxiv']}), code: {p['url']}" for p in data["papers"])]
    out += ["", "## Creator", "", *(f"- {name}: {url}" for name, url in data["creator"].items())]
    out += ["", f"<!-- generated: edit {DATA}, then run {BUILD} -->"]
    return "\n".join(out) + "\n"


def markers(name):
    return (f"<!-- universe:{name}:start | generated: edit {DATA}, then run {BUILD} -->", f"<!-- universe:{name}:end -->")


def block_span(text, name):
    """(start, end) of what lies between the markers of a block, or None when they are not one clean pair."""
    starts = list(re.finditer(rf"^<!-- universe:{name}:start\b[^\n]*-->$", text, re.M))
    ends = list(re.finditer(rf"^<!-- universe:{name}:end -->$", text, re.M))
    if len(starts) == len(ends) == 1 and starts[0].end() < ends[0].start():
        return starts[0].start(), ends[0].end()
    return None


def render(data, page, text):
    """The page with every generated block current. Raises ValueError when its markers are broken."""
    for name, body in blocks(data, page).items():
        span = block_span(text, name)
        if not span:
            raise ValueError(f"{page}: needs exactly one pair of `universe:{name}` markers; put back "
                             f"`{markers(name)[0]}` and `{markers(name)[1]}` around the generated block")
        begin, end = markers(name)
        text = f"{text[:span[0]]}{begin}\n\n{body}\n\n{end}{text[span[1]:]}"
    return text


def build(data):
    problems = data_problems(data)
    new = {LLMS: llms(data)} if not problems else {}
    for page in PAGES if not problems else []:
        try:
            new[page] = render(data, page, read(page))
        except (ValueError, OSError) as error:
            problems.append(str(error))
    if problems:
        for p in problems:
            log(p)
        log("nothing written")
        return 1
    changed = []
    for page, text in new.items():
        path = os.path.join(ROOT, page)
        if not os.path.exists(path) or read(page) != text:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            changed.append(page)
    log(f"built {', '.join(changed)}" if changed else "nothing to build: every page is current")
    return 0


# --- check --------------------------------------------------------------------------------------

def line_of(text, index):
    return text.count("\n", 0, index) + 1


def mermaid_blocks(text):
    return [(line_of(text, m.start()), m.group(1).splitlines()) for m in re.finditer(r"^```mermaid\n(.*?)^```$", text, re.M | re.S)]


ARROW = re.compile(r"\s*(<?(?:-{2,}|-\.+-|={2,})[>ox]?)\s*(?:\|[^|]*\|)?\s*")


def flowchart(lines):
    """(edges as (from, arrow, to), ids defined with a label, problems as (line offset, text)) of a flowchart."""
    edges, defined, problems, groups = [], set(), [], 0
    pairs = {")": "(", "]": "[", "}": "{"}
    for n, line in enumerate(lines, 1):
        if line.count('"') % 2:
            problems.append((n, "unbalanced quote"))
            continue
        bare = re.sub(r'"[^"]*"', "", line)
        words = bare.split()
        if not words or words[0].startswith("%%") or words[0] in ("flowchart", "graph", "classDef", "class", "style", "linkStyle", "direction", "click"):
            continue
        if words[0] == "end":
            groups -= 1
            continue
        stack = []
        for ch in ARROW.sub(" ", bare):
            if ch in "([{":
                stack.append(ch)
            elif ch in pairs and (not stack or stack.pop() != pairs[ch]):
                stack = ["!"]
                break
        if stack:
            problems.append((n, "unbalanced bracket"))
        if words[0] == "subgraph":
            groups += 1
            defined.update(re.findall(r"subgraph\s+([\w-]+)", bare))
            continue
        pieces = ARROW.split(bare.strip())
        ends = [[re.match(r"[\w-]*", p.strip()).group() for p in piece.split("&")] for piece in pieces[::2]]
        defined.update(re.findall(r"([\w-]+)\s*[\[({]", ARROW.sub(" ", bare)))
        for left, sign, right in zip(ends, pieces[1::2], ends[1:]):
            edges += [(a, sign, b, n) for a in left for b in right]
    if groups:
        problems.append((len(lines), "subgraph without its end"))
    for a, _, b, n in edges:
        problems += [(n, f"edge to undefined node {end or '(empty)'}") for end in (a, b) if end not in defined]
    return [e[:3] for e in edges], defined, problems


def links(text):
    """Every web address on a page, then its relative links."""
    found = [u.rstrip(".,;:") for u in URL.findall(text)]
    for a, b in re.findall(r"\]\(([^)\s]+)\)|(?:src|href)=\"([^\"]+)\"", text):
        if not (a or b).startswith("http"):
            found.append(a or b)
    return found


def hub_shape(text):
    """What both hub READMEs must share, as (name of the part, value, how to say it)."""
    plain = re.sub(r"^```.*?^```$", "", text, flags=re.M | re.S)
    heads = re.findall(r"^(#{2,}) (.*)$", plain, re.M)
    flow = re.findall(r"^### (\d+)\.", plain, re.M)
    urls = collections.Counter(u for u in links(text) if not re.fullmatch(r"README(\.ko)?\.md", u))
    charts = [(sorted(d), e) for e, d, _ in (flowchart(lines) for _, lines in mermaid_blocks(text))]
    return {"sections": [h for h, _ in heads], "workflows": flow, "links": urls, "diagrams": charts,
            "`🔒 Private` marks": plain.count("🔒 Private"), "`Public Repo` links": plain.count("[Public Repo ↗]")}


def check(data):
    problems = data_problems(data)
    if problems:
        return problems
    texts = {}
    for page in [*PAGES, LLMS]:
        try:
            texts[page] = read(page)
        except OSError:
            problems.append(f"{page}: missing; restore it or run {BUILD}")

    # Generated blocks are current.
    for page in (p for p in PAGES if p in texts):
        try:
            want = render(data, page, texts[page])
        except ValueError as error:
            problems.append(str(error))
            continue
        for name in blocks(data, page):
            a, b = block_span(texts[page], name), block_span(want, name)
            old, new = texts[page][slice(*a)].splitlines(), want[slice(*b)].splitlines()
            if old != new:
                off = next((i for i, (x, y) in enumerate(zip(old, new)) if x != y), min(len(old), len(new)))
                problems.append(f"{page}:{line_of(texts[page], a[0]) + off}: the generated block `{name}` differs from {DATA}; "
                                f"edit the data if the page is right, then run {BUILD}")
    if LLMS in texts and texts[LLMS] != llms(data):
        problems.append(f"{LLMS}: differs from {DATA}; run {BUILD}")

    # Both hub READMEs say the same.
    if all(p in texts for p in HUBS):
        en, ko = (hub_shape(texts[p]) for p in HUBS)
        for part in en:
            if en[part] == ko[part]:
                continue
            if part == "links":
                detail = "; ".join(f"{side} lacks {', '.join(sorted(gone))}" for side, gone in
                                   (("README.ko.md", en[part] - ko[part]), ("README.md", ko[part] - en[part])) if gone)
            elif part == "diagrams":
                detail = "nodes or arrows differ"
            else:
                detail = f"README.md has {en[part] if isinstance(en[part], int) else len(en[part])}, " \
                         f"README.ko.md {ko[part] if isinstance(ko[part], int) else len(ko[part])}"
            problems.append(f"README.ko.md: {part} differ from README.md ({detail}); make both pages match")
        for page in HUBS:
            flows = dict(re.findall(r"^### (\d+)\.(.*?)(?=^#{2,3} |\Z)", texts[page], re.M | re.S))
            for s in data["services"]:
                problems += [f"{page}: workflow {n} does not name {s['id']}; add it or change `workflows` in {DATA}"
                             for n in s.get("workflows", []) if not re.search(rf"(?<![\w-]){re.escape(s['id'])}(?![\w-])", flows.get(str(n), ""))]

    public, private = repos(data)
    own = {"yuniverse", owner(data)}
    known = {n.lower() for n in public} | own
    hidden = {n.lower() for n in private}
    papers = {p["arxiv"] for p in data["papers"]}
    creator = data["creator"]
    hosts = {"scholar.google.com": creator["Google Scholar"], "linkedin.com": creator["LinkedIn"]}
    for page, text in texts.items():
        for start, lines in mermaid_blocks(text):
            problems += [f"{page}:{start + n}: mermaid {what}; fix the diagram" for n, what in flowchart(lines)[2]]
        seen = list(dict.fromkeys(links(text)))
        for url in seen:
            where = f"{page}:{line_of(text, text.index(url))}"
            repo = repo_name(data, url).lower()
            if repo in hidden:
                problems.append(f"{where}: links the private repo {repo}; remove the link and keep 🔒 Private")
            elif repo and repo not in known:
                problems.append(f"{where}: links {url}, a repo that is not in {DATA}; fix the link or add the repo there")
            for host, right in hosts.items():
                if re.match(rf"https?://(?:[\w-]+\.)?{re.escape(host)}/", url) and url != right:
                    problems.append(f"{where}: {url} is not the creator link; use {right}")
            if re.match(r"https?://(?:www\.)?arxiv\.org/", url) and url not in papers:
                problems.append(f"{where}: {url} is not a paper in {DATA}; fix the arXiv id")
            path = own_file(data, url)
            if page in HUBS and not path and not url.startswith(("http", "#", "mailto:")):
                path = url.split("#")[0]
            if path and not os.path.exists(os.path.join(ROOT, path)):
                problems.append(f"{where}: {path} does not exist in this repo; restore the file or fix the link")
        if page != PRECONQUER:
            problems += [f"{page}: the {name} link is missing; add {url}" for name, url in creator.items()
                         if url not in seen and (page, name) != (PROFILE, "GitHub")]  # that page is the GitHub profile
        for s in data["services"]:
            problems += [f"{page}: uses the old name {old}; write {s['id']}" for old in s.get("formerly", [])
                         if re.search(rf"(?<![\w-]){re.escape(old)}(?![\w-])", text)]
    for page, text in [*texts.items(), (DATA, read(DATA))]:
        for what, pattern in (("a secret-like token", SECRETS), ("an email address", EMAIL), ("a local home path", LOCAL_PATH)):
            problems += [f"{page}:{line_of(text, m.start())}: {what}; remove it" for m in pattern.finditer(text)]
    return problems


def own_file(data, url):
    """The path in this repo that a public URL of the hub serves, or ''."""
    raw = data["hub"].replace("https://github.com/", "https://raw.githubusercontent.com/") + "/main/"
    for base in (raw, data["hub"] + "/blob/main/"):
        if url.startswith(base):
            return re.split(r"[?#]", url[len(base):])[0]
    return ""


# --- audit --------------------------------------------------------------------------------------

def gone(error):
    return bool(re.search(r"HTTP (?:404|410)\b", error))


def audit_repo(data, name, item):
    """(faults, warnings) of a public member repo."""
    path, where = f"repos/{owner(data)}/{name}", f"{owner(data)}/{name}"
    code, out, err = gh("api", path)
    if code != 0:
        text = f"{where}: {(err or out).strip()[:200]}"
        return ([f"{text}; fix or remove it in {DATA}"], []) if gone(err) else ([], [text])
    info = json.loads(out)
    if info.get("visibility") != "public":
        return [f"{where}: is {info.get('visibility')} on GitHub; mark it private in {DATA}"], []
    faults, warnings = [], []
    if "yuniverse" not in (info.get("topics") or []):
        faults.append(f"{where}: has no `yuniverse` topic; add it on GitHub")
    homepage = item.get("homepage", data.get("homepage"))
    if (info.get("homepage") or "").rstrip("/") != (homepage or "").rstrip("/"):
        warnings.append(f"{where}: homepage is {info.get('homepage')!r}, expected {homepage}")
    code, readme, err = gh("api", f"{path}/readme", "-H", "Accept: application/vnd.github.raw")
    if code != 0:
        (faults if gone(err) else warnings).append(f"{where}: README could not be read: {(err or readme).strip()[:200]}")
        return faults, warnings
    banner = data["hub"].replace("https://github.com/", "https://raw.githubusercontent.com/") + "/main/assets/yuniverse-banner.svg"
    block = re.search(r"<!-- yuniverse:start -->(.*?)<!-- yuniverse:end -->", readme, re.S)
    if not block or data["hub"] not in block.group(1) or banner not in block.group(1):
        faults.append(f"{where}: README has no Yuniverse banner block; run scripts/add-yuniverse-icon.sh on it")
    faults += [f"{where}: README no longer contains the {quote}; update {DATA}" for quote in missing_quotes(data, name, readme)]
    return faults, warnings


def audit_private(data, name):
    code, out, err = gh("api", f"repos/{owner(data)}/{name}", "--jq", ".visibility")
    if code == 0 and out.strip() == "public":
        return [f"{owner(data)}/{name}: is public on GitHub; mark it public in {DATA}"], []
    return [], [] if code == 0 or gone(err) else [f"{owner(data)}/{name}: {err.strip()[:200]}"]


def audit_link(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; link-check)"})
    try:
        with urllib.request.urlopen(request, timeout=15):
            return [], []
    except urllib.error.HTTPError as error:
        text = f"{url}: HTTP {error.code}"
        return ([f"{text}; fix the link"], []) if error.code in (404, 410) else ([], [text])
    except Exception as error:  # a timeout, DNS or TLS failure says nothing about the page
        return [], [f"{url}: {error}"]


def audit(data):
    public, private = repos(data)
    urls = set()
    for page in [*PAGES, LLMS]:
        for url in links(read(page)):
            url = url.split("#")[0].replace("&amp;", "&")
            # Member repos are asked through gh, and files of this repo are checked offline.
            if url.startswith("http") and not repo_name(data, url) and not own_file(data, url):
                urls.add(url)
    with concurrent.futures.ThreadPoolExecutor(12) as pool:
        jobs = [pool.submit(audit_repo, data, name, item) for name, item in public.items()]
        jobs += [pool.submit(audit_private, data, name) for name in private]
        jobs += [pool.submit(audit_link, url) for url in sorted(urls)]
        results = [job.result() for job in jobs]
    for _, warnings in results:
        for w in warnings:
            log(f"warning: {w}")
    log(f"audited {len(public)} public repos, {len(private)} private services, {len(urls)} outside links")
    return [f for faults, _ in results for f in faults]


def main(argv):
    command = argv[1] if len(argv) == 2 else ""
    if command not in ("build", "check", "audit"):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        data = load()
    except (OSError, ValueError) as error:
        log(f"{DATA}: cannot be read ({error}); fix the file")
        return 1
    try:
        if command == "build":
            return build(data)
        problems = check(data) if command == "check" else audit(data)
    except KeyError as error:
        log(f"{DATA}: an entry has no {error} field; add it")
        return 1
    for p in problems:
        log(p)
    log(f"{command}: {len(problems)} problem(s)" if problems else f"{command}: ok")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
