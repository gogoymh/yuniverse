<div align="center">

<img src="assets/yuniverse-banner.svg" alt="Yuniverse — A Connected Universe of AI Agents, Ontology & Creative Tools" width="100%">

<p>
  <strong>English</strong> &nbsp;|&nbsp; <a href="README.ko.md">한국어</a>
</p>

<p>
  <a href="https://github.com/gogoymh"><img src="https://img.shields.io/badge/GitHub-gogoymh-181717?style=flat-square&logo=github" alt="GitHub"></a>
  <a href="https://scholar.google.com/citations?user=JtqCb5kAAAAJ&hl=en"><img src="https://img.shields.io/badge/Google_Scholar-Minhyeong_Yu-4285F4?style=flat-square&logo=google-scholar&logoColor=white" alt="Google Scholar"></a>
  <a href="https://www.linkedin.com/in/gogoymh/"><img src="https://img.shields.io/badge/LinkedIn-gogoymh-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://goyodrive.com"><img src="https://img.shields.io/badge/GoyoDrive-goyodrive.com-0F172A?style=flat-square&logo=google-chrome&logoColor=white" alt="GoyoDrive"></a>
</p>

</div>

---

## What is Yuniverse?

**Yuniverse** — inspired by **Minhyeong Yu** — is a connected ecosystem of personal AI agents, MCP servers, ontology engines, creative studios, and scholarly learning tools.

Rather than treating each project as an isolated utility, Yuniverse connects them into one coherent loop: **learn and gather knowledge → structure it as an ontology → orchestrate agents safely → create visual and practical outputs.**

<!-- universe:made:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

Claude Code (claude-sonnet-5-6) made these through [drawing-mcp](https://github.com/gogoymh/drawing-mcp), each from the one sentence under it. They are as it saved them, picked by hand from several runs.

<table>
<tr>
<td align="center" valign="top" width="33%"><img src="assets/made/logo-for-anyone-claude-1.svg" width="260" alt="Navy square logo with a yellow owl and the name Night Owls"><br><sub>Using the drawing server of my MCP hub, design a square logo for a running club called Night Owls with its name on a layer of its own. Save it as a vector SVG in which the name is still text, and leave the saved file as it is.</sub></td>
<td align="center" valign="top" width="33%"><img src="assets/made/sticker-claude-1.png" width="260" alt="Green frog sticker with a white outline"><br><sub>Using the drawing server of my MCP hub, make a sticker of a frog with a white outline on a transparent background. Save it as a PNG.</sub></td>
<td align="center" valign="top" width="33%"><img src="assets/made/draw-anything-claude-2.png" width="260" alt="Red bicycle leaning against a tree"><br><sub>Using the drawing server of my MCP hub, draw a bicycle leaning against a tree and save it as a PNG.</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="assets/made/animate-anything-claude-5.gif" width="260" alt="Orange fish swimming over the sand"><br><sub>Using the drawing server of my MCP hub, animate a fish swimming in at least four frames and save it as a GIF.</sub></td>
<td align="center" valign="top" width="33%"><img src="assets/made/animate-anything-claude-4.gif" width="260" alt="White candle with a flickering flame"><br><sub>Using the drawing server of my MCP hub, animate a flickering candle in at least four frames and save it as a GIF.</sub></td>
<td align="center" valign="top" width="33%"><img src="assets/made/birthday-card-claude-2.svg" width="260" alt="Birthday card for Grandpa Joe with a two-tier cake and four candles"><br><sub>Using the drawing server of my MCP hub, make a birthday card for Grandpa Joe with a cake, lit candles and a birthday wish on a layer of its own. Save it as a vector SVG in which the words are still text, and leave the saved file as it is.</sub></td>
</tr>
</table>

<!-- universe:made:end -->

---

## Universe Map

<!-- universe:map:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  subgraph HUB["Command & Hub"]
    PRE["preconquer<br/>(Workspace Hub · Live)"]
    AMC["meta-agentic-mcp<br/>(Universal MCP Hub · Public)"]
  end

  subgraph ONT["Ontology & Agent Core"]
    subgraph TRI["Ontology Trilogy"]
      OAN["ontology-anything<br/>(I. Extract relations · Public)"]
      MOL["meta-ontology-lean<br/>(II. Compare answers · Public)"]
      AOM["auto-ontology-mcp<br/>(III. Query over MCP · Public)"]
    end
    GOA["git-ontology-agent<br/>(Branch & Merge Agent · Public)"]
  end

  subgraph SCH["Language & Scholar"]
    SCM["scholar-monster<br/>(Research & Papers · Live)"]
    SNM["sentence-monster<br/>(Language & Sentences · Live)"]
  end

  subgraph CRE["Creative & Visual"]
    DRW["drawing-mcp<br/>(MCP Paint Studio · Public)"]
    CMP["composing-mcp<br/>(MCP Composing Studio · Public)"]
    FPS["fewshot-ai-photo-sorter<br/>(Few-Shot Photo Sorter · Public)"]
  end

  SCM -.->|"Insights & citations"| AOM
  SNM -.->|"Language patterns"| OAN
  OAN -->|"property_graph"| MOL
  MOL -->|"Checked mappings & diagnostics"| AOM
  AOM -->|"Edited ontology to recheck"| MOL
  OAN -->|"Records & passages"| AOM
  AOM -->|"Schemas & known keys"| OAN
  PRE <-->|"Single MCP entrypoint"| AMC
  AMC <-->|"MCP context & memory"| AOM
  PRE <-->|"Mid-task branching"| GOA
  AOM -->|"Decision ontology"| GOA
  FPS -.->|"Sorted visual datasets"| OAN
  AOM -->|"Structured concepts"| DRW
  AOM -->|"Structured motifs & themes"| CMP
  AMC -->|"Visual generation"| DRW
  AMC -->|"Music & audio synthesis"| CMP
  AMC -->|"Mid-task requests"| GOA
```

Solid links are documented in a project's README or passed a real run. Dotted links are combinations you set up yourself.

<!-- universe:map:end -->

---

<a name="preconquer"></a>

## Preconquer: End to end workplace for AI Agents

<img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/icon.png" width="96" height="96" alt="Preconquer's black helm">

[**Preconquer**](https://goyodrive.com/product/preconquer/) is Yuniverse's workspace for running multiple AI agents and automatically checking their work against each mission's completion criteria. It brings agent orchestration, browser and desktop app control, messaging, mail, notes, issue tracking, CRM, bots, and workflows together on macOS, Windows, and Linux. See the [product page](https://goyodrive.com/product/preconquer/) or the [Preconquer GitHub profile](https://github.com/preconquer).

---

## The Ontology Trilogy

Three open projects take a group's raw data all the way to knowledge an AI assistant can query and cite. Each works on its own, and each reads what the others write, so together they run as one loop.

<!-- universe:trilogy:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  I["I · ontology-anything<br/>Extract relations"] -->|"property_graph"| II["II · meta-ontology-lean<br/>Check mappings with Lean 4"]
  II -->|"Checked mappings & diagnostics"| III["III · auto-ontology-mcp<br/>Apply term mappings"]
  III -->|"Edited ontology to recheck"| II
  I -->|"Records, concepts & passages"| III
  III -->|"Schemas & known keys"| I
```

| | Project | What it does | Passes on |
|:-:|---|---|---|
| I | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Keeps a separate source for each file when you extract a folder without merging it. | `property_graph` to II, records and partition keys to III |
| II | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | The Meta Ontology Lean GitHub Action compares ontology versions and reports breaking changes on pull requests. | checked mappings and diagnostics to III, revised schemas to I |
| III | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | Returns the cited value that applied on a given date, using only what the source knew at the time you choose. | schemas and known keys back to I, the edited ontology back to II |

<!-- universe:trilogy:end -->

---

## Pick a Tool by Task

Find what you want to do, then paste the command or open the link. Every command was run in an empty home folder before it went on this page; where one would edit your AI client's settings, only that part was left out. AI agents can read the same catalog in [`llms.txt`](llms.txt).

<!-- universe:tasks:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| I want to | Project | Start with |
| --- | --- | --- |
| Run a team of AI agents in one workplace | [**preconquer**](https://goyodrive.com/product/preconquer/) | [Product page](https://goyodrive.com/product/preconquer/) |
| Share one MCP hub across all your AI clients | [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | `npx meta-agentic-mcp init` |
| Turn files into an ontology | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | `cargo install --git https://github.com/gogoymh/ontology-anything ontology-anything` |
| Check mappings between ontologies | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | `lake exe meta-ontology check demo`<br>(inside a clone of the repo) |
| Let an AI assistant query and cite your knowledge | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`<br>(for Claude Code; other clients are in its README) |
| Change or add requests while an agent works | [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install` |
| Give an agent a canvas and brushes | [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | `git clone https://github.com/gogoymh/drawing-mcp.git`<br>(then follow Quick start in its README) |
| Have an agent compose and mix music | [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | `git clone https://github.com/gogoymh/composing-mcp.git`<br>(then follow Quick start in its README) |
| Sort iPhone photos from a few examples | [**fewshot-ai-photo-sorter**](https://github.com/gogoymh/fewshot-ai-photo-sorter) | [App Store](https://apps.apple.com/app/fewshot-ai-photo-sorter/id6824167683) |

<!-- universe:tasks:end -->

---

## Connect the Tools Through One Hub

Put the drawing, composing, knowledge and GOA tools behind one `meta-agentic-mcp` hub, and your agent can use them together. Each connection below was made for real, and its tools were called through the hub.

<!-- universe:recipes:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

<details>
<summary>Commands for <code>drawing</code>, <code>composing</code>, <code>knowledge</code>, <code>goa</code></summary>

Run `npx meta-agentic-mcp init` once, set up each tool you want with its Quick start, then add it to the hub. Replace `/path/to` with the folder you cloned into.

```bash
npx meta-agentic-mcp add drawing --command node --args "/path/to/drawing-mcp/src/server.js"
npx meta-agentic-mcp add composing --command uv --args "--directory,/path/to/composing-mcp,run,composing-mcp"
npx meta-agentic-mcp add knowledge --command uvx --args "--from,git+https://github.com/gogoymh/auto-ontology-mcp,auto-ontology-mcp"
npx meta-agentic-mcp add goa --command ~/.local/bin/goa --args "mcp,--repo,/path/to/goa-conversation,--llm,offline,--decision,local"
```

Then ask your agent: "Using the drawing server of my MCP hub, draw {a cat} and save it as a PNG."

</details>

<!-- universe:recipes:end -->

---

<!-- universe:count:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

## The 4 Constellations & 11 Services

<!-- universe:count:end -->

> Public repositories link to GitHub. Closed-source services link to their website or App Store page.

<!-- universe:catalog:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| Constellation | Service | Role | Get it |
| --- | --- | --- | --- |
| **Command & Hub** | [**preconquer**](https://goyodrive.com/product/preconquer/) | The end-to-end workplace for AI agents ([GitHub profile](https://github.com/preconquer)) | [Website ↗](https://goyodrive.com/product/preconquer/) |
| **Command & Hub** | [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | Routes requests across MCP servers, runs independent reads together and gives you a job ID to check on long calls. | [Public Repo ↗](https://github.com/gogoymh/meta-agentic-mcp) |
| **Ontology & Agent Core** | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Extracts facts from files into your schema or one named from the ohi.dev catalog, reads tables without a model, runs on local models such as Ollama, and keeps each fact's source. | [Public Repo ↗](https://github.com/gogoymh/ontology-anything) |
| **Ontology & Agent Core** | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | Checks ontology mappings against a baseline and proves in the Lean kernel that each rule it blames is needed. | [Public Repo ↗](https://github.com/gogoymh/meta-ontology-lean) |
| **Ontology & Agent Core** | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | Lets you query a knowledge base over MCP and warns when a SQL filter misses or reverses a condition such as “unfinished repairs.” | [Public Repo ↗](https://github.com/gogoymh/auto-ontology-mcp) |
| **Ontology & Agent Core** | [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | Lets you steer an agent mid-task on Git branches and, with a model connected, preview, apply, or undo its file edits while keeping your own changes, even in folders without Git. | [Public Repo ↗](https://github.com/gogoymh/git-ontology-agent) |
| **Creative & Visual** | [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | MCP paint studio for AI agents with layers, brushes, symmetry, SVG export, and animation | [Public Repo ↗](https://github.com/gogoymh/drawing-mcp) |
| **Creative & Visual** | [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | Self-contained MCP server for human-like multitrack composition, synthesis, DSP mixing, and hybrid-ear audio analysis ([listen to samples](https://gogoymh.github.io/composing-mcp/)) | [Public Repo ↗](https://github.com/gogoymh/composing-mcp) |
| **Creative & Visual** | [**fewshot-ai-photo-sorter**](https://github.com/gogoymh/fewshot-ai-photo-sorter) | Few-shot AI image and photo classification tool for organizing visual collections | [Public Repo ↗](https://github.com/gogoymh/fewshot-ai-photo-sorter) · [App Store ↗](https://apps.apple.com/app/fewshot-ai-photo-sorter/id6824167683) |
| **Language & Scholar** | [**sentence-monster**](https://www.sentencemonster.com/) | Sentence and language learning service for building expressive fluency | [Website ↗](https://www.sentencemonster.com/) · [App Store ↗](https://apps.apple.com/app/sentence-monster/id6769966713) |
| **Language & Scholar** | [**scholar-monster**](https://scholarmonster.com/) | Collaborative LaTeX paper writing that connects your AI tools over MCP and lets you review their suggested edits | [Website ↗](https://scholarmonster.com/) |

<!-- universe:catalog:end -->

---

## Jobs you can run now

<!-- universe:jobs:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

The agents named in each row (Claude Code (claude-sonnet-5-6), Codex (gpt-6.2-sol)) did the request twice in a row or more through `meta-agentic-mcp`, at least once in Korean, and a script checked the result. Put your own words in place of the ones in {braces}.

| Ask your agent | Tools it uses | Done by | Last run |
| --- | --- | --- | --- |
| Using the drawing server of my MCP hub, draw {a cat} and save it as a PNG. | drawing-mcp | Claude Code, Codex | 2026-12-26 |
| Using the drawing server of my MCP hub, design a square logo for {a bakery called Morning Loaf} with its name on a layer of its own. Save it as a vector SVG in which the name is still text, and leave the saved file as it is. | drawing-mcp | Claude Code, Codex | 2026-12-26 |
| Using the drawing server of my MCP hub, animate {a rocket taking off} in at least four frames and save it as a GIF. | drawing-mcp | Claude Code, Codex | 2026-12-26 |
| Using the drawing server of my MCP hub, make a birthday card for {Mina} with a cake, lit candles and a birthday wish on a layer of its own. Save it as a vector SVG in which the words are still text, and leave the saved file as it is. | drawing-mcp | Claude Code, Codex | 2026-12-26 |
| Using the composing server of my MCP hub, write a short {jazz} song with at least two instruments and save it as WAV and MIDI. | composing-mcp | Claude Code, Codex | 2026-12-25 |
| Using the composing server of my MCP hub, write a {cheerful} ringtone of about 8 seconds with a melody that is easy to recognize. Save it as WAV and MIDI. | composing-mcp | Claude Code, Codex | 2026-12-26 |
| Using the knowledge server of my MCP hub, load sales.csv as a data source and answer from it: {which month had the most revenue, and how much?} | auto-ontology-mcp | Claude Code | 2026-12-25 |
| Using the knowledge server of my MCP hub, load members.csv and visits.csv as one data source, join them and answer: {which plan trained the most minutes in all, and how many?} | auto-ontology-mcp | Claude Code, Codex | 2026-12-26 |
| Using the knowledge server of my MCP hub, remember this with the source team wiki: {the office printer is called Gutenberg}. Then search for it and read it back to me with its source. | auto-ontology-mcp | Claude Code, Codex | 2026-12-25 |
| Using the knowledge server of my MCP hub, record this decision and its reason with the source decision log: {we use SQLite because it needs no server}. Then look it up and tell me what we decided and why. | auto-ontology-mcp | Claude Code, Codex | 2026-12-26 |

Each link of 73 more paths is proved on its own, not the path as a whole: `python3 scripts/universe.py jobs` or [llms.txt](llms.txt) lists them.

An agent did 29 more the same way. Find a request to paste, a service or one of 140 tools for a job with `python3 scripts/universe.py find preview merge`. It says so when nothing here does the job.

Search offline with `python3 scripts/universe.py find --batch --json 'draw a cat' '레이어를 합치기'`. Quote 1–20 nonblank requests of up to 500 characters each, with no line breaks or control characters. The JSON array keeps input order and duplicates. Each row has `query`, `status` (`found` or `no_match`) and `results`. A valid batch exits 0 even with misses. Invalid input exits 2 with empty stdout. Tool rows have `ask: null`. Request rows give an `ask` suggestion. The evidence describes earlier runs. The search only reads local records and does not run the requests or verify them against current HEAD.

<!-- universe:jobs:end -->

---

## Connected Workflows

<!-- universe:flows:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

Solid links are documented in a project's README or passed a real run. Dotted links are combinations you set up yourself.

### 1. Research & Language Learning → Ontology Memory

Academic insights and language expressions don't stay trapped in notes—they feed directly into a reusable personal knowledge graph.

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  SCM["scholar-monster"]
  SNM["sentence-monster"]
  OAN["ontology-anything"]
  MOL["meta-ontology-lean"]
  AOM["auto-ontology-mcp"]
  SCM -.->|"Insights & citations"| AOM
  SNM -.->|"Language patterns"| OAN
  OAN -->|"property_graph"| MOL
  MOL -->|"Checked mappings & diagnostics"| AOM
```

- **Capture:** Extract paper insights and citations in `scholar-monster` and language patterns in `sentence-monster`. not run yet
- **Structure:** Use `ontology-anything` to extract a relation from your schema when a sentence links two terms.
- **Verify:** Use `meta-ontology-lean` to check the mappings and compare the authors each data set lists for the same paper.
- **Recall:** Review conflicting facts in `auto-ontology-mcp` before asking your MCP client to look up an author.

### 2. Hub-Driven Agent Collaboration & Git-Ontology Control

Complex multi-step tasks run inside a unified workspace where mid-task direction changes are handled safely through Git and ontology rules.

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  PRE["preconquer"]
  AMC["meta-agentic-mcp"]
  AOM["auto-ontology-mcp"]
  GOA["git-ontology-agent"]
  PRE <-->|"Single MCP entrypoint"| AMC
  AMC <-->|"MCP context & memory"| AOM
  AOM -->|"Decision ontology"| GOA
  PRE <-->|"Mid-task branching"| GOA
  AMC -->|"Mid-task requests"| GOA
```

- **Orchestrate:** Launch and monitor agent sessions in `preconquer`.
- **Route:** Connect every sub-MCP through `meta-agentic-mcp` with 4 meta-tools, zero-restart hot-swap, and isolated secrets.
- **Ground:** Inject personal and project ontology context from `auto-ontology-mcp`.
- **Branch & Merge:** Steer agents mid-task with `git-ontology-agent` and use the ontology to decide what to redo and merge. With a model connected, preview the file diff before applying it or ask what changed after it lands. GOA keeps unapplied or cancelled edits so you can return to them later.

### 3. Visual Sorting & Knowledge → Creative Output

Organized photo libraries and structured concepts become direct inputs for AI-assisted visual creation.

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  FPS["fewshot-ai-photo-sorter"]
  OAN["ontology-anything"]
  AOM["auto-ontology-mcp"]
  DRW["drawing-mcp"]
  CMP["composing-mcp"]
  AMC["meta-agentic-mcp"]
  FPS -.->|"Sorted visual datasets"| OAN
  OAN -->|"Records & passages"| AOM
  AOM -->|"Structured concepts"| DRW
  AMC <-->|"MCP context & memory"| AOM
  AMC -->|"Music & audio synthesis"| CMP
```

- **Curate:** Automatically group visual references and photos with `fewshot-ai-photo-sorter`. not run yet
- **Connect:** Extract concepts from your Obsidian photo notes with `ontology-anything` and keep the vault paths so `auto-ontology-mcp` won’t index the notes twice.
- **Create:** Generate illustrations, layered artwork, diagrams, and SVGs from those concepts via `drawing-mcp`.
- **Compose:** Produce multitrack music, synthesis, DSP mixing, and hybrid-ear audio analysis via `composing-mcp`, added to the same `meta-agentic-mcp` hub.

<!-- universe:flows:end -->

---

## Brand Banner & Icon

<p>
  <img src="assets/yuniverse-icon.svg" alt="Yuniverse icon" width="72" align="left">
  A Y-shaped constellation inside a planetary orbit: separate projects, linked into one universe.
  The animated 8-bit banner at the top carries this icon, and every project in the Yuniverse shows it.
</p>
<br clear="left">

Paste this into any project README. The banner is served from this repo, so every project picks up changes automatically:

```html
<a href="https://github.com/gogoymh/yuniverse"><img src="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg" alt="Part of Yuniverse" width="100%"></a>
```

Or add it to several repos at once (appends the block to `README.md` and `README.ko.md`; running it again updates the block instead of duplicating it):

```bash
scripts/add-yuniverse-icon.sh ../drawing-mcp ../composing-mcp ../auto-ontology-mcp
```

| Asset | Use |
| --- | --- |
| [`assets/yuniverse-banner.svg`](assets/yuniverse-banner.svg) | Animated 8-bit banner with the icon inside (1200 × 320), built by `scripts/build-banner.py` |
| [`assets/yuniverse-icon.svg`](assets/yuniverse-icon.svg) | App icon, avatar, social preview (512 × 512) |
| [`assets/yuniverse-badge.svg`](assets/yuniverse-badge.svg) | Small "Part of Yuniverse" badge |

---

## Creator

**Minhyeong Yu** — AI Researcher, Builder & Founder of GoyoDrive

| Channel | Link |
| --- | --- |
| **GitHub** | [github.com/gogoymh](https://github.com/gogoymh) |
| **Google Scholar** | [scholar.google.com/citations?user=JtqCb5kAAAAJ](https://scholar.google.com/citations?user=JtqCb5kAAAAJ&hl=en) |
| **LinkedIn** | [linkedin.com/in/gogoymh](https://www.linkedin.com/in/gogoymh/) |
| **GoyoDrive** | [goyodrive.com](https://goyodrive.com) |

The facts about every project, and the Connected Workflows between them, live in [`data/universe.json`](data/universe.json), and `python3 scripts/universe.py build` writes them into both hub pages, the GitHub profiles of [gogoymh](https://github.com/gogoymh) ([`profile/README.md`](profile/README.md)) and [preconquer](https://github.com/preconquer) ([`profile/preconquer/README.md`](profile/preconquer/README.md)), and `llms.txt`. After a start command or recipe changes, `python3 scripts/universe.py try` runs it for real (on macOS inside a sandbox that writes only in its own throwaway folder and cannot reach your home folder apart from its toolchains, nor your clipboard, keychain, screen or local ports; on Linux through `bwrap`, checked on Ubuntu 24.04, which does the same for files but leaves local ports in reach; anywhere else it refuses to run unless you add `--unsafe`), and `check` keeps the profiles from being published until it has passed. Preconquer workflows bring in changes from the project repos every day and run every command again each week.
