<a href="https://github.com/gogoymh/yuniverse"><img src="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg" alt="Yuniverse by Minhyeong Yu" width="100%"></a>

<p align="center">
  <a href="https://scholar.google.com/citations?user=JtqCb5kAAAAJ&hl=en"><img src="https://img.shields.io/badge/Google_Scholar-Minhyeong_Yu-4285F4?style=flat-square&logo=google-scholar&logoColor=white" alt="Google Scholar"></a>
  <a href="https://www.linkedin.com/in/gogoymh/"><img src="https://img.shields.io/badge/LinkedIn-gogoymh-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://goyodrive.com"><img src="https://img.shields.io/badge/GoyoDrive-goyodrive.com-0F172A?style=flat-square&logo=google-chrome&logoColor=white" alt="GoyoDrive"></a>
  <a href="https://github.com/gogoymh/yuniverse"><img src="https://img.shields.io/badge/Yuniverse-explore-A78BFA?style=flat-square" alt="Yuniverse"></a>
</p>

### Hi, I'm Minhyeong Yu

I'm an AI researcher and the founder of [GoyoDrive](https://goyodrive.com).
I build tools that let AI agents do real work: they remember what they learn, change course mid-task, draw, compose, and sort.
Each project started on its own, and over time they began to feed each other.
I call the whole set **[Yuniverse](https://github.com/gogoymh/yuniverse)**.

### The Yuniverse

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

<a name="preconquer"></a>

### Preconquer: End to end workplace for AI Agents

<img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/icon.png" width="96" height="96" alt="Preconquer's black helm">

[**Preconquer**](https://goyodrive.com/product/preconquer/) is Yuniverse's workspace for running multiple AI agents and automatically checking their work against each mission's completion criteria. It brings agent orchestration, browser and desktop app control, messaging, mail, notes, issue tracking, CRM, bots, and workflows together on macOS, Windows, and Linux. See the [product page](https://goyodrive.com/product/preconquer/) or the [Preconquer GitHub profile](https://github.com/preconquer).

### The Ontology Trilogy

Three of these projects form the **[Ontology Trilogy](https://github.com/gogoymh/yuniverse#the-ontology-trilogy)**. Together they take a group's raw data to knowledge an AI assistant can query and cite. Each works on its own, and each reads what the others write, so they run as one loop.

<!-- universe:trilogy:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| | Project | Role |
| :-: | --- | --- |
| I | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Keeps a separate source for each file when you extract a folder without merging it. |
| II | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | The Meta Ontology Lean GitHub Action compares ontology versions and reports breaking changes on pull requests. |
| III | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | Returns the cited value that applied on a given date, using only what the source knew at the time you choose. |

<!-- universe:trilogy:end -->

### Open projects

<!-- universe:projects:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| Project | What it does |
| --- | --- |
| [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | Routes requests across MCP servers, runs independent reads together and gives you a job ID to check on long calls. |
| [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Extracts facts from files into your schema or one named from the ohi.dev catalog, reads tables without a model, runs on local models such as Ollama, and keeps each fact's source. |
| [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | Checks ontology mappings against a baseline and proves in the Lean kernel that each rule it blames is needed. |
| [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | Lets you query a knowledge base over MCP and warns when a SQL filter misses or reverses a condition such as “unfinished repairs.” |
| [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | Tracks each request on a Git branch, tells changes and what-ifs from questions on running or finished work however they are worded, previews a merge before it happens, and adds a new kind of task from one JSON file with no code. |
| [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | A canvas and brushes for agents over MCP, with layers, pressure, symmetry, SVG export and animation |
| [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | Self-contained MCP server for human-like multitrack composition, synthesis, DSP mixing, and hybrid-ear audio analysis ([listen to samples](https://gogoymh.github.io/composing-mcp/)) |
| [**fewshot-ai-photo-sorter**](https://github.com/gogoymh/fewshot-ai-photo-sorter) | Sort a few photos by hand, and the AI on your iPhone sorts the rest ([App Store](https://apps.apple.com/app/fewshot-ai-photo-sorter/id6824167683)) |
| [**D-means**](https://github.com/gogoymh/d-means) | Clusters texts by topic or intent; a decision model settles the points that sit between groups |

<!-- universe:projects:end -->

### Research code

<!-- universe:papers:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| Paper | Code |
| --- | --- |
| [MARIC: Multi-Agent Reasoning for Image Classification](https://arxiv.org/abs/2509.14860) | [**maric**](https://github.com/gogoymh/maric) |
| [DM-Call: Decision-Model-Guided Function Calling with Cumulative Verification Feedback](https://arxiv.org/abs/2611.10977) | [**decision-model-guided-function-calling**](https://github.com/gogoymh/decision-model-guided-function-calling) |

<!-- universe:papers:end -->

### Also in the universe

<!-- universe:private:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| Service | What it does | Get it |
| --- | --- | --- |
| [**scholar-monster**](https://scholarmonster.com/) | Write LaTeX papers together, connect AI tools over MCP and review their suggested edits | [Website](https://scholarmonster.com/) |
| [**sentence-monster**](https://www.sentencemonster.com/) | Builds fluency one sentence at a time | [Website](https://www.sentencemonster.com/) · [App Store](https://apps.apple.com/app/sentence-monster/id6769966713) |

<!-- universe:private:end -->
