<div align="center">

<img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/icon.png" width="96" height="96" alt="Preconquer's black helmet">

# Preconquer

**End to end workplace for AI Agent.**

Run a fleet of AI agents on one desk. Say once what done means. Preconquer grades the work and sees it through, so you review less and decide less.

<p>
  <a href="https://goyodrive.com/product/preconquer/"><img src="https://img.shields.io/badge/Download-macOS_%C2%B7_Windows_%C2%B7_Linux-0F172A?style=flat-square&logo=google-chrome&logoColor=white" alt="Download Preconquer"></a>
  <a href="https://github.com/gogoymh/yuniverse"><img src="https://img.shields.io/badge/Yuniverse-ecosystem-A78BFA?style=flat-square" alt="Yuniverse"></a>
  <a href="https://github.com/gogoymh"><img src="https://img.shields.io/badge/Creator-gogoymh-181717?style=flat-square&logo=github" alt="Creator"></a>
  <a href="https://goyodrive.com"><img src="https://img.shields.io/badge/GoyoDrive-goyodrive.com-334155?style=flat-square&logo=google-chrome&logoColor=white" alt="GoyoDrive"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/hero-light.png">
  <img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/hero-dark.png" width="100%" alt="Preconquer: missions in the sidebar, an agent's terminal in the middle, and the page it is driving on the right">
</picture>

</div>

---

## Why Preconquer?

Agents write fast. Checking is the slow part. Ten agents means ten terminals, ten sets of changes, and no easy way to tell which one is waiting for you. Preconquer moves the checking into the app, so your time goes to the few decisions that are really yours.

The name is the promise: the work is conquered before it reaches you. The black helmet is its mark, calm on the outside and in full command underneath.

- **Read less.** Every result arrives graded against criteria you already agreed to.
- **Decide less.** Agents take the recommended option and report it in one line, stepping back only when a choice is truly yours.
- **Finish with confidence.** Nothing is marked done until every check passes. A failed check goes straight back to the same agent to fix.
- **Keep your screen.** Agents work in the background without taking your pointer, your keyboard, or the front window.

---

## Six tools, one desk

| Tool | What it does |
| --- | --- |
| **Agent orchestrator** | Run Claude, Codex, Antigravity, Grok, and Muse side by side, each mission in its own worktree and terminal. Sessions keep running when you quit or update the app, and work moves to another account or agent when one hits its usage limit. |
| **Browser use** | Agents drive dedicated windows of your own Google Chrome on a virtual monitor, so your sign-ins, passkeys, and extensions just work. Each window streams live into the app; click into it to take over, or hand a passkey or 2FA step back to you. |
| **Computer use** | Agents read and operate desktop apps through the accessibility tree, without moving your pointer or bringing the app to the front. |
| **Messenger** | Threaded channels and DMs shared by you and every agent. Mention an agent or a bot by name and the work starts in that thread. |
| **Notes** | Agents write reports, plans, and research as documents. Select any words to comment, and agents answer in the thread. |
| **Issue tracker** | Every mission is a card that moves itself across the board as the agent works. Due days show on the shared calendar. |
| **CRM** | Accounts, contacts, and deals moving through pipeline stages, with a weighted forecast. Close days land on the calendar, and a deal that stops moving gets a follow-up issue on its own. |

<img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/demo.gif" width="100%" alt="A mission in the real app: one sentence, agents working in parallel, and the app running the checks">

---

## Missions, bots, and workflows

- **Missions.** One sentence becomes a mission with numbered completion criteria, each with a check the app runs itself. An agent can split a large job into several missions that start right away and wait for the ones they depend on.
- **Bots.** Named teammates such as `@reviewer` that live in a project. Mention one and it takes the request on as a graded mission, then replies in the same thread. Bots can also watch channels, issues, mail, the calendar, the CRM, or a project webhook, and act when something changes, with no session open.
- **Workflows.** Shell commands and agent instructions as steps, run with one click or on a routine, even while the app is closed. Share one with the bots it calls as a single `.preconquer` file.
- **Memory of you.** Agents note your preferences as they notice them, and every new session starts with them.
- **Saved info.** Sign-ins, keys, and environment variables stay sealed on your machine. Agents use a saved password only on the site it belongs to.

---

## How it works

```mermaid
flowchart LR
  A["1. Say it once<br/>Turn one sentence into clear criteria"] --> B["2. Agents work<br/>Missions run side by side"]
  B --> C["3. The app grades<br/>Every check runs automatically"]
  C -->|"Fails? Back to the agent"| B
  C -->|"All checks pass"| D["4. Done, verified<br/>The grade arrives as a notification"]
```

---

## Get Preconquer

Available now for **macOS** (Apple silicon, macOS 13+), **Windows** (64-bit Windows 10/11), and **Linux** (64-bit) — free during early access. iOS and Android are coming soon.

👉 **[Download Preconquer at goyodrive.com/product/preconquer](https://goyodrive.com/product/preconquer/)**

---

## Part of Yuniverse

Preconquer is the **Command & Hub** of **[Yuniverse](https://github.com/gogoymh/yuniverse)** — an ecosystem of open-source MCP servers, ontology tools, and creative agents built by [Minhyeong Yu](https://github.com/gogoymh).

| Open-source project | Role in the ecosystem |
| --- | --- |
| [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | Universal single-entrypoint MCP hub and router with 4 meta-tools, zero-restart hot-swap, and isolated secrets |
| [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | Semantic layer and personal knowledge base served over MCP |
| [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Stateless Rust CLI & service turning text, documents, images, audio, and video into schema-grounded ontologies |
| [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | Mid-task conversational agent guided by an ontology to steer branches and revisions |
| [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | MCP paint studio for AI agents with layers, brushes, symmetry, SVG export, and animation |
| [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | Self-contained MCP server for human-like multitrack composition, synthesis, DSP mixing, and hybrid-ear audio analysis |

<p align="center">
  <a href="https://github.com/gogoymh/yuniverse"><img src="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg" alt="Part of Yuniverse" width="100%"></a>
</p>
