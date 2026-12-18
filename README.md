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

---

## Universe Map

<!-- universe:map:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  subgraph HUB["Command & Hub"]
    PRE["preconquer<br/>(Workspace Hub · 🔒 Private)"]
    AMC["meta-agentic-mcp<br/>(Universal MCP Hub · Public)"]
  end

  subgraph ONT["Ontology & Agent Core"]
    subgraph TRI["Ontology Trilogy"]
      OAN["ontology-anything<br/>(I · Extract · Public)"]
      MOL["meta-ontology-lean<br/>(II · Verify with Lean 4 · Public)"]
      AOM["auto-ontology-mcp<br/>(III · Serve over MCP · Public)"]
    end
    GOA["git-ontology-agent<br/>(Branch & Merge Agent · Public)"]
  end

  subgraph SCH["Language & Scholar"]
    SCM["scholar-monster<br/>(Research & Papers · 🔒 Private)"]
    SNM["sentence-monster<br/>(Language & Sentences · 🔒 Private)"]
  end

  subgraph CRE["Creative & Visual"]
    DRW["drawing-mcp<br/>(MCP Paint Studio · Public)"]
    CMP["composing-mcp<br/>(MCP Composing Studio · Public)"]
    FPS["fewshot-ai-photo-sorter<br/>(Few-Shot Photo Sorter · Public)"]
  end

  SCM -.->|"Insights & citations"| AOM
  SNM -.->|"Language patterns"| OAN
  OAN -->|"property_graph"| MOL
  MOL -->|"Checked mappings"| AOM
  OAN -->|"Records & passages"| AOM
  AOM -->|"Schemas & known keys"| OAN
  PRE <-->|"Single MCP entrypoint"| AMC
  AMC <-->|"MCP context & memory"| AOM
  PRE <-->|"Mid-task branching"| GOA
  AOM -.->|"Decision ontology"| GOA
  FPS -.->|"Sorted visual datasets"| OAN
  AOM -->|"Structured concepts"| DRW
  AMC -->|"Visual generation"| DRW
  AMC -->|"Music & audio synthesis"| CMP
  AMC -->|"Mid-task requests"| GOA
```

Solid links are documented in a project's README or passed a real run. Dotted links are combinations you set up yourself.

<!-- universe:map:end -->

---

## Preconquer

**End to end workplace for AI Agents.**

[**Preconquer**](https://goyodrive.com/product/preconquer/) is the Command & Hub of Yuniverse where a fleet of AI agents works on one desk. It brings together an Agent orchestrator, Browser use, Computer use, Messenger, Mail, Notes, Issue tracker, and CRM with auto-graded missions, bots, and workflows. It runs on macOS, Windows, and Linux; see the [product page](https://goyodrive.com/product/preconquer/) or the [Preconquer GitHub profile](https://github.com/preconquer).

---

## The Ontology Trilogy

Three open projects take a group's raw data all the way to knowledge an AI assistant can query and cite. Each works on its own, and each reads what the others write, so together they run as one loop.

<!-- universe:trilogy:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

```mermaid
%%{init: {"look": "classic"}}%%
flowchart LR
  I["I · ontology-anything<br/>Extract"] -->|"property_graph"| II["II · meta-ontology-lean<br/>Verify"]
  II -->|"Checked mappings"| III["III · auto-ontology-mcp<br/>Serve"]
  I -->|"Records, concepts & passages"| III
  III -->|"Schemas & known keys"| I
```

| | Project | What it does | Passes on |
|:-:|---|---|---|
| I | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Turns any file (text, PDF, Office, HWP, images, audio, video) into an ontology, with the source of every fact, and takes its schema straight from an OWL ontology, SQL DDL, JSON Schema or GraphQL SDL | `property_graph` to II, records to III |
| II | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | Reads ontologies and schemas from OWL/RDF, SHACL shapes, SQL DDL, JSON Schema and GraphQL SDL, checks the mappings between them, checks data against its constraints and reviews schemas against held facts, with Lean 4 as a judge: every proved mapping is a theorem the Lean kernel checks, with a certificate that shows any tampering, and its 0.2.0 GitHub Action posts a semantic diff when a pull request changes an ontology file | checked mappings to III, revised schemas to I |
| III | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | Keeps ontologies and facts, with the history of superseded and retracted ones, in a store an AI assistant queries over MCP with checked SQL and search, loads an extraction from I or the checked mappings from II in one call, rolls back a batch of writes that breaks a saved check query, and gives each user only the tools their role allows | schemas and known keys back to I |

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

Then ask your agent: "Save the concept Orbit in knowledge, search for it, then draw its name with drawing and save it as an SVG."

</details>

<!-- universe:recipes:end -->

---

<!-- universe:count:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

## The 4 Constellations & 11 Services

<!-- universe:count:end -->

> Public repositories link directly to GitHub. Non-public services are marked **`🔒 Private`**.

<!-- universe:catalog:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| Constellation | Service | Role | Visibility |
| --- | --- | --- | --- |
| **Command & Hub** | [**preconquer**](https://goyodrive.com/product/preconquer/) | The end-to-end workplace for AI agents ([GitHub profile](https://github.com/preconquer)) | 🔒 Private |
| **Command & Hub** | [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | Universal single-entrypoint MCP hub and router with 4 meta-tools and zero-restart hot-swap; it finds new MCP servers in the official MCP Registry, runs a batch of calls in one round trip, takes approvals from you rather than the agent, and runs its router on a hosted API, a local model such as Ollama, or a signed-in CLI | [Public Repo ↗](https://github.com/gogoymh/meta-agentic-mcp) |
| **Ontology & Agent Core** | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Turns any data (text, PDF, Office, HWP, images, audio, video) into a verified, schema-grounded ontology with provenance for every fact; one stateless Rust CLI and HTTP/gRPC engine that reads tables and nested JSON, YAML or XML with no model and no schema, runs on a local model such as Ollama with no API key, swaps the extraction algorithm or output format with one flag, and merges a whole folder into one ontology; a property mapping that adds a domain, range, subproperty, functionality or symmetry one side did not have does not stay the same under Meta Ontology Lean, and a relation that can have no pair is refuted | [Public Repo ↗](https://github.com/gogoymh/ontology-anything) |
| **Ontology & Agent Core** | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | Connects ontologies written by different groups, from OWL/RDF, SHACL shapes, SQL DDL, JSON Schema or GraphQL SDL, lets Lean 4 judge which mappings hold, checks data against SHACL shapes and other constraints, and reviews schemas against held facts; only what logic and data cannot settle is left for a person, and its 0.2.0 GitHub Action posts a semantic diff when a pull request changes an ontology file | [Public Repo ↗](https://github.com/gogoymh/meta-ontology-lean) |
| **Ontology & Agent Core** | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | Semantic layer and personal knowledge base exposed as an MCP server for Claude, ChatGPT and other MCP clients, with no LLM API key needed; it reads databases, plain CSV, JSON and Excel files or your Obsidian vault, warns about SQL that runs but answers wrongly, flags figures in an answer that the rows do not hold, and after a change re-runs only the saved queries and reports that depend on it | [Public Repo ↗](https://github.com/gogoymh/auto-ontology-mcp) |
| **Ontology & Agent Core** | [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | Mid-task conversational agent where requests become Git branches and an ontology decides what to redo and how to merge | [Public Repo ↗](https://github.com/gogoymh/git-ontology-agent) |
| **Creative & Visual** | [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | MCP paint studio for AI agents with layers, brushes, symmetry, SVG export, and animation | [Public Repo ↗](https://github.com/gogoymh/drawing-mcp) |
| **Creative & Visual** | [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | Self-contained MCP server for human-like multitrack composition, synthesis, DSP mixing, and hybrid-ear audio analysis ([listen to samples](https://gogoymh.github.io/composing-mcp/)) | [Public Repo ↗](https://github.com/gogoymh/composing-mcp) |
| **Creative & Visual** | [**fewshot-ai-photo-sorter**](https://github.com/gogoymh/fewshot-ai-photo-sorter) | Few-shot AI image and photo classification tool for organizing visual collections | [Public Repo ↗](https://github.com/gogoymh/fewshot-ai-photo-sorter) |
| **Language & Scholar** | **sentence-monster** | Sentence and language learning service for building expressive fluency | 🔒 Private |
| **Language & Scholar** | **scholar-monster** | Academic paper reading, research synthesis, and scholarly learning service | 🔒 Private |

<!-- universe:catalog:end -->

---

## Jobs you can run now

<!-- universe:jobs:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

- `auto-ontology-mcp -> meta-agentic-mcp -> git-ontology-agent -> preconquer`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`; https://goyodrive.com/product/preconquer/
- `auto-ontology-mcp -> meta-agentic-mcp -> preconquer -> git-ontology-agent`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; https://goyodrive.com/product/preconquer/; `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`
- `git-ontology-agent -> preconquer -> meta-agentic-mcp -> auto-ontology-mcp`: `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`; https://goyodrive.com/product/preconquer/; `npx meta-agentic-mcp init`; `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`
- `git-ontology-agent -> preconquer -> meta-agentic-mcp -> composing-mcp`: `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`; https://goyodrive.com/product/preconquer/; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/composing-mcp.git`
- `git-ontology-agent -> preconquer -> meta-agentic-mcp -> drawing-mcp`: `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`; https://goyodrive.com/product/preconquer/; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/drawing-mcp.git`
- `preconquer -> meta-agentic-mcp -> auto-ontology-mcp -> drawing-mcp`: https://goyodrive.com/product/preconquer/; `npx meta-agentic-mcp init`; `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `git clone https://github.com/gogoymh/drawing-mcp.git`
- `auto-ontology-mcp -> meta-agentic-mcp -> composing-mcp`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/composing-mcp.git`
- `auto-ontology-mcp -> meta-agentic-mcp -> drawing-mcp`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/drawing-mcp.git`
- `auto-ontology-mcp -> meta-agentic-mcp -> git-ontology-agent`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`
- `auto-ontology-mcp -> meta-agentic-mcp -> preconquer`: `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `npx meta-agentic-mcp init`; https://goyodrive.com/product/preconquer/
- `git-ontology-agent -> preconquer -> meta-agentic-mcp`: `git clone https://github.com/gogoymh/git-ontology-agent && cd git-ontology-agent && python3 -m goa install`; https://goyodrive.com/product/preconquer/; `npx meta-agentic-mcp init`
- `meta-agentic-mcp -> auto-ontology-mcp -> drawing-mcp`: `npx meta-agentic-mcp init`; `claude mcp add auto-ontology -- uvx --from git+https://github.com/gogoymh/auto-ontology-mcp auto-ontology-mcp`; `git clone https://github.com/gogoymh/drawing-mcp.git`

12 of 28

### Tried at an older commit

24 proved paths were tried at an older commit.

- `cargo install --git https://github.com/gogoymh/ontology-anything ontology-anything`: ontology-anything tried `f803890`, head `1cb553f`
- `lake exe meta-ontology check demo`: meta-ontology-lean tried `2c91de9`, head `ab5f861`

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
  MOL -->|"Checked mappings"| AOM
```

- **Capture:** Extract paper insights and citations in `scholar-monster` and language patterns in `sentence-monster`. not run yet
- **Structure:** Normalize concepts and relationships with `ontology-anything`.
- **Verify:** Check how the new concepts map onto existing ontologies with `meta-ontology-lean`, so only mappings that hold reach memory.
- **Recall:** Query the semantic layer from any MCP-compatible AI client via `auto-ontology-mcp`.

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
  AOM -.->|"Decision ontology"| GOA
  PRE <-->|"Mid-task branching"| GOA
  AMC -->|"Mid-task requests"| GOA
```

- **Orchestrate:** Launch and monitor agent sessions in `preconquer`.
- **Route:** Connect every sub-MCP through `meta-agentic-mcp` with 4 meta-tools, zero-restart hot-swap, and isolated secrets.
- **Ground:** Inject personal and project ontology context from `auto-ontology-mcp`. not run yet
- **Branch & Merge:** Steer agents mid-task with `git-ontology-agent` so every request maps to a clean Git branch with ontology-guided merging.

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
- **Connect:** Link visual categories with semantic concepts: `ontology-anything` turns them into an ontology, and `auto-ontology-mcp` keeps it.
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

The facts about every project, and the Connected Workflows between them, live in [`data/universe.json`](data/universe.json), and `python3 scripts/universe.py build` writes them into both hub pages, the GitHub profiles of [gogoymh](https://github.com/gogoymh) ([`profile/README.md`](profile/README.md)) and [preconquer](https://github.com/preconquer) ([`profile/preconquer/README.md`](profile/preconquer/README.md)), and `llms.txt`. After a start command or recipe changes, `python3 scripts/universe.py try` runs it for real, and `check` keeps the profiles from being published until it has passed. Preconquer workflows bring in changes from the project repos every day and run every command again each week.
