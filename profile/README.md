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

### Preconquer

**End to end workplace for AI Agents.**

[**Preconquer**](https://goyodrive.com/product/preconquer/) is the Command & Hub of Yuniverse where a fleet of AI agents works on one desk. It brings together an Agent orchestrator, Browser use, Computer use, Messenger, Mail, Notes, Issue tracker, and CRM with auto-graded missions, bots, and workflows. It runs on macOS, Windows, and Linux; see the [product page](https://goyodrive.com/product/preconquer/) or the [Preconquer GitHub profile](https://github.com/preconquer).

### The Ontology Trilogy

Three of these projects form the **[Ontology Trilogy](https://github.com/gogoymh/yuniverse#the-ontology-trilogy)**. Together they take a group's raw data to knowledge an AI assistant can query and cite. Each works on its own, and each reads what the others write, so they run as one loop.

<!-- universe:trilogy:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| | Project | Role |
| :-: | --- | --- |
| I | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | **Extract.** Turns any file into an ontology, with the source of every fact, and takes its schema straight from an OWL ontology, SQL DDL, JSON Schema or GraphQL SDL |
| II | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | **Verify.** Checks mappings between ontologies from OWL/RDF, SHACL shapes, SQL DDL, JSON Schema or GraphQL SDL, checks data against its constraints and reviews schemas against held facts, with Lean 4 as a judge, and its 0.2.0 GitHub Action posts a semantic diff when a pull request changes an ontology file |
| III | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | **Serve.** Keeps ontologies and facts in a store an AI assistant queries over MCP, rolls back a batch of writes that breaks a saved check query, and gives each user only the tools their role allows |

<!-- universe:trilogy:end -->

### Open projects

<!-- universe:projects:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| Project | What it does |
| --- | --- |
| [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | One shared MCP hub for every AI client — routes requests through 4 meta-tools with zero-restart hot-swap and isolated secrets, finds new servers in the MCP Registry, batches calls and takes approvals only from you, on a hosted API, a local model or a signed-in CLI |
| [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Turns any data (text, PDF, Office, HWP, images, audio, video) into a verified, schema-grounded ontology with the source of every fact. One stateless Rust CLI and HTTP/gRPC engine that reads tables and nested JSON, YAML or XML with no model and no schema, runs on a local model such as Ollama with no API key, swaps the extraction algorithm or output format with one flag, and merges a whole folder into one ontology; a property mapping that adds a domain, range, subproperty, functionality or symmetry one side did not have does not stay the same under Meta Ontology Lean, and a relation that can have no pair is refuted |
| [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | Connects ontologies written by different groups, from OWL/RDF, SHACL shapes, SQL DDL, JSON Schema or GraphQL SDL, lets Lean 4 say which connections hold, checks data against SHACL shapes and other constraints, and reviews schemas against held facts; only what logic and data cannot settle is left for a person, and its 0.2.0 GitHub Action posts a semantic diff when a pull request changes an ontology file |
| [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | A semantic layer and personal knowledge base, served over MCP to Claude, ChatGPT and other clients, that reads databases, plain CSV, JSON and Excel files or your Obsidian vault, warns about SQL that runs but answers wrongly, flags answer figures the rows do not hold, and re-runs only the saved queries and reports a change touches |
| [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | Talk to your agent mid-task: every request becomes a Git branch, and an ontology decides what to redo and how to merge |
| [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | A canvas and brushes for agents over MCP, with layers, pressure, symmetry, SVG export and animation |
| [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | Self-contained MCP server for human-like multitrack composition, synthesis, DSP mixing, and hybrid-ear audio analysis ([listen to samples](https://gogoymh.github.io/composing-mcp/)) |
| [**fewshot-ai-photo-sorter**](https://github.com/gogoymh/fewshot-ai-photo-sorter) | Sort a few photos by hand, and the AI on your iPhone sorts the rest |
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

| Service | What it does | Status |
| --- | --- | --- |
| **scholar-monster** | Reads papers and pulls research together | 🔒 Private |
| **sentence-monster** | Builds fluency one sentence at a time | 🔒 Private |

<!-- universe:private:end -->
