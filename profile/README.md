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

### The universe

```mermaid
flowchart LR
  LRN["Learn<br/>scholar-monster · sentence-monster"] --> ONT["Structure · Ontology Trilogy<br/>ontology-anything · meta-ontology-lean · auto-ontology-mcp"]
  ONT --> AGT["Orchestrate<br/>preconquer · meta-agentic-mcp · git-ontology-agent"]
  AGT --> CRE["Create<br/>drawing-mcp · composing-mcp · fewshot-ai-photo-sorter"]
  CRE -. "new data" .-> ONT
```

### The Ontology Trilogy

Three of these projects form the **[Ontology Trilogy](https://github.com/gogoymh/yuniverse#the-ontology-trilogy)**. Together they take a group's raw data to knowledge an AI assistant can query and cite. Each works on its own, and each reads what the others write, so they run as one loop.

| | Project | Role |
| :-: | --- | --- |
| I | [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | **Extract.** Turns any file into an ontology, with the source of every fact |
| II | [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | **Verify.** Checks mappings between groups' ontologies and reviews schemas against held facts, with Lean 4 as the judge |
| III | [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | **Serve.** Keeps ontologies and facts in a store an AI assistant queries over MCP |

### Open projects

| Project | What it does |
| --- | --- |
| [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | One shared MCP hub for every AI client — routes requests through 4 meta-tools with zero-restart hot-swap and isolated secrets |
| [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Turns any data (text, PDF, Office, HWP, images, audio, video) into a verified, schema-grounded ontology with the source of every fact. One stateless Rust CLI and HTTP/gRPC engine, where one flag swaps the extraction algorithm or output format |
| [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | Connects ontologies written by different groups, lets Lean 4 say which connections hold, and reviews schemas against held facts; only what logic and data cannot settle is left for a person |
| [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | A semantic layer and personal knowledge base, served over MCP to Claude, ChatGPT and other clients |
| [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | Talk to your agent mid-task: every request becomes a Git branch, and an ontology decides what to redo and how to merge |
| [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | A canvas and brushes for agents over MCP, with layers, pressure, symmetry, SVG export and animation |
| [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | Self-contained MCP server for human-like multitrack composition, synthesis, DSP mixing, and hybrid-ear audio analysis ([listen to samples](https://gogoymh.github.io/composing-mcp/)) |
| [**fewshot-ai-photo-sorter**](https://github.com/gogoymh/fewshot-ai-photo-sorter) | Sort a few photos by hand, and the AI on your iPhone sorts the rest |
| [**D-means**](https://github.com/gogoymh/d-means) | Clusters texts by topic or intent; a decision model settles the points that sit between groups |

### Research code

| Paper | Code |
| --- | --- |
| [MARIC: Multi-Agent Reasoning for Image Classification](https://arxiv.org/abs/2509.14860) | [**maric**](https://github.com/gogoymh/maric) |
| [DM-Call: Decision-Model-Guided Function Calling with Cumulative Verification Feedback](https://arxiv.org/abs/2611.10977) | [**decision-model-guided-function-calling**](https://github.com/gogoymh/decision-model-guided-function-calling) |

### Also in the universe

| Service | What it does | Status |
| --- | --- | --- |
| [**Preconquer**](https://goyodrive.com/product/preconquer/) | The end-to-end workplace for AI agents ([GitHub profile](https://github.com/preconquer)) | 🔒 Private |
| **scholar-monster** | Reads papers and pulls research together | 🔒 Private |
| **sentence-monster** | Builds fluency one sentence at a time | 🔒 Private |
