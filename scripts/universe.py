#!/usr/bin/env python3
"""Build and check the Yuniverse pages from data/universe.json, the only place facts about services live.

Usage:
  scripts/universe.py build   # write the generated blocks of the four pages, llms.txt, and data/catalog.json
  scripts/universe.py check   # offline: one line per problem on the pages or data, exit 1 when there is any
  scripts/universe.py audit   # online: the data still matches GitHub, the member READMEs, npm/PyPI and the web
  scripts/universe.py jobs [--current]
                              # proved paths, one `a -> b -> c` a line (2 to 4 services, none repeated).
                              # --current keeps a path only when every start is a link or was tried at the
                              # head in data/repo-state.json, and every recipe on the path was tried there too
  scripts/universe.py plan <from> <to> [--current] [--all] [--json]
  scripts/universe.py plan --service <id> [--current] [--json]
                              # execution plan for the shortest proved path of any length (or all <=4-hop paths
                              # with --all); --current also drops a path whose plan runs a recipe tried at an
                              # older commit than the head in data/repo-state.json
  scripts/universe.py doctor [--json]
                              # check local runtimes and count runnable services, recipes, and proved jobs;
                              # a service runs only when its start command's first program is on PATH
  scripts/universe.py find <word ...> [--json]
                              # offline: what does the job these words name (English or Korean), best first: a request to
                              # an agent that ran, a service, or a tool of the MCP servers here, with its start command,
                              # whether a recipe called it for real, and the shortest request that did. A verb a service
                              # is known by takes any object: `draw a cat` answers a request with a cat in its blank.
                              # Exit 1 and one line when nothing here does it
  scripts/universe.py find --batch --json <request> ...
  scripts/universe.py find --batch --json --stdin
                              # search 1 to 20 quoted arguments or 1 to 20,000 strings in a UTF-8 JSON array
                              # on stdin (12,500,000 bytes max). Use -- before arguments starting with a hyphen.
  scripts/universe.py find --batch --json --ndjson < requests.ndjson
                              # one UTF-8 JSON string per line, 1 to 2,000,000 requests. Including line endings,
                              # max 6,100 bytes per line and 125,000,000 bytes total. Uses a private temporary file.
                              # All batches search offline after validation. Each request must be nonblank,
                              # up to 500 characters without controls or line breaks. The output is a UTF-8 JSON array
                              # that preserves order and duplicates (found or no_match). A valid batch exits 0.
                              # Invalid input or temporary storage failure exits 2 with empty stdout.
  scripts/universe.py try [--quick] [--no-record] [--unsafe] [name ...]
                              # run the start commands and recipes for real, up to 4 at once, in a throwaway folder.
                              # On macOS sandbox-exec lets them write in that folder only, and keeps your home (but for
                              # reading its toolchains), clipboard, keychain, screen and local ports out of reach. On
                              # Linux bwrap does this for files, processes and the desktop's sockets, checked on Ubuntu
                              # 24.04 by tests/check_linux.sh. Local ports stay in reach there: bwrap could only close
                              # them with the whole network, which the downloads need. Without either, as on Windows or
                              # where AppArmor denies bwrap its namespace, nothing runs and try fails, unless you say
                              # --unsafe: then the commands can reach your files
  scripts/universe.py ask [--agent claude|codex] [--no-record | --keep] [--runs N] [name ...]
                              # give the published requests to a real agent (Claude Code or Codex, signed in as you) and
                              # look at what it made. It uses your plan, with Claude about 0.05 to 0.40 dollars a run, so
                              # nothing else starts it: not check, audit or a routine. A request that the agent did as it is
                              # now is not asked again, unless --runs says how often. --keep saves the pictures of the runs
                              # that were ok in assets/made

To add or change a service, edit data/universe.json and run build. Text outside the
`<!-- universe:<block>:start ... -->` / `<!-- universe:<block>:end -->` markers is written by hand and kept.
An edge is drawn solid when it has `evidence` (text quoted from the README of a member `repo`, or from the
Preconquer `page` here) or a `recipe` that passed `try`; any other edge is dotted.
`start.readme` holds the text of the member README where our command differs from it on purpose.
`flows` are the Connected Workflows of the hub READMEs: each step names the edges it uses ("from -> to"), and
only those are drawn. A step that uses an edge with no evidence and no passing recipe ends with "not run yet"
(한글 "아직 실행으로 확인하지 않음"); the step sentence in the data stays as it is. `jobs` lists every simple
path of those proved edges, and llms.txt has them all. The hub READMEs show a table of the requests (`ask` of a
recipe) that an agent did, whose tools ran at the recorded heads, 10 at most and those to fill in first, and name the repos tried at an older commit. In every
mermaid diagram of the four pages, an arrow between two services must be an edge of the data with its direction
and kind, solid when proved and dotted otherwise; `check` names the line if not.

A start command or recipe goes public only after `try` ran it: a pass is kept in data/tried.json, and `check`
fails while the text on the pages has none. `try` beside a command says how to run it (default: the command):
  needs    programs that must be on this computer, else the item is skipped
  after    items to run first; they share one work folder and one HOME, and items that do not need each other run
           at the same time (those that use the hub, meta-agentic-mcp, one after another)
  run      shell lines; each must end with status 0
  mcp      a server to start over stdio; it must list at least one tool
  calls    MCP tool calls to make there: tool, arguments, `expect`, text the answer must contain, and `take`, a
           regular expression that must match the answer; what its named groups (?P<name>...) find is put where
           later arguments and `expect` say ${name}, so a value goes from tool to tool. ${file:name} is the text of a work file
  creates  files that must be there afterwards (~ is the throwaway HOME)
  slow     left out by --quick
An item that fails only because it ran out of time (the limit here, or the hub's "timed out after Nms") runs once more,
alone, after the others, from the line it stopped at, and its log line then says `second try`. No other failure repeats.
Results are logged in the order of the data. The tools each server lists go to data/tools.json, which `find` reads;
`check` fails when it is missing or when a recipe calls a tool that is not in it. `doctor` counts the tools called for real.
A pass says what ran: `ran` is the sha256 of the item's run, mcp, calls, creates and needs and of the items it runs after.
Change or remove any of that and `check` names the `try` line to run again; a pass without `ran` counts for nothing. The
last call of a recipe needs an `expect` or a `take`. `packages` holds the version npx really ran, read from its cache: the
npm package of the hub can be older than the newest commit of its repo, which `commits` holds. Each repo's commit is read
once before and once after. An item whose repo changed meanwhile is not recorded and has to run again (exit 1).
`/path/to/` stands for the work folder. A run that was ended by force leaves its folder: the next one
removes those of ours that nothing changed for a day and no process uses. Rust is built without optimizing, which only makes the build faster. --no-record leaves both files alone; a failure drops the old pass.
`try` warns `contract: ...` when a server no longer lists a tool of data/tools.json, or changed its description or its
arguments, and fails an item whose server hides invisible characters in what it says of a tool.

A request (`ask`) is published when an agent did it. Beside it a recipe has:
  goal     what has to be there afterwards. No model judges it, and what the agent says it did counts for nothing:
             uses   servers of the hub, or server.tool, that must have worked for it (default: those of `services`)
             files  files a server saved, not the agent itself: kind (png, svg, gif, mp4, mid, wav, md), and if it matters
                    name, many, colors, square, clear (a transparent background), shapes, frames, parts, notes, seconds (least and
                    most), holds. A blank picture, a still GIF or a silent WAV is none
             state  calls to the same hub after the agent has left, each with `expect` or `take`, as in `calls`
             says   what its answer has to hold: a text, or a list of which one is enough
  given    files that lie in the agent's work folder: {path: text}
  fill     for a request with one {blank} in each language: at least three of {lang, value, and more of a goal}
`ask` sets up the servers once, as `try` does, and gives each agent a HOME, a hub daemon and a work folder of its own, with
the requests in `after` already done there by their `calls`. The hub and its servers run in the isolation of `try`; without
one nothing is asked. The agent gets the text alone and the hub's tools, and may read and write files in its work folder: no
shell, web, other agents or schedules, and `agentic_manage` only where `uses` names it. It has 5 minutes and one dollar.
Codex gets the same, and its result is judged by the same code. Its home is an empty folder with a copy of your sign-in that
cannot renew itself, so your AGENTS.md, config.toml, rules, memories and skills stay out, and so does its image generator.
data/asked.json keeps every run of a request as it is now, by agent, failed ones too. It counts as done when the last runs, one in each
language or one with each `fill`, were all ok. `ran` is the sha256 of the request, its goal, fill, given and what sets up
its servers: change any of that and `check` names the `ask` line to run again. A run in which the agent could not work (not
signed in, a usage limit) is not recorded. A recipe without a goal, as one that needs a shell, is not in the table. What is
published goes by Claude's runs; the table names Codex beside it where Codex did it by the same measure.
`made` lists the archived pictures, `file` in assets/made and `alt`. Each is the very file an agent saved:
`ask --keep` notes its sha256 with the run, and `check` fails when a file, or the request it came from, is another one.

What passes with --no-record is noted in yuniverse-verified.json in the .git folder, which all worktrees share, and what
fails is taken out. Only `audit` reads it: it fails when a published item last passed, by either record, more than 14
days ago (the weekly run stopped). The pages and `check` go by data/tried.json alone.
scripts/yuniverse-repos.py report ends with the `try` line for the items of the repos that changed.
A quote (start command, link or evidence) gone from a member README only warns when the README at the head
recorded in data/repo-state.json still had it and a commit of the last 3 days removed it: the daily repo watch
has not reported it yet. Gone at the recorded head, or removed earlier, it fails, whatever else changed lately.
Either way audit prints `suggest: <text>`, the sentence of the current README most like the lost quote.

Optional fields: find (English and Korean words `find` knows a service or a request by: only what its README or product page says it does),
does (the jobs `find` takes from a service whatever they are about: `act`, its verbs, `to`, the things they go with when not
anything will do, `with`, words of which one has to be there too, `ask`, the request that does it, `takes`, whether its blank
gets the whole object, the style before the noun or what it is for, and `new` for a verb that, with "the" or "my", is about a thing that is there already),
catalog_order and preconquer_order (smaller first, none last), homepage, formerly
(old names that must not come back), workflows (the hub workflows that must name the service), url of a private
service (its website, never its repo), app_store (https://apps.apple.com/app/<slug>/id<number>, no country code), and
app_store_developer at the top (audit fails on an app of that account that no service links).
Environment: YUNIVERSE_GH (gh binary), YUNIVERSE_ROOT (repo folder), YUNIVERSE_TRY_LIMIT (seconds a command may
run), YUNIVERSE_NPM and YUNIVERSE_PYPI (registry addresses), YUNIVERSE_TODAY (the day `audit` counts from, YYYY-MM-DD),
YUNIVERSE_STATE (the repo watch state file, default data/repo-state.json), YUNIVERSE_APP_STORE (the App Store lookup
address, default https://itunes.apple.com), YUNIVERSE_REAL_HOME (the home folder `try` keeps commands out of),
YUNIVERSE_PLATFORM (the system `try` picks its isolation for, default this one; for tests), YUNIVERSE_CLAUDE and
YUNIVERSE_CODEX (their binaries), YUNIVERSE_TMP (where the throwaway folders go, default /tmp), YUNIVERSE_ASK_LIMIT (seconds an agent has) and YUNIVERSE_ASK_LOGS (a folder that keeps what each agent did).
"""
import base64
import collections
import concurrent.futures
import contextlib
import copy
import datetime
import difflib
import fnmatch
import functools
import hashlib
import html
import ipaddress
import json
import math
import os
import re
import shlex
import shutil
import signal
import struct
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree
import zlib

try:
    import pwd
except ImportError:  # Windows
    pwd = None

ROOT = os.environ.get("YUNIVERSE_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# A routine may run with a bare PATH, so look where gh is usually installed too.
GH = os.environ.get("YUNIVERSE_GH") or shutil.which("gh") or next(
    (p for p in ("/opt/homebrew/bin/gh", "/usr/local/bin/gh", "/usr/bin/gh") if os.path.exists(p)), "gh")
DATA, TRIED, ASKED, CATALOG, TOOLS = "data/universe.json", "data/tried.json", "data/asked.json", "data/catalog.json", "data/tools.json"
VERIFIED = "yuniverse-verified.json"  # in the .git folder: what passed without being recorded
# The heads the repo watch (scripts/yuniverse-repos.py) recorded last; relative to ROOT unless absolute.
STATE = os.environ.get("YUNIVERSE_STATE") or "data/repo-state.json"
REPORT = "python3 scripts/yuniverse-repos.py report"
BUILD = "python3 scripts/universe.py build"
TRY = "python3 -I scripts/universe.py try"
ASK = "python3 -I scripts/universe.py ask"
HUBS = {"README.md": "en", "README.ko.md": "ko"}
PROFILE, PRECONQUER, LLMS = "profile/README.md", "profile/preconquer/README.md", "llms.txt"
PAGES = [*HUBS, PROFILE, PRECONQUER]
LANGS = ("en", "ko")
RUNTIMES = ("git", "node", "npx", "python3", "uv", "uvx", "cargo", "lake", "gh")
TRUSTED_HOSTS = (
    "github.com",
    "raw.githubusercontent.com",
    "goyodrive.com",
    "scholar.google.com",
    "linkedin.com",
    "arxiv.org",
    "apps.apple.com",
    "img.shields.io",
    "gogoymh.github.io",
    "goyo-drive.github.io",
    "scholarmonster.com",
    "sentencemonster.com",
)
APP_STORE = re.compile(r"https://apps\.apple\.com/app/[a-z0-9]+(?:-[a-z0-9]+)*/id(\d+)")  # no country code: each visitor's own store
SEP = " \u00b7 "  # between the links of one cell, as the map nodes already join their parts
LAST = 10**6
STALE_DAYS = 14  # two weekly runs missed
JOBS_SHOWN = 10  # requests a page lists; `find` has the others
MADE = "assets/made"  # pictures agents made, exactly as they saved them
MADE_EACH, MADE_ALL = 300_000, 1_000_000  # bytes
LLMS_LIMIT = 15000  # characters of llms.txt, so that an agent reads it whole
PENDING_DAYS = 3  # how long a README change may wait for the daily repo watch before audit fails on it
TEXT = {
    "en": {
        "legend": "Solid links are documented in a project's README or passed a real run. Dotted links are combinations you set up yourself.",
        "trilogy": "| | Project | What it does | Passes on |",
        "tasks": "| I want to | Project | Start with |",
        "catalog": "| Constellation | Service | Role | Get it |",
        "count": "## The {c} Constellations & {s} Services",
        "recipes": "Commands for {names}",
        "before": "Run `{hub}` once, set up each tool you want with its Quick start, then add it to the hub. "
                  "Replace `/path/to` with the folder you cloned into.",
        "ask": "Then ask your agent: \"{ask}\"",
        "not_run": "not run yet",
        "jobs": "| Ask your agent | Tools it uses | Done by | Last run |",
        "jobs_intro": "The agents named in each row ({agents}) did the request twice in a row or more through `meta-agentic-mcp`, at least once in Korean, "
                      "and a script checked the result. Put your own words in place of the ones in {{braces}}.",
        "jobs_none": "No agent has done a request at the latest commit of every tool it uses.",
        "jobs_paths": "Each link of {n} more paths is proved on its own, not the path as a whole: `python3 scripts/universe.py jobs` or [llms.txt](llms.txt) lists them.",
        "jobs_find": "Find a request, a service or one of {n} tools for a job: `python3 scripts/universe.py find preview merge`.",
        "jobs_more": "An agent did {more} more the same way. Find a request to paste, a service or one of {n} tools for a job with "
                     "`python3 scripts/universe.py find preview merge`. It says so when nothing here does the job.",
        "jobs_batch": "Search offline with `python3 scripts/universe.py find --batch --json 'draw a cat' '레이어를 합치기'` (1–20 requests). "
                      "Nonblank, up to 500 characters each, no controls or line breaks.\n\n"
                      "- `find --batch --json --stdin` reads a UTF-8 JSON array of 1–20,000 strings (12,500,000 bytes max).\n"
                      "- `find --batch --json --ndjson` reads one UTF-8 JSON string per line "
                      "(1–2,000,000 lines, 6,100 bytes each, 125,000,000 total including line endings).\n\n"
                      "Output is a UTF-8 JSON array in input order with duplicates. Rows have `query`, `status` (`found` or `no_match`) and `results`. "
                      "Success exits 0. Bad input or temporary storage failure exits 2 with empty stdout. "
                      "Batches cache 4,096 queries and use past runs without running requests or checking HEAD. "
                      "Tools have `ask: null`. Requests suggest an `ask`.",
        "jobs_older": "Tried at an older commit, so not listed: ",
        "jobs_moved": "{repo} (tried `{tried}`, now `{head}`)",
        "jobs_no_head": "not recorded",
    },
    "ko": {
        "legend": "실선은 프로젝트 README에 적혀 있거나 실제로 실행해 확인한 연결이고, 점선은 직접 설정해서 쓰는 조합입니다.",
        "trilogy": "| | 프로젝트 | 하는 일 | 넘겨주는 것 |",
        "tasks": "| 하려는 일 | 프로젝트 | 시작 |",
        "catalog": "| 영역 (Constellation) | 서비스 | 역할 | 바로가기 |",
        "count": "## {c}개 영역(성좌)과 {s}개 서비스",
        "recipes": "{names} 연결 명령",
        "before": "먼저 `{hub}`을 한 번 실행하고, 쓰려는 도구를 각 README의 Quick start대로 준비한 다음 허브에 추가하세요. "
                  "`/path/to`는 레포를 클론한 폴더로 바꿔 주세요.",
        "ask": "이제 에이전트에게 이렇게 부탁해 보세요. \"{ask}\"",
        "not_run": "아직 실행으로 확인하지 않음",
        "jobs": "| 에이전트에게 부탁할 말 | 쓰는 도구 | 해낸 에이전트 | 마지막 실행일 |",
        "jobs_intro": "줄마다 적힌 에이전트({agents})가 `meta-agentic-mcp`를 거쳐 그 부탁을 두 번 이상 연달아 해냈고, 그중 한 번 이상은 한국어로 부탁했습니다. 결과는 스크립트로 "
                      "확인했습니다. {{중괄호}} 안의 말은 원하는 내용으로 바꿔 쓰세요.",
        "jobs_none": "쓰는 도구가 모두 최신 커밋일 때 에이전트가 해낸 부탁이 아직 없습니다.",
        "jobs_paths": "이음마다 따로 확인한 경로는 {n}개입니다. 경로 전체를 한 번에 실행한 것은 아니며, `python3 scripts/universe.py jobs`나 [llms.txt](llms.txt)에서 볼 수 있습니다.",
        "jobs_find": "할 일을 `python3 scripts/universe.py find 병합 미리`처럼 적으면 맞는 요청과 서비스, 도구 {n}개 중 하나를 찾아 줍니다.",
        "jobs_more": "에이전트가 같은 방식으로 해낸 부탁이 {more}개 더 있습니다. 할 일을 `python3 scripts/universe.py find 병합 미리`처럼 적으면 "
                     "붙여 넣을 부탁 문장과 서비스, 도구 {n}개 중 맞는 것을 찾아 주고, 할 수 있는 것이 없으면 없다고 답합니다.",
        "jobs_batch": "`python3 scripts/universe.py find --batch --json 'draw a cat' '레이어를 합치기'`로 오프라인에서 일괄 검색할 수 있습니다. "
                      "요청을 하나씩 따옴표로 감싸 1~20개를 입력하세요. 요청당 최대 500자이며 빈 요청과 줄바꿈, 제어 문자는 허용하지 않습니다. "
                      "요청 1~20,000개를 UTF-8 JSON 문자열 배열로 저장한 뒤 `python3 scripts/universe.py find --batch --json --stdin < requests.json`으로 검색하세요. "
                      "파일 크기는 최대 12,500,000바이트입니다.\n\n"
                      "요청 1~2,000,000개를 검색하려면 UTF-8 JSON 문자열을 한 줄에 하나씩 저장하고 "
                      "`python3 scripts/universe.py find --batch --json --ndjson < requests.ndjson`을 실행하세요. "
                      "줄바꿈을 포함해 한 줄은 최대 6,100바이트, 전체는 최대 125,000,000바이트입니다. "
                      "검색 전에 모든 요청을 검사하고 비공개 임시 파일에 저장합니다. 검색이 끝나면 파일을 삭제합니다.\n\n"
                      "일괄 검색마다 최근 요청 4,096개까지 결과를 재사용합니다. "
                      "결과는 입력 순서와 중복을 유지한 UTF-8 JSON 배열로 출력합니다. 각 항목에는 `query`, `status`(`found` 또는 `no_match`), `results`가 들어 있습니다. "
                      "결과가 없는 요청이 있어도 종료 코드는 0입니다. 입력이 잘못됐거나 임시 저장에 실패하면 표준 출력 없이 종료 코드 2를 반환합니다. "
                      "도구 항목의 `ask`는 `null`이고 요청 항목의 `ask`는 제안입니다. 근거는 이전 실행의 기록입니다. "
                      "검색은 로컬 기록만 읽으며 입력한 요청을 실행하거나 현재 HEAD에서 검증하지 않습니다.",
        "jobs_older": "예전 커밋에서 실행해 목록에서 뺀 도구: ",
        "jobs_moved": "{repo} (실행 `{tried}`, 현재 `{head}`)",
        "jobs_no_head": "기록 없음",
    },
}
SECRETS = re.compile(
    r"gh[pousr]_\w{20,}|github_pat_\w{20,}|\bsk-[\w-]{20,}|\b(?:AKIA|ASIA)[0-9A-Z]{16}\b|\bAIza[\w-]{30,}"
    r"|\bxox[abprs]-[\w-]{10,}|\bnpm_\w{30,}|\bglpat-[\w-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----")
EMAIL = re.compile(r"\b(?!git@)[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b")
LOCAL_PATH = re.compile(r"(?:/Users|/home)/[\w.-]+|\b[A-Za-z]:\\Users\\")
PHONE = re.compile(r"(?<![\w.+/=-])(?:\+\d{1,3}(?:[ .()-]{0,2}\d){7,12}|01[016789][ .-]?\d{3,4}[ .-]?\d{4}"
                   r"|0\d{1,2}-\d{3,4}-\d{4}|\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4})(?![\w-])")
# Characters a reader cannot see: control, zero-width, bidi, filler and tag characters.
INVISIBLE = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f\u00ad\u034f\u061c\u115f\u1160\u17b4\u17b5\u180b-\u180e\u200b-\u200f"
                       "\u2028-\u202e\u2060-\u206f\u3164\ufeff\uffa0\ufff9-\ufffb\U000e0000-\U000e007f]")
BAD_SVG = re.compile(r"""<(?:\w+:)?(?:script|foreignObject|iframe|embed|object)\b|\son\w+\s*=|@import|<!ENTITY"""
                     r"""|\b(?:href|src)\s*=\s*["']?(?!["'#]|data:image/)|url\(\s*["']?(?!["'#]|data:image/)""", re.I)
URL = re.compile(r"https?://(?:\[[0-9A-Fa-f:.%]+\][^\s<>\"'`)\]|]*|[^\s<>\"'`)\]|]+)")
GIT_USE = re.compile(r"\bgit\b|git\+https?://|--git\b")
CMD_INJECTION = re.compile(r"[|`\n]|\$\(")


def log(message):
    print(f"[yuniverse-hub] {message}", file=sys.stderr)


def gh(*args):
    run = subprocess.run([GH, *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return run.returncode, run.stdout, run.stderr


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8", newline="") as f:
        return f.read()


# --- data ---------------------------------------------------------------------------------------

@functools.lru_cache(maxsize=None)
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


def quotes_missing(data, repo, readme):
    """(label, quoted text, the repo a replacement should link to) of what the data quotes from this repo's README
    that the README does not contain."""
    quotes = []
    start = repos(data)[0].get(repo, {}).get("start") or {}
    for key in ("command", "link"):
        if start.get(key) and start[key] not in readme:  # a README that caught up with ours is fine
            quotes.append((f"start {key}", start.get("readme", start[key]), repo))
    for edge in data.get("edges", []):
        if (edge.get("evidence") or {}).get("repo") == repo:
            other = edge["to"] if edge["from"] == repo else edge["from"]
            quotes.append((f"evidence for {edge['from']} {edge['arrow']} {edge['to']}", edge["evidence"]["text"], other))
    return [(f"{kind}: {text}", text, other) for kind, text, other in quotes if text not in readme]


def missing_quotes(data, repo, readme):
    """What the data quotes from this repo's README that the README no longer contains."""
    return [label for label, _, _ in quotes_missing(data, repo, readme)]


def suggest_quote(data, old, readme, linked=""):
    """The sentence or line of the README most like a quote it lost, or '': a paragraph that links the repo
    the quote is about counts for more, so a rewritten sentence about the same repo is found."""
    link = f"github.com/{owner(data)}/{linked}" if linked else ""
    best, best_score = "", 0.0
    for paragraph in re.split(r"\n\s*\n", readme):
        linked_here = bool(link) and link in paragraph
        for line in paragraph.splitlines():
            for piece in {line.strip(), *re.split(r"(?<=[.!?])\s+(?=[A-Z*`\[])", line.strip())}:
                piece = re.sub(r"^(?:[>*+-]\s+|#+\s+)+", "", piece).strip()
                if len(piece) < 12:
                    continue
                matcher = difflib.SequenceMatcher(None, old, piece, autojunk=False)
                if matcher.real_quick_ratio() + 0.3 < best_score:
                    continue
                score = matcher.ratio() + (0.3 if linked_here and link in piece else 0.15 if linked_here else 0)
                if score > best_score:
                    best, best_score = piece, score
    return best if best_score >= 0.4 else ""


@functools.lru_cache(maxsize=None)
def tried():
    """The recorded passes by item name; empty when there is no readable object record."""
    try:
        parsed = json.loads(read(TRIED))
    except (OSError, ValueError):
        return {}
    return parsed if isinstance(parsed, dict) else {}


def items(data):
    """Everything `try` runs: the start commands, then the recipes. `text` is what the pages show of it."""
    out = [{"id": s["id"], "text": s["start"]["command"], "services": [s["id"]], "shown": True, **s["start"].get("try", {})}
           for s in data["services"] if (s.get("start") or {}).get("command")]
    return out + [{"id": r["id"], "text": r.get("command") or r["ask"]["en"], "services": r["services"],
                   "shown": r.get("shown", True), **r.get("try", {})} for r in data.get("recipes", [])]


def lines_of(item):
    return item.get("run", [] if item.get("mcp") else [item["text"]])


def digest(value):
    """The sha256 of a value written as JSON in one way only, so that the order of keys and the spacing say nothing."""
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8", "surrogatepass")).hexdigest()


def fingerprints(data):
    """{item: the digest of all that `try` runs and checks for it, and of the items that run before it}."""
    out = {}
    for item in items(data):
        out[item["id"]] = digest({"run": lines_of(item), "mcp": item.get("mcp", ""), "calls": item.get("calls", []),
                                  "creates": item.get("creates", []), "needs": item.get("needs", []),
                                  "after": [out.get(name, name) for name in item.get("after", [])]})
    return out


PUBLISHED = [None, {}]  # the data asked about last and its {item: (text, fingerprint)}: a command asks hundreds of times


def ran_as(data, name, record):
    """True when this record is a pass of what the data says now: the text the pages show and all that runs behind it.
    Every question whether an item passed ends here."""
    if PUBLISHED[0] is not data:
        prints = fingerprints(data)
        PUBLISHED[:] = data, {i["id"]: (i["text"], prints[i["id"]]) for i in items(data)}
    return isinstance(record, dict) and (record.get("command"), record.get("ran")) == PUBLISHED[1].get(name)


def passed(data, name):
    """True when this item passed as it is now."""
    return ran_as(data, name, tried().get(name))


def proved(data, edge):
    return bool(edge.get("evidence") or (edge.get("recipe") and passed(data, edge["recipe"])))


def edge_of(data, ref):
    """The edge a flow step names as "from -> to" or "from <-> to", or None."""
    found = re.fullmatch(r"\s*([\w.-]+)\s+(->|<->)\s+([\w.-]+)\s*", ref) if isinstance(ref, str) else None
    return next((e for e in data["edges"] if found and (e["from"], e["arrow"], e["to"]) == found.groups()), None)


def flow_edges(data, flow):
    """The edges a flow draws, in the order its steps name them."""
    return [edge_of(data, r) for r in dict.fromkeys(r for step in flow["steps"] for r in step.get("edges", []))]


def flow_services(data, flow):
    """The services a flow draws, in the order its English steps name them."""
    said = " ".join(step["text"]["en"] for step in flow["steps"])
    drawn = {x for e in flow_edges(data, flow) for x in (e["from"], e["to"])}
    return sorted(drawn, key=lambda name: re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", said).start())


def step_unproved(data, step):
    """True when a step draws an edge that has no evidence and no passing recipe."""
    return any(not proved(data, edge) for edge in (edge_of(data, ref) for ref in step.get("edges", [])) if edge)


def edge_between(data, left, right):
    """The proved-or-not edge that runs from left to right, treating `<->` as both ways."""
    for edge in data["edges"]:
        if edge["from"] == left and edge["to"] == right:
            return edge
        if edge["arrow"] == "<->" and edge["from"] == right and edge["to"] == left:
            return edge
    return None


def repo_heads():
    """The recorded head of each repo, or {} when data/repo-state.json cannot be read."""
    try:
        state = json.loads(read(STATE))
    except (OSError, ValueError):
        return {}
    repos = state.get("repos") if isinstance(state, dict) else None
    return {name: (info or {}).get("sha") or "" for name, info in (repos or {}).items() if isinstance(info, dict)}


def commits_match(record, heads):
    """True when every commit of this pass is the head recorded for that repo."""
    commits = (record or {}).get("commits") or {}
    return bool(commits) and all(heads.get(repo) == sha and sha for repo, sha in commits.items())


def service_current(data, name, heads):
    """A link needs no commit. A command is current only at the head recorded for its repo."""
    service = next(s for s in data["services"] if s["id"] == name)
    start = service.get("start") or {}
    command = start.get("command")
    if not command:
        return bool(start.get("link"))
    record = tried().get(name) or {}
    if not ran_as(data, name, record) or name not in (record.get("commits") or {}):
        return False
    if not heads.get(name):
        return False
    return commits_match(record, heads)


def recipe_current(data, name, heads):
    return passed(data, name) and commits_match(tried().get(name), heads)


def job_paths(data):
    """Sorted `a -> b -> c` lines: proved edges only, 2 to 4 services, no service repeated."""
    graph = collections.defaultdict(set)
    for edge in data["edges"]:
        if not proved(data, edge):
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
    return sorted(found)


def path_current(data, path, heads):
    """Every start is a link or was tried at the recorded head, and so was every recipe on the path."""
    names = path.split(" -> ")
    if not all(service_current(data, name, heads) for name in names):
        return False
    for left, right in zip(names, names[1:]):
        recipe = (edge_between(data, left, right) or {}).get("recipe")
        if recipe and not recipe_current(data, recipe, heads):
            return False
    return True


def current_paths(data, heads=None):
    heads = repo_heads() if heads is None else heads
    return [path for path in job_paths(data) if path_current(data, path, heads)]


def stale_commands(data, heads):
    """Start commands and recipes that keep a proved path off the current list, with the commits that differ."""
    current = set(current_paths(data, heads))
    services = {s["id"]: s for s in data["services"]}
    groups = {}

    def add(command, record):
        bad = groups.setdefault(command, {})
        for repo, sha in ((record or {}).get("commits") or {}).items():
            head = heads.get(repo) or ""
            if sha != head:
                bad[repo] = (sha, head)

    for path in job_paths(data):
        if path in current:
            continue
        names = path.split(" -> ")
        for name in names:
            start = services[name].get("start") or {}
            if start.get("command"):
                add(start["command"], tried().get(name))
        for left, right in zip(names, names[1:]):
            recipe = (edge_between(data, left, right) or {}).get("recipe")
            if recipe:
                item = next(i for i in items(data) if i["id"] == recipe)
                add(item["text"], tried().get(recipe))
    out = []
    for command in sorted(groups):
        repos = [(repo, sha, head) for repo, (sha, head) in sorted(groups[command].items())]
        if repos:
            out.append((command, repos))
    return out


def run_jobs(data, heads):
    """The requests an agent did, whose tools also ran at the recorded heads; those to fill in with your own words first."""
    return sorted((r for r in data.get("recipes", []) if r.get("ask") and r.get("shown", True) and agent_did(data, r["id"])
                   and recipe_current(data, r["id"], heads)), key=lambda r: not r.get("fill"))


def job_tools(recipe):
    return ", ".join(s for s in recipe["services"] if s != "meta-agentic-mcp")


def moved_repos(data, heads):
    """[(repo, tried sha, recorded head)] of every commit that keeps a request or path off the current list."""
    out = {(repo, sha, head) for _, repos in stale_commands(data, heads) for repo, sha, head in repos}
    for r in data.get("recipes", []):
        if r.get("ask") and passed(data, r["id"]):
            commits = (tried().get(r["id"]) or {}).get("commits") or {}
            out |= {(repo, sha, heads.get(repo) or "") for repo, sha in commits.items() if sha != heads.get(repo)}
    return sorted(out)


def moved_line(data, lang, heads):
    text = TEXT[lang]
    return text["jobs_older"] + ", ".join(
        text["jobs_moved"].format(repo=repo, tried=sha[:7], head=head[:7] or text["jobs_no_head"])
        for repo, sha, head in moved_repos(data, heads))


def markdown_ask(ask):
    """Mark the drawing server name as code only in README examples."""
    return ask.replace("the drawing server", "the `drawing` server")


def jobs_block(data, lang):
    """The requests that ran end to end as a table, and one line on the proved paths (all of them are in llms.txt)."""
    text, heads = TEXT[lang], repo_heads()
    ran = run_jobs(data, heads)
    models = dedup(f"{record_of(r['id'], a)['agent'].rsplit(' ', 1)[0]} ({record_of(r['id'], a)['model']})"
                   for a in ASK_MODELS for r in ran[:JOBS_SHOWN] if agent_did(data, r["id"], a))
    lines = [text["jobs_intro"].format(agents=", ".join(models)), "",
             table(text["jobs"], [(markdown_ask(r["ask"][lang]), job_tools(r), ", ".join(who_did(data, r["id"])), record_of(r["id"])["date"])
                                  for r in ran[:JOBS_SHOWN]])] if ran else [text["jobs_none"]]
    lines += ["", text["jobs_paths"].format(n=len(job_paths(data)))]
    if known_tools():
        more = len(ran) - JOBS_SHOWN
        lines += ["", text["jobs_more"].format(more=more, n=listed_count()) if more > 0 else text["jobs_find"].format(n=listed_count())]
        lines += ["", text["jobs_batch"]]
    if moved_repos(data, heads):
        lines += ["", moved_line(data, lang, heads)]
    return "\n".join(lines)


def jobs_command(data, current_only):
    paths = current_paths(data) if current_only else job_paths(data)
    sys.stdout.write("".join(f"{path}\n" for path in paths))
    return 0


def dedup(seq):
    return list(dict.fromkeys(seq))


def direct_needs(lines, explicit):
    out = []
    if any(GIT_USE.search(line or "") for line in lines):
        out.append("git")
    for binary in explicit or ():
        if binary not in out:
            out.append(binary)
            if binary == "npx" and "node" not in out:
                out.insert(out.index("npx"), "node")
    return out


def start_program(command):
    """The program a start command runs first: `claude` in `claude mcp add ...`, or ''."""
    try:
        words = shlex.split(command or "")
    except ValueError:
        words = (command or "").split()
    while words and re.fullmatch(r"[A-Za-z_]\w*=.*", words[0]):  # FOO=bar cmd
        words = words[1:]
    return os.path.basename(words[0]) if words else ""


def service_needs(service):
    """What a visitor must have on PATH: the start command's own program first, then what it runs."""
    start = service.get("start") or {}
    if not start.get("command"):
        return []
    how = start.get("try") or {}
    needs = direct_needs([start["command"], *how.get("run", []), how.get("mcp", "")], how.get("needs", []))
    first = start_program(start["command"])
    if first and first not in needs:
        needs.append(first)
        if first == "npx" and "node" not in needs:
            needs.insert(needs.index("npx"), "node")
    return needs


def item_needs(data, name):
    by_id = {i["id"]: i for i in items(data)}
    services = {s["id"]: s for s in data["services"]}
    seen = set()

    def collect(cur):
        if cur in seen or cur not in by_id:
            return []
        seen.add(cur)
        item = by_id[cur]
        acc = []
        for other in item.get("after", []):
            acc += collect(other)
        if cur in services:
            acc += service_needs(services[cur])
        else:
            acc += direct_needs([item["text"], *lines_of(item), item.get("mcp", "")], item.get("needs", []))
        return dedup(acc)

    return collect(name)


def path_needs(data, path):
    services = {s["id"]: s for s in data["services"]}
    names = path.split(" -> ")
    acc = []
    for name in names:
        acc += service_needs(services[name])
    for left, right in zip(names, names[1:]):
        edge = edge_between(data, left, right) or {}
        if edge.get("recipe") and not edge.get("evidence") and passed(data, edge["recipe"]):
            acc += item_needs(data, edge["recipe"])
    return dedup(acc)


def catalog_data(data):
    heads = repo_heads()
    all_paths = job_paths(data)
    cur_set = set(current_paths(data, heads))
    services_by_id = {s["id"]: s for s in data["services"]}
    services_out = []
    for _, s in in_catalog_order(data):
        start = s.get("start") or {}
        start_out = None
        if start.get("command"):
            start_out = {"kind": "command", "command": start["command"]}
            if start.get("note"):
                start_out["note"] = start["note"]
        elif start.get("link"):
            start_out = {"kind": "link", "link": start["link"]}
            if start.get("label"):
                start_out["label"] = start["label"]
        rec = tried().get(s["id"])
        tried_out = (
            {
                "passed": passed(data, s["id"]),
                "command": rec.get("command"),
                "commits": dict(sorted((rec.get("commits") or {}).items())),
            }
            if rec
            else None
        )
        services_out.append({
            "id": s["id"],
            "constellation": s["constellation"],
            "visibility": s["visibility"],
            "url": s.get("url"),
            "app_store": s.get("app_store"),
            "label": s["label"],
            "role": s["role"],
            "start": start_out,
            "needs": service_needs(s),
            "current": service_current(data, s["id"], heads),
            "tried": tried_out,
        })
    edges_out = [
        {
            "from": e["from"],
            "to": e["to"],
            "arrow": e["arrow"],
            "label": e["label"],
            "proved": proved(data, e),
            "evidence": e.get("evidence"),
            "recipe": e.get("recipe"),
        }
        for e in data["edges"]
    ]
    recipes_out = [
        {
            "id": r["id"],
            "shown": r.get("shown", True),
            "services": list(r["services"]),
            "command": r.get("command"),
            "ask": r.get("ask"),
            "needs": item_needs(data, r["id"]),
            "passed": passed(data, r["id"]),
            "current": recipe_current(data, r["id"], heads),
        }
        for r in data.get("recipes", [])
    ]
    job_items = []
    for p in all_paths:
        cmds = []
        for name in p.split(" -> "):
            st = services_by_id[name].get("start") or {}
            if st.get("command"):
                cmds.append(st["command"])
            elif st.get("link"):
                cmds.append(st["link"])
        job_items.append({
            "path": p,
            "current": p in cur_set,
            "commands": cmds,
        })
    stale_out = [
        {
            "command": cmd,
            "repos": [{"repo": repo, "tried": sha, "head": head} for repo, sha, head in repos_list],
        }
        for cmd, repos_list in stale_commands(data, heads)
    ]
    return {
        "hub": data["hub"],
        "owner": owner(data),
        "constellations": [{"id": c["id"], "name": c["name"]} for c in by(data["constellations"], "catalog_order")],
        "services": services_out,
        "edges": edges_out,
        "recipes": recipes_out,
        "jobs": {
            "total": len(all_paths),
            "current_count": len(cur_set),
            "stale_count": len(all_paths) - len(cur_set),
            "paths": job_items,
        },
        "stale_commands": stale_out,
    }


def catalog_json(data):
    return json.dumps(catalog_data(data), ensure_ascii=False, indent=2) + "\n"


def item_stale_diffs(data, item_id, command, heads):
    rec = tried().get(item_id) or {}
    diffs = []
    if not ran_as(data, item_id, rec):
        diffs.append({"item": item_id, "command": command, "repo": item_id, "tried": "", "head": heads.get(item_id, "")})
        return diffs
    commits = rec.get("commits") or {}
    if not commits:
        diffs.append({"item": item_id, "command": command, "repo": item_id, "tried": "", "head": heads.get(item_id, "")})
        return diffs
    for repo, sha in sorted(commits.items()):
        head = heads.get(repo) or ""
        if sha != head:
            diffs.append({"item": item_id, "command": command, "repo": repo, "tried": sha, "head": head})
    return diffs


def path_stale_diffs(data, names, heads):
    services = {s["id"]: s for s in data["services"]}
    by_item = {i["id"]: i for i in items(data)}
    diffs, seen = [], set()

    def push(entry):
        key = (entry["item"], entry["repo"], entry["tried"], entry["head"])
        if key not in seen:
            seen.add(key)
            diffs.append(entry)

    for name in names:
        start = services[name].get("start") or {}
        if start.get("command"):
            for d in item_stale_diffs(data, name, start["command"], heads):
                push(d)
    for left, right in zip(names, names[1:]):
        recipe = (edge_between(data, left, right) or {}).get("recipe")
        if recipe and recipe in by_item:
            for d in item_stale_diffs(data, recipe, by_item[recipe]["text"], heads):
                push(d)
    return diffs


def proved_graph(data):
    graph = collections.defaultdict(set)
    for edge in data["edges"]:
        if not proved(data, edge):
            continue
        graph[edge["from"]].add(edge["to"])
        if edge["arrow"] == "<->":
            graph[edge["to"]].add(edge["from"])
    return graph


def proved_hops(data, src, dst):
    """The fewest proved hops from src to dst (breadth-first, no limit), or None."""
    graph, seen, frontier, hops = proved_graph(data), {src}, [src], 0
    while frontier:
        hops += 1
        frontier = [n for cur in frontier for n in sorted(graph.get(cur, ())) if n not in seen and not seen.add(n)]
        if dst in frontier:
            return hops
    return None


def proved_paths_between(data, src, dst, max_hops=4):
    graph = proved_graph(data)
    found = []

    def walk(path):
        if len(path) > 1 and path[-1] == dst:
            found.append(list(path))
            return
        if len(path) - 1 >= max_hops:
            return
        for nxt in sorted(graph.get(path[-1], ())):
            if nxt not in path:
                walk(path + (nxt,))

    walk((src,))
    return found


def plan_items(data, raw_paths, heads, current_only=False):
    """The services and recipes a plan for these paths starts, in run order (each after what it needs)."""
    recipes_by_id = {r["id"]: r for r in data.get("recipes", [])}
    items_by_id = {i["id"]: i for i in items(data)}
    ordered_nodes = dedup(n for p in raw_paths for n in p)
    node_set = set(ordered_nodes)
    edge_recipes = []
    for p in raw_paths:
        for left, right in zip(p, p[1:]):
            rec_id = (edge_between(data, left, right) or {}).get("recipe")
            if rec_id and passed(data, rec_id) and (not current_only or recipe_current(data, rec_id, heads)):
                edge_recipes.append(rec_id)
    wanted_recipes = list(dedup(edge_recipes))
    for r in data.get("recipes", []):
        rid = r["id"]
        if not r.get("shown", True) or not passed(data, rid):
            continue
        if current_only and not recipe_current(data, rid, heads):
            continue
        if r.get("command") and "meta-agentic-mcp" in node_set and set(r["services"]) <= node_set:
            wanted_recipes.append(rid)
        if r.get("ask") and len(node_set) >= 2:
            non_hub = set(r["services"]) - {"meta-agentic-mcp"}
            if len(non_hub) >= 2 and non_hub <= node_set:
                wanted_recipes.append(rid)
    wanted_recipes = dedup(wanted_recipes)

    ordered_items, visited = [], set()

    def visit(item_id):
        if item_id in visited:
            return
        visited.add(item_id)
        item = items_by_id.get(item_id)
        if item:
            for dep in item.get("after", []):
                visit(dep)
            if item_id in recipes_by_id and "meta-agentic-mcp" in recipes_by_id[item_id].get("services", []):
                visit("meta-agentic-mcp")
        ordered_items.append(item_id)

    for rid in wanted_recipes:
        if rid in recipes_by_id and "meta-agentic-mcp" in recipes_by_id[rid].get("services", []):
            visit("meta-agentic-mcp")
    for n in ordered_nodes:
        visit(n)
    for rid in wanted_recipes:
        visit(rid)
    return ordered_items


def plan_current(data, path, heads):
    """True when the path is current and so is every recipe its plan connects or asks, including the ones
    a recipe runs after (a `goa` connect pulled in by `knowledge-to-goa`)."""
    if not (service_current(data, path[0], heads) if len(path) == 1 else path_current(data, " -> ".join(path), heads)):
        return False
    recipes = {r["id"] for r in data.get("recipes", [])}
    return all(recipe_current(data, i, heads) for i in plan_items(data, [path], heads) if i in recipes)


def plan_stale_diffs(data, path, heads):
    """path_stale_diffs plus the stale passes of the other recipes the plan runs."""
    diffs = path_stale_diffs(data, path, heads)
    seen = {(d["item"], d["repo"]) for d in diffs}
    by_item = {i["id"]: i for i in items(data)}
    recipes = {r["id"] for r in data.get("recipes", [])}
    for item_id in plan_items(data, [path], heads):
        if item_id in recipes and item_id in by_item:
            for d in item_stale_diffs(data, item_id, by_item[item_id]["text"], heads):
                if (d["item"], d["repo"]) not in seen:
                    seen.add((d["item"], d["repo"]))
                    diffs.append(d)
    return diffs


def build_plan(data, src=None, dst=None, service_id=None, current_only=False, all_paths_flag=False):
    heads = repo_heads()
    services_by_id = {s["id"]: s for s in data["services"]}
    recipes_by_id = {r["id"]: r for r in data.get("recipes", [])}

    if service_id is not None:
        svc = services_by_id[service_id]
        start = svc.get("start") or {}
        is_proved = bool(start.get("link") or (start.get("command") and passed(data, service_id)))
        is_cur = plan_current(data, [service_id], heads)
        if not is_proved or (current_only and not is_cur):
            return {"ok": False, "service": service_id, "from": None, "to": None, "current": False,
                    "paths": [], "needs": [], "start_commands": [], "connect_commands": [], "asks": [], "stale": [], "steps": []}
        raw_paths = [[service_id]]
    else:
        # --all lists every path of up to 4 hops; otherwise the shortest proved path, however long it is.
        fewest = 4 if all_paths_flag else proved_hops(data, src, dst)
        scored, limit = [], fewest
        while limit is not None and not scored and limit <= (4 if all_paths_flag else len(services_by_id) - 1):
            for p in proved_paths_between(data, src, dst, max_hops=limit):
                is_cur = plan_current(data, p, heads)
                if current_only and not is_cur:
                    continue
                scored.append((len(p) - 1, not is_cur, " -> ".join(p), p))
            limit += 1  # --current: a longer path may be the shortest current one
        scored.sort()
        if not scored:
            return {"ok": False, "service": None, "from": src, "to": dst, "current": False,
                    "paths": [], "needs": [], "start_commands": [], "connect_commands": [], "asks": [], "stale": [], "steps": []}
        raw_paths = [entry[3] for entry in (scored if all_paths_flag else scored[:1])]

    paths_out, all_stale, seen_stale = [], [], set()
    for p in raw_paths:
        p_str = " -> ".join(p)
        is_cur = plan_current(data, p, heads)
        diffs = plan_stale_diffs(data, p, heads)
        for d in diffs:
            key = (d["item"], d["repo"], d["tried"], d["head"])
            if key not in seen_stale:
                seen_stale.add(key)
                all_stale.append(d)
        paths_out.append({
            "path": p_str,
            "services": p,
            "hops": len(p) - 1,
            "current": is_cur,
            "stale": diffs,
        })

    ordered_items = plan_items(data, raw_paths, heads, current_only)

    needs_acc = []
    start_commands, connect_commands, asks = [], [], []
    steps = []
    for item_id in ordered_items:
        if item_id in services_by_id:
            svc = services_by_id[item_id]
            needs_acc += service_needs(svc)
            st = svc.get("start") or {}
            if st.get("command"):
                start_commands.append(st["command"])
                steps.append({"kind": "start", "id": item_id, "service": item_id, "command": st["command"]})
            elif st.get("link"):
                start_commands.append(st["link"])
                steps.append({"kind": "link", "id": item_id, "service": item_id, "link": st["link"]})
    for item_id in ordered_items:
        if item_id in recipes_by_id:
            r = recipes_by_id[item_id]
            needs_acc += item_needs(data, item_id)
            if r.get("command") and r.get("shown", True):
                connect_commands.append(r["command"])
                steps.append({"kind": "connect", "id": item_id, "services": list(r["services"]), "command": r["command"]})
    for item_id in ordered_items:
        if item_id in recipes_by_id:
            r = recipes_by_id[item_id]
            if r.get("ask") and r.get("shown", True):
                asks.append(r["ask"]["en"])
                steps.append({"kind": "ask", "id": item_id, "services": list(r["services"]),
                              "ask": r["ask"]["en"], "ask_ko": r["ask"]["ko"]})

    return {
        "ok": True,
        "service": service_id,
        "from": src,
        "to": dst,
        "current": all(p["current"] for p in paths_out),
        "paths": paths_out,
        "needs": dedup(needs_acc),
        "start_commands": dedup(start_commands),
        "connect_commands": dedup(connect_commands),
        "asks": dedup(asks),
        "stale": all_stale,
        "steps": steps,
    }


def plan_command(data, src=None, dst=None, service_id=None, current_only=False, all_paths_flag=False, as_json=False):
    plan = build_plan(data, src=src, dst=dst, service_id=service_id, current_only=current_only, all_paths_flag=all_paths_flag)
    if as_json:
        sys.stdout.write(json.dumps(plan, ensure_ascii=False, indent=2) + "\n")
        return 0 if plan["ok"] else 1
    if not plan["ok"]:
        target = service_id if service_id else f"{src} -> {dst}"
        suffix = " at current HEAD" if current_only else ""
        log(f"plan: no proved path for {target}{suffix}")
        return 1
    lines = []
    for idx, p in enumerate(plan["paths"], 1):
        label = "Path" if len(plan["paths"]) == 1 else f"Path {idx}"
        state = "current" if p["current"] else "stale"
        lines.append(f"{label}: {p['path']} ({state})")
    if plan["stale"]:
        lines.append("Stale commits:")
        for d in plan["stale"]:
            head_part = d["head"][:7] if d["head"] else "missing"
            tried_part = d["tried"][:7] if d["tried"] else "unrecorded"
            lines.append(f"  - {d['repo']}: tried {tried_part}, head {head_part} ({d['command']})")
    lines.append("Needs: " + (", ".join(plan["needs"]) if plan["needs"] else "none"))
    if plan["start_commands"]:
        lines.append("Start:")
        for idx, cmd in enumerate(plan["start_commands"], 1):
            lines.append(f"  {idx}. {cmd}")
    if plan["connect_commands"]:
        lines.append("Connect:")
        for cmd in plan["connect_commands"]:
            lines.append(f"  - {cmd}")
    if plan["asks"]:
        lines.append("Ask:")
        for prompt in plan["asks"]:
            lines.append(f'  - "{prompt}"')
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


def doctor_data(data):
    extra = [n for s in data["services"] for n in service_needs(s)] + [n for r in data.get("recipes", []) for n in item_needs(data, r["id"])]
    runtime_names = dedup([*RUNTIMES, *extra])
    runtimes = {}
    installed = set()
    for rt in runtime_names:
        found = shutil.which(rt)
        runtimes[rt] = {"installed": bool(found), "path": found}
        if found:
            installed.add(rt)

    heads = repo_heads()
    runnable_services, blocked_services = [], []
    service_missing = {}
    for s in data["services"]:
        sid = s["id"]
        st = s.get("start") or {}
        if not (st.get("link") or (st.get("command") and passed(data, sid))):
            continue
        miss = set(service_needs(s)) - installed
        service_missing[sid] = miss
        if not miss:
            runnable_services.append(sid)
        else:
            blocked_services.append(sid)

    runnable_recipes, blocked_recipes = [], []
    for r in data.get("recipes", []):
        rid = r["id"]
        if not passed(data, rid):
            continue
        miss = set(item_needs(data, rid)) - installed
        if not miss:
            runnable_recipes.append(rid)
        else:
            blocked_recipes.append(rid)

    all_jobs = job_paths(data)
    cur_set = set(current_paths(data, heads))
    job_missing = {}
    runnable_jobs_list, runnable_current_list = [], []
    for p in all_jobs:
        miss = set(path_needs(data, p)) - installed
        job_missing[p] = miss
        if not miss:
            runnable_jobs_list.append(p)
            if p in cur_set:
                runnable_current_list.append(p)

    missing_runtimes = []
    for rt in runtime_names:
        if rt in installed:
            continue
        unlocks_services = [sid for sid, miss in service_missing.items() if miss == {rt}]
        unlocks_jobs = sum(1 for miss in job_missing.values() if miss == {rt})
        needed_services = [sid for sid, miss in service_missing.items() if rt in miss]
        needed_jobs = sum(1 for miss in job_missing.values() if rt in miss)
        missing_runtimes.append({
            "runtime": rt,
            "unlocks_services": len(unlocks_services),
            "unlocks_jobs": unlocks_jobs,
            "needed_by_services": len(needed_services),
            "needed_by_jobs": needed_jobs,
            "services": needed_services,
        })
    missing_runtimes.sort(key=lambda x: (-x["unlocks_jobs"], -x["unlocks_services"], -x["needed_by_jobs"], -x["needed_by_services"], x["runtime"]))

    return {
        "runtimes": runtimes,
        "installed_count": len(installed),
        "total_runtimes": len(runtime_names),
        "runnable_services": runnable_services,
        "blocked_services": blocked_services,
        "runnable_recipes": runnable_recipes,
        "blocked_recipes": blocked_recipes,
        "runnable_jobs": len(runnable_jobs_list),
        "total_jobs": len(all_jobs),
        "runnable_current_jobs": len(runnable_current_list),
        "total_current_jobs": len(cur_set),
        "missing_runtimes": missing_runtimes,
        "tools_called": len(called_tools(data)),
        "tools_listed": listed_count(),
        "asked_passed": sum(agent_did(data, r["id"]) for r in asked_recipes(data)),
        "asked_open": sum(agent_did(data, r["id"]) for r in asked_recipes(data) if r.get("fill")),
        "asked_by": {agent: sum(agent_did(data, r["id"], agent) for r in asked_recipes(data)) for agent in ASK_MODELS},
    }


def doctor_command(data, as_json=False):
    report = doctor_data(data)
    if as_json:
        sys.stdout.write(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
        return 0
    lines = ["Runtimes:"]
    for rt, info in report["runtimes"].items():
        status = info["path"] if info["installed"] else "MISSING"
        lines.append(f"  {rt}: {status}")
    total_svc = len(report["runnable_services"]) + len(report["blocked_services"])
    total_rec = len(report["runnable_recipes"]) + len(report["blocked_recipes"])
    lines.append(f"Runnable services: {len(report['runnable_services'])}/{total_svc}"
                 + (f" ({', '.join(report['runnable_services'])})" if report["runnable_services"] else ""))
    lines.append(f"Runnable recipes: {len(report['runnable_recipes'])}/{total_rec}"
                 + (f" ({', '.join(report['runnable_recipes'])})" if report["runnable_recipes"] else ""))
    lines.append(f"Runnable jobs: {report['runnable_jobs']}/{report['total_jobs']}")
    lines.append(f"Runnable current jobs: {report['runnable_current_jobs']}/{report['total_current_jobs']}")
    lines.append(f"Tools called for real: {report['tools_called']}/{report['tools_listed']}")
    lines.append(f"Requests an agent did: {report['asked_passed']}/{len(asked_recipes(data))} ({report['asked_open']} to fill in with your own words); "
                 + ", ".join(f"{agent} did {n}" for agent, n in report["asked_by"].items()))
    if report["missing_runtimes"]:
        lines.append("Install priority:")
        for item in report["missing_runtimes"]:
            lines.append(
                f"  - {item['runtime']}: unlocks {item['unlocks_services']} service(s) and {item['unlocks_jobs']} job(s) now"
                f" (needed by {item['needed_by_services']} service(s), {item['needed_by_jobs']} job(s))"
            )
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


def answer_checked(call):
    """True when a call says what its answer must hold. A `take` that fits an empty answer says nothing."""
    try:
        return bool(call.get("expect") or (call.get("take") and not re.search(call["take"], "")))
    except re.error:
        return False


def npm_packages(item):
    """The npm packages an item runs through npx, as its lines name them."""
    return dedup(source for line in [*lines_of(item), item.get("mcp", "")] for program, source in installs(line)
                 if program == "npx" and ":" not in source and ("/" not in source or source.startswith("@")))


def package_name(source):
    """An npm package without its version: x@1.2 is x, @a/x@1.2 is @a/x."""
    return re.sub(r"(?<=.)@.*", "", source)


def item_problems(data):
    """Faults that would let a pass stand for something that was not run."""
    out, before = [], set()
    public = {s["id"] for s in data["services"] if s["visibility"] == "public"}
    for i in items(data):
        name, ran = i["id"], [*lines_of(i), i.get("mcp", "")]
        if name in before:
            out.append(f"{name}: the name is used twice")
        out += [f"{name}: `after` names {a!r}, which is not an item before it" for a in i.get("after", []) if a not in before]
        before.add(name)
        out += [f"{name}: {s!r} is not a public service" for s in i["services"] if s not in public]
        if "\n" in i["text"] or "`" in i["text"]:
            out.append(f"{name}: what the pages show is one line without `")
        if not any(i["text"] in line for line in ran) and i.get("mcp") != i["text"].partition(" -- ")[2] and not i.get("calls"):
            out.append(f"{name}: `try` does not run the command the pages show")
        if any(re.search(r"meta-agentic-mcp init\b(?!.*--dry-run)", line) for line in ran):
            out.append(f"{name}: `try` runs init without --dry-run, which rewrites client settings")
        if i.get("calls") and not answer_checked(i["calls"][-1]):
            out.append(f"{name}: nothing checks the answer of its last call; give it an `expect` or a `take` that not every answer fits")
    recipes = {r["id"]: r for r in data.get("recipes", [])}
    for e in data["edges"]:
        if e.get("recipe") and not {e["from"], e["to"]} <= set(recipes.get(e["recipe"], {}).get("services", [])):
            out.append(f"edge {e['from']} {e['arrow']} {e['to']}: no recipe {e['recipe']!r} that runs both")
    return out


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
        store, link = s.get("app_store"), (s.get("start") or {}).get("link") or ""
        if store is not None and not (isinstance(store, str) and APP_STORE.fullmatch(store)):
            out.append(f"{name}: app_store must be https://apps.apple.com/app/<slug>/id<number>, without a country code or query")
        if link.startswith("https://apps.apple.com/") and link != store:
            out.append(f"{name}: start link is an App Store page, so app_store must be that same address")
        both(f"{name}: role", s.get("role"))
        if "find" in s:
            both(f"{name}: find", s["find"])
        label(f"{name}: label", s.get("label"))
        if "task" in s or "start" in s:
            both(f"{name}: task", s.get("task"))
            start = s.get("start") or {}
            if bool(start.get("command")) == bool(start.get("link")):
                out.append(f"{name}: start needs either a command or a link")
            elif start.get("command") and (s["visibility"] != "public" or CMD_INJECTION.search(start["command"])):
                out.append(f"{name}: a start command is one line without | or ` or $(, of a public service")
            if start.get("link"):
                both(f"{name}: start label", start.get("label"))
            elif "note" in start:
                both(f"{name}: start note", start["note"])
    if not re.fullmatch(r"\d+", str(data.get("app_store_developer", "0"))):
        out.append("app_store_developer must be the number of the App Store developer account")
    for e in data["edges"]:
        name = f"edge {e['from']} {e['arrow']} {e['to']}"
        out += [f"{name}: unknown service {end!r}" for end in (e["from"], e["to"]) if end not in ids]
        if e["arrow"] not in ("->", "<->"):
            out.append(f"{name}: arrow must be -> or <->")
        label(f"{name}: label", e.get("label"))
        proof = e.get("evidence")
        if proof and not (proof.get("repo") in repos(data)[0] or proof.get("page") == PRECONQUER):
            out.append(f"{name}: evidence needs the public repo whose README it is quoted from, or the page {PRECONQUER}")
        if proof and len((proof.get("text") or "").strip()) < 20:
            out.append(f"{name}: evidence needs the sentence that documents the link, at least 20 characters of it")
    for n, flow in enumerate(data.get("flows", []), 1):
        where, drawn, said = f"flow {n}", set(), {lang: "" for lang in LANGS}
        both(f"{where}: title", flow.get("title"))
        both(f"{where}: summary", flow.get("summary"))
        for k, step in enumerate(flow.get("steps") or [], 1):
            both(f"{where} step {k}: name", step.get("name"))
            both(f"{where} step {k}: text", step.get("text"))
            text = step.get("text") if isinstance(step.get("text"), dict) else {}
            for lang in LANGS:
                said[lang] += f" {text.get(lang, '')}"
            for ref in step.get("edges", []):
                edge = edge_of(data, ref)
                if edge:
                    drawn |= {edge["from"], edge["to"]}
                else:
                    out.append(f"{where} step {k}: {ref!r} is no edge; write the \"from -> to\" or \"from <-> to\" of an edge in `edges`")
        if not drawn:
            out.append(f"{where}: needs steps, and at least one step needs an edge to draw")
        out += [f"{where}: the {lang} steps never name {name}, which the diagram draws; name it in the step that uses it"
                for lang in LANGS for name in sorted(drawn) if not re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", said[lang])]
    for r in data.get("recipes", []):
        if "command" in r:
            if not isinstance(r["command"], str) or not r["command"].strip() or CMD_INJECTION.search(r["command"]):
                out.append(f"{r['id']}: a recipe command is one line without | or ` or $(")
        if "find" in r:
            both(f"{r['id']}: find", r["find"])
        if "ask" in r:
            said = len(out)
            both(f"{r['id']}: ask", r["ask"])
            if len(out) == said and "goal" in r:
                out += goal_problems(r)
        elif not r.get("command"):
            out.append(f"{r['id']}: a recipe needs a command or an ask")
    return [f"{DATA}: {p}" for p in out or item_problems(data)]


# --- generated blocks ---------------------------------------------------------------------------

def by(items, key):
    return sorted(items, key=lambda i: i.get(key, LAST))


def title(item):
    name = f"**{item.get('name', item['id'])}**"
    return f"[{name}]({item['url']})" if item.get("url") else name


def get_links(s):
    """Where a visitor gets a service, as [(name, url)]: its public repo, else its website; then its App Store page.
    `visibility` says whether the GitHub repo is public, not whether the service is, so a closed-source service on
    sale still shows where to use it. Only a service with neither link is marked private."""
    out = [("Public Repo", s["url"])] if s["visibility"] == "public" else [("Website", s["url"])] if s.get("url") else []
    return out + ([("App Store", s["app_store"])] if s.get("app_store") else [])


def get_it(s, arrow=True):
    """The links of get_links joined by SEP (with ↗ on the hub pages), or `🔒 Private` when there are none."""
    return SEP.join(f"[{name}{' ↗' if arrow else ''}]({url})" for name, url in get_links(s)) or "🔒 Private"


def status(s):
    """Public for a public repo, Live for a closed-source service a visitor can use, else private. Every page asks here."""
    return "Public" if s["visibility"] == "public" else "Live" if get_links(s) else "🔒 Private"


def arrow(data, edge):
    line = "-->" if proved(data, edge) else "-.->"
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
        return f'{indent}{s["node"]}["{s["id"]}<br/>({s["label"][lang]}{SEP}{status(s)})"]'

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
    lines += [f'  {node_of[e["from"]]} {arrow(data, e)}|"{e["label"][lang]}"| {node_of[e["to"]]}' for e in data["edges"]]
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
            lines.append(f'  {node(e["from"])} {arrow(data, e)}|"{text}"| {node(e["to"])}')
    rows = [(s["trilogy"]["chapter"], title(s), s["trilogy"]["does"][lang], s["trilogy"]["passes"][lang]) for s in part.values()]
    return mermaid(lines) + "\n\n" + table(TEXT[lang]["trilogy"], rows, "|:-:|---|---|---|")


def flows(data, lang):
    """The Connected Workflows: per flow its title, summary, diagram of the edges its steps use, and the steps."""
    node_of, out = {s["id"]: s["node"] for s in data["services"]}, [TEXT[lang]["legend"]]
    for n, flow in enumerate(data.get("flows", []), 1):
        edges = flow_edges(data, flow)
        lines = [f'  {node_of[name]}["{name}"]' for name in flow_services(data, flow)]
        lines += [f'  {node_of[e["from"]]} {arrow(data, e)}|"{e["label"][lang]}"| {node_of[e["to"]]}' for e in edges]
        steps = []
        for step in flow["steps"]:
            line = f"- **{step['name'][lang]}:** {step['text'][lang]}"
            if step_unproved(data, step):
                line += " " + TEXT[lang]["not_run"]
            steps.append(line)
        out += [f"### {n}. {flow['title'][lang]}\n\n{flow['summary'][lang]}", mermaid(lines), "\n".join(steps)]
    return "\n\n".join(out)


def start_with(service, lang):
    start = service["start"]
    if start.get("link"):
        return f"[{start['label'][lang]}]({start['link']})"
    return f"`{start['command']}`" + (f"<br>({start['note'][lang]})" if start.get("note") else "")


def tasks(data, lang):
    return table(TEXT[lang]["tasks"], [(s["task"][lang], title(s), start_with(s, lang)) for s in data["services"] if s.get("task")])


def recipe_parts(data, lang):
    """(commands that add a tool to the hub, what to ask an agent next)."""
    shown = [r for r in data.get("recipes", []) if r.get("shown", True)]
    return [r["command"] for r in shown if r.get("command")], [r["ask"][lang] for r in sorted(shown, key=lambda r: not r.get("fill")) if agent_did(data, r["id"])]


def hub_setup(data):
    return next((s["start"]["command"] for s in data["services"] if s["id"] == "meta-agentic-mcp"), "")


def recipes(data, lang):
    text, (commands, asks) = TEXT[lang], recipe_parts(data, lang)
    names = ", ".join(f"<code>{r['id']}</code>" for r in data["recipes"] if r.get("shown", True) and r.get("command"))
    return "\n".join(["<details>", f"<summary>{text['recipes'].format(names=names)}</summary>", "",
                      text["before"].format(hub=hub_setup(data)), "", "```bash", *commands, "```", "",
                      *(text["ask"].format(ask=markdown_ask(a)) for a in asks[:1]), "", "</details>"])


def in_catalog_order(data):
    for c in by(data["constellations"], "catalog_order"):
        for s in by([s for s in data["services"] if s["constellation"] == c["id"]], "catalog_order"):
            yield c, s


def catalog(data, lang):
    return table(TEXT[lang]["catalog"], [
        (f"**{c['name']}**", title(s), s["role"][lang], get_it(s))
        for c, s in in_catalog_order(data)])


def count(data, lang):
    return TEXT[lang]["count"].format(c=len({s["constellation"] for s in data["services"]}), s=len(data["services"]))


def blocks(data, page):
    """The generated text of each block of a page, by block name."""
    services = data["services"]
    if page in HUBS:
        lang = HUBS[page]
        return {"map": universe_map(data, lang), "trilogy": trilogy_loop(data, lang), "tasks": tasks(data, lang), "recipes": recipes(data, lang),
                "count": count(data, lang), "catalog": catalog(data, lang), "jobs": jobs_block(data, lang), "flows": flows(data, lang)}
    if page == PROFILE:
        public = [s for s in services if s["visibility"] == "public"] + data.get("projects", [])
        private = [s for s in services if s["visibility"] == "private" and s.get("profile")]
        return {
            "map": universe_map(data, "en"),
            "trilogy": table("| | Project | Role |", [(s["trilogy"]["chapter"], title(s), s["trilogy"]["profile"]) for s in chapters(data)],
                             "| :-: | --- | --- |"),
            "projects": table("| Project | What it does |", [(title(s), (s.get("profile") or s["role"]["en"])
                                                               + (f" ([App Store]({s['app_store']}))" if s.get("app_store") else ""))
                                                              for s in public]),
            "papers": table("| Paper | Code |", [(f"[{p['title']}]({p['arxiv']})", title(p)) for p in data["papers"]]),
            "private": table("| Service | What it does | Get it |", [(title(s), s["profile"], get_it(s, arrow=False)) for s in private]),
        }
    shown = [s for s in services if s.get("preconquer") and s["visibility"] == "public"]
    return {"ecosystem": table("| Open-source project | Role in the ecosystem |",
                               [(title(s), s["preconquer"]) for s in by(shown, "preconquer_order")])}


def llms(data, shown=JOBS_SHOWN):
    """The page for agents, with as many of the requests in the README table as keep it within LLMS_LIMIT characters."""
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
           "Each command was tried in an empty home folder before it was published, without the part that would edit a "
           "client's settings. Read the project's README before you run it.", "", "## Services"]
    last = None
    for c, s in in_catalog_order(data):
        if c is not last:
            out += ["", f"### {c['name']}", ""]
            last = c
        mark = {"Public": "Public repo.", "Live": "Closed source, live service."}.get(status(s), "Private, no public repo.")
        role = s["role"]["en"].strip()
        sep = "" if role.endswith((".", "!", "?", '."', ".'", ".”", ".’")) else "."
        store = s.get("app_store")
        store = f" App Store: {store}" if store and store != (s.get("start") or {}).get("link") else ""
        out.append(f"- {link(s)}: {role}{sep} {mark}{start(s)}{store}")
    out += ["", "## Pick a tool by task", ""]
    out += [f"- {s['task']['en']}: {link(s)}" for s in data["services"] if s.get("task")]
    if known_tools():
        out += ["", f"Find what does a job among these requests, services and {listed_count()} tools, inside a clone of the hub: `python3 scripts/universe.py find <words>`"]
        out += ["", TEXT["en"]["jobs_batch"]]
    commands = recipe_parts(data, "en")[0]
    out += ["", "## Connect the tools through one hub", "", TEXT["en"]["before"].format(hub=hub_setup(data)), ""]
    out += [f"- `{c}`" for c in commands]
    out += ["", "## Connected workflows", ""]
    for flow in data.get("flows", []):
        out.append(f"- {flow['title']['en']}: {flow['summary']['en']} Services: {', '.join(flow_services(data, flow))}.")
    heads = repo_heads()
    current = current_paths(data, heads)
    older = [path for path in job_paths(data) if path not in set(current)]
    out += ["", "## Jobs you can run now", "", "### Requests an agent did twice in a row or more", ""]
    ran = run_jobs(data, heads)
    out += [f"- {r['ask']['en']} ({job_tools(r)}; {record_of(r['id'])['date']})" for r in ran[:shown]] or ["None."]
    if len(ran) > shown:
        out += ["", f"{len(ran) - shown} more were done the same way; `find` prints one with each tool it finds."]
    out += ["", "### Paths whose links are each proved, not run as a whole", "",
            "The start command of each service is under Services.", "", *(f"- {path}" for path in current)]
    if older or moved_repos(data, heads):
        out += ["", "## Tried at an older commit", "", moved_line(data, "en", heads), "", *(f"- {path}" for path in older)]
    for heading, solid in (("Connections documented in a project's README or proved by a real run", True),
                           ("Combinations you set up yourself", False)):
        edges = [e for e in data["edges"] if proved(data, e) is solid]
        out += ["", f"## {heading}", "", *(f"- {e['from']} {e['arrow']} {e['to']}: {e['label']['en']}" for e in edges)]
    out += ["", "## Other open projects", "", *(f"- {link(p)}: {p['profile']}" for p in data.get("projects", []))]
    out += ["", "## Research papers", "", *(f"- [{p['title']}]({p['arxiv']}), code: {p['url']}" for p in data["papers"])]
    out += ["", "## Creator", "", *(f"- {name}: {url}" for name, url in data["creator"].items())]
    out += ["", f"<!-- generated: edit {DATA}, then run {BUILD} -->"]
    page = "\n".join(out) + "\n"
    return llms(data, min(shown, len(ran)) - 1) if len(page) > LLMS_LIMIT and min(shown, len(ran)) > 1 else page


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
    new = {LLMS: llms(data), CATALOG: catalog_json(data)} if not problems else {}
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


VERSION = re.compile(r"\d+\.\d+\.\d+[\w.+-]*")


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
    return edges, defined, problems


NODE = re.compile(r'([\w-]+)\s*[\[({]+\s*(?:"([^"]*)"|([^"\[\](){}]*))')


def diagram_problems(data, page, text):
    """Arrows between services that the data does not back: no such edge, or solid and dotted mixed up."""
    by_node, ids, out = {s["node"]: s["id"] for s in data["services"]}, [s["id"] for s in data["services"]], []
    for start, lines in mermaid_blocks(text):
        label = {}
        for line in lines:
            for m in NODE.finditer(ARROW.sub(" ", line)):
                label.setdefault(m.group(1), m.group(2) if m.group(2) is not None else m.group(3))

        def services(node):  # the services named in its label, else the service whose node it is
            named = [i for i in ids if re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", label.get(node, ""))]
            return named or ([by_node[node]] if node in by_node else [])

        for a, sign, b, n in flowchart(lines)[0]:
            dotted, left, right = "." in sign, sign.startswith("<"), sign[-1] in ">ox"
            for x in services(a):
                for y in services(b):
                    if x == y:
                        continue
                    one, kind, two = (y, "->", x) if left and not right else (x, "<->" if left else "->", y)
                    edge = next((e for e in data["edges"] if (e["from"], e["arrow"], e["to"]) == (one, kind, two)
                                 or kind == "<->" == e["arrow"] and (e["to"], e["from"]) == (one, two)
                                 or not (left or right) and {e["from"], e["to"]} == {one, two}), None)
                    where = f"{page}:{start + n}: the diagram draws {one} {kind if left or right else '---'} {two}"
                    if edge is None:
                        out.append(f"{where}, an arrow {DATA} has no edge for; draw only edges of the data with their direction "
                                   "and arrow, or add the edge there with its evidence")
                    elif proved(data, edge) and dotted:
                        out.append(f"{where} dotted ({sign}), but the edge is proved; draw it solid (-->)")
                    elif not proved(data, edge) and not dotted:
                        out.append(f"{where} solid ({sign}), but the edge has no evidence or passing recipe; draw it dotted (-.->), "
                                   f"or prove it in {DATA}")
    return out


def links(text):
    """Every web address on a page, then its relative links."""
    found = [u.rstrip(".,;:") for u in URL.findall(text)]
    for a, b in re.findall(r"\]\(([^)\s]+)\)|(?:src|href)=[\"']([^\"']+)[\"']", text):
        if not (a or b).startswith("http"):
            found.append(a or b)
    return found


def without_fences(text):
    """The page with fenced code blocks and HTML comments blanked out, preserving line numbers."""
    kept, fence = [], ""
    for line in text.splitlines():
        mark = re.match(r" {0,3}(`{3,}(?=[^`]*$)|~{3,})(.*)", line)
        if fence and not (mark and mark.group(1).startswith(fence) and not mark.group(2).strip()):
            kept.append("")
        elif mark:
            fence = "" if fence else mark.group(1)
            kept.append("")
        else:
            kept.append(line)
    return re.sub(r"<!--.*?-->", lambda m: "\n" * m.group().count("\n"), "\n".join(kept), flags=re.S)


def heading_slug(raw):
    text = re.sub(r"\s+#+\s*$", "", raw.strip())
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).replace("`", "").replace("*", "")
    text = re.sub(r"[^\w\- ]", "", text.strip().lower(), flags=re.UNICODE)
    return text.replace(" ", "-")


def markdown_anchors(text):
    """All valid fragment targets of a Markdown page: GitHub heading slugs (with -1, -2), <a name>, and id."""
    plain = without_fences(text)
    anchors = set()
    counts = {}
    for m in re.finditer(r"^ {0,3}#{1,6}[ \t]+(.+)$", plain, re.M):
        slug = heading_slug(m.group(1))
        if not slug:
            continue
        if slug not in anchors and slug not in counts:
            counts[slug] = 0
            anchors.add(slug)
        else:
            k = counts.get(slug, 0) + 1
            while f"{slug}-{k}" in anchors:
                k += 1
            counts[slug] = k
            anchors.add(f"{slug}-{k}")
    for m in re.finditer(r"""<a\b[^>]*\bname\s*=\s*["']([^"']+)["']""", plain, re.I):
        anchors.add(m.group(1))
    for m in re.finditer(r"""<[A-Za-z][\w-]*\b[^>]*\bid\s*=\s*["']([^"']+)["']""", plain, re.I):
        anchors.add(m.group(1))
    return anchors


def anchor_problems(data, page, text, anchors_cache):
    """Broken #anchor links on a Markdown page (same-page #frag, relative file.md#frag, or hub#frag)."""
    plain, _, _ = without_code(text)
    out = []

    def anchors_of(rel_path):
        if rel_path not in anchors_cache:
            try:
                anchors_cache[rel_path] = markdown_anchors(read(rel_path))
            except OSError:
                anchors_cache[rel_path] = None
        return anchors_cache[rel_path]

    for m in re.finditer(r"\]\(([^)\s]+)\)|\bhref\s*=\s*[\"']([^\"']+)[\"']", plain, re.I):
        target = m.group(1) if m.group(1) is not None else m.group(2)
        where = f"{page}:{line_of(plain, m.start())}"
        if target.startswith("#"):
            frag = urllib.parse.unquote(target[1:])
            valid = anchors_of(page) or set()
            if not frag or frag not in valid:
                out.append(f"{where}: broken anchor {target}; no such heading or anchor in {page}")
            continue
        if "#" not in target or target.startswith("mailto:"):
            continue
        if target.startswith(("http://", "https://")):
            base, _, raw_frag = target.partition("#")
            if base.rstrip("/") == data["hub"].rstrip("/"):
                dest = "README.md"
            else:
                own = own_file(data, target)
                dest = own if own.endswith(".md") else ""
        else:
            rel, _, raw_frag = target.partition("#")
            dest = os.path.normpath(os.path.join(os.path.dirname(page), rel)) if rel.endswith(".md") else ""
        if dest:
            frag = urllib.parse.unquote(raw_frag)
            valid = anchors_of(dest)
            if valid is not None and (not frag or frag not in valid):
                out.append(f"{where}: broken anchor #{raw_frag} in {dest}; no such heading or anchor")
    return out


def url_security_problems(where, url):
    """Block plain http://, private/loopback/local addresses, punycode hosts, and look-alike domains."""
    out = []
    if url.lower().startswith("http://"):
        out.append(f"{where}: {url} uses plain http://; use https://")
    try:
        parts = urllib.parse.urlsplit(url)
        raw_host = (parts.hostname or "").rstrip(".")
    except ValueError:
        return out + [f"{where}: {url} is not a valid URL"]
    host = raw_host.lower()
    if not host:
        return out + [f"{where}: {url} has no host"]
    is_local = host == "localhost" or host.endswith(".localhost") or host.endswith(".local")
    is_ip = False
    try:
        ip = ipaddress.ip_address(host.split("%")[0])
        is_ip = True
        addrs = [ip, ip.ipv4_mapped] if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped else [ip]
        if any(a.is_private or a.is_loopback or a.is_link_local or a.is_unspecified or a.is_reserved or a.is_multicast or not a.is_global
               for a in addrs):
            is_local = True
    except ValueError:
        pass
    if is_local:
        out.append(f"{where}: {url} points to a private or loopback address ({host}); remove it")
        return out
    if is_ip:
        return out
    ascii_host = host
    if not host.isascii():
        try:
            ascii_host = host.encode("idna").decode("ascii").lower()
        except UnicodeError:
            ascii_host = "xn--invalid"
    if "xn--" in ascii_host or any(lbl.startswith("xn--") for lbl in ascii_host.split(".")):
        out.append(f"{where}: {url} uses a punycode host ({host}); use an ASCII trusted host")
        return out
    bare = host[4:] if host.startswith("www.") else host
    if bare not in TRUSTED_HOSTS:
        for trusted in TRUSTED_HOSTS:
            ratio = max(difflib.SequenceMatcher(None, host, trusted).ratio(),
                        difflib.SequenceMatcher(None, bare, trusted).ratio())
            if ratio >= 0.85:
                out.append(f"{where}: {url} uses a look-alike domain ({host} resembles {trusted}); fix the host")
                break
    return out


def tried_problems(data):
    """Schema, item id, date (no future date vs YUNIVERSE_TODAY), and 40-char hex commit SHA checks on data/tried.json."""
    try:
        raw_text = read(TRIED)
    except OSError:
        return [f"{TRIED}: missing; run {TRY}"]
    try:
        parsed = json.loads(raw_text)
    except ValueError as error:
        return [f"{TRIED}: invalid JSON ({error})"]
    if not isinstance(parsed, dict):
        return [f"{TRIED}: must be a JSON object"]
    try:
        day = today()
    except ValueError:
        return [f"YUNIVERSE_TODAY={os.environ.get('YUNIVERSE_TODAY')!r} is no day; write it as YYYY-MM-DD"]
    known_items = {i["id"]: i for i in items(data)}
    out = []
    for name, entry in parsed.items():
        if name not in known_items:
            out.append(f"{TRIED}: unknown item {name!r}; remove it or add it to {DATA}")
        if not isinstance(entry, dict):
            out.append(f"{TRIED}: {name} must be a JSON object")
            continue
        if not isinstance(entry.get("command"), str) or not entry["command"].strip():
            out.append(f"{TRIED}: {name} needs a non-empty command string")
        if not isinstance(entry.get("ran"), str) or not re.fullmatch(r"[0-9a-f]{64}", entry["ran"]):
            out.append(f"{TRIED}: {name} does not say what ran (`ran`, a sha256), so it is no pass; run {TRY} {name}")
        packages = entry.get("packages", {})
        if not isinstance(packages, dict) or not all(isinstance(v, str) and VERSION.fullmatch(v) for v in packages.values()):
            out.append(f"{TRIED}: {name} has invalid packages {packages!r}; expected {{package: version that ran}}")
        elif passed(data, name):
            out += [f"{TRIED}: {name} does not say which version of {package} ran; run {TRY} {name}"
                    for package in map(package_name, npm_packages(known_items[name])) if package not in packages]
        date_val = entry.get("date")
        if not isinstance(date_val, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_val):
            out.append(f"{TRIED}: {name} has invalid date {date_val!r}; expected YYYY-MM-DD")
        else:
            try:
                parsed_day = datetime.date.fromisoformat(date_val)
            except ValueError:
                out.append(f"{TRIED}: {name} has invalid date {date_val!r}; expected YYYY-MM-DD")
            else:
                if parsed_day > day:
                    out.append(f"{TRIED}: {name} date {date_val} is in the future (today is {day.isoformat()})")
        commits = entry.get("commits")
        if not isinstance(commits, dict) or not commits:
            out.append(f"{TRIED}: {name} needs a non-empty commits object")
        else:
            for repo, sha in commits.items():
                if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-fA-F]{40}", sha):
                    out.append(f"{TRIED}: {name} commit for {repo} must be a 40-char hex SHA, got {sha!r}")
    return out


def without_code(text):
    """(the page with code and comments blanked out, the code, the line of a fence that is never closed or 0)."""
    kept, code, fence, opened = [], [], "", 0
    for n, line in enumerate(text.splitlines(), 1):
        mark = re.match(r" {0,3}(`{3,}(?=[^`]*$)|~{3,})(.*)", line)
        if fence and not (mark and mark.group(1).startswith(fence) and not mark.group(2).strip()):
            code.append(line)
            kept.append("")
        elif mark:
            fence, opened = ("", 0) if fence else (mark.group(1), n)
            kept.append("")
        else:
            code += [m.group(2) for m in re.finditer(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", line)]
            kept.append(re.sub(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", "", line))
    plain = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group().count("\n"), "\n".join(kept), flags=re.S)
    return plain, code, opened


TAG = re.compile(r"""<(/?)([A-Za-z][\w-]*)((?:"[^"]*"|'[^']*'|[^<>"'])*)>""")


def markup_problems(text):
    """(line, problem) of the HTML and fences of a published page."""
    plain, _, opened = without_code(text)
    out, stack = [(opened, "this code fence is never closed; add its end")] if opened else [], []
    out += [(line_of(plain, m.start()), f"<{m.group(1)}> does not belong on a page; remove it")
            for m in re.finditer(r"<(script|iframe|object|embed)\b", plain, re.I)]
    out += [(line_of(plain, m.start()), "an image without alt text; describe it") for m in re.finditer(r"!\[\s*\]\(", plain)]
    out += [(line_of(plain, m.start()), "a link that runs code; use a web address")
            for m in re.finditer(r"(?:\]\(|\b(?:href|src)\s*=\s*[\"']?)\s*(?:javascript|vbscript|data):", plain, re.I)]
    for m in TAG.finditer(plain):
        close, name, attrs, n = m.group(1), m.group(2).lower(), m.group(3), line_of(plain, m.start())
        if re.search(r"""(?:^|[\s"'/])on\w+\s*=""", re.sub(r"""=\s*(?:"[^"]*"|'[^']*')""", "= ", attrs), re.I):
            out.append((n, f"<{name}> has an on* attribute; remove it"))
        if name == "img" and not re.search(r"""\balt\s*=\s*(?:"[^"]*[^"\s][^"]*"|'[^']*[^'\s][^']*')""", attrs, re.I):
            out.append((n, "an image without alt text; describe it"))
        if name not in ("details", "summary", "div"):
            continue
        if not close:
            stack.append((name, n))
        elif stack and stack[-1][0] == name:
            stack.pop()
        else:
            out.append((n, f"</{name}> closes nothing that is open here"))
    return out + [(n, f"<{name}> is never closed; add </{name}>") for name, n in stack]


INSTALL = re.compile(
    r"(?<![\w./-])(npx|bunx|uvx|pipx (?:run|install)|uv tool (?:run|install)|uv add|(?:uv )?pip3? install|cargo install|git clone"
    r"|(?:npm|pnpm|yarn|bun) (?:i|install|add|exec|dlx|x)|brew install|go install|gem install)(?![\w./-])([^\n;&|#<>]*)")
SOURCE_FLAGS = ("--from", "--git", "--package", "-p", "--with")
VALUE_FLAGS = ("--branch", "-b", "--depth", "--tag", "--rev", "--root", "--python", "--bin", "--features", "--version", "--extra")


def installs(code):
    """(program, package name or address) of everything these shell lines fetch and run."""
    for m in INSTALL.finditer(code.replace("\\\n", " ").replace(",", " ").replace('"', " ").replace("'", " ")):
        program, words = m.group(1), m.group(2).replace("=", " ").split()
        named, plain = [], []
        while words:
            word = words.pop(0)
            if word in SOURCE_FLAGS and words:
                named.append(words.pop(0))
            elif word in VALUE_FLAGS and words:
                words.pop(0)
            elif not word.startswith("-"):
                plain.append(word)
        if not named and program in ("npx", "bunx", "uvx", "git clone", "pipx run", "uv tool run"):
            plain = plain[:1]  # the rest are arguments of what runs
        for source in named or plain:
            if not source.startswith((".", "/", "~", "$")):
                yield program, source


def install_problems(data, code):
    """Install commands whose source is neither a repo of the owner nor a package of a member repo."""
    known = {n.lower() for n in repos(data)[0]} | {"yuniverse"}
    for program, source in dict.fromkeys(installs(code)):
        address = re.sub(r"^(?:git\+)?(?:ssh://)?git@github\.com[:/]|^github:", "https://github.com/", re.sub(r"^git\+", "", source))
        fetched = repo_name(data, address) if re.search(r"[:/]", address) and not address.startswith("@") \
            else re.sub(r"(?<=.)(?:@|\[|[=<>~]=).*", "", address)
        if fetched.lower() not in known:
            yield f"`{program}` fetches {source}, which is not a package or repo in {DATA}; fix the name"


def labels(lines):
    """The texts a diagram shows."""
    text = "\n".join(line for line in lines if not line.lstrip().startswith("%%"))
    return re.findall(r'"([^"]*)"', text) + re.findall(r"[\[({|]([^\"\[\](){}|\n]+)[\])}|]", text)


def service_words(data, lines):
    """(services a diagram names in order, names that look like a service but are none)."""
    ids, named, wrong = {s["id"] for s in data["services"]}, [], []
    others = {i["id"] for i in data.get("projects", []) + data.get("papers", [])}
    for piece in (p.strip() for label in labels(lines) for p in re.split(r"<br\s*/?>|\s+[/·,&+]\s+", label)):
        for word in (w.strip("()·,.:;/").lower() for w in piece.split()):
            # A misspelt name: the only word there and written like one, or almost the name of a service.
            alike = [i for i in ids if ("-" in i) == ("-" in word)]
            if word in ids:
                named.append(word)
            elif word not in others and (re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)+", piece) or difflib.get_close_matches(word, alike, 1, 0.8)):
                wrong.append(word)
    return named, wrong


def hub_shape(data, text):
    """What both hub READMEs must share, as (name of the part, value, how to say it)."""
    plain = re.sub(r"^```.*?^```$", "", text, flags=re.M | re.S)
    heads = re.findall(r"^(#{2,}) (.*)$", plain, re.M)
    flow = re.findall(r"^### (\d+)\.", plain, re.M)
    urls = collections.Counter(u for u in links(text) if not re.fullmatch(r"README(\.ko)?\.md", u))
    charts = [(sorted(d), [x[:3] for x in e]) for e, d, _ in (flowchart(lines) for _, lines in mermaid_blocks(text))]
    names = [service_words(data, lines)[0] for _, lines in mermaid_blocks(text)]
    return {"sections": [h for h, _ in heads], "workflows": flow, "links": urls, "diagrams": charts, "services in the diagrams": names,
            "`🔒 Private` marks": plain.count("🔒 Private"), "`Public Repo` links": plain.count("[Public Repo ↗]"),
            "`Website` links": plain.count("[Website ↗]"), "`App Store` links": plain.count("[App Store ↗]")}


def repo_files():
    """The path of every file of this repo, tracked or about to be."""
    run = subprocess.run(["git", "-C", ROOT, "ls-files", "-z", "-co", "--exclude-standard"], capture_output=True) \
        if shutil.which("git") else None
    if run and run.returncode == 0 and run.stdout:
        return [p for p in run.stdout.decode("utf-8", "surrogateescape").split("\0") if p and os.path.isfile(os.path.join(ROOT, p))]
    return [os.path.relpath(os.path.join(folder, f), ROOT) for folder, _, names in os.walk(ROOT) for f in names
            if not {".git", "__pycache__"} & set(os.path.relpath(folder, ROOT).split(os.sep))]


def hidden_chars(text):
    for m in INVISIBLE.finditer(text):
        around = (text[m.start() - 1:m.start()], text[m.end():m.end() + 1])
        # A joiner between two emoji makes one emoji of them.
        if m.group() != "\u200d" or not all(c and (c == "\ufe0f" or unicodedata.category(c) in ("So", "Sk")) for c in around):
            yield m


def file_problems():
    """Secrets, personal data, invisible characters and unsafe SVG in any text file of the repo."""
    out = []
    for path in sorted(repo_files()):
        with open(os.path.join(ROOT, path), "rb") as f:
            raw = f.read()
        if b"\0" in raw and not path.endswith((".md", ".svg", ".txt", ".json", ".py", ".sh")):
            continue  # a binary file
        text = raw.decode("utf-8", "replace")
        for what, pattern in (("a secret-like token", SECRETS), ("an email address", EMAIL), ("a local home path", LOCAL_PATH)):
            out += [f"{path}:{line_of(text, m.start())}: {what}; remove it" for m in pattern.finditer(text)]
        out += [f"{path}:{line_of(text, m.start())}: an invisible character U+{ord(m.group()):04X}; remove it" for m in hidden_chars(text)]
        if path.lower().endswith(".svg"):
            out += [f"{path}:{line_of(text, m.start())}: an SVG here holds no script, event handler, foreignObject or outside link; "
                    f"remove `{m.group().strip()}`" for m in BAD_SVG.finditer(text)]
    return out


def jobs_on_page(text):
    """The requests in the jobs table of a page, or None when the page has no jobs markers."""
    span = block_span(text, "jobs")
    if not span:
        return None
    rows = [line[1:].split(" | ")[0].strip() for line in text[span[0]:span[1]].splitlines() if line.startswith("| ")]
    return rows[2:]  # after the header and its rule


def paths_in_current(text):
    """The paths llms.txt lists as current."""
    section = re.search(r"^## Jobs you can run now$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return set(re.findall(r"^- ([\w.-]+(?: -> [\w.-]+)+)$", section.group(1), re.M)) if section else set()


def flow_note_problems(data, page, text):
    """A flow step that draws an unproved edge has to say so, in that step's own line."""
    if page not in HUBS:
        return []
    lang, note = HUBS[page], TEXT[HUBS[page]]["not_run"]
    span = block_span(text, "flows")
    body = text[span[0]:span[1]] if span else ""
    out = []
    for n, flow in enumerate(data.get("flows", []), 1):
        for k, step in enumerate(flow.get("steps") or [], 1):
            if not step_unproved(data, step):
                continue
            shown = step["text"][lang]
            at = body.find(shown)
            end = body.find("\n", at) if at != -1 else -1
            line = "" if at < 0 else body[at:end if end != -1 else None]
            if note not in line:
                out.append(f"{page}: flow {n} step {k} uses an edge that was not run, and does not say {note!r}")
    return out


def jobs_problems(data, texts):
    """Current jobs were run at the recorded heads: every path of llms.txt link by link, every request of the hub
    pages as a whole. Both hub pages list the same requests."""
    out, heads = [], repo_heads()
    paths, current = job_paths(data), current_paths(data, heads)
    for path in paths:
        names = path.split(" -> ")
        for left, right in zip(names, names[1:]):
            edge = edge_between(data, left, right)
            if edge is None or not proved(data, edge):
                out.append(f"jobs: {left} -> {right} is listed, but that edge is not proved")
    for path in current:
        for name in path.split(" -> "):
            if not service_current(data, name, heads):
                out.append(f"jobs: {path} is current, but {name} was not tried at the head in {STATE}")
        names = path.split(" -> ")
        for left, right in zip(names, names[1:]):
            recipe = (edge_between(data, left, right) or {}).get("recipe")
            if recipe and not recipe_current(data, recipe, heads):
                out.append(f"jobs: {path} is current, but recipe {recipe} was not tried at the head in {STATE}")
    for path in sorted(paths_in_current(texts.get(LLMS, "")) - set(current)):
        out.append(f"{LLMS}: current jobs include {path}, which is not proved or not tried at the heads in {STATE}")
    shown = {}
    for page in (p for p in HUBS if p in texts):
        recipe_of = {markdown_ask(r["ask"][HUBS[page]]): r["id"] for r in data.get("recipes", []) if r.get("ask")}
        rows = jobs_on_page(texts[page]) or []
        shown[page] = [recipe_of.get(row) for row in rows]
        for row, recipe in zip(rows, shown[page]):
            if recipe is None or not recipe_current(data, recipe, heads):
                out.append(f"{page}: current jobs include {row!r}, which did not run from start to end at the heads in {STATE}")
            elif not agent_did(data, recipe):
                out.append(f"{page}: current jobs include {row!r}, which no agent did twice in a row as it is now")
    if len(shown) == len(HUBS) and shown["README.md"] != shown["README.ko.md"]:
        out.append("README.ko.md: current jobs differ from README.md")
    for page in HUBS:
        if page in texts:
            out += flow_note_problems(data, page, texts[page])
    return out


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
    catalog_path = os.path.join(ROOT, CATALOG)
    try:
        with open(catalog_path, "rb") as f:
            catalog_bytes = f.read()
    except OSError:
        problems.append(f"{CATALOG}: missing; run {BUILD}")
    else:
        if catalog_bytes != catalog_json(data).encode("utf-8"):
            problems.append(f"{CATALOG}: differs from {DATA}; run {BUILD}")

    try:
        data_raw = read(DATA)
    except OSError:
        data_raw = ""
    seen_data_urls = set()
    for m in URL.finditer(data_raw):
        u = m.group(0).rstrip(".,;:")
        if u not in seen_data_urls:
            seen_data_urls.add(u)
            problems += url_security_problems(f"{DATA}:{line_of(data_raw, m.start())}", u)

    # Both hub READMEs say the same.
    if all(p in texts for p in HUBS):
        en, ko = (hub_shape(data, texts[p]) for p in HUBS)
        for part in en:
            if en[part] == ko[part]:
                continue
            if part == "links":
                detail = "; ".join(f"{side} lacks {', '.join(sorted(gone))}" for side, gone in
                                   (("README.ko.md", en[part] - ko[part]), ("README.md", ko[part] - en[part])) if gone)
            elif part == "diagrams":
                detail = "nodes or arrows differ"
            elif part == "services in the diagrams":
                detail = "; ".join(f"diagram {n}: {', '.join(b) or 'none'} instead of {', '.join(a) or 'none'}"
                                   for n, (a, b) in enumerate(zip(en[part], ko[part]), 1) if a != b) or "one diagram more or less"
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
    anchors_cache = {p: markdown_anchors(texts[p]) for p in PAGES if p in texts}
    for page, text in texts.items():
        for start, lines in mermaid_blocks(text):
            problems += [f"{page}:{start + n}: mermaid {what}; fix the diagram" for n, what in flowchart(lines)[2]]
        if page in PAGES:
            problems += diagram_problems(data, page, text)
            problems += anchor_problems(data, page, text, anchors_cache)
        seen = list(dict.fromkeys(links(text)))
        for url in seen:
            where = f"{page}:{line_of(text, text.index(url))}"
            if url.lower().startswith(("http://", "https://")):
                problems += url_security_problems(where, url)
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
        problems += [f"{page}: the diagram names {word}, which is no service in {DATA}; fix the name"
                     for _, lines in mermaid_blocks(text) for word in service_words(data, lines)[1]]
        problems += [f"{page}:{n}: {what}" for n, what in markup_problems(text)]
        problems += [f"{page}: {what}" for what in install_problems(data, "\n".join(without_code(text)[1]))]
        problems += [f"{page}:{line_of(text, m.start())}: a phone number; remove it" for m in PHONE.finditer(text)]
        shown = html.unescape(text)
        if shown != text:
            problems += [f"{page}: an invisible character U+{ord(m.group()):04X} written as an entity; remove it" for m in hidden_chars(shown)
                         if m.group() not in text]

    # Nothing is published that was not run, and no quote is made up.
    problems += tried_problems(data) + tools_problems(data) + asked_problems(data) + made_problems(data)
    for i in items(data):
        record = tried().get(i["id"])
        if (i["shown"] or record) and not passed(data, i["id"]):
            what = f"what {i['id']} runs, or an item before it, is not what passed" \
                if isinstance(record, dict) and record.get("command") == i["text"] else f"no pass for exactly `{i['text']}`"
            problems.append(f"{TRIED}: {what}; run {TRY} {i['id']}")
    for e in data["edges"]:
        proof = e.get("evidence") or {}
        if proof.get("page") in texts and proof["text"] not in texts[proof["page"]]:
            problems.append(f"{proof['page']}: no longer says what {DATA} quotes for {e['from']} {e['arrow']} {e['to']}: {proof['text']}; "
                            "quote what it says now, or set the evidence to null")
    return problems + jobs_problems(data, texts) + file_problems()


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
    missing = quotes_missing(data, name, readme)
    if missing:
        recent, why = removed_recently(data, name, info.get("default_branch") or "HEAD", [text for _, text, _ in missing])
        for quote, text, linked in missing:
            suggestion = suggest_quote(data, text, readme, linked)
            hint = f"; suggest: {suggestion}" if suggestion else ""
            if text in recent:
                warnings.append(f"{where}: README no longer contains the {quote}, in commits after {recent[text]} that the "
                                f"repo watch has not recorded yet; {REPORT} lists them{hint}")
            else:
                faults.append(f"{where}: README no longer contains the {quote}; {why.get(text, '')}update {DATA}{hint}")
    start = item.get("start") or {}
    if start.get("readme") and start["command"] in readme:
        warnings.append(f"{where}: README has our start command now; remove `readme` from its start in {DATA}")
    return faults, warnings


def readme_at(data, name, ref):
    """The README of a repo at a commit, or None when it cannot be read."""
    code, out, err = gh("api", f"repos/{owner(data)}/{name}/readme?ref={ref}", "-H", "Accept: application/vnd.github.raw")
    if code != 0:
        log(f"{owner(data)}/{name}: README at {ref[:7]} could not be read: {(err or out).strip()[:200]}")
        return None
    return out


def commits_after(data, name, sha, branch):
    """[(day, sha)] of every commit of the branch after sha, oldest first. GitHub answers one page at a time.
    Raises ValueError when not all of them can be read."""
    dated, page = {}, 1
    while True:
        code, out, err = gh("api", f"repos/{owner(data)}/{name}/compare/{sha}...{branch}?per_page=100&page={page}")
        if code != 0:
            raise ValueError((err or out).strip()[:200])
        answer, known = json.loads(out), len(dated)
        for c in answer.get("commits") or []:
            dated.setdefault(c["sha"], datetime.date.fromisoformat(c["commit"]["committer"]["date"][:10]))
        total = answer.get("total_commits") or 0
        if len(dated) >= total:
            return [(day, c) for c, day in dated.items()]
        if len(dated) == known:
            raise ValueError(f"only {known} of {total} commits could be read")
        page += 1


def removed_recently(data, name, branch, texts):
    """({quote: short recorded sha}, {quote: why it fails}) for quotes the current README lacks.

    A quote waits for the daily repo watch (a warning) only when the README at the head the watch recorded
    still had it, and so did the README at the last commit older than PENDING_DAYS: then a commit of the
    last PENDING_DAYS removed it. A quote already gone at the recorded head, or removed earlier, fails,
    whatever else changed lately."""
    sha = repo_heads().get(name)
    if not sha:
        return {}, {t: "the repo watch has recorded no head for it; " for t in texts}
    at_head = readme_at(data, name, sha)
    if at_head is None:
        return {}, {t: f"the README at the recorded head {sha[:7]} could not be read; " for t in texts}
    why = {t: f"it was already gone at {sha[:7]}, the head the repo watch recorded; " for t in texts if t not in at_head}
    kept = [t for t in texts if t in at_head]
    if not kept:
        return {}, why
    try:
        dated = commits_after(data, name, sha, branch)
        if not dated:  # nothing after the recorded head: the README there is the current one
            return {}, {**why, **{t: f"it was already gone at {sha[:7]}, the head the repo watch recorded; " for t in kept}}
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        log(f"{owner(data)}/{name}: commits after {sha[:7]} could not be dated: {error}")
        return {}, {**why, **{t: f"the commits after {sha[:7]} could not all be read; " for t in kept}}
    old = [(day, c) for day, c in dated if (today() - day).days > PENDING_DAYS]
    before = readme_at(data, name, old[-1][1]) if old else at_head  # the README the grace period started from
    if before is None:
        return {}, {**why, **{t: f"the README at {old[-1][1][:7]} could not be read; " for t in kept}}
    recent = {t: sha[:7] for t in kept if t in before}
    for t in kept:
        if t not in before:
            why[t] = (f"a commit after {sha[:7]} removed it by {old[-1][0].isoformat()} ({old[-1][1][:7]}), more than "
                      f"{PENDING_DAYS} days ago, and the repo watch has not recorded it; ")
    return recent, why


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


def audit_app_store(data):
    """(faults, warnings): an app of the App Store developer account that no service links in app_store.
    Only the developer id is sent. A new app on sale fails the daily audit until its service shows it."""
    developer = data.get("app_store_developer")
    if not developer:
        return [], []
    base = os.environ.get("YUNIVERSE_APP_STORE") or "https://itunes.apple.com"
    url = f"{base}/lookup?id={urllib.parse.quote(str(developer))}&entity=software&limit=200"
    try:
        with urllib.request.urlopen(url, timeout=15) as answer:
            found = json.load(answer).get("results") or []
    except urllib.error.HTTPError as error:
        return [], [f"App Store developer {developer}: the lookup answered HTTP {error.code}"]
    except Exception as error:  # offline, a timeout or a broken answer says nothing about the apps
        return [], [f"App Store developer {developer}: {error}"]
    linked = {APP_STORE.fullmatch(s["app_store"]).group(1) for s in data["services"]
              if isinstance(s.get("app_store"), str) and APP_STORE.fullmatch(s["app_store"])}
    apps = [a for a in found if a.get("wrapperType") == "software" and a.get("trackId")]
    log(f"App Store developer {developer}: {len(apps)} apps, {len(linked)} linked")
    return [f"App Store app '{a.get('trackName', '?')}' (id{a['trackId']}) is not linked; add app_store to its service in {DATA}"
            for a in apps if str(a["trackId"]) not in linked], []


REGISTRIES = {  # program: (where its packages are described, the fields of the answer that can name the repo)
    "npx": (os.environ.get("YUNIVERSE_NPM") or "https://registry.npmjs.org", "{}/{}/latest"),
    "uvx": (os.environ.get("YUNIVERSE_PYPI") or "https://pypi.org", "{}/pypi/{}/json"),
}


def audit_package(data, program, name):
    """(faults, warnings) of a package that visitors run by name. Only the name is sent to the registry."""
    base, path = REGISTRIES[program]
    where, want = f"{program} {name}", f"{owner(data)}/{name}".lower()
    try:
        with urllib.request.urlopen(path.format(base, name), timeout=15) as answer:
            info = json.load(answer)
    except urllib.error.HTTPError as error:
        if error.code in (404, 410):
            return [f"{where}: the registry has no such package (HTTP {error.code}); take the command off the pages"], []
        return [], [f"{where}: the registry answered HTTP {error.code}"]
    except Exception as error:
        return [], [f"{where}: {error}"]
    if program == "npx":
        found = info.get("repository") or ""
        found = [found.get("url", "") if isinstance(found, dict) else found]
    else:
        found = list(((info.get("info") or {}).get("project_urls") or {}).values())
    found = [f for f in found if f]
    address = re.compile(r"(?:(?:git\+)?(?:https|ssh|git)://(?:git@)?(?:www\.)?github\.com/|git@github\.com:|github:)?"
                         rf"{re.escape(want)}(?:\.git)?/?(?:#.*)?", re.I)
    if any(address.fullmatch(f) for f in found):
        return [], []
    return [f"{where}: the registry says it comes from {', '.join(found) or 'no repository'}, not from {want}; "
            "take the command off the pages until that is cleared up"], []


def today():
    """The day audit counts from: YUNIVERSE_TODAY (YYYY-MM-DD), else today in UTC."""
    text = os.environ.get("YUNIVERSE_TODAY")
    return datetime.date.fromisoformat(text) if text else datetime.datetime.now(datetime.timezone.utc).date()


def verified_path():
    """Where `try --no-record` notes its passes: the .git folder that every worktree of this repo shares, or None."""
    try:
        run = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=ROOT, capture_output=True, text=True, errors="replace")
    except OSError:
        return None
    folder = os.path.join(ROOT, run.stdout.strip())
    return os.path.join(folder, VERIFIED) if run.returncode == 0 and run.stdout.strip() and os.path.isdir(folder) else None


def verified():
    """The passes of the runs that recorded nothing in data/tried.json; empty when there is no readable note."""
    path = verified_path()
    try:
        with open(path or os.devnull, encoding="utf-8") as f:
            parsed = json.load(f)
    except (OSError, ValueError):
        return {}
    return {n: p for n, p in parsed.items() if isinstance(p, dict)} if isinstance(parsed, dict) else {}


def note_verified(passes, failed):
    """Add these passes to the note and take the failed items out. The file is replaced whole, never half written."""
    path = verified_path()
    if not path:
        log(f"warning: no .git folder to keep {VERIFIED} in, so audit will not know of these passes")
        return
    new = {**{n: p for n, p in verified().items() if n not in failed}, **passes}
    fresh = f"{path}.{os.getpid()}"
    try:
        with open(fresh, "w", encoding="utf-8") as f:
            json.dump(new, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(fresh, path)
    except OSError as error:
        log(f"warning: {VERIFIED} could not be written ({error}), so audit will not know of these passes")
        try:
            os.remove(fresh)
        except OSError:
            pass


def stale_passes(data, day):
    """Published items whose last pass, recorded or of a weekly `try --no-record`, is older than STALE_DAYS:
    the weekly run stopped or keeps failing."""
    out, noted = [], verified()
    for i in items(data):
        if not i["shown"] or not passed(data, i["id"]):
            continue  # check already fails on a missing pass
        date = tried()[i["id"]].get("date") or ""
        again = noted.get(i["id"], {})
        if ran_as(data, i["id"], again) and date < str(again.get("date")) <= day.isoformat():
            date = again["date"]
        try:
            age = (day - datetime.date.fromisoformat(date)).days
        except ValueError:
            age = None
        if age is None or age > STALE_DAYS:
            out.append(f"{TRIED}: the pass of {i['id']} is {f'{age} days old ({date})' if age is not None else f'undated ({date!r})'}, "
                       f"more than {STALE_DAYS}; run {TRY} {i['id']} again, and see why the weekly run did not")
    return out


def audit(data):
    try:
        day = today()
    except ValueError:
        return [f"YUNIVERSE_TODAY={os.environ.get('YUNIVERSE_TODAY')!r} is no day; write it as YYYY-MM-DD"]
    public, private = repos(data)
    packages = sorted({(p, re.sub(r"(?<=.)@.*", "", s)) for i in items(data) for p, s in installs(i["text"])
                       if p in REGISTRIES and not re.search(r"[:/]", s)})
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
        jobs += [pool.submit(audit_package, data, *package) for package in packages]
        jobs += [pool.submit(audit_link, url) for url in sorted(urls)]
        jobs.append(pool.submit(audit_app_store, data))
        results = [job.result() for job in jobs]
    for _, warnings in results:
        for w in warnings:
            log(f"warning: {w}")
    log(f"audited {len(public)} public repos, {len(private)} private services, {len(packages)} packages, "
        f"{len(urls)} outside links")
    return [f for faults, _ in results for f in faults] + stale_passes(data, day)


# --- tools --------------------------------------------------------------------------------------

HUB = "meta-agentic-mcp"
HUB_SERVE = f"npx {HUB} serve"
TOOL_NAME = re.compile(r"[A-Za-z0-9_.-]{1,128}")
ABOUT = 160  # characters of a tool's description that are kept
SHOWN = 8  # answers `find` prints at most
WORTH = 0.3  # of the best score, below which an answer is left out
# How a Korean word begins: what the servers, which describe their tools in English, call it. The longest beginning that
# fits counts. "a b" asks for both words, "a|b" for either.
KOREAN = {
    # any tool
    "가져오": "import", "불러오": "load|import", "내보내": "export", "저장": "save", "만들": "create|generate|compose", "추가": "add|attach",
    "넣": "add", "등록": "register|save", "설치": "install", "연결": "connect|attach", "삭제": "delete", "지우": "erase|delete", "제거": "remove|delete",
    "고치": "edit|update", "수정": "edit|update", "편집": "edit", "바꾸": "update|change", "변경": "change", "변환": "transform", "옮기": "transpose|move",
    "이동": "move", "복사": "copy|duplicate", "복제": "duplicate", "합치": "merge|join", "합쳐": "merge|join", "잘못": "breaks|conflict", "다르": "conflict|disagree|different", "다를": "conflict|disagree|different", "나누": "split", "찾": "list|search|find", "검색": "search",
    "보기": "view", "보여": "view", "목록": "list", "확인": "get|verify|check", "검사": "check", "검증": "validate|verify", "비교": "compare",
    "분석": "analyze", "실행": "run|execute", "되돌리": "undo", "취소": "cancel", "중단": "cancel|stop", "멈추": "stop|cancel", "작업": "request|task",
    "복원": "restore|reopen", "되살리": "restore|reopen", "이전": "previous|earlier", "버전": "version|snapshot", "최근": "recent|newest", "상태": "state|status",
    "이력": "history", "기록": "history|record", "요청": "request", "설정": "set", "선택": "select", "미리": "preview", "차이": "diff", "영향": "impact",
    "크기": "resize|size", "확대": "zoom", "이름": "name", "규칙": "rule", "서버": "server", "도구": "tool", "파일": "file", "문서": "document",
    # git and knowledge
    "병합": "merge", "브랜치": "branch", "정책": "policy", "기준": "threshold", "감사": "audit", "안전": "safety", "추적": "trace", "가정": "assumption",
    "충돌": "conflict", "어긋": "conflict", "출처": "source", "근거": "evidence|source", "개념": "concept", "용어": "term|glossary", "사전": "glossary",
    "약어": "abbreviation", "관계": "relationship", "온톨로지": "ontology", "지식": "knowledge", "사실": "fact", "발췌": "excerpt|passage",
    "노트": "note", "메모": "note", "옵시디언": "obsidian", "색인": "index", "데이터베이스": "database", "데이터": "data", "디비": "database", "테이블": "table",
    "표": "table", "조인": "join", "경로": "path|route", "질의": "query", "쿼리": "query|sql", "질문": "question", "답": "answer", "보고서": "report", "지표": "metric",
    # pictures
    "그리": "draw|paint", "그림자": "shadow", "그림": "picture|draw", "사진": "photo|image|picture", "이미지": "image", "원": "ellipse", "동그라미": "ellipse",
    "네모": "rectangle", "선": "line|stroke", "글자": "text", "글씨": "text", "텍스트": "text", "레이어": "layer", "캔버스": "canvas", "배경": "background",
    "지우개": "eraser|erase", "좌우": "vertical|horizontal", "대칭": "symmetry|mirror", "뒤집": "flip", "회전": "rotate", "자르": "crop", "색": "color",
    "색칠": "fill|paint", "채우": "fill", "붓": "brush", "브러시": "brush", "빛": "light", "질감": "texture", "그라데이션": "gradient", "그러데이션": "gradient",
    "애니메이션": "animation", "프레임": "frame", "영상": "video", "동영상": "video", "비디오": "video", "움직": "animation",
    # music
    "음악": "audio|musical|track", "노래": "song|project", "곡": "song|project", "작곡": "compose", "소리": "audio|acoustic", "믹싱": "mixer", "믹스": "mixer",
    "악기": "instrument|preset", "트랙": "track", "드럼": "drum", "리듬": "groove|rhythm", "화음": "chord", "코드": "chord", "진행": "progression",
    "아르페지오": "arpeggio", "멜로디": "melody|motif", "변주": "variation", "음": "note", "높이": "pitch|height", "박자": "tempo|swing", "템포": "tempo",
    "빠르기": "tempo", "미디": "midi", "듣": "listen", "들어": "listen", "잔향": "reverb", "메아리": "echo", "음량": "volume"}
# Everyday English words the servers have another word for, written as in KOREAN.
ENGLISH = {
    "circle": "ellipse", "oval": "ellipse", "square": "rectangle", "draw": "paint|render", "picture": "image", "photo": "image", "movie": "video",
    "clip": "video", "write": "render|enter|save", "reorder": "reorder|move", "flatten": "flatten|merge", "undo": "undo|revert", "revert": "undo|restore",
    "reverb": "mixer effects", "echo": "mixer effects", "delay": "mixer effects", "mix": "mixer", "song": "project|composition", "music": "musical|audio",
    "beat": "drum|groove", "speed": "tempo|fps", "timing": "timing|swing", "connect": "connect|attach", "database": "database|datasource",
    "wrong": "breaks|conflict", "contradictory": "conflict|disagree", "contradiction": "conflict", "disagree": "conflict", "earlier": "cancelled|previous|history",
    "restore": "restore|reopen", "lookup": "retrieve|search", "affect": "impact|touches", "affects": "impact|touches", "break": "impact|invalidated",
    "bring": "restore|reopen", "abort": "cancel", "stop": "cancel|stop", "remove": "delete|remove", "make": "create|generate", "change": "update|change",
    "said": "source|provenance", "lately": "recent|newest", "recently": "recent|newest"}
SMALL_WORDS = {"a", "an", "and", "as", "at", "by", "for", "from", "i", "in", "into", "is", "it", "my", "of", "on", "or", "the", "to", "with",
               "does", "do", "did", "how", "this", "that", "me", "we", "who", "what", "which", "when", "where", "why", "up", "once",
               "\ub54c"}  # who asks and when, not what the job is about
TIMES = re.compile(r"\b(?:(?:last|this) (?:week|month|year)|today|yesterday)\b", re.I)  # says when, not what the job is about


COVERS = 0.6  # the part of what a query is about, by rarity, that an answer has to have more than
SMALL_PRINT = 0.45  # what a word counts for when an answer has it only in passing; one in its name or first sentence counts whole
FAINT = 0.5  # what a word that fits any job counts for, beside the others
EXACT = 0.95  # a word found in a tool's name or first sentence
HANGUL = re.compile("[\uac00-\ud7a3]")
PARTICLES = set("을를이가은는의도에로과와만")
# The syllables that end a word: a particle, or the ending of a verb. After a noun any other one makes another word of it:
# 노래방 is a place to sing, not a song.
ENDINGS = PARTICLES | set("기고자서해한할하된될들다지면어아여려줘게")
KINDS = ("request", "service", "tool")
# Words that fit any job, so they alone find nothing.
BROAD = ("make", "create", "write", "do", "get", "show", "find", "add", "run", "use", "new", "change", "만들", "하기", "보기", "보여", "찾", "쓰기", "추가",
         "넣", "look", "알려", "해줘", "바꾸")


# How a request is built, whatever it is about. English says the verb first, Korean says it last.
OPENERS = {"please", "can", "could", "you", "i", "want", "need", "to", "help", "me", "let", "us"}
ARTICLES = {"a", "an", "one", "two", "three", "some", "the", "my", "your", "our", "his", "her", "their", "this", "that", "these", "those"}
THERE = {"the", "my", "your", "our", "his", "her", "their", "this", "that", "these", "those"}  # it is there already
PLACES = {"from", "for", "with", "in", "at", "of", "on", "to", "into", "by", "about", "over", "under", "behind", "like", "and"}
PARTS = {"up", "out", "off", "down", "away", "over"}  # after a verb they make it another one: draw up, tune up
POINTERS = {"this", "that", "it", "these", "those", "everything", "\uc774\uac70", "\uc774\uac83", "\uadf8\uac70", "\uc774"}  # say nothing to put in a blank
ASKING = {"\uc918", "\ub46c", "\uc8fc\uc138\uc694", "\ud574", "\ud574\uc918", "\ud574\uc8fc\uc138\uc694", "\uc880", "\ud558\uae30"}
HOLDERS = {"file", "files", "data", "\ud30c\uc77c", "\ub370\uc774\ud130"}
OBJECT = re.compile(r"(?<=[\uac00-\ud7a3])(?:\uc744|\ub97c)$")


@functools.lru_cache(maxsize=None)
def known_tools():
    """{service: {"commit": ..., "tools": [{"name", "about", "needs", "words"}]}} as `try` recorded it; empty when unreadable."""
    try:
        parsed = json.loads(read(TOOLS))
    except (OSError, ValueError):
        return {}
    good = isinstance(parsed, dict) and all(isinstance(v, dict) and isinstance(v.get("tools"), list) for v in parsed.values())
    return parsed if good else {}


def listed_count():
    return sum(len(entry["tools"]) for entry in known_tools().values())


def listed_service(data, item):
    """The service whose own server this item starts, or ''."""
    if item.get("mcp") == HUB_SERVE:
        return "meta-agentic-mcp" if "meta-agentic-mcp" in item["services"] else ""
    return item["id"] if item.get("mcp") and item["id"] in {s["id"] for s in data["services"]} else ""


def cleaned(text):
    """What a server wrote, as plain text in one line: no hidden character, address or markup."""
    text = unicodedata.normalize("NFC", str(text or ""))
    text = INVISIBLE.sub("", re.sub(r"\s+", " ", text))
    for pattern in (r"\bhttps?://\S+|\bwww\.\S+", SECRETS, EMAIL, LOCAL_PATH):
        text = re.sub(pattern, "", text)
    return re.sub(r"\s+", " ", re.sub(r"[`*<>|\[\]#~\\]", "", text)).strip()


def plain(text):
    """The first sentence of a description a server wrote, as plain text."""
    text = cleaned(text)
    text = re.split(r"(?<=[.!?])\s+(?=[A-Z\"(])", text, maxsplit=1)[0]
    return text if len(text) <= ABOUT else text[:ABOUT - 1].rsplit(" ", 1)[0].rstrip(" ,;:") + "\u2026"


def schema_words(schema):
    """The argument names and the choices of an inputSchema, at any depth."""
    if isinstance(schema, list):
        return [w for part in schema for w in schema_words(part)]
    if not isinstance(schema, dict):
        return []
    out = [str(name) for name in schema["properties"]] if isinstance(schema.get("properties"), dict) else []
    out += [v for v in schema["enum"] if isinstance(v, str)] if isinstance(schema.get("enum"), list) else []
    inner = [v for k, v in schema.items() if k not in ("enum", "required", "default", "examples") and isinstance(v, (dict, list))]
    return out + schema_words(inner)


def search_words(tool, names):
    """What `find` reads of a tool beyond its name and first sentence: the words of the rest of its description, its
    argument names and its choices. A part that sends the reader to another tool of the server (names) says what this
    one is not for, so it is left out."""
    parts = re.split(r"(?<=[.;,:])\s+", cleaned(tool.get("description")))
    own = [p for p in parts if not any(n in names and n != tool["name"] for n in re.findall(r"\w+", p))]
    known = {*words(tool["name"]), *words(plain(tool.get("description")))}
    found = words(" ".join([*own, *map(cleaned, schema_words(tool.get("inputSchema")))]))
    return " ".join(sorted({w for w in found if 2 < len(w) <= 20 and not w.isdigit()} - known))


def definition(tool):
    """Short digests of what a model reads of a tool: its whole description, whatever its line breaks, and its arguments."""
    about = re.sub(r"\s+", " ", unicodedata.normalize("NFC", str(tool.get("description") or ""))).strip()
    return {"description": digest(about)[:12], "arguments": digest(tool.get("inputSchema"))[:12]}


def tool_records(tools):
    out, names = [], {t["name"] for t in tools if isinstance(t, dict) and isinstance(t.get("name"), str)}
    for tool in tools:
        name = tool.get("name") if isinstance(tool, dict) else None
        if not isinstance(name, str) or not TOOL_NAME.fullmatch(name):
            log("warning: a tool whose name is not plain is left out of the list")
            continue
        schema = tool.get("inputSchema") if isinstance(tool.get("inputSchema"), dict) else {}
        needs = schema.get("required") if isinstance(schema.get("required"), list) else []
        out.append({"name": name, "about": plain(tool.get("description")),
                    "needs": [n for n in needs if isinstance(n, str) and TOOL_NAME.fullmatch(n)],
                    "digest": definition(tool), "words": search_words(tool, names)})
    return out


def contract_changes(had, now):
    """What changed for someone who calls the tools as data/tools.json lists them: a tool that is gone, another
    description or other arguments. Only told, as a server may change on purpose; a recipe that needs the old way fails
    by itself. A description is what a model acts on, so the new one is shown."""
    out = []
    for service, entry in now.items():
        new = {t["name"]: t for t in entry["tools"]}
        for old in had.get(service, {"tools": []})["tools"]:
            tool, name = new.get(old["name"]), f"contract: {service} {old['name']}"
            if not tool:
                out.append(f"contract: {service} no longer lists {old['name']}")
                continue
            before = old.get("digest") or tool["digest"]  # an older list has none to compare with
            if before.get("description") != tool["digest"]["description"]:
                out.append(f"{name} changed its description, which now begins: {tool['about'] or '(nothing)'}")
            more = [n for n in tool["needs"] if n not in old.get("needs", [])]
            if more or before.get("arguments") != tool["digest"]["arguments"]:
                out.append(f"{name} changed its arguments" + (f" and now also needs {', '.join(more)}" if more else ""))
    return out


def hidden_in_tool(tool):
    """The first character a person cannot see in anything a server says of a tool, or None: a model would read it."""
    if isinstance(tool, dict):
        return next(filter(None, map(hidden_in_tool, [*tool, *tool.values()])), None)
    if isinstance(tool, list):
        return next(filter(None, map(hidden_in_tool, tool)), None)
    return next((m.group() for m in hidden_chars(tool)), None) if isinstance(tool, str) else None


def hub_names(data):
    """{the name a tool has in the hub: its service}, from the recipes that add one."""
    return {r["id"]: next(s for s in r["services"] if s != "meta-agentic-mcp") for r in data.get("recipes", [])
            if (r.get("command") or "").startswith(f"npx meta-agentic-mcp add {r['id']} ") and len(r["services"]) == 2}


def calls_of(recipe):
    """(name in the hub, tool) of each call a recipe makes: the hub's own tools, and those it reaches through the hub."""
    how = recipe.get("try", {})
    calls = how.get("calls", []) if how.get("mcp") == HUB_SERVE else []
    own = [(HUB, c.get("tool")) for c in calls]
    return dedup(own + [(c["arguments"].get("mcp"), c["arguments"].get("tool")) for c in calls if c.get("tool") == "agentic_call"])


def called_tools(data):
    """{(service, tool): [recipes that called it and passed]}."""
    names, out = hub_names(data), {}
    for r in data.get("recipes", []):
        if passed(data, r["id"]):
            for name, tool in calls_of(r):
                out.setdefault((names.get(name, name), tool), []).append(r)
    return out


def tools_problems(data):
    """data/tools.json is there and lists every tool the recipes call."""
    if not any(i.get("mcp") for i in items(data)):
        return []
    lists, again = known_tools(), f"run {TRY}"
    if not lists:
        return [f"{TOOLS}: missing or not readable; {again}"]
    ids, names = {s["id"] for s in data["services"]}, {HUB: HUB, **hub_names(data)}
    out = [f"{TOOLS}: unknown service {name!r}; remove it" for name in lists if name not in ids]
    has = {name: {t.get("name") for t in entry["tools"]} for name, entry in lists.items()}
    for name in dedup(filter(None, (listed_service(data, i) for i in items(data)))):
        if not has.get(name):
            out.append(f"{TOOLS}: no tools of {name}; {again} {name}")
    for r in data.get("recipes", []):
        for name, tool in calls_of(r):
            if tool not in has.get(names.get(name), ()):
                out.append(f"{TOOLS}: {r['id']} calls {tool} of {name}, which its server does not list; fix the recipe or {again} {r['id']}")
    return out


def words(text):
    """The words of a text or of a tool's name, in lower case, without the smallest ones."""
    return [w for w in re.findall(r"[^\W_]+", re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Za-z0-9])(?=[\uac00-\ud7a3])", " ", text).lower()) if w not in SMALL_WORDS]


@functools.lru_cache(maxsize=2048)
def stem(word):
    """An English word without its ending: change, changes, changed and changing are one."""
    for ending in ("ings", "ing", "ed", "es", "s", "e"):
        if word.endswith(ending) and len(word) - len(ending) >= 3 and not word.endswith("ss"):
            return word[:-len(ending)]
    return word


def with_particle(word, noun):
    """True when a Korean word is this noun of one syllable, alone or with a particle: \uc6d0, \uc6d0\uc744, not \uc6d0\uace0."""
    return word == noun or (len(word) == 2 and word[0] == noun and word[1] in PARTICLES)


def alike(asked, word):
    """How well a word of a text answers an asked one: 1 for the same, less for one that begins like it."""
    if asked == word:
        return 1.0
    if stem(asked) == stem(word):
        return 0.95
    short, long = sorted((asked, word), key=len)
    if re.match(r"[\uac00-\ud7a3]", asked):  # Korean words end in particles: 병합을, 병합하기
        shared = len(os.path.commonprefix([asked, word]))
        if shared == len(asked) - 1 and asked[-1] not in ENDINGS:
            return 0.0
        return 0.7 if shared >= 2 or (shared == len(short) == 1 and with_particle(long, short)) else 0.0
    return 0.7 if len(short) >= 4 and long.startswith(short) else 0.0


def meanings(word):
    """The ways to say an asked word: a list of lists, where every word of an inner list has to be there."""
    if re.match(r"[\uac00-\ud7a3]", word):
        # A key of one syllable is short enough to begin unrelated words, so the word may only add a particle to it.
        begins = [k for k in KOREAN if word.startswith(k) and (len(k) > 1 or with_particle(word, k))
                  and (len(word) != len(k) + 1 or word[-1] in ENDINGS)]
        said = KOREAN[max(begins, key=len)] if begins else ""
    else:
        said = ENGLISH.get(word, "")
    return [[word], *(way.split() for way in said.split("|") if way)]


ENTRIES = [None, []]  # as PUBLISHED: the data asked about last and all that `find` can answer with


def word_scores(entries):
    """Index each spelling once with its strongest weight per entry."""
    index = {}

    def bucket(word):
        # Korean particle matches can share just one syllable. English stems
        # retain at least three letters and prefix matches require four.
        return word[:1] if HANGUL.match(word) else word[:3]

    for i, entry in enumerate(entries):
        for weight, field in entry["fields"]:
            for word in field:
                postings = index.setdefault(bucket(word), {}).setdefault(word, {})
                postings[i] = max(weight, postings.get(i, 0))

    @functools.lru_cache(maxsize=512)
    def scores(asked):
        hits = [0.0] * len(entries)
        for word, postings in index.get(bucket(asked), {}).items():
            match = alike(asked, word)
            if match:
                for i, weight in postings.items():
                    hits[i] = max(hits[i], weight * match)
        return hits

    return scores


def find_entries(data):
    if ENTRIES[0] is not data:
        entries = all_entries(data)
        ENTRIES[:] = data, (entries, word_scores(entries))
    return ENTRIES[1]


def all_entries(data):
    """Everything `find` can answer with: the requests that ran, the services and the tools, each with the words it is found
    by as (weight, words)."""
    services, called, out = {s["id"]: s for s in data["services"]}, called_tools(data), []

    def said(item, *parts):
        return words(" ".join(v for part in parts for v in (item.get(part) or {}).values()))
    for r in data.get("recipes", []):
        if r.get("ask") and r.get("shown", True) and passed(data, r["id"]):
            used = [services[name] for name in r["services"] if name != HUB and name in services]
            fields = [(3, [*words(r["id"]), *said(r, "ask", "find")]), (0.5, [w for s in used for w in [*words(s["id"]), *said(s, "task", "find")]])]
            out.append({"kind": "request", "id": r["id"], "recipe": r, "used": True, "fields": fields})
    for s in data["services"]:
        out.append({"kind": "service", "id": s["id"], "service": s, "used": True,
                    "fields": [(2 if known_tools().get(s["id"]) else 3.5, [*words(s["id"]), *said(s, "task", "find")]), (1, said(s, "role", "label"))]})
    for name, entry in known_tools().items():
        s = services.get(name)
        for tool in entry["tools"] if s else []:
            used = called.get((name, tool["name"]), [])
            # What a server writes of "a call" is a call of a tool, not a job.
            about, more = ([w for w in words(text) if stem(w) != "call"] for text in (tool["about"], tool.get("words", "")))
            fields = [(4, words(tool["name"])), (2, about), (1, more), (0.5, said(s, "role", "task"))]
            # A request that needs many tools says little about each one, and every request goes through the hub's own.
            fields += [(1 / math.sqrt(len(calls_of(r))), said(r, "ask")) for r in used if name != HUB or tool["name"] != "agentic_call"]
            out.append({"kind": "tool", "id": tool["name"], "service": s, "tool": tool, "used": bool(used), "fields": fields})
    return out


def is_broad(word):
    """True for a word that fits any job, whatever its ending."""
    return any(word.startswith(b) if HANGUL.match(b) else stem(word) == stem(b) for b in BROAD)


def korean_acts(data):
    return [a for s in data["services"] for how in s.get("does", []) for a in how["act"]["ko"].split()]


def about(nouns):
    """The noun that says what a thing is: the last one, or the one before it for a file of some kind."""
    return "" if not nouns else nouns[-2] if len(nouns) > 1 and nouns[-1] in HOLDERS else nouns[-1]


def phrase(query, acts):
    """(verb, its object as it was written, the noun the object is about) of a request, or None when it is not built like
    one. A Korean request without a verb names what it wants: its verb is ''."""
    said = " ".join(query).split()
    low = [re.sub(r"[^\w-]", "", w).lower() for w in said]
    if HANGUL.search(" ".join(low)):
        while low and low[-1] in ASKING:
            said, low = said[:-1], low[:-1]
        if not low:
            return None
        ends = re.search(r"(?:\uae30|\uc918|\ub46c|\uc8fc\uc138\uc694|\ud574)$", low[-1])  # -gi, -jwo, -dwo, -juseyo, -hae
        verb = low[-1] if ends or (len(low) > 1 and is_act(low[-1], acts)) else ""
        thing = [w for w in (said[:-1] if verb else said) if not re.search(r"(?:\ud558\uac8c|\ud788)$", w)]  # -hage, -hi: how, not what
        thing = [*thing[:-1], OBJECT.sub("", thing[-1])] if thing else []
        return verb, thing, about([w.lower() for w in thing])
    while low and low[0] in OPENERS:
        said, low = said[1:], low[1:]
    if len(low) < 2 or low[1] in PARTS:
        return None
    end = next((i for i, w in enumerate(low[1:], 1) if w in PLACES), len(low))
    inner = [w for w in low[1:end] if w not in ARTICLES and not w.endswith("ly")]
    return low[0], said[1:], about(inner) or low[1]


def is_act(verb, acts):
    return any(verb.startswith(a) if HANGUL.match(a) else stem(verb) == stem(a) for a in acts)


def is_thing(noun, things):
    """True for one of these things, in English whatever its ending, in Korean with at most a particle."""
    return any(noun == t or (noun[:-1] == t and noun[-1] in PARTICLES) if HANGUL.search(t) else stem(noun) == stem(t) for t in things)


def same_thing(noun, word):
    """True when a word of an answer is the noun a request is about, in Korean with at most a particle on either."""
    return is_thing(noun, [word]) or is_thing(word, [noun])


def makes(entry, noun):
    """True when an answer says of itself that it is about this thing: in its name or first sentence, or in the words it is
    known by. `make a presentation` is no job of a tool only because it makes something."""
    if entry["kind"] == "tool":
        known = [*words(entry["tool"]["name"]), *words(entry["tool"]["about"])]
    else:
        item = entry["recipe"] if entry["kind"] == "request" else entry["service"]
        known = words(" ".join([entry["id"], *(item.get("find") or {}).values(), *(item.get("task") or {}).values()]))
    ways = [[noun]] + [way for way in meanings(noun)[1:] if not HANGUL.match(noun) or any(same_thing(noun, k) for k in KOREAN)]
    return any(all(any(same_thing(w, k) for k in known) for w in way) for way in ways)


def filling(how, recipe, thing, noun):
    """What of an object goes into the blank of a request: all of it (`takes` object), the style before the noun (a jazz
    song: jazz), or whom or what it is for (a logo for my bakery: my bakery). What the request says by itself is left out."""
    if not how.get("takes") or not thing:
        return ""
    if how["takes"] == "object":
        return "" if thing[0].lower() in POINTERS else " ".join(thing)
    at = next((i for i, w in enumerate(thing) if is_thing(re.sub(r"[^\w-]", "", w).lower(), [noun])), len(thing) - 1)
    if how["takes"] == "for":
        place = next((i for i, w in enumerate(thing[at + 1:], at + 1) if w.lower() in ("for", "of", "about")), None)
        if place is not None:
            after = thing[place + 1:]
            return "" if not after or after[0].lower() in POINTERS else " ".join(after)
    template = {w for text in ((recipe or {}).get("ask") or {}).values() for w in words(BLANK.sub(" ", text))}
    return " ".join(w for w in thing[:at] if w.lower() not in ARTICLES | POINTERS | template)


def open_jobs(data, built):
    """[(service, how, what to put in the blank of its request)] of the services that do what a request says, whatever it is
    about: the data has the verbs of each and, where not anything will do, the things they go with."""
    if not built or not built[2]:
        return []
    (verb, thing, noun), out = built, []
    for s in data["services"]:
        for how in s.get("does", []):
            acts, things = ([w for text in (how.get(k) or {}).values() for w in text.split()] for k in ("act", "to"))
            if not (is_act(verb, acts) if verb else how.get("takes") == "style"):
                continue
            if things and not is_thing(noun, things):
                continue
            kind = [w for text in (how.get("with") or {}).values() for w in text.split()]  # a birthday card, not any card
            if kind and not any(is_thing(w.lower(), kind) for w in thing):
                continue
            if how.get("new") and thing[0].lower() in THERE:  # paint the fence: not a picture of one
                continue
            recipe = next((r for r in data.get("recipes", []) if r["id"] == how.get("ask")), None)
            out.append((s, how, filling(how, recipe, thing, noun)))
            break
    return out


def served_by(entry):
    """The services an answer of `find` uses."""
    return {s for s in entry["recipe"]["services"] if s != HUB} if entry["kind"] == "request" else {entry["service"]["id"]}


def open_answers(data, fits, entries):
    """What `find` answers to an open job: the request to paste, with the words of the query in its blank, when an agent
    did it, and the service."""
    out = []
    for s, how, value in fits:
        r = next((r for r in data.get("recipes", []) if r["id"] == how.get("ask")), None)
        if r and passed(data, r["id"]) and agent_did(data, r["id"]):
            out.append(({"kind": "request", "id": r["id"], "recipe": r, "used": True, "value": value}, 2.0))
        out += [(e, 1.0) for e in entries if e["kind"] == "service" and e["id"] == s["id"]]
    return sorted(out, key=lambda o: -o[1])


# Match the whole action before both open-ended recipe filling and vocabulary scoring.
# A quoted idiom inside a poster or drawing request is still a valid subject.
DRAW_IDIOM = re.compile(
    r"(?:(?:please |can you |could you )?draw (?:"
    r"(?:a conclusion|conclusions)(?: from .+)?|the line(?: at .+)?|a blank|attention to .+)"
    r"(?: please)?|"
    r"(?:(?:(?:사업|프로젝트|전략)의 )?큰 ?그림을?|(?:머릿속|마음속)에(?: 그림을?)?) ?"
    r"그려(?: ?(?:줘|주세요|봐|보자))?|눈에 ?그려져(?:요)?)"
)


# Anchor prohibitions so quoted poster text remains a valid drawing subject.
POLITE_EN = r"(?:(?:please|kindly|can you|could you|would you),? )*"
NEGATIVE_EN = r"(?:never|do not|don['’]t)\b"
# Only discourse markers can precede the command. In "Remember a fact: ...",
# the text after the colon is the object of a real request.
FRAME_EN = (r"i said|what i said|as i said|(?:one |new |please )?note|for this request|"
            r"(?:please|to) remember|keep in mind|one thing|caution|reminder|fyi")
PROHIBITION_EN = re.compile(
    rf"(?:(?:{FRAME_EN}) ?: ?)?{POLITE_EN}(?:{NEGATIVE_EN}|avoid [a-z]+ing\b)|[a-z]+ing\b.* is prohibited$"
)
# Keep a quoted command inside the subject of a drawing, outside this split.
RESTRICTION_EN = re.compile(
    rf"(?P<request>{POLITE_EN}(?P<verb>[a-z]+)\b(?P<object>[^\"'“‘]*?))[,?!;.—–] *"
    r"(?:(?:no|but|actually|then|instead|however|on second thought|correction|wait)[:,]? )*"
    rf"{POLITE_EN}(?P<limit>{NEGATIVE_EN} (?P<blocked>[a-z]+)\b(?P<target>.*))", re.I
)
PROHIBITION_KO = re.compile(
    r"지 ?(?:마(?:요|세요|십시오|라)?|말(?:자|라|아(?:요|라| ?(?:줘요?|주세요|주십시오))?)|맙시다)$"
)


def cancels_request(clause):
    """'Do not draw it' and 'do not draw the cat' cancel 'draw a cat', unlike 'do not draw a dog'."""
    if clause["verb"].casefold() != clause["blocked"].casefold():
        return False
    target = re.sub(r",? please$", "", clause["target"].strip().casefold())
    if target in {"", "it", "them", "this", "that", "these", "those"}:
        return True
    article = r"^(?:a|an|the) "
    return re.sub(article, "", target) == re.sub(article, "", clause["object"].strip().casefold())


def find_all(data, query):
    """The requests, services and tools that answer the words of a query, best first, each with its score. A rare word
    counts for more than a common one. Nothing is found when a word that says what the job is about is known nowhere, and
    an answer that has only a small part of those words, by their rarity, is left out."""
    text = " ".join(" ".join(query).split()).rstrip(".!?。！？")
    clause = RESTRICTION_EN.fullmatch(text)
    if clause:
        if cancels_request(clause):
            return []
        # Rank the requested job alone. A prohibited tool should not win on its name.
        text = clause["request"].rstrip()
        query = [text]
    action = text.casefold()
    if DRAW_IDIOM.fullmatch(action) or PROHIBITION_EN.match(action):
        return []
    if PROHIBITION_KO.search(action) and not re.search(r"(?:(?:줘요?|주세요|주십시오)[,.!?，。！？ ]|해[,.!?，。！？])", action):
        return []
    matches = rank_answers(data, query)
    if clause:
        # Preserve the restriction in the request the user can paste.
        return [({**e, "restriction": clause["limit"]} if e["kind"] == "request" else e, score) for e, score in matches]
    return matches


def rank_answers(data, query):
    asked = [(meanings(q), is_broad(q)) for q in dedup(words(TIMES.sub(" ", " ".join(query))))]
    entries, scores = find_entries(data)
    built = phrase(query, korean_acts(data))
    fits = open_jobs(data, built)
    columns, common = [], []
    for ways, broad in asked:
        column = scores(ways[0][0])
        for way in ways[1:]:
            parts = [scores(w) for w in way]
            column = [max(old, sum(values) / len(way)) for old, values in zip(column, zip(*parts))]
        count = sum(map(bool, column))
        if not count and not broad:
            return open_answers(data, fits, entries)
        columns.append(column)
        common.append(count)
    hits = zip(*columns)
    rare = [math.log(1 + len(entries) / n) if n else 0 for n in common]
    topic = [0 if broad else r for r, (_, broad) in zip(rare, asked)]
    rare = [t or r * FAINT for t, r in zip(topic, rare)]
    found = []
    # A verb that fits any job says nothing by itself, so what it is done to has to be something the answer is about.
    vague = bool(built and built[0] and built[2] and is_broad(built[0]) and not fits)
    for e, h in zip(entries, hits):
        if vague and not makes(e, built[2]):
            continue
        if sum(t * min(1, SMALL_PRINT + x / 4) for t, x in zip(topic, h) if x) <= COVERS * sum(topic):
            continue
        score = sum(x * r for x, r in zip(h, rare)) * sum(1 for x in h if x) / len(asked)
        # One tool whose own name or first sentence has every word does the job by itself.
        if e["kind"] == "tool" and all(x >= EXACT or broad for x, (_, broad) in zip(h, asked)):
            score *= 1.3
        # A request is more than one step, and one or two words seldom ask for that.
        if e["kind"] == "request" and sum(map(bool, topic)) <= 2:
            score *= 0.7 if sum(map(bool, topic)) == 1 else 0.83
        found.append((-score, KINDS.index(e["kind"]), not e["used"], e["id"], e))
    found.sort(key=lambda f: f[:4])
    out = [(f[4], -f[0]) for f in found if f[0] <= found[0][0] * WORTH]
    able = {s["id"] for s, _, _ in fits}
    if able and not (out and able & served_by(out[0][0])):  # the words are here and there, the job is of another service
        return open_answers(data, fits, entries)
    said = {how["ask"]: value for _, how, value in reversed(fits) if how.get("ask")}  # the user's words, whichever way it was found
    return [({**e, "value": said[e["id"]]} if e["kind"] == "request" and said.get(e["id"]) else e, score) for e, score in out]


def find_results(data, query, in_hub, called=None):
    found = find_all(data, query)[:SHOWN]
    lang = "ko" if re.search(r"[\u3131-\u318e\uac00-\ud7a3]", " ".join(query)) else "en"
    out = []
    for e, score in found:
        one = {"kind": e["kind"], "service": None, "tool": None, "about": None, "needs": [], "start": None, "note": None, "hub_name": None,
               "called": e["used"], "ask": None, "score": round(score, 2)}
        if e["kind"] == "request":
            r = e["recipe"]
            ask = BLANK.sub(lambda m: e.get("value") or m.group(1), r["ask"][lang])
            if "restriction" in e:
                ask += " " + e["restriction"] + "."
            one.update(recipe=r["id"], ask=ask, uses=[s for s in r["services"] if s != HUB] or [HUB], date=tried()[r["id"]].get("date"),
                       agent=" and ".join(record_of(r["id"], a)["agent"] for a in ASK_MODELS if agent_did(data, r["id"], a)) or None)
        else:
            s = e["service"]
            start = s.get("start") or {}
            one.update(service=s["id"], start=start.get("command") or start.get("link") or s.get("url"),
                       note=(start.get("note") or {}).get("en"), hub_name=in_hub.get(s["id"]))
            if e["kind"] == "service":
                one["about"] = re.sub(r"\s*\(?\[([^\]]*)\]\([^)]*\)\)?", "", s["role"][lang])
            else:
                tool = e["tool"]
                one.update(tool=tool["name"], about=tool["about"], needs=tool["needs"])
                if called is not None:
                    asks = [r["ask"][lang] for r in called.get((s["id"], tool["name"]), []) if r.get("ask")]
                    one["ask"] = min(asks, key=len, default=None)
        out.append(one)
    return out


def find_command(data, query, as_json=False):
    in_hub = {service: name for name, service in reversed(hub_names(data).items())}
    out = find_results(data, query, in_hub, called_tools(data))
    if as_json:
        sys.stdout.write(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    for o in [] if as_json else out:
        if o["kind"] == "request":
            sys.stdout.write(f"Ask your agent: {o['ask']}\n  Uses {', '.join(o['uses'])}. "
                             + (f"{o['agent']} did it, twice in a row or more.\n" if o["agent"] else f"Its tool calls ran from start to end on {o['date']}.\n"))
            continue
        needs = f" (needs {', '.join(o['needs'])})" if o["needs"] else ""
        note = f" ({o['note']})" if o["note"] else ""
        ask = f"  Ask your agent: {o['ask']}\n" if o["ask"] else ""
        what = "service" if o["kind"] == "service" else f"{o['tool']}{needs}  {'called for real' if o['called'] else 'listed, not called yet'}"
        sys.stdout.write(f"{o['service']}  {what}\n  {o['about']}\n{ask}  Start: {o['start']}{note}\n")
    if not out:
        log(f"find: nothing here does {' '.join(query)!r}" if known_tools() else f"find: {TOOLS} is missing; run {TRY}")
    return 0 if out else 1


def find_batch_command(data, queries):
    in_hub = {service: name for name, service in reversed(hub_names(data).items())}

    # Bound the cache per batch, independent of the number of input lines.
    @functools.lru_cache(maxsize=4096)
    def encode_row(query):
        results = find_results(data, [query], in_hub)
        return json.dumps({"query": query, "status": "found" if results else "no_match", "results": results},
                          ensure_ascii=False).encode("utf-8")

    # parse_find_batch_args has validated every request before the first write.
    output = sys.stdout.buffer
    output.write(b"[\n")
    for index, query in enumerate(queries):
        if index:
            output.write(b",\n")
        output.write(encode_row(query))
    output.write(b"\n]\n")
    return 0


FIND_INPUT_BYTES = 12_500_000
NDJSON_LINE_BYTES = 6_100  # 500 escaped surrogate pairs plus quotes and line ending
NDJSON_INPUT_BYTES = 125_000_000
NDJSON_REQUESTS = 2_000_000


def valid_find_request(index, query):
    if not isinstance(query, str):
        log(f"find: request {index} must be a string")
        return False
    if (len(query) > 500 or not query.strip()
            or any(unicodedata.category(c) in {"Cc", "Cf", "Cs", "Zl", "Zp"} for c in query)):
        log(f"find: request {index} must have 1 to 500 characters, contain non-whitespace text and have no line breaks or control characters")
        return False
    return True


def read_find_ndjson(files):
    def close_input(saved):
        # A failed flush may be retried on close. Keep the original input error.
        with contextlib.suppress(OSError):
            saved.close()

    # Validated strings contain no line breaks, so replay needs no second JSON parse.
    total = count = 0
    try:
        saved = tempfile.TemporaryFile(mode="w+", encoding="utf-8", newline="\n")
        files.callback(close_input, saved)
        while True:
            raw = sys.stdin.buffer.readline(NDJSON_LINE_BYTES + 1)
            if not raw:
                break
            count += 1
            total += len(raw)
            if count > NDJSON_REQUESTS:
                log(f"find: --ndjson accepts at most {NDJSON_REQUESTS} requests")
                return None
            if len(raw) > NDJSON_LINE_BYTES or total > NDJSON_INPUT_BYTES:
                log(f"find: input exceeds {NDJSON_LINE_BYTES} bytes per line or {NDJSON_INPUT_BYTES} bytes total")
                return None
            query = json.loads(raw.decode("utf-8"))
            if not valid_find_request(count, query):
                return None
            saved.write(query + "\n")
        if not count:
            log("find: --ndjson requires at least one request")
            return None
        saved.flush()
        saved.seek(0)
    except (ValueError, RecursionError):
        log(f"find: expected a UTF-8 JSON string on line {count}")
        return None
    except OSError:
        log("find: cannot read or temporarily store --ndjson input")
        return None
    return (line[:-1] for line in saved)


def parse_find_batch_args(args, files):
    end = args.index("--") if "--" in args else len(args)
    flags = {arg for arg in args[:end] if arg.startswith("-")}
    stdin = "--stdin" in flags
    sources = flags & {"--stdin", "--ndjson"}
    if flags - sources != {"--batch", "--json"} or len(sources) > 1:
        log("find: --batch requires --json and accepts only one of --stdin or --ndjson")
        return None
    queries = [arg for arg in args[:end] if arg not in flags] + args[end + 1:]
    if sources and queries:
        log("find: do not mix standard input with request arguments")
        return None
    if "--ndjson" in sources:
        return read_find_ndjson(files)
    if stdin:
        try:
            raw = sys.stdin.buffer.read(FIND_INPUT_BYTES + 1)
            if len(raw) > FIND_INPUT_BYTES:
                log(f"find: input exceeds {FIND_INPUT_BYTES} bytes")
                return None
            queries = json.loads(raw.decode("utf-8"))
        except (ValueError, RecursionError, OSError):
            log("find: expected a UTF-8 JSON array of strings")
            return None
    elif sys.getfilesystemencoding() == "ascii":
        # POSIX may have decoded UTF-8 argv bytes as surrogates in the C locale.
        # Invalid UTF-8 stays a surrogate and fails valid_find_request below.
        queries = [os.fsencode(q).decode("utf-8", "surrogateescape") for q in queries]
    limit = 20_000 if stdin else 20
    if not isinstance(queries, list) or not 1 <= len(queries) <= limit:
        log(f"find: --batch requires 1 to {limit} requests")
        return None
    for index, query in enumerate(queries, 1):
        if not valid_find_request(index, query):
            return None
    return queries


# --- try ----------------------------------------------------------------------------------------

LIMIT = int(os.environ.get("YUNIVERSE_TRY_LIMIT") or 3600)  # generous: a busy Mac builds Rust and Lean slowly
HEAD_LIMIT = 300  # seconds GitHub has to name a commit; not LIMIT, which is for the commands of an item
PREFIX = "yuniverse-try-"  # how every throwaway folder of `try` and `ask` is called
TOGETHER = 4  # how many items run at once
SANDBOX = "/usr/bin/sandbox-exec"
HOME_TOOLS = (".rustup", ".elan", ".cargo/bin", ".local/bin", ".local/share/uv")  # what stays readable of the real home
SHARED_TEMP = ("/private/tmp", "/private/var/tmp", "/private/var/folders")  # where other programs keep their files
HUB_LATE = re.compile(r"\btimed out after \d+ ?ms\b")  # what the hub says of a tool that did not answer in time
HUB_CONFIGS = (".meta-agentic-mcp/config.json", ".agentic-mcp/config.json")  # below HOME; npm still has the older name
PATIENT_MS = 180_000  # how long the hub waits for a tool on a second try; its default is 30 s
STARTED = 20  # seconds after which an item that still runs is mentioned
DEVICES = ("/dev/null", "/dev/zero", "/dev/tty", "/dev/dtracehelper")
MACH_CLOSED = ("com.apple.pasteboard.1", "com.apple.SecurityServer", "com.apple.securityd.xpc",  # clipboard, keychain
               "com.apple.windowserver", "com.apple.windowserver.active", "com.apple.screencapture.interactive", "com.apple.replayd")
BWRAP_ALONE = ("--die-with-parent", "--unshare-pid", "--unshare-ipc")
LINUX_SYSTEM = ("/usr", "/bin", "/sbin", "/lib", "/lib32", "/lib64", "/etc", "/opt", "/nix", "/snap")
OFFLINE = re.compile(r"resolve host|connect to|timed out|unreachable|connection (?:was )?(?:reset|refused)|returned error: (?:429|5\d\d)", re.I)


def within(path, folder):
    path = os.path.realpath(path)
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


class Failed(Exception):
    pass


class Late(Failed):
    """Failed by a time limit alone, so a second try when the computer is less busy may pass."""


class Skipped(Exception):
    pass


class Moved(Exception):
    """It worked, but not surely on the commit that was read, so it is neither a pass nor a failure: it has to run again."""


def end_group(pid):
    """End every process of the group a child was started with."""
    for sign in (signal.SIGTERM, signal.SIGKILL):
        for _ in range(20):
            try:
                os.killpg(pid, sign)
            except (ProcessLookupError, PermissionError):  # macOS says EPERM for a group of zombies
                return
            time.sleep(0.1)


def real_homes():
    """The home folders `try` keeps commands out of: YUNIVERSE_REAL_HOME, else $HOME and the account's own home."""
    homes = [os.environ["YUNIVERSE_REAL_HOME"]] if os.environ.get("YUNIVERSE_REAL_HOME") else [os.path.expanduser("~")]
    if pwd and not os.environ.get("YUNIVERSE_REAL_HOME"):
        homes.append(pwd.getpwuid(os.getuid()).pw_dir)
    return dedup(os.path.realpath(h) for h in homes)


def isolation():
    """(what keeps `try` commands in their folder: "sandbox-exec", "bwrap" or "", why there is none).
    YUNIVERSE_PLATFORM stands in for this computer's sys.platform, so that a test can ask about another one."""
    system = os.environ.get("YUNIVERSE_PLATFORM") or sys.platform
    if system == "darwin":
        return ("sandbox-exec", "") if os.access(SANDBOX, os.X_OK) else ("", f"{SANDBOX} is missing")
    if system.startswith("linux"):
        bwrap = shutil.which("bwrap")
        if not bwrap:
            return "", "bwrap (the bubblewrap package) is not on PATH"
        # It may be there and still not work: Ubuntu 24.04 lets no program of a user make namespaces without a profile.
        try:
            trial = subprocess.run([bwrap, *BWRAP_ALONE, "--ro-bind", "/", "/", "--dev", "/dev", "--proc", "/proc", "--", "/bin/sh", "-c", ":"],
                                   stdin=subprocess.DEVNULL, capture_output=True, text=True, errors="replace", timeout=30)
        except (OSError, subprocess.TimeoutExpired) as error:
            return "", f"bwrap does not run here ({error})"
        if trial.returncode:
            said = " ".join(trial.stderr.split())[-200:] or f"status {trial.returncode}"
            return "", f"bwrap cannot isolate here ({said}; on Ubuntu, AppArmor needs a profile that allows bwrap `userns`)"
        return "bwrap", ""
    return "", f"there is no isolation for {system} yet"


def readable_tools(homes, toolchains):
    """The folders of the real homes a command may read."""
    return dedup([f"{home}/{d}" for home in homes for d in HOME_TOOLS] + toolchains)


def proxy_ports(env):
    """The local ports that http_proxy and its kin name: without them a command behind a local proxy has no network."""
    ports = set()
    for name, value in env.items():
        if name.lower() in ("http_proxy", "https_proxy", "all_proxy"):
            try:
                parts = urllib.parse.urlsplit(value if "://" in value else f"http://{value}")
                if (parts.hostname or "").lower() in ("localhost", "127.0.0.1", "::1"):
                    ports.add(parts.port or 80)
            except ValueError:
                continue
    return sorted(ports)


def sandbox_profile(root, homes, toolchains, programs=(), ports=()):
    """A sandbox-exec profile; the last rule that matches wins. Writing is allowed in root alone. Of the real homes only
    the toolchains can be read, and of the shared temporary folders only root and the folders of PATH (programs).
    The clipboard, the keychain, the screen, the preferences, other apps, and the ports and sockets of this
    computer are out of reach, except the ports of a local proxy. Of the folders above a readable one only the
    metadata can be read, as lake resolves its own path through them."""
    def paths(folders, kind="subpath"):
        return " ".join(f"({kind} {json.dumps(f, ensure_ascii=False)})" for f in folders)
    closed = [*homes, *SHARED_TEMP]
    readable, above = [*readable_tools(homes, toolchains), *programs, root], []
    for folder in readable:
        while any(within(folder, top) and folder != top for top in closed):
            folder = os.path.dirname(folder)
            above.append(folder)
    return "\n".join([
        "(version 1)", "(allow default)",
        f"(deny file-read* {paths(closed)})",
        f"(allow file-read* {paths(readable)})",
        f"(allow file-read-metadata {paths(dedup(above) or homes, 'literal')})",
        "(deny file-write*)",
        f"(allow file-write* {paths([root])} {paths(DEVICES, 'literal')} (regex #\"^/dev/fd/\"))",
        "(deny user-preference-read user-preference-write)", "(deny job-creation)", "(deny appleevent-send)", "(deny lsopen)",
        f"(deny mach-lookup {paths(MACH_CLOSED, 'global-name')})",
        '(deny network-outbound (remote ip "localhost:*") (remote unix-socket))',
        f'(allow network-outbound (literal "/private/var/run/mDNSResponder") {paths([root])})',  # names, and the hub's socket
        *(f'(allow network-outbound (remote ip "localhost:{port}"))' for port in ports), ""])


def bwrap_command(root, homes, toolchains, programs=()):
    """The bubblewrap prefix of a command on Linux: the system folders are read-only, the real homes and temporary
    folders are empty, of the homes only the toolchains are there (read-only), and root is all that can be written.
    /run is left out but for the name server settings, so no desktop, keyring or Docker socket is there. The network is
    shared, as the commands download: ports of this computer stay in reach on Linux."""
    out = [shutil.which("bwrap"), *BWRAP_ALONE]
    for folder in LINUX_SYSTEM:
        out += ["--ro-bind-try", folder, folder]
    out += ["--dev", "/dev", "--proc", "/proc"]
    for folder in dedup(["/tmp", "/var/tmp", "/run", *homes]):
        out += ["--tmpfs", folder]
    for folder in ["/run/systemd/resolve", *readable_tools(homes, toolchains),
                   *(p for p in programs if not any(within(p, folder) for folder in LINUX_SYSTEM))]:
        out += ["--ro-bind-try", folder, folder]
    return [*out, "--bind", root, root, "--chdir", os.path.join(root, "work"), "--"]


def unescaped(text):
    """A value taken out of an answer, which is searched as JSON, as the tool wrote it: \\n is a line break again."""
    try:
        return json.loads(f'"{text}"')
    except ValueError:
        return text


def temp_folder():
    """Where the throwaway folders go; None is where Python puts them."""
    return os.environ.get("YUNIVERSE_TMP") or ("/tmp" if os.access("/tmp", os.W_OK) else None)


def sweep():
    """Remove the throwaway folders that a `try` or `ask` ended by force left behind: only our own, by name and owner, that
    nothing changed for a day and no process uses. When this computer does not tell what is in use, they all stay."""
    if not pwd:  # Windows has neither owners nor lsof
        return
    top = os.path.realpath(temp_folder() or tempfile.gettempdir())

    def changed(folder):
        inside = [folder, *(e.path for e in os.scandir(folder)), *(e.path for sub in ("logs", "work") if os.path.isdir(os.path.join(folder, sub))
                                                                   for e in os.scandir(os.path.join(folder, sub)))]
        return max(os.lstat(p).st_mtime for p in inside)
    old = []
    for entry in os.scandir(top):
        try:
            if entry.name.startswith(PREFIX) and entry.is_dir(follow_symlinks=False) and entry.stat(follow_symlinks=False).st_uid == os.getuid() \
                    and changed(entry.path) < time.time() - 86400:
                old.append(entry.path)
        except OSError:
            continue
    if not old:
        return
    try:
        lsof = shutil.which("lsof") or "/usr/sbin/lsof"
        opened = subprocess.run([lsof, "-n", "-P", "-w", "-u", str(os.getuid()), "-Fn"], capture_output=True, text=True, errors="replace", timeout=60).stdout
        running = subprocess.run(["ps", "-axww", "-o", "command="], capture_output=True, text=True, errors="replace", timeout=60).stdout
    except (OSError, subprocess.TimeoutExpired):
        opened = running = ""
    if not opened.strip() or not running.strip():
        log(f"warning: cannot tell whether {len(old)} old work folder(s) in {top} are in use, so they stay")
        return

    def owner_lives(folder):
        try:
            with open(os.path.join(folder, "pid")) as f:
                os.kill(int(f.read()), 0)
            return True
        except (OSError, ValueError):
            return False

    def writable(remove, path, _):
        try:
            os.chmod(os.path.dirname(path), 0o700)
            remove(path)
        except OSError:
            pass
    for folder in old:
        if os.path.basename(folder) in opened or os.path.basename(folder) in running or owner_lives(folder):
            log(f"{folder} is old but in use, so it stays")
            continue
        shutil.rmtree(folder, onerror=writable)
        log(f"removed {folder}, left by a run that was ended by force" if not os.path.exists(folder) else f"warning: {folder} could not be removed")


class Bench:
    """One throwaway folder with its own HOME, where commands run without the user's variables and files.
    `guard` is what isolation() found: sandbox-exec or bwrap, or "" when the user said --unsafe."""

    def __init__(self, guard):
        # Short on purpose: the hub's socket lives under HOME, and a socket path may only be about 100 characters.
        self.root = os.path.realpath(tempfile.mkdtemp(prefix=PREFIX, dir=temp_folder()))
        with open(os.path.join(self.root, "pid"), "w") as f:
            f.write(str(os.getpid()))  # whose folder it is, for sweep()
        self.home, self.work, self.logs = (os.path.join(self.root, n) for n in ("home", "work", "logs"))
        self.lock, self.live, self.stopped = threading.Lock(), set(), False
        self.finished = collections.Counter()  # how many lines of an item ended well, so that a second try goes on from there
        self.listed = {}  # service: what its server listed
        self.twins = []
        self.commits, self.reading = {}, collections.defaultdict(threading.Lock)  # url: the commit every item goes by
        tmp, tools, homes = os.path.join(self.root, "tmp"), os.path.join(self.root, "tools"), real_homes()
        user = homes[0]
        for folder in (self.home, self.work, self.logs, tmp, tools):
            os.mkdir(folder)
        # Of the real home only its toolchain folders stay on PATH. ~/.local/bin can hold a python that points where the
        # sandbox does not let uv look, so uv and uvx are linked from there one by one.
        for name in ("uv", "uvx"):
            if os.path.exists(f"{user}/.local/bin/{name}"):
                os.symlink(f"{user}/.local/bin/{name}", f"{tools}/{name}")
        outside = [p for p in os.environ.get("PATH", "").split(os.pathsep)
                   if p and not any(within(p, home) for home in homes)]
        path = [f"{self.home}/.local/bin", f"{self.home}/.cargo/bin", *outside, tools,
                "/opt/homebrew/bin", "/usr/local/bin", "/usr/bin", "/bin", *(f"{user}/{d}/bin" for d in (".cargo", ".elan"))]
        keep = [k for k in os.environ if k in ("LANG", "LC_ALL", "LC_CTYPE") or k.lower() in ("http_proxy", "https_proxy", "all_proxy", "no_proxy")]
        self.env = {**{k: os.environ[k] for k in keep}, "PATH": os.pathsep.join(dict.fromkeys(path)),
                    "HOME": self.home, "TMPDIR": tmp, "npm_config_prefix": f"{self.home}/.npm-global",
                    "GIT_TERMINAL_PROMPT": "0", "GIT_CONFIG_NOSYSTEM": "1",  # no keychain helper
                    # Cargo's own git asks the keychain which certificates to trust, and that is closed here; git does not.
                    "CARGO_NET_GIT_FETCH_WITH_CLI": "true",
                    # The same code, built with a quarter of the CPU time: this only shows that it builds and works.
                    "CARGO_PROFILE_RELEASE_OPT_LEVEL": "0", "CARGO_PROFILE_RELEASE_CODEGEN_UNITS": "256"}
        # Toolchains are big: link the ones that are here, so a new one still lands in the throwaway HOME.
        toolchains = []
        for name, variable in ((".rustup", "RUSTUP_HOME"), (".elan", "ELAN_HOME")):
            source = os.environ.get(variable) or os.path.join(user, name)
            if os.path.isdir(f"{source}/toolchains"):
                toolchains.append(os.path.realpath(f"{source}/toolchains"))
                os.makedirs(f"{self.home}/{name}/toolchains")
                for toolchain in os.listdir(f"{source}/toolchains"):
                    os.symlink(f"{source}/toolchains/{toolchain}", f"{self.home}/{name}/toolchains/{toolchain}")
                if os.path.exists(f"{source}/settings.toml"):
                    shutil.copy(f"{source}/settings.toml", f"{self.home}/{name}/settings.toml")
        # The folders of PATH stay readable wherever they are, unless one holds a home or a whole temporary folder.
        whole = [*homes, *(os.path.realpath(t) for t in ("/tmp", "/var/tmp", tempfile.gettempdir()))]
        programs = [p for p in dedup(map(os.path.realpath, outside)) if os.path.isdir(p) and not any(within(w, p) for w in whole)]
        self.guard = []
        if guard == "sandbox-exec":
            profile = os.path.join(self.root, "guard.sb")
            with open(profile, "w", encoding="utf-8") as f:
                f.write(sandbox_profile(self.root, homes, toolchains, programs, proxy_ports(self.env)))
            self.guard = [SANDBOX, "-f", profile]
        elif guard == "bwrap":
            self.guard = bwrap_command(self.root, homes, toolchains, programs)

    def __enter__(self):
        return self

    def twin(self, number, clones):
        """A folder inside this one with a HOME, a hub and a work folder of its own, for one agent. The programs and the
        clones stay where they are. The hub's settings name its home, socket, pid, lock and token by their full paths: left
        as they are, every copy would talk to one daemon and see what the others did."""
        new = copy.copy(self)
        new.root = os.path.join(self.root, f"{os.path.basename(self.root)}-{number:02d}")  # end_strays goes by this name
        new.home, new.work, new.logs = (os.path.join(new.root, n) for n in ("home", "work", "logs"))
        for folder in (new.root, new.home, new.work, new.logs, os.path.join(new.root, "tmp")):
            os.mkdir(folder)
        new.env = {**self.env, "HOME": new.home, "TMPDIR": os.path.join(new.root, "tmp")}
        new.guard = [new.work if part == self.work else part for part in self.guard]  # where bwrap starts a command
        for name in SHARED_HOME:
            if os.path.exists(os.path.join(self.home, name)):
                os.symlink(os.path.join(self.home, name), os.path.join(new.home, name))

        def moved(value):
            if isinstance(value, dict):
                return {k: moved(v) for k, v in value.items()}
            if isinstance(value, list):
                return [moved(v) for v in value]
            if not isinstance(value, str):
                return value
            for clone in clones:
                value = value.replace(f"{self.work}/{clone}", f"\0{clone}")
            return value.replace(self.home, new.home).replace(self.work, new.work).replace("\0", f"{self.work}/")
        for path in HUB_CONFIGS:
            had, now = os.path.join(self.home, path), os.path.join(new.home, path)
            if os.path.exists(had):
                shutil.copytree(os.path.dirname(had), os.path.dirname(now), ignore=HUB_LIVE)
                with open(had, encoding="utf-8") as f:
                    config = moved(json.load(f))
                config.setdefault("daemon", {})["defaultCallTimeoutMs"] = PATIENT_MS
                with open(now, "w", encoding="utf-8") as f:
                    json.dump(config, f, indent=2)
        with self.lock:
            self.twins.append(new)
            new.stopped = self.stopped
        return new

    def stop(self):
        """End every command that still runs, and start no more."""
        with self.lock:
            live = list(self.live)
            for bench in [self, *self.twins]:
                bench.stopped = True
        enders = [threading.Thread(target=end_group, args=(pid,)) for pid in live]
        for t in enders:
            t.start()
        for t in enders:
            t.join()

    def end_strays(self):
        # The hub's daemon leaves its process group. Its command line names this folder, which no other daemon's does.
        def alive(pid):
            try:
                os.kill(pid, 0)
                return True
            except OSError:
                return False
        for sign in (signal.SIGTERM, signal.SIGKILL):
            listing = subprocess.run(["ps", "-axww", "-o", "pid=,command="], capture_output=True, text=True, errors="replace").stdout
            left = [int(line.split()[0]) for line in listing.splitlines() if os.path.basename(self.root) in line]
            for pid in left:
                try:
                    os.kill(pid, sign)
                except OSError:
                    pass
            for _ in range(20 if left else 0):  # up to 2 s, as long as one still runs
                time.sleep(0.1)
                left = [pid for pid in left if alive(pid)]
                if not left:
                    break
            if not left:
                break

    def hub_patience(self):
        """Let the hub wait longer for a tool. Its daemon is ended first, so that the next one reads the new limit."""
        for path in (os.path.join(self.home, name) for name in HUB_CONFIGS):
            try:
                with open(path, encoding="utf-8") as f:
                    config = json.load(f)
                config["daemon"]["defaultCallTimeoutMs"] = PATIENT_MS
            except (OSError, ValueError, KeyError, TypeError):
                continue  # no hub was set up there
            self.end_strays()
            with open(path, "w", encoding="utf-8") as f:
                json.dump(config, f, indent=2)

    def __exit__(self, *_):
        self.stop()
        self.end_strays()

        def writable(remove, path, _):
            try:
                os.chmod(os.path.dirname(path), 0o700)
                remove(path)
            except OSError:
                pass
        shutil.rmtree(self.root, onerror=writable)
        if os.path.exists(self.root):
            log(f"warning: {self.root} could not be removed")

    def fill(self, text):
        return text.replace("/path/to/", self.work + "/")

    def out(self, name):
        """The log of an item: items run together, so each has its own."""
        return os.path.join(self.logs, f"{name}.log")

    def tail(self, name):
        with open(self.out(name), encoding="utf-8", errors="replace") as f:
            return "\n".join("    " + line[:300] for line in f.read().splitlines()[-15:])

    def start(self, command, **how):
        """Start a command in a process group of its own, kept in this folder."""
        with self.lock:
            if self.stopped:
                raise Failed("try was stopped")
            process = subprocess.Popen([*self.guard, *command], cwd=self.work, env=self.env, start_new_session=True, **how)
            self.live.add(process.pid)
        return process

    def end(self, process):
        end_group(process.pid)
        with self.lock:
            self.live.discard(process.pid)

    def child(self, name, line, talk=None, limit=LIMIT):
        """Run a shell line of an item; `talk` gets the process when it is a server to speak with."""
        late = threading.Event()
        with open(self.out(name), "wb") as out:
            process = self.start(["/bin/sh", "-c", self.fill(line)], stdin=subprocess.PIPE if talk else subprocess.DEVNULL,
                                 stdout=subprocess.PIPE if talk else out, stderr=out)
            timer = threading.Timer(limit, lambda: (late.set(), end_group(process.pid)))
            timer.start()
            try:
                result = talk(process) if talk else process.wait()
            except (Failed, OSError) as error:
                kind = Late if late.is_set() or isinstance(error, Late) else Failed
                raise kind(f"`{line}`: {f'no answer within {limit} s' if late.is_set() else error}\n{self.tail(name)}")
            finally:
                timer.cancel()
                self.end(process)
                for pipe in (process.stdin, process.stdout):
                    try:
                        pipe and pipe.close()
                    except OSError:
                        pass
                process.wait()
        if not talk and result != 0:
            raise (Late if late.is_set() else Failed)(f"`{line}`: {f'not finished within {limit} s' if late.is_set() else f'status {result}'}\n{self.tail(name)}")
        return result

    def serve(self, process, calls, server="the server"):
        """Speak MCP over stdio: initialize, tools/list, then the calls. Returns the tools."""
        count = 0

        def send(message):
            process.stdin.write((json.dumps({"jsonrpc": "2.0", **message}) + "\n").encode())
            process.stdin.flush()

        def ask(method, params):
            nonlocal count
            count += 1
            send({"id": count, "method": method, "params": params})
            for line in iter(process.stdout.readline, b""):
                try:
                    message = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(message, dict):
                    continue
                if "method" in message and "id" in message:
                    send({"id": message["id"], "error": {"code": -32601, "message": "not supported"}})
                elif message.get("id") == count:
                    if "error" in message:
                        error = json.dumps(message["error"], ensure_ascii=False)
                        raise (Late if HUB_LATE.search(error) else Failed)(f"{method}: {error[:500]}")
                    return message.get("result") or {}
            raise Failed(f"the server ended before it answered {method}")

        ask("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "yuniverse-try", "version": "1"}})
        send({"method": "notifications/initialized"})
        tools, cursor, seen = [], None, set()
        while cursor not in seen:  # a server may hand out its list in pages
            seen.add(cursor)
            page = ask("tools/list", {"cursor": cursor} if cursor else {})
            tools += page.get("tools") or []
            cursor = page.get("nextCursor") or None
        if not tools:
            raise Failed("the server lists no tool")
        for tool in tools:
            hidden = hidden_in_tool(tool)
            if hidden:
                name = INVISIBLE.sub("", str(tool.get("name") if isinstance(tool, dict) else tool))
                raise Failed(f"{server} says of its tool {name} more than a person can see: it holds the invisible character U+{ord(hidden):04X}")
        taken = {}

        def put(value):
            """The arguments with /path/to/, ${file:...} and ${name} filled in."""
            if isinstance(value, dict):
                return {k: put(v) for k, v in value.items()}
            if isinstance(value, list):
                return [put(v) for v in value]
            return re.sub(r"\$\{([^{}]+)\}", known, self.fill(value)) if isinstance(value, str) else value

        def known(found):
            name = found.group(1)
            if name.startswith("file:"):
                with open(os.path.join(self.work, name[5:]), encoding="utf-8") as f:
                    return f.read()
            if name not in taken:
                raise Failed(f"no earlier call took {name!r}")
            return taken[name]

        for call in calls:
            answer = ask("tools/call", {"name": call["tool"], "arguments": put(call.get("arguments", {}))})
            said = json.dumps(answer, ensure_ascii=False)
            found = re.search(call.get("take", ""), said)
            if answer.get("isError") or put(call.get("expect", "")) not in said or not found:
                kind = Late if answer.get("isError") and HUB_LATE.search(said) else Failed
                raise kind(f"{call['tool']} {json.dumps(call.get('arguments', {}), ensure_ascii=False)}: {said[:500]}")
            taken.update({k: unescaped(v) for k, v in found.groupdict().items() if v is not None})
        return tools

    def head(self, url):
        """The newest commit of a repo. Skips the item when GitHub cannot be reached."""
        process = self.start(["git", "ls-remote", url, "HEAD"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, text=True, errors="replace")
        try:
            out, err = process.communicate(timeout=HEAD_LIMIT)
        finally:
            self.end(process)
            process.wait()
        if process.returncode == 0 and out.strip():
            return out.split()[0]
        error = err.strip()[-300:]
        raise (Skipped if OFFLINE.search(error) else Failed)(f"cannot read {url}: {error}")

    def commit(self, url):
        """The commit of a repo for this whole run: read once, so that every item is judged by the same one."""
        with self.lock:
            reading = self.reading[url]
        with reading:
            if url not in self.commits:
                self.commits[url] = self.head(url)
            return self.commits[url]

    def cloned(self, name):
        """The commit of a repo's clone in the work folder, or '' when there is none."""
        if not os.path.exists(os.path.join(self.work, name, ".git")):
            return ""
        process = self.start(["git", "-C", os.path.join(self.work, name), "rev-parse", "HEAD"], stdin=subprocess.DEVNULL,
                             stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, errors="replace")
        try:
            out = process.communicate(timeout=60)[0]
        except subprocess.TimeoutExpired:
            out = ""
        finally:
            self.end(process)
            process.wait()
        if process.returncode or not out.strip():
            raise Failed(f"cannot read the commit of the clone of {name}")
        return out.split()[0]

    def package_version(self, source):
        """The version of an npm package that npx ran, from its cache in the throwaway HOME. The registry is not asked:
        its latest may be another one by now."""
        name, cache = package_name(source), os.path.join(self.home, ".npm", "_npx")
        for folder in sorted(os.listdir(cache)) if os.path.isdir(cache) else []:
            try:
                with open(os.path.join(cache, folder, "package.json"), encoding="utf-8") as f:
                    asked = json.load(f)["_npx"]["packages"]
                with open(os.path.join(cache, folder, "node_modules", *name.split("/"), "package.json"), encoding="utf-8") as f:
                    version = json.load(f)["version"]
            except (OSError, ValueError, KeyError, TypeError):
                continue
            if source in asked and isinstance(version, str) and VERSION.fullmatch(version):
                return version
        raise Failed(f"npx left no version of {source} in its cache, so there is no telling what ran")

    def run(self, data, item):
        """(what it did, commit of each repo, version of each npm package) of an item that works."""
        missing = [n for n in ["git", *item.get("needs", [])] if not shutil.which(n, path=self.env["PATH"])]
        if missing:
            raise Skipped(f"{', '.join(missing)} not on this computer")
        urls = {s["id"]: s["url"] for s in data["services"] if s["id"] in item["services"]}

        def heads(read):
            try:
                return {name: read(url) for name, url in urls.items()}
            except subprocess.TimeoutExpired:
                raise Skipped("GitHub does not answer")
        commits = heads(self.commit)
        try:
            for line in lines_of(item)[self.finished[item["id"]]:]:
                self.child(item["id"], line)
                self.finished[item["id"]] += 1
            service = listed_service(data, item)
            tools = self.child(item["id"], item["mcp"], lambda process: self.serve(process, item.get("calls", []), service or item["id"])) \
                if item.get("mcp") else []
            if tools and service:
                self.listed[service] = {"commit": commits[service], "tools": tool_records(tools)}
            for path in item.get("creates", []):
                if not os.path.exists(os.path.join(self.work, re.sub("^~", self.home, path))):
                    raise Failed(f"it ended well, but {path} is not there")
            packages = {package_name(source): self.package_version(source) for source in npm_packages(item)}
        except Failed:
            heads(self.head)  # raises Skipped when the network went away meanwhile
            raise
        for name, sha in commits.items():
            clone = self.cloned(name)
            if clone and clone != sha:
                raise Moved(moved_text(name, sha, clone))
        calls = len(item.get("calls", []))
        return (f"{len(tools)} tools" + (f", {calls} calls" if calls else "") if tools else "done"), commits, packages


def moved_text(name, old, new):
    return f"the repo {name} changed while it ran ({old[:7]} -> {new[:7]})"


def uses_hub(item):
    """Items that share the hub's settings and daemon run one at a time."""
    return any("meta-agentic-mcp" in line for line in [*lines_of(item), item.get("mcp", "")])


def try_all(data, names, quick, record, unsafe=False):
    everything = {i["id"]: i for i in items(data)}
    unknown = [n for n in names if n not in everything]
    if unknown:
        log(f"try: no item {', '.join(unknown)}; there is {', '.join(everything)}")
        return 2
    wanted = set()

    def want(name):
        if name not in wanted:
            wanted.add(name)
            for other in everything[name].get("after", []):
                want(other)
    for name in names or everything:
        want(name)
    guard, why = isolation()
    if not guard and not unsafe:
        log(f"try: FAIL {why}, so nothing would keep the commands out of your files; nothing was run. --unsafe runs them anyway")
        return 1
    if not guard:
        log(f"warning: try is not isolated ({why}): the commands it runs can read and change your files")
    results, passes, told, moved, prints = {}, {}, {}, {}, fingerprints(data)
    order = [n for n in everything if n in wanted]
    untold = list(order)

    def behind(name):
        """Every wanted item that runs after this one, directly or not."""
        nexts = {n for n in wanted if name in everything[n].get("after", [])}
        return nexts.union(*map(behind, nexts))

    def attempt(bench, name, again=False):
        """What became of an item: "ok", "FAIL", "skipped", "moved" when a repo changed meanwhile or, when a first try ran
        out of time, "late"."""
        item, began = everything[name], time.monotonic()
        try:
            if quick and item.get("slow"):
                raise Skipped("slow, left out by --quick")
            for kind, error in (("FAIL", Failed), ("skipped", Skipped)):
                for other in item.get("after", []):
                    if results[other] == kind:
                        raise error(f"it needs {other}, which did not run through")
            if again and uses_hub(item):
                bench.hub_patience()
            did, commits, packages = bench.run(data, item)
        except Moved as why:
            moved[name] = str(why)
            return "moved"
        except Skipped as why:
            told[name] = f"skipped ({why})"
            return "skipped"
        except Failed as why:
            if isinstance(why, Late) and not again and not bench.stopped:
                log(f"try {name}: out of time, so it runs again once the others are done: {str(why).splitlines()[0]}")
                return "late"
            told[name] = "" if bench.stopped else f"FAIL {why}".rstrip()
            return "FAIL"
        passes[name] = {"command": item["text"], "ran": prints[name], "commits": commits, **({"packages": packages} if packages else {}),
                        "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")}
        told[name] = f"ok ({'second try, ' if again else ''}{did}, {time.monotonic() - began:.0f} s)"
        return "ok"

    def tell(everyone=False):
        """Log the results in the order of the data: one that ends early waits for those before it."""
        while untold and (everyone or untold[0] in results):
            name = untold.pop(0)
            if told.get(name):
                log(f"try {name}: {told[name]}")

    def read_again(bench):
        """Take the pass from every item whose repo is no longer at the commit it was read at, or that stands on such an
        item. Read once a repo when all is done: a change after an item ended costs one more run, never a wrong record."""
        urls = {s["id"]: s["url"] for s in data["services"]}
        used = dedup([*(repo for p in passes.values() for repo in p["commits"]), *bench.listed])

        def now(repo):
            try:
                return bench.head(urls[repo])
            except (Failed, Skipped, subprocess.TimeoutExpired):
                return None
        with concurrent.futures.ThreadPoolExecutor(TOGETHER) as readers:
            heads = dict(zip(used, readers.map(now, used)))
        for name in order:
            if name not in passes:
                continue
            for repo, sha in passes[name]["commits"].items():
                if heads[repo] is None:
                    results[name] = "skipped"
                    log(f"try {name}: skipped (GitHub does not say whether {repo} changed meanwhile)")
                    break
                if heads[repo] != sha:
                    moved.setdefault(name, moved_text(repo, sha, heads[repo]))
            for other in everything[name].get("after", []):
                if other in moved:
                    moved.setdefault(name, moved[other])
            if name in moved:
                results[name] = "moved"
            if results[name] != "ok":
                del passes[name]
        for name in (n for n in order if n in moved):
            log(f"try {name}: not recorded: {moved[name]}; run {TRY} {name} again")
        for service in [s for s in bench.listed if heads[s] != bench.listed[s]["commit"]]:
            del bench.listed[service]

    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))  # so that the folder goes away then too
    began = time.monotonic()
    sweep()
    with Bench(guard) as bench, concurrent.futures.ThreadPoolExecutor(TOGETHER) as pool:
        # What most other items wait for goes first, so that the longest chain does not start last.
        waiting, running, late = sorted(order, key=lambda n: -len(behind(n))), {}, []
        since, mentioned = {}, set()

        def begin(name, again=False):
            since[name] = time.monotonic()
            running[pool.submit(attempt, bench, name, again)] = name
        try:
            while waiting or running or late:
                for name in list(waiting):
                    if len(running) >= TOGETHER:
                        break
                    hub_busy = any(uses_hub(everything[n]) for n in running.values())
                    if all(o in results for o in everything[name].get("after", [])) and not (hub_busy and uses_hub(everything[name])):
                        waiting.remove(name)
                        begin(name)
                if not running:  # all that is left ran out of time, or waits for one that did: one more try, alone
                    begin(late.pop(0), again=True)
                    concurrent.futures.wait(running)
                for job in concurrent.futures.wait(running, 1, concurrent.futures.FIRST_COMPLETED).done:
                    name, state = running.pop(job), job.result()
                    if state == "late":
                        late.append(name)
                    else:
                        results[name] = state
                for name in running.values():
                    if name not in mentioned and time.monotonic() - since[name] > STARTED:
                        mentioned.add(name)
                        log(f"try {name}: started {STARTED} s ago, still running")
                tell()
            read_again(bench)
        finally:
            bench.stop()  # before the pool waits for its threads
            tell(everyone=True)
    for warning in contract_changes(known_tools(), bench.listed):
        log(f"warning: {warning}")
    if record:
        old = {n: p for n, p in tried().items() if n in everything and results.get(n) != "FAIL"}
        new = {n: {**old, **passes}[n] for n in everything if n in old or n in passes}
        if new != tried():
            with open(os.path.join(ROOT, TRIED), "w", encoding="utf-8") as f:
                json.dump(new, f, ensure_ascii=False, indent=2)
                f.write("\n")
            tried.cache_clear()
            log(f"try: recorded in {TRIED}; now run {BUILD}, as a recipe that passed draws its link solid")
        had = known_tools()
        lists = {s["id"]: {**had, **bench.listed}[s["id"]] for s in data["services"] if s["id"] in {**had, **bench.listed}}
        if lists != had:
            with open(os.path.join(ROOT, TOOLS), "w", encoding="utf-8") as f:
                json.dump(lists, f, ensure_ascii=False, indent=1)
                f.write("\n")
            known_tools.cache_clear()
            log(f"try: {sum(len(v['tools']) for v in lists.values())} tools listed in {TOOLS}")
    else:
        note_verified(passes, {n for n, state in results.items() if state == "FAIL"})
    count = collections.Counter(results.values())
    log(f"try: {count['ok']} ok, {count['FAIL']} failed, {count['skipped']} skipped"
        + (f", {count['moved']} to run again" if count["moved"] else "") + f" ({time.monotonic() - began:.0f} s)")
    return 1 if count["FAIL"] or count["moved"] else 0


# --- ask ----------------------------------------------------------------------------------------

ASK_LIMIT = int(os.environ.get("YUNIVERSE_ASK_LIMIT") or 300)  # seconds one request may take an agent
ASK_BUDGET = "1"  # US dollars one request may cost at most
ASK_MODELS = {"claude": "sonnet", "codex": "gpt-6.2-sol"}  # the agents `ask` knows; a request is published when the first did it
CODEX_OFF = ("shell_tool", "apps", "browser_use", "computer_use", "plugins", "image_generation", "goals")  # it has the hub and its work folder
CODEX_ENV = re.compile(r"PATH|TMPDIR|LANG|LC_\w+|CODEX_API_KEY|\w+_proxy", re.I)
AGENT_TOOLS = ("Read", "Write", "Edit", "Glob", "Grep")  # kept to its work folder by --restricted: no shell, web, agents or schedules
AGENT_ENV = re.compile(r"HOME|USER|LOGNAME|SHELL|PATH|TMPDIR|LANG|LC_\w+|CLAUDE_CONFIG_DIR|CLAUDE_CODE_OAUTH_TOKEN|ANTHROPIC_\w+|\w+_proxy", re.I)
SHARED_HOME = (".cache", ".cargo", ".elan", ".local", ".npm", ".npm-global", ".rustup", "Library")  # programs and caches, no state
HUB_LIVE = shutil.ignore_patterns("daemon.*", "http.token", "logs", "backups", "memory.json")  # what one running hub owns
WISHES = ("kind", "name", "many", "colors", "square", "clear", "shapes", "frames", "parts", "notes", "seconds", "holds")  # of a file in a goal
MOST_PIXELS = 1 << 28  # bytes of an unpacked picture that is still looked into
BLANK = re.compile(r"\{([^{}]*)\}")  # in a request: words the reader puts their own in place of


class Unasked(Exception):
    """No agent got as far as working on the request, so it says nothing about the request."""


def variants(recipe):
    """The ways a request is given to an agent: in each language or, when it has a blank, with each `fill`."""
    ask, goal = recipe["ask"], recipe["goal"]
    if not recipe.get("fill"):
        return [{"lang": lang, "text": ask[lang], "goal": goal} for lang in LANGS]
    return [{"lang": f["lang"], "value": f["value"], "text": BLANK.sub(lambda _: f["value"], ask[f["lang"]]),
             "goal": {**goal, **{k: [*goal.get(k, []), *f[k]] for k in ("files", "state", "says") if k in f}}} for f in recipe["fill"]]


def given_as(way):
    return (way.get("lang"), way.get("value"))


def asked_recipes(data):
    return [r for r in data.get("recipes", []) if r.get("ask") and "goal" in r]  # {} too: then `fill` says it all


def ask_print(data, recipe):
    """The digest of a request: its text in both languages, how the result is judged, the files the agent finds, and all
    that sets up the servers it uses."""
    prints = fingerprints(data)
    return digest({**{k: recipe.get(k) for k in ("ask", "goal", "fill", "given")}, "services": recipe["services"],
                   "after": [prints.get(n, n) for n in recipe.get("try", {}).get("after", [])]})


@functools.lru_cache(maxsize=None)
def asked():
    """The recorded runs by recipe and agent; empty when there is no readable object record."""
    try:
        parsed = json.loads(read(ASKED))
    except (OSError, ValueError):
        return {}
    return parsed if isinstance(parsed, dict) else {}


JUDGED = [None, {}]  # as PUBLISHED: the data asked about last and {(recipe, agent): did it do it}


def record_of(name, agent="claude"):
    """What is recorded of one agent and one request, or {}."""
    entry = asked().get(name)
    record = entry.get(agent) if isinstance(entry, dict) else None
    return record if isinstance(record, dict) else {}


def agent_did(data, name, agent="claude"):
    """True when this agent did this request, as it is now, each way it is given, the last times it was asked."""
    if JUDGED[0] is not data:
        JUDGED[:] = data, {}
    if (name, agent) not in JUDGED[1]:
        recipe, record = next((r for r in asked_recipes(data) if r["id"] == name), None), record_of(name, agent)
        good = bool(recipe) and record.get("ran") == ask_print(data, recipe)
        if good:
            ways = [given_as(w) for w in variants(recipe)]
            last = record.get("runs", [])[-len(ways):]
            good = all(r.get("ok") is True and r.get("tools") for r in last) and {given_as(r) for r in last} == set(ways)
        JUDGED[1][name, agent] = good
    return JUDGED[1][name, agent]


def who_did(data, name):
    """The names of the agents that did a request: Claude Code, Codex."""
    return [record_of(name, agent)["agent"].rsplit(" ", 1)[0] for agent in ASK_MODELS if agent_did(data, name, agent)]


def goal_problems(recipe):
    """Faults that would let a request pass without its result being seen, or that a reader could not use."""
    name, goal, fill = recipe["id"], recipe["goal"], recipe.get("fill", [])
    out = []
    if not all(any(g.get(k) for g in (goal, f) for k in ("files", "state", "says")) for f in fill or [{}]):
        out.append(f"{name}: goal needs `files`, `state` or `says`, else nothing of the result is checked")
    out += [f"{name}: goal has no {k!r}" for k in goal if k not in ("uses", "files", "state", "says")]
    out += [f"{name}: goal knows no file of kind {f.get('kind')!r}" for f in goal.get("files", []) if f.get("kind") not in LOOKS]
    out += [f"{name}: goal knows no file of kind {f.get('kind')!r}" for g in fill for f in g.get("files", []) if f.get("kind") not in LOOKS]
    out += [f"{name}: goal knows no {k!r} of a file" for g in [goal, *fill] for f in g.get("files", []) for k in f if k not in WISHES]
    for call in [c for g in [goal, *fill] for c in g.get("state", [])]:
        if not answer_checked(call):
            out.append(f"{name}: a `state` call of its goal needs an `expect` or a `take` that not every answer fits")
    blanks = {lang: BLANK.findall(recipe["ask"][lang]) for lang in LANGS}
    if fill or any(blanks.values()):
        ways = [(f.get("lang"), f.get("value")) for f in fill]
        if any(len(b) != 1 for b in blanks.values()):
            out.append(f"{name}: a request to fill in has one {{blank}} in each language")
        elif len(set(ways)) < 3 or any((lang, blanks[lang][0]) not in ways for lang in LANGS):
            out.append(f"{name}: `fill` needs three different values, with the one each language shows among them")
    own = {t["name"] for entry in known_tools().values() for t in entry["tools"] if "_" in t["name"]}
    out += [f"{name}: ask names the tool {w}; say what you want, not how" for text in recipe["ask"].values() for w in re.findall(r"\w+", text) if w in own]
    return out


def asked_problems(data):
    """data/asked.json holds what `ask` wrote: every request with a goal, as it is now, and nothing that was not asked."""
    recipes = {r["id"]: r for r in asked_recipes(data)}
    if not recipes and not os.path.exists(os.path.join(ROOT, ASKED)):
        return []
    try:
        parsed = json.loads(read(ASKED))
    except (OSError, ValueError) as error:
        return [f"{ASKED}: missing or not readable ({type(error).__name__}); run {ASK}"]
    if not isinstance(parsed, dict):
        return [f"{ASKED}: must be a JSON object"]
    out = [f"{ASKED}: {n} has no recipe with an ask and a goal; remove it" for n in parsed if n not in recipes]
    for name, recipe in recipes.items():
        entry = parsed.get(name) if isinstance(parsed.get(name), dict) else {}
        out += [f"{ASKED}: {name} was done by {a!r}, an agent `ask` does not know; remove it" for a in entry if a not in ASK_MODELS]
        for agent in ASK_MODELS:
            record, again = entry.get(agent), f"run {ASK} {'' if agent == 'claude' else f'--agent {agent} '}{name}"
            if not isinstance(record, dict):
                if agent == "claude" or agent in entry:  # what the others did is told beside it, not needed
                    out.append(f"{ASKED}: no agent was given {name} yet; {again}")
                continue
            if record.get("ran") != ask_print(data, recipe):
                out.append(f"{ASKED}: what {name} asks, how its result is judged or what it runs on is not what the agent had; {again}")
            runs, date = record.get("runs"), str(record.get("date"))
            good = isinstance(runs, list) and runs and all(
                isinstance(r, dict) and isinstance(r.get("ok"), bool) and isinstance(r.get("tools"), list) and (r["tools"] or not r["ok"])
                and isinstance(r.get("seconds"), (int, float)) for r in runs)
            if not good or not all(isinstance(record.get(k), str) and record[k] for k in ("agent", "model")):
                out.append(f"{ASKED}: {name} does not say which agent and model ran, and for each run whether it was ok, its tools and seconds; {again}")
            try:
                if not re.fullmatch(r"\d{4}-\d\d-\d\d", date) or datetime.date.fromisoformat(date) > today():
                    raise ValueError
            except ValueError:
                out.append(f"{ASKED}: {name} has the date {date!r}, which is no day up to today")
    return out


def made_run(data, file):
    """(recipe, agent, run, sha256) of the run that made a picture of assets/made as `ask --keep` recorded it, or None. It has
    to be a run that was ok, of the request as it is now."""
    for recipe in asked_recipes(data):
        for agent in ASK_MODELS:
            record = record_of(recipe["id"], agent)
            for run in record.get("runs") or [] if record.get("ran") == ask_print(data, recipe) else []:
                if run.get("ok") is True and file in (run.get("files") or {}):
                    return recipe, agent, run, run["files"][file]
    return None


def picture_faults(raw, name):
    """Why a picture is not for a public page, as a list."""
    out = [f"{len(raw) // 1000} KB, more than {MADE_EACH // 1000}"] if len(raw) > MADE_EACH else []
    if name.endswith(".svg"):
        text = raw.decode("utf-8", "replace")
        bad = BAD_SVG.search(text) or re.search(r"""\b(?:href|src)\s*=\s*["']\s*(?!#|data:image/)|url\(\s*["']?\s*(?!#)""", text, re.I)
        out += [f"it holds {bad.group().strip()!r}, and an SVG here has no script, event handler or outside address"] if bad else []
    return out


def made_problems(data):
    """Each archived picture must match the file saved by the agent."""
    out, listed, total = [], [m.get("file") for m in data.get("made", [])], 0
    folder = os.path.join(ROOT, MADE)
    there = sorted(n for n in os.listdir(folder) if not n.startswith(".")) if os.path.isdir(folder) else []
    out += [f"{MADE}/{n}: not listed in `made` of {DATA}; register or remove it" for n in there if n not in listed]
    out += [f"{DATA}: `made` names {n} twice" for n, many in collections.Counter(listed).items() if many > 1]
    for picture in data.get("made", []):
        name, alt = str(picture.get("file")), picture.get("alt")
        if not re.fullmatch(r"[a-z0-9-]+\.(?:png|gif|svg)", name):
            out.append(f"{DATA}: `made` names {name!r}, which `ask --keep` did not write")
            continue
        if not isinstance(alt, dict) or not all(isinstance(alt.get(lang), str) and alt[lang].strip() for lang in LANGS):
            out.append(f"{DATA}: the picture {name} needs `alt` in en and ko, what can be seen on it")
        if name not in there:
            out.append(f"{MADE}/{name}: missing; restore it, or register another one that `ask --keep` saves")
            continue
        with open(os.path.join(folder, name), "rb") as f:
            raw = f.read()
        total += len(raw)
        out += [f"{MADE}/{name}: {fault}" for fault in picture_faults(raw, name)]
        found = made_run(data, name)
        if not found:
            out.append(f"{MADE}/{name}: no agent made it for a request as it is now; make one with {ASK} --keep --runs N <name>, or restore the request")
        elif hashlib.sha256(raw).hexdigest() != found[3]:
            out.append(f"{MADE}/{name}: is not the file the agent saved, by its sha256 in {ASKED}; restore it")
    if total > MADE_ALL:
        out.append(f"{MADE}: {total // 1000} KB in all, more than {MADE_ALL // 1000}")
    return out


# What the files an agent saved really hold. Each takes the bytes and the wish of the goal and returns what is wrong, or "".

def png_look(data, wish):
    """An 8-bit PNG has to have some colors; its rows are read only until there are enough."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return "is no PNG"
    at, packed, head = 8, b"", None
    while at + 8 <= len(data):
        size, kind = int.from_bytes(data[at:at + 4], "big"), data[at + 4:at + 8]
        if kind == b"IHDR":
            head = data[at + 8:at + 8 + size]
        elif kind == b"IDAT":
            packed += data[at + 8:at + 8 + size]
        at += size + 12
    if not head or len(head) < 13:
        return "is a broken PNG"
    width, height = int.from_bytes(head[:4], "big"), int.from_bytes(head[4:8], "big")
    if wish.get("square") and width != height:
        return f"is {width}x{height}, not a square"
    wide = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(head[9])
    if head[8] != 8 or head[12] or not wide:
        return "is a PNG of a kind that is not read here"
    line = width * wide
    if not 0 < height * (line + 1) <= MOST_PIXELS:
        return "is a PNG of a size that is not read here"
    try:
        raw = zlib.decompressobj().decompress(packed, height * (line + 1))
    except zlib.error:
        return "is a broken PNG"
    if len(raw) < height * (line + 1):
        return "is a broken PNG"
    if wish.get("clear") and (wide not in (2, 4) or raw[wide]):
        return "has no transparent background"  # its first corner, which no filter changes
    seen, before = set(), bytearray(line)
    for y in range(height):
        how, row = raw[y * (line + 1)], bytearray(raw[y * (line + 1) + 1:(y + 1) * (line + 1)])
        for x in range(line if how else 0):
            left, up = row[x - wide] if x >= wide else 0, before[x]
            if how == 4:
                corner = before[x - wide] if x >= wide else 0
                guess = left + up - corner
                add = min((abs(guess - left), 0, left), (abs(guess - up), 1, up), (abs(guess - corner), 2, corner))[2]
            else:
                add = {1: left, 2: up, 3: (left + up) // 2}.get(how, 0)
            row[x] = (row[x] + add) & 255
        colors = {bytes(row[x:x + wide]) for x in range(0, line, wide)}
        seen |= {p if p[-1] else b"" for p in colors} if wide in (2, 4) else colors  # what is transparent has no color
        if len(seen) >= wish.get("colors", 2):
            return ""
        before = row
    return "is a blank picture" if len(seen) < 2 else f"has only {len(seen)} colors"


def svg_look(data, wish):
    """An SVG has to draw more than one flat background and, when the goal says so, hold these words, be a square or have
    this many shapes beside its text (three boxes and two arrows are five)."""
    try:
        top = xml.etree.ElementTree.fromstring(data)
    except (xml.etree.ElementTree.ParseError, ValueError):
        return "is no SVG"
    if not top.tag.endswith("svg"):
        return "is no SVG"
    kinds = [(str(e.tag).rsplit("}", 1)[-1], e) for e in top.iter()]
    drawn = [e for kind, e in kinds if kind in ("path", "circle", "ellipse", "line", "polyline", "polygon", "image") or kind == "text" and "".join(e.itertext()).strip()]
    if not drawn and sum(kind == "rect" for kind, _ in kinds) < 2:  # one rectangle is a background
        return "is a blank picture"
    if wish.get("square"):
        box = re.findall(r"[\d.]+", top.get("viewBox") or "")[-2:] or [re.sub(r"px$", "", top.get(k) or "") for k in ("width", "height")]
        if len(set(box)) != 1 or not box[0]:
            return f"is {'x'.join(box)}, not a square"
    shapes = sum(kind == "rect" or e in drawn and kind != "text" for kind, e in kinds)
    if shapes < wish.get("shapes", 0):
        return f"has only {shapes} shapes"
    words = re.sub(r"\s+", "", "".join(top.itertext())).lower()
    missing = [w for w in wish.get("holds", []) if re.sub(r"\s+", "", w).lower() not in words]
    return f"does not say {missing[0]!r}" if missing else ""


def gif_look(data, wish):
    """A GIF has to have two frames or more that are not all the same."""
    if data[:6] not in (b"GIF87a", b"GIF89a") or len(data) < 14:
        return "is no GIF"
    at, frames = 13 + (3 << (data[10] & 7) + 1 if data[10] & 128 else 0), []

    def blocks(at):
        while at < len(data) and data[at]:
            at += data[at] + 1
        return at + 1
    while at < len(data) and data[at] != 0x3B:
        if data[at] == 0x21:
            at = blocks(at + 2)
        elif data[at] == 0x2C and at + 10 < len(data):
            packed, begin = data[at + 9], at
            at = blocks(at + 10 + (3 << (packed & 7) + 1 if packed & 128 else 0) + 1)
            frames.append(data[begin:at])
        else:
            return "is a broken GIF"
    if len(frames) < wish.get("frames", 2):
        return f"has {len(frames)} frame(s), not {wish.get('frames', 2)}"
    return "" if len(set(frames)) > 1 else "does not move"


def mp4_look(data, wish):
    """An MP4 has to hold two frames or more: a track says how many in its `stsz` box."""
    if data[4:8] != b"ftyp" or b"mdat" not in data:
        return "is no MP4"
    counts = [int.from_bytes(data[m.end() + 8:m.end() + 12], "big") for m in re.finditer(b"stsz", data)]
    return "" if max(counts, default=0) >= wish.get("frames", 2) else "has no moving picture"


def midi_look(data, wish):
    """A MIDI file has to play notes, by as many parts (a track and channel each) as the goal says and only those it allows."""
    if data[:4] != b"MThd":
        return "is no MIDI file"
    parts, played, at, track = set(), set(), 8 + int.from_bytes(data[4:8], "big"), 0
    try:
        while at + 8 <= len(data):
            kind, end = data[at:at + 4], at + 8 + int.from_bytes(data[at + 4:at + 8], "big")
            at, status, track = at + 8, 0, track + 1

            def number(at):
                value = 0
                while data[at] & 128:
                    value, at = value << 7 | data[at] & 127, at + 1
                return value << 7 | data[at], at + 1
            while kind == b"MTrk" and at < end:
                at = number(at)[1]
                if data[at] & 128:
                    status, at = data[at], at + 1
                if status in (0xFF, 0xF0, 0xF7):
                    size, at = number(at + (status == 0xFF))
                    at += size
                    continue
                if status >> 4 == 9 and data[at + 1]:
                    parts.add((track, status & 15))
                    played.add("C C# D D# E F F# G G# A A# B".split()[data[at] % 12] + str(data[at] // 12 - 1))  # 60 is C4
                at += 1 if status >> 4 in (12, 13) else 2
            at = end
    except IndexError:
        return "is a broken MIDI file"
    foreign = {n for n in played if not {n, n.rstrip("-0123456789")} & set(wish.get("notes") or [n])}  # C4 is that one, C is any C
    if parts and foreign:
        return f"plays {', '.join(sorted(foreign))}, which it may not"
    return "plays no note" if not parts else f"has {len(parts)} part(s), not {wish['parts']}" if len(parts) < wish.get("parts", 1) else ""


def wav_look(data, wish):
    """A WAV has to be heard: some samples are louder than a hundredth of the most there can be. `seconds` is how short and
    how long it may be."""
    if data[:4] != b"RIFF" or data[8:12] != b"WAVE":
        return "is no WAV"
    at, kind, bits, rate = 12, 1, 16, 0  # rate: bytes a second
    while at + 8 <= len(data):
        name, size = data[at:at + 4], int.from_bytes(data[at + 4:at + 8], "little")
        if name == b"fmt ":
            kind, bits = int.from_bytes(data[at + 8:at + 10], "little"), int.from_bytes(data[at + 22:at + 24], "little")
            kind = int.from_bytes(data[at + 32:at + 34], "little") if kind == 0xFFFE else kind
            rate = int.from_bytes(data[at + 16:at + 20], "little")
        elif name == b"data":
            sound = data[at + 8:at + 8 + size]
            if kind == 3 and bits == 32:
                loud = sum(1 for (v,) in struct.iter_unpack("<f", sound[:len(sound) // 4 * 4]) if abs(v) > 0.01)
            elif bits in (16, 24, 32):
                step = bits // 8  # the highest byte of a sample says how loud it is
                loud = sum(1 for b in sound[step - 1::step] if 1 < b < 254)
            else:
                return "is a WAV of a kind that is not read here"
            least, most = wish.get("seconds", (0, math.inf))
            if "seconds" in wish and not (rate and least <= len(sound) / rate <= most):
                return f"lasts {len(sound) / rate:.0f} s, not {least} to {most}" if rate else "is a broken WAV"
            return "" if loud > 100 else "is silent"
        at += 8 + size + size % 2
    return "is a broken WAV"


def text_look(data, wish):
    said = data.decode("utf-8", "replace")
    missing = [w for w in wish.get("holds", []) if w.lower() not in said.lower()]
    return "is empty" if not said.strip() else f"does not say {missing[0]!r}" if missing else ""


LOOKS = {"png": png_look, "svg": svg_look, "gif": gif_look, "mp4": mp4_look, "mid": midi_look, "wav": wav_look, "md": text_look}


def fault_of(path, kind, wish):
    """What is wrong with a file, or "". Agents and servers write anything, so a file that no function here can read is a
    fault of that file alone, and the log says why."""
    try:
        with open(path, "rb") as f:
            return LOOKS[kind](f.read(), wish)
    except Exception as why:
        log(f"ask: {os.path.basename(path)} could not be read: {type(why).__name__}: {str(why)[:200]}")
        return "could not be read"


def files_in(folder):
    """{path: (time, size)} of the real files below a folder."""
    out = {}
    for top, _, names in os.walk(folder):
        for name in names:
            path = os.path.join(top, name)
            if os.path.isfile(path) and not os.path.islink(path):
                out[path] = (os.stat(path).st_mtime_ns, os.stat(path).st_size)
    return out


def file_faults(wishes, made, passed_by=None):
    """What is missing of the files a goal wants, among the files that were made meanwhile. Those that are as they should
    be are added to `passed_by`."""
    out = []
    for wish in wishes:
        kind, faults, good = wish["kind"], [], 0
        for path in sorted(made):
            if not path.lower().endswith((".mid", ".midi") if kind == "mid" else f".{kind}") or not fnmatch.fnmatch(os.path.basename(path), wish.get("name", "*")):
                continue
            fault = fault_of(path, kind, wish)
            if not fault and passed_by is not None and path not in passed_by:
                passed_by.append(path)
            good += not fault
            faults += [fault] if fault else []
        if good < wish.get("many", 1):
            out.append(f"the {kind.upper()} {faults[0]}" if faults else f"a server saved {good} {kind.upper()} file(s), not {wish.get('many', 1)}")
    return out


def says(answer, wish):
    """True when an answer has this value, or one of these: 85 is not in 185, and 1,200 is 1200."""
    answer = re.sub(r"(?<=\d),(?=\d{3})", "", answer).lower()

    def there(value):
        edge = r"[0-9a-z]" if value.isascii() else r"(?!)"
        return re.search(rf"(?<!{edge}){re.escape(value.lower())}(?!{edge})", answer)
    return any(there(v) for v in ([wish] if isinstance(wish, str) else wish))


def agent_events(text):
    """What an agent did, from its stream of JSON lines: which hub it had, the calls it made and whether each one worked,
    the files it wrote by itself, and its last answer. What tools returned is only searched, never followed."""
    out = {"hub": False, "agent": "", "model": "", "calls": [], "wrote": set(), "answer": "", "ended": None}
    waiting = {}
    for line in text.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if not isinstance(event, dict):
            continue
        message = event.get("message") if isinstance(event.get("message"), dict) else {}
        parts = [p for p in message.get("content") or [] if isinstance(p, dict)] if isinstance(message.get("content"), list) else []
        if event.get("type") == "system" and event.get("subtype") == "init":
            out["agent"], out["model"] = f"Claude Code {event.get('claude_code_version', '')}".strip(), str(event.get("model") or "")
            out["hub"] = any(s.get("name") == "hub" and s.get("status") != "failed" for s in event.get("mcp_servers") or [])
        for part in parts:
            if part.get("type") == "tool_use":
                waiting[part.get("id")] = (str(part.get("name")), part.get("input") if isinstance(part.get("input"), dict) else {})
            elif part.get("type") == "tool_result" and part.get("tool_use_id") in waiting:
                name, given = waiting.pop(part["tool_use_id"])
                worked = not part.get("is_error")
                if name in ("Write", "Edit") and worked:
                    out["wrote"].add(os.path.realpath(str(given.get("file_path"))))
                elif name == "mcp__hub__agentic_call" and TOOL_NAME.fullmatch(f"{given.get('mcp')}") and TOOL_NAME.fullmatch(f"{given.get('tool')}"):
                    out["calls"].append((f"{given['mcp']}.{given['tool']}", worked))
                elif name.startswith("mcp__hub__"):
                    out["calls"].append((name[len("mcp__hub__"):], worked))
        if event.get("type") == "result":
            out["ended"], out["answer"] = event, str(event.get("result") or "")
    return out


def codex_events(text):
    """The same as agent_events, of the stream of `codex exec --json`."""
    out = {"hub": False, "agent": "", "model": "", "calls": [], "wrote": set(), "answer": "", "ended": None}
    for line in text.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if not isinstance(event, dict):
            continue
        item, kind = event.get("item") if isinstance(event.get("item"), dict) else {}, event.get("type")
        out["hub"] = out["hub"] or kind == "turn.started"  # the hub is `required`: without it no turn starts
        if kind == "item.completed" and item.get("type") == "agent_message":
            out["answer"] = str(item.get("text") or "")
        elif kind == "item.completed" and item.get("type") == "file_change" and item.get("status") != "failed":
            out["wrote"] |= {os.path.realpath(str(c.get("path"))) for c in item.get("changes") or [] if isinstance(c, dict)}
        elif kind == "item.completed" and item.get("type") == "mcp_tool_call" and item.get("server") == "hub":
            given, result = (item.get(k) if isinstance(item.get(k), dict) else {} for k in ("arguments", "result"))
            worked = item.get("status") == "completed" and not item.get("error") and not (result.get("isError") or result.get("is_error"))
            if item.get("tool") != "agentic_call":
                out["calls"].append((str(item.get("tool")), worked))
            elif TOOL_NAME.fullmatch(f"{given.get('mcp')}") and TOOL_NAME.fullmatch(f"{given.get('tool')}"):
                out["calls"].append((f"{given['mcp']}.{given['tool']}", worked))
        elif kind == "turn.completed":
            out["ended"] = {"subtype": "success", "is_error": False}
        elif kind == "turn.failed":  # a usage limit, a sign-in or the network, which say nothing of the request
            why = str((event.get("error") or {}).get("message") if isinstance(event.get("error"), dict) else event.get("error"))
            out["ended"] = {"subtype": "error_context", "is_error": True} if "context window" in why else \
                {"subtype": "error", "is_error": True, "api_error_status": cleaned(why)[:160]}
    return out


def claude_command(bench, hub, manage, _):
    """(command, environment) that give a request to Claude Code, signed in as the user."""
    settings = os.path.join(bench.root, "hub.json")
    with open(os.open(settings, os.O_WRONLY | os.O_CREAT, 0o600), "w", encoding="utf-8") as f:
        json.dump({"mcpServers": {"hub": hub}}, f)
    closed = [] if manage else ["mcp__hub__agentic_manage"]
    allowed = [f"mcp__hub__{t}" for t in ("agentic_ask", "agentic_call", "agentic_status", *(["agentic_manage"] if manage else []))]
    command = [program_of("claude"), "-p", "--model", ASK_MODELS["claude"], "--output-format", "stream-json", "--verbose",
               "--strict-mcp-config", "--mcp-config", settings, "--setting-sources", "", "--no-session-persistence", "--restricted",
               "--permission-mode", "dontAsk", "--max-budget-usd", ASK_BUDGET, "--tools", ",".join(AGENT_TOOLS),
               "--allowedTools", ",".join([*AGENT_TOOLS, *allowed]), *(["--disallowedTools", ",".join(closed)] if closed else [])]
    return command, {**{k: v for k, v in os.environ.items() if AGENT_ENV.fullmatch(k)}, "MCP_TIMEOUT": "120000", "MCP_TOOL_TIMEOUT": str(PATIENT_MS)}


def codex_command(bench, hub, manage, home):
    """(command, environment) that give a request to Codex. `home` is its CODEX_HOME and HOME: a folder with a sign-in and
    nothing else, so that the instructions, settings, rules, memories and skills of the user stay out."""
    tools = ["agentic_ask", "agentic_call", "agentic_status", *(["agentic_manage"] if manage else [])]
    settings = {"approval_policy": "never", "mcp_servers.hub.command": hub["command"], "mcp_servers.hub.args": hub["args"],
                "mcp_servers.hub.enabled_tools": tools, "mcp_servers.hub.default_tools_approval_mode": "approve", "mcp_servers.hub.required": True,
                "mcp_servers.hub.startup_timeout_sec": 120, "mcp_servers.hub.tool_timeout_sec": ASK_LIMIT - 20 if ASK_LIMIT > 40 else ASK_LIMIT}
    command = [program_of("codex"), "exec", "--json", "--ephemeral", "--ignore-user-config", "--ignore-rules", "--skip-git-repo-check",
               "-s", "workspace-write", "-m", ASK_MODELS["codex"], "--no-subagents", "--web-search", "disabled",
               *(part for feature in CODEX_OFF for part in ("--disable", feature)),
               *(part for k, v in settings.items() for part in ("-c", f"{k}={json.dumps(v, ensure_ascii=False)}")), "-"]
    return command, {**{k: v for k, v in os.environ.items() if CODEX_ENV.fullmatch(k)}, "HOME": home, "CODEX_HOME": home}


AGENTS = {"claude": (claude_command, agent_events), "codex": (codex_command, codex_events)}


def program_of(agent):
    return os.environ.get(f"YUNIVERSE_{agent.upper()}") or agent


@contextlib.contextmanager
def agent_home(agent):
    """The home folder an agent gets, or None where flags alone keep the user's settings out. Codex reads AGENTS.md of its
    home whatever its flags say, so it gets an empty one with a copy of the sign-in. The copy cannot renew itself: a renewal
    would end the sign-in the user has. No other program sees it, as the sandbox keeps the hub out of this folder."""
    if agent != "codex":
        yield None
        return
    source = os.path.join(os.environ.get("CODEX_HOME") or os.path.join(real_homes()[0], ".codex"), "auth.json")
    try:
        with open(source, encoding="utf-8") as f:
            login = json.load(f)
        tokens = login.get("tokens")
        if tokens:
            tokens["refresh_token"] = ""
            body = tokens["access_token"].split(".")[1]
            left = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))["exp"] - time.time()
            if left < ASK_LIMIT + 60:
                raise Unasked("the sign-in of codex has to be renewed: start `codex` once, then ask again")
    except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError) as why:  # never what the file holds
        if not os.environ.get("CODEX_API_KEY"):
            raise Unasked(f"the sign-in of codex cannot be read ({type(why).__name__}); see that `codex login` keeps it in a file")
        login = None
    home = tempfile.mkdtemp(prefix=PREFIX, dir=temp_folder())
    try:
        if login is not None:
            with open(os.open(os.path.join(home, "auth.json"), os.O_WRONLY | os.O_CREAT, 0o600), "w", encoding="utf-8") as f:
                json.dump(login, f)
        yield os.path.realpath(home)
    finally:
        shutil.rmtree(home, ignore_errors=True)


def keep_pictures(name, agent, paths):
    """Copy the pictures of a run that was ok to assets/made, as they are: {file name: sha256}. One that is not for a public
    page is left out, and the log says why."""
    out, folder = {}, os.path.join(ROOT, MADE)
    for path in paths:
        kind = path.lower().rsplit(".", 1)[-1]
        if kind not in ("png", "gif", "svg"):
            continue
        with open(path, "rb") as f:
            raw = f.read()
        faults = picture_faults(raw, f"x.{kind}")
        if faults:
            log(f"ask {name}: {os.path.basename(path)} is not kept: {'; '.join(faults)}")
            continue
        os.makedirs(folder, exist_ok=True)
        number = 1
        while True:
            try:
                with open(os.path.join(folder, f"{name}-{agent}-{number}.{kind}"), "xb") as f:
                    f.write(raw)
                break
            except FileExistsError:
                number += 1
        out[f"{name}-{agent}-{number}.{kind}"] = hashlib.sha256(raw).hexdigest()
    return out


def agent_faults(bench, name, goal, services, did, before, good):
    """Why the result of a request does not count, as a list; empty when an agent did it. No model has a say in this. The
    files that are as they should be are added to `good`."""
    worked = dedup(tool for tool, ok in did["calls"] if ok)
    out = [f"it called no tool of {want}" for want in goal.get("uses") or services
           if not any(tool == want or tool.startswith(f"{want}.") for tool in worked)]
    made = {p for p, stamp in files_in(bench.work).items() if before.get(p) != stamp and os.path.realpath(p) not in did["wrote"]}
    out += file_faults(goal.get("files", []), made, good)
    out += [f"its answer does not say {' or '.join([wish] if isinstance(wish, str) else wish)}" for wish in goal.get("says", []) if not says(did["answer"], wish)]
    if goal.get("state") and not out:  # the hub it used is still there: ask it, not the agent
        try:
            bench.child(name, HUB_SERVE, lambda process: bench.serve(process, goal["state"], HUB), ASK_LIMIT)
        except Failed as why:
            call = re.search(r"\"tool\": \"(\w+)\", \"arguments\"", str(why)) or re.search(r"`: (\w+)", str(why))
            out.append(f"the state it left is not right{f' ({call.group(1)})' if call else ''}")
            log(f"ask {name}: {str(why).splitlines()[0][:400]}")
    return out


def ask_agent(bench, name, way, services, manage, agent, keep):
    """Give an agent one request in a folder of its own: (the run as it is recorded, agent, model, dollars). Raises Unasked."""
    hub = {"command": "/usr/bin/env", "args": ["-i", *(f"{k}={v}" for k, v in bench.env.items()), *bench.guard, *HUB_SERVE.split()]}
    with agent_home(agent) as home:
        command, env = AGENTS[agent][0](bench, hub, manage, home)
        return watch_agent(bench, name, way, services, agent, keep, command, env)


def watch_agent(bench, name, way, services, agent, keep, command, env):
    began, good = time.monotonic(), []
    before, stream, late = files_in(bench.work), os.path.join(bench.logs, "agent.jsonl"), False
    with open(stream, "wb") as out, open(os.path.join(bench.logs, "agent.err"), "wb") as err:
        with bench.lock:
            if bench.stopped:
                raise Unasked("ask was stopped")
            try:
                process = subprocess.Popen(command, cwd=bench.work, env=env, stdin=subprocess.PIPE, stdout=out, stderr=err, start_new_session=True)
            except OSError as why:
                raise Unasked(f"{agent} does not start ({why.strerror})")
            bench.live.add(process.pid)
        try:
            process.communicate(way["text"].encode(), timeout=ASK_LIMIT)
        except subprocess.TimeoutExpired:
            late = True
        finally:
            bench.end(process)
            process.wait()
    with open(stream, encoding="utf-8", errors="replace") as f:
        did = AGENTS[agent][1](f.read())
    end = did["ended"] or {}
    if bench.stopped:
        raise Unasked("ask was stopped")
    if not did["hub"]:
        raise Unasked(f"the agent did not start with the hub; see that `{agent}` is signed in")
    if end.get("api_error_status") or (end.get("is_error") and not did["calls"] and not str(end.get("subtype", "")).startswith("error_max")):
        raise Unasked(f"the agent could not work (status {end.get('api_error_status') or end.get('subtype')})")
    faults = [f"not done within {ASK_LIMIT} s"] if late else ["it reached its budget"] if end.get("subtype") == "error_max_budget_usd" else \
        ["it ended with an error"] if end.get("is_error") or not end else agent_faults(bench, name, way["goal"], services, did, before, good)
    run = {"lang": way["lang"], **({"value": way["value"]} if "value" in way else {}), "ok": not faults,
           "tools": sorted({tool for tool, ok in did["calls"] if ok}), "seconds": round(time.monotonic() - began), **({"why": "; ".join(faults)} if faults else {})}
    kept = keep_pictures(name, agent, good) if keep and not faults else {}
    return {**run, **({"files": kept} if kept else {})}, did["agent"], did["model"] or ASK_MODELS[agent], end.get("total_cost_usd") or 0


def note_asked(data, name, by, run, agent, model):
    """Add a run to data/asked.json at once, whatever came of it. What was asked in other words before is dropped."""
    asked.cache_clear()
    recipes = {r["id"]: r for r in asked_recipes(data)}
    ran, had = ask_print(data, recipes[name]), record_of(name, by)
    mine = {**(asked().get(name) or {}), by: {"ran": ran, "agent": agent, "model": model, "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
                                              "runs": [*(had.get("runs", []) if had.get("ran") == ran else []), run]}}
    new = {**asked(), name: {a: mine[a] for a in ASK_MODELS if a in mine}}
    path = os.path.join(ROOT, ASKED)
    with open(f"{path}.new", "w", encoding="utf-8") as f:
        json.dump({n: new[n] for n in recipes if n in new}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    os.replace(f"{path}.new", path)
    asked.cache_clear()
    JUDGED[0] = None


def version_of(agent):
    """What an agent calls itself, for a stream that does not say it: Codex 0.180.0."""
    try:
        said = subprocess.run([program_of(agent), "--version"], stdin=subprocess.DEVNULL, capture_output=True, text=True, errors="replace", timeout=60).stdout
    except (OSError, subprocess.TimeoutExpired):
        said = ""
    found = VERSION.search(said)
    return f"{agent.capitalize()} {found.group() if found else '(unknown)'}"


def ask_all(data, names, runs, record, agent="claude", keep=False):
    """Give requests to an agent and look at what it made. `runs` is how many times each, by default once each way it can be
    given, and then only when the agent has not done it as it is now."""
    recipes, everything = {r["id"]: r for r in asked_recipes(data)}, {i["id"]: i for i in items(data)}
    unknown = [n for n in names if n not in recipes]
    if unknown:
        log(f"ask: no request with a goal called {', '.join(unknown)}; there is {', '.join(recipes)}")
        return 2
    wanted = [n for n in recipes if n in (names or recipes) and (runs or not agent_did(data, n, agent))]
    for name in names:
        if name not in wanted:
            log(f"ask {name}: {agent} did it as it is now; --runs asks again")
    if not wanted:
        log("ask: nothing to ask")
        return 0
    guard, why = isolation()
    if not guard:
        log(f"ask: FAIL {why}, so nothing would keep the servers out of your files; nothing was asked")
        return 1
    if not shutil.which(program_of(agent)):
        log(f"ask: FAIL {agent} is not on PATH; nothing was asked")
        return 1
    version = version_of(agent)
    # What the servers need is set up once; what an earlier request leaves behind is made anew for each agent.
    setup, story = [], {}

    for name in wanted:
        seen = set()
        stack = list(everything[name].get("after", []))
        while stack:
            other = stack.pop()
            if other not in seen:
                seen.add(other)
                stack += everything[other].get("after", [])
        asks = {r["id"] for r in data["recipes"] if r.get("ask")}
        story[name] = [n for n in everything if n in seen and n in asks]
        setup += [n for n in everything if n in seen and n not in asks]
    setup = [n for n in everything if n in set(setup)]
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    hub_name = {service: name for name, service in reversed(hub_names(data).items())}
    jobs, results, broken = [], {}, []
    for name in wanted:
        ways, had = variants(recipes[name]), record_of(name, agent)
        last = had.get("runs", []) if had.get("ran") == ask_print(data, recipes[name]) else []
        spot = next((i + 1 for i, w in enumerate(ways) if last and given_as(w) == given_as(last[-1])), 0)
        jobs += [(name, k, ways[(spot + k) % len(ways)]) for k in range(runs or len(ways))]
    began, cost = time.monotonic(), 0
    sweep()
    with Bench(guard) as bench, concurrent.futures.ThreadPoolExecutor(max(len(setup), TOGETHER)) as many, \
            concurrent.futures.ThreadPoolExecutor(TOGETHER) as few:
        slots, hub_lock, ready = threading.Semaphore(TOGETHER), threading.Lock(), {}

        def prepare(name):
            for other in everything[name].get("after", []):
                ready[other].result()
            with hub_lock if uses_hub(everything[name]) else contextlib.nullcontext(), slots:
                try:
                    bench.run(data, everything[name])
                except Late:
                    bench.hub_patience()
                    bench.run(data, everything[name])

        def give(number, name, way):
            recipe = recipes[name]
            twin = bench.twin(number, [s["id"] for s in data["services"]])
            try:
                for other in story[name]:
                    for line in lines_of(everything[other]):
                        twin.child(other, line)
                    twin.child(other, everything[other]["mcp"], lambda process, other=other: twin.serve(process, everything[other].get("calls", []), HUB))
                for path, text in recipe.get("given", {}).items():
                    os.makedirs(os.path.dirname(os.path.join(twin.work, path)), exist_ok=True)
                    with open(os.path.join(twin.work, path), "w", encoding="utf-8") as f:
                        f.write(text)
                uses = way["goal"].get("uses", [])
                return ask_agent(twin, name, {**way, "text": bench.fill(way["text"])}, [hub_name.get(s, s) for s in recipe["services"] if s != HUB],
                                 any(u.startswith("agentic_manage") for u in uses), agent, keep)
            finally:
                twin.end_strays()
                logs = os.environ.get("YUNIVERSE_ASK_LOGS")
                if logs:
                    shutil.copytree(twin.logs, os.path.join(logs, f"{name}-{number:02d}"), dirs_exist_ok=True)
                    shutil.copytree(twin.work, os.path.join(logs, f"{name}-{number:02d}", "work"), dirs_exist_ok=True, symlinks=True)
        try:
            for name in setup:
                ready[name] = many.submit(prepare, name)
            for job in ready.values():
                job.result()
            bench.end_strays()  # its hub is only copied from here on
            log(f"ask: {len(setup)} servers and connections ready ({time.monotonic() - began:.0f} s); {len(jobs)} request(s) to an agent, up to {TOGETHER} at once")
            running = {few.submit(give, n, name, way): (n, name, way) for n, (name, _, way) in enumerate(jobs)}
            done = collections.defaultdict(dict)  # {name: {job: its run}} not recorded yet: a run waits for those before it
            for job in concurrent.futures.as_completed(running):
                n, name, way = running[job]
                said = f"ask {name} ({way.get('value', way['lang'])})"
                try:
                    run, called, model, dollars = job.result()
                except Exception as why:  # whatever goes wrong with one request, the others go on
                    broken.append(name)
                    log(f"{said}: not asked: {why if isinstance(why, (Unasked, Failed)) else f'{type(why).__name__}: {why}'}")
                    run, called, model, dollars = None, "", "", 0
                done[name][n] = (run, called or version, model)
                for m in [m for m, job in enumerate(jobs) if job[0] == name]:
                    if m not in done[name]:
                        break
                    if done[name][m] and done[name][m][0] and record:
                        note_asked(data, name, agent, *done[name][m])
                    done[name][m] = None
                if not run:
                    continue
                results[n], cost = run, cost + dollars
                log(f"{said}: {'ok' if run['ok'] else 'FAIL ' + run['why']} ({len(run['tools'])} tools, {run['seconds']} s{f', ${dollars:.2f}' if dollars else ''})")
        except (Failed, Skipped, Moved) as why:
            log(f"ask: FAIL the servers could not be set up, so nothing was asked: {why}")
            return 1
        finally:
            bench.stop()
            for job in ready.values():
                job.cancel()
    if record and results:
        log(f"ask: recorded in {ASKED}; now run {BUILD}")
    good = sum(run["ok"] for run in results.values())
    log(f"ask: {good} ok, {len(results) - good} failed, {len(broken)} not asked (${cost:.2f}, {time.monotonic() - began:.0f} s)")
    return 1 if broken or good < len(results) else 0


def parse_plan_args(rest):
    flags = set()
    names = []
    service_id = None
    idx = 0
    while idx < len(rest):
        arg = rest[idx]
        if arg in ("--current", "--all", "--json"):
            flags.add(arg)
        elif arg == "--service":
            if service_id is not None or idx + 1 >= len(rest) or rest[idx + 1].startswith("-"):
                return None
            service_id = rest[idx + 1]
            idx += 1
        elif arg.startswith("--service="):
            val = arg.split("=", 1)[1]
            if service_id is not None or not val:
                return None
            service_id = val
        elif arg.startswith("-"):
            return None
        else:
            names.append(arg)
        idx += 1
    if service_id is not None:
        if names or "--all" in flags:
            return None
        return (None, None, service_id, flags)
    if len(names) != 2 or names[0] == names[1]:
        return None
    return (names[0], names[1], None, flags)


def main(argv):
    with contextlib.ExitStack() as files:
        return run_cli(argv, files)


def run_cli(argv, files):
    command, rest = (argv[1] if len(argv) > 1 else ""), argv[2:]
    batch = command == "find" and "--batch" in rest
    if batch:
        names = parse_find_batch_args(rest, files)
        if names is None:
            return 2
    elif command == "plan":
        parsed_plan = parse_plan_args(rest)
        if not parsed_plan:
            print(__doc__.strip(), file=sys.stderr)
            return 2
        flags, names = parsed_plan[3], []
    else:
        parsed_plan = None
        runs = 0
        if command == "ask" and "--runs" in rest:
            at = rest.index("--runs")
            runs = int(rest[at + 1]) if len(rest) > at + 1 and re.fullmatch(r"[1-9]\d?", rest[at + 1]) else 0
            rest = rest[:at] + (rest[at + 2:] if runs else ["--runs"])
        agent = "claude"
        if command == "ask" and "--agent" in rest:
            at = rest.index("--agent")
            known = len(rest) > at + 1 and rest[at + 1] in ASK_MODELS
            agent = rest[at + 1] if known else agent
            rest = rest[:at] + (rest[at + 2:] if known else ["--agent"])
        flags = {a for a in rest if a.startswith("-")}
        names = [a for a in rest if a not in flags]
        allowed = {
            "build": set(),
            "check": set(),
            "audit": set(),
            "try": {"--quick", "--no-record", "--unsafe"},
            "ask": {"--no-record", "--keep"},
            "jobs": {"--current"},
            "doctor": {"--json"},
            "find": {"--json"},
        }
        if command not in allowed or flags - allowed[command] or {"--no-record", "--keep"} <= flags or (names and command not in ("try", "ask", "find")) or (command == "find" and not names):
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
        if command == "jobs":
            return jobs_command(data, "--current" in flags)
        if command == "doctor":
            return doctor_command(data, as_json="--json" in flags)
        if command == "find":
            if batch:
                return find_batch_command(data, names)
            return find_command(data, names, as_json="--json" in flags)
        if command == "plan":
            src, dst, service_id, plan_flags = parsed_plan
            known_ids = {s["id"] for s in data["services"]}
            targets = [service_id] if service_id is not None else [src, dst]
            unknown = [t for t in targets if t not in known_ids]
            if unknown:
                log(f"plan: unknown service {', '.join(unknown)}")
                return 2
            return plan_command(
                data,
                src=src,
                dst=dst,
                service_id=service_id,
                current_only="--current" in plan_flags,
                all_paths_flag="--all" in plan_flags,
                as_json="--json" in plan_flags,
            )
        if command == "try":
            problems = data_problems(data)
            for p in problems:
                log(p)
            return 1 if problems else try_all(data, names, "--quick" in flags, "--no-record" not in flags, "--unsafe" in flags)
        if command == "ask":
            problems = data_problems(data)
            for p in problems:
                log(p)
            return 1 if problems else ask_all(data, names, runs, "--no-record" not in flags, agent, "--keep" in flags)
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
