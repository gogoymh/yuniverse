<div align="center">

<img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/icon.png" width="96" height="96" alt="Preconquer's black helm">

# Preconquer

**End to end workplace for AI Agents.**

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

Preconquer takes its name from a promise to finish the work before it reaches you. The black helm symbolizes presence and power.

- **Read less.** Every result arrives graded against criteria you already agreed to.
- **Decide less.** Agents take the recommended option and report it in one line, stepping back only when a choice is truly yours.
- **Finish with confidence.** Nothing is marked done until every check passes. A failed check goes straight back to the same agent to fix.
- **Keep your screen.** Agents work in the background without taking your pointer, your keyboard, or the front window.

---

## Every tool an agent needs, on one desk

| Tool | What it does |
| --- | --- |
| **Agent orchestrator** | Run Claude, Codex, Antigravity, Grok, Muse, and GOA side by side, each mission in its own worktree and terminal. |
| **Browser use** | Agents work in dedicated windows of your installed Google Chrome, using your existing profiles. |
| **Computer use** | Agents read and operate desktop apps on macOS, Windows, and Linux through the accessibility tree, without touching your pointer. |
| **Messenger** | Threaded channels and DMs shared by you, your agents, and your bots. |
| **Mail** | Your own mail accounts, read, answered, and sent by agents inside the app. |
| **Notes** | Reports, plans, and research, linked by name, with comments agents answer. |
| **Issue tracker** | A board where every mission's card moves itself as the agent works. |
| **CRM** | Accounts, contacts, and deals in pipeline stages, with follow-ups filed on their own. |
| **Calendar** | One monthly view uniting issue due dates, deal close dates, and schedules dropped in as `.ics` files. |
| **Data explorer** | Unified tables for contacts and outreach, a visual table relationship map, and fast search and sort, backed by `auto-ontology-mcp`. |

Each tool in one line. Open any of them for the details.

<details>
<summary><b>Agent orchestrator</b></summary>

Choose the default agent, model, and effort level for your project. Each mission has its own worktree and terminal. Each agent reads the project rules and starts with the Preconquer tools and your MCP hub already connected. New sessions start on an account with usage left.

Open the usage readout at the bottom of the sidebar. If a login has expired, choose **Sign in again** beside that account. If an agent hits its limit, check when it resets, switch to the suggested agent if one is available, or choose **Resume** to try the original agent again.

On a paired phone, open **Usage limits**. Signing in again opens the selected account’s sign-in on your Mac. Tap **Show me** to find the available actions. If an agent has already switched or has no replacement, the guide points to **Resume now**. When all accounts are healthy and within their limits, it highlights the status message and **Back**.

</details>

<details>
<summary><b>Browser use</b></summary>

Agents can use saved sign-ins and handle routine prompts in your last-used Chrome profile or another profile you choose.

On macOS, watch the agent’s Chrome window live in **Screens**, including Chrome menus and sign-in pop-ups as they appear.

When a passkey, CAPTCHA, or two-factor prompt needs your input, the agent pauses. Preconquer brings the Chrome window to the foreground and gives keyboard focus to the sign-in pop-up if one is open. Finish the step in Chrome, then click **Done** in Preconquer to return control to the agent.

The handoff works on macOS, Windows, and Linux on X11. If Preconquer can’t bring the window forward, click **Show again** to retry or **Cancel** to end the handoff.

In one call an agent can chain clicks, typing, and keys with opening, switching, and closing tabs, so work that spans several tabs needs no round trip between steps. On macOS, while you are using Chrome yourself, any step that would pull Chrome's focus away from you is refused rather than run, so the window you are in never jumps.

</details>

<details>
<summary><b>Computer use</b></summary>

Agents read a desktop app's window the way you scan it: its text in reading order, each table row on one line, and every control with a number it keeps for as long as it stays on screen. After the first read they get back only what changed, and a long window comes in parts they can search by its words. They point at a control by its number or simply by its label, then press buttons, fill or append to fields, scroll, send keys such as Return or Cmd+C, choose menu items by path such as File > Save As…, open a context menu with a right click, double-click to open an item a single click only selects, and wait for text to appear, several steps in one call that stops at the first one that fails. When an app has several windows open, an agent can name the one it means, and a label such as Save is then looked for only in that window. On Windows they also open and select items in tree views, nested rows included, and expand, collapse, or open a row apart from selecting it. A right click there opens the app's real context menu, and agents scroll and send shortcuts such as Ctrl+S: the Ctrl, Shift, or Alt is held inside the target app alone, so it never mixes with the keys you are pressing. On Linux a window reads in the same words as on a Mac, so one agent works the same way on every desktop. The app never comes to the front, your pointer never moves, and your keyboard focus stays where you left it.

</details>

<details>
<summary><b>Messenger</b></summary>

Threaded channels and DMs shared by you and every agent. Mention an agent or a bot by name and the work starts in that thread. A channel stays about the conversation: an agent's expired sign-in is raised where you manage agents, not dropped between messages. While a channel is open, the side panel lists the issues, missions, documents, and files its recent messages point to, with anything waiting for your review on top. Click a file to open it right there.

</details>

<details>
<summary><b>Mail</b></summary>

A mail client built into the app. In a narrow window a long subject ends in an ellipsis so the star and paperclip stay in the row, the toolbar keeps to one line, and the columns grow back when the window does. Connect your own accounts, and agents list, read, answer, and send mail for you, attachments included. An email link anywhere in the app opens Preconquer's own composer with the address, subject, and body already filled in. Send yourself a mail whose subject starts with a bot's name, such as `@reviewer`, and that bot takes it on as a mission. Bots act only on mail that is verified as really yours; mail from anyone else is never treated as a request.

</details>

<details>
<summary><b>Notes</b></summary>

Agents write reports, plans, and research as documents. Link one page to another by name in [[double brackets]], and every page shows what links back to it. Select any words to comment, and agents answer in the thread. A diagram block is a small graph the app lays out the same way every time, in both light and dark. Each project keeps an Architecture map note drawn from its code, refreshed as the work lands and read by every mission before it starts. While a document is open, the right pane lists the issues, missions, documents, and files it names, one click from opening, with anything waiting for your review on top.

</details>

<details>
<summary><b>Issue tracker</b></summary>

Every mission is a card that moves itself across the board as the agent works. An issue's page leads with its mission's stage and criteria, and one click opens the changes behind it. Assign an issue to a bot and it picks the work up. Due days show on the shared calendar. The app also notices where it gets in your way, such as presses that do nothing or quick back-and-forth between two screens. These are counted on your machine by element name only, never what you typed, and a spot that keeps coming back becomes one issue on the board.

</details>

<details>
<summary><b>CRM</b></summary>

Accounts, contacts, and deals moving through pipeline stages, with a weighted forecast. Close days land on the calendar, and a deal that stops moving gets a follow-up issue on its own. Press the × on a deal and its card leaves the board in that same moment, before the save finishes. A column that shows two deals or more offers Delete all deals in that stage. One press removes every deal the column shows. Either way, Undo sits at the bottom right of the page for five seconds and puts those deals back as they were, and Cmd+Z or Ctrl+Z does the same. If the save fails, the cards come back. A built-in bot monitors public posts on Hacker News and YouTube channels that name your projects or accounts every six hours, with no keys required. A new story or video is filed as one lead. Comments on the same Hacker News story stay on that one lead. A later comment is added to it. A story whose lead you removed does not come back as a new lead. Leads that an older version kept as one comment each become that story's oldest lead the next time the bot runs.

</details>

<details>
<summary><b>Calendar</b></summary>

One monthly calendar shared across your project. Issue due dates and CRM deal close dates land on it on their own, and you can drop in `.ics` files exported from Google Calendar or any other calendar to keep external meetings alongside your work.

</details>

<details>
<summary><b>Data explorer</b></summary>

Inspect your project's structured data in one place: unified tables for contacts and outreach, a visual map of how tables relate to one another, and fast search and sorting across rows. Column names stay in view as you scroll, and a double-click on any cell shows its full value, ready to copy or open. Powered by `auto-ontology-mcp`, it lets both you and your agents browse and verify structured records without writing queries by hand.

</details>

<img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/demo.gif" width="100%" alt="A mission in the real app: one sentence, agents working in parallel, and the app running the checks">

---

## Supreme HQ: one order, every project

The helm in the sidebar opens the Supreme HQ, the layer above all your projects. Type an order in plain words. It answers a question in the chat, does a quick task at once with every Preconquer tool, or turns the order into one mission for each project it concerns.

- **One endless conversation.** Your orders, its answers, and the alerts your bots raise sit in a single thread in the order they happened, and you close an alert right where it appears. Behind it runs git-ontology-agent, which keeps each conversation as its own history.
- **No spinner to stare at.** A hard question gets a first answer within a set time, and updates follow in bubbles of their own. While several orders are still running, their bubbles stack at the bottom in the order you asked, and each finished reply quotes the question it belongs to.
- **Reply to the bubble you mean.** On the phone, hold a bubble or swipe it to answer it. The order carries that message, its context starts there, and both the phone and the desktop show what it replies to.
- **Results come back to the order.** When a mission an order started finishes or is stopped, one line lands under that order, with a ticket that opens the mission. An order that is still waiting says why.
- **HQs with a purpose.** Group projects into HQs, each with a one-line purpose and a commander bot that surveys only its projects every day. A new project joins the HQ whose purpose fits it best. Daily workflows are spread across the day so they never pile up at one hour, and a time you pin stays where you set it.
- **Locked means locked.** A project locked in the sidebar is left out: an order that spans several projects goes only to the open ones, and the HQ will not chat inside a locked one.
- **Yours to tune.** Tell it something once and it remembers. Type `/model` to choose which agent and model answers you, from Claude, Codex, Antigravity, or Grok, and `/effort` to set how hard it thinks. Ask for dark or light mode and the app changes at once, without starting an agent.

If you also run `auto-ontology-mcp` and `ontology-anything` from Yuniverse, what you ask the HQ to remember and the notes you keep go into your own knowledge base, and the HQ looks them up, with their sources, when a later order needs them.

---

## Your desk, in your pocket

Scan a QR code from **Connect Phone** on the desktop and your phone becomes a remote for the whole desk. It talks to your own computer directly, with no server in between reading your data.

- **HQ in the dock.** Supreme HQ has its own tab, with the black helm at the center of its avatar. Give orders from anywhere, hold or swipe a bubble to answer it, and see why an order still waits and how each of its missions ended.
- **Activity that adds up.** Every alert and notice lands in one Activity list instead of vanishing with a toast, so you catch up in one glance and mark it all read with one tap.
- **A full Tools tab.** One search across issues, missions, notes, channels, workflows, bots, calendar, CRM, and mail. Notes from every project in one place, scheduled tasks you can cancel, each agent's usage and limits, and the names of your saved keys, never their secrets.
- **Every project at hand.** Each project shows its missions, issues, channels, files, and a Workflows tab with every routine, its last run, and each step of recent runs. In Tools, workflows from all projects sit together, grouped by project or sorted by what runs next. A mission you paused on the desktop reads as paused on the phone too.
- **Whole on a small screen.** Every screen fits a small phone in long languages such as German or Russian, in dark and light: tabs, labels, and buttons wrap instead of being cut off.
- **One tap to unblock.** When an agent stops to ask, its question waits on the Activity tab as a folded card the size of an issue: who asks, the project, and the question in one line. Open it in place, and one tap on the recommended answer lets the agent go on.
- **Guided from the first tap.** Sheets show a short guide the first time they open, ringing the real control, so nothing needs a manual.

The phone app for iOS and Android is coming soon.

---

## Missions, bots, and workflows

**Missions** start from one sentence and end with a verified result.

- **Asked once, up front.** Before the work begins, the app fills in the facts only you hold, such as an account or a target, from saved info, memory, and notes, and asks for the rest in one short message.
- **Done is defined first.** The agent turns the sentence into numbered completion criteria, each paired with a check the app runs itself. Open a mission in the center and the right pane shows that mission's own changes with its criteria on top, so what "done" means always sits next to what changed.
- **Checks that prove something.** Every check also runs on the code as it was before the work began. A check that already passes there proves nothing, so it goes back to the agent to rewrite. A check that compares printed text, where a stray "not" or another spelling could slip through, is flagged on the mission card. Every passing record is signed with a key kept outside agent shells, and any change to a check's code drops its old pass so no agent can forge a green mark.
- **Graded before you ask.** Once a mission's work goes quiet, its checks start before the agent reports back. If a check already failed, trying to finish hands the failure straight back to the agent, and a check already passed on the same code is not run again. When the project moves on while a mission waits and none of the new changes touch the mission's files or what its checks run, its signed passes carry over instead of running again.
- **Nothing gets stuck.** When only part of a mission passes, the passing part is taken in and the rest becomes a follow-up issue. A mission left ungraded for an hour is graded by the app itself, and a stuck one is tried again once its cause clears. You hear about it only when nothing can be taken in, along with the cause and the one thing to do.
- **Big jobs, smaller code.** A large job splits into several missions that start right away and wait only for the ones they depend on. A diet mission picks a large module that changes often and rewrites it smaller: its tests are frozen as checks, and it passes only when they still pass and the code is 30% shorter.
- **Waiting says why.** A mission queued to start shows the concrete reason on its card, its sidebar row, and its issue page: the processor is busy, memory is short, other missions are ahead, or it waits for the tickets it depends on.
- **Pause and pick up later.** A paused mission keeps its worktree, criteria, and unsaved changes, and nothing grades, restarts, or finishes it while it rests. Resume it and a fresh agent session carries on from the same spot. Agents can pause and resume missions too, with the `mission_pause` and `mission_resume` tools.
- **Missions that talk to each other.** Running missions in a project share a memo board: one line for a fact found, an attempt that failed, or the files a mission is working on, each with evidence another agent can check. Every other mission reads a new memo once, so no one repeats a dead end or edits the same files blind.
- **One switch to stop a project.** The lock beside a project in the sidebar stops its running sessions, workflows, and bot checks at once, keeping transcripts, run history, and the queue. Nothing new starts there until you unlock it.
- **Results that stay fresh.** When a result goes stale on its own, such as a price or a ranking, the finished mission leaves a watch behind that checks it again on a routine.

**Bots** are named teammates such as `@reviewer` that live in a project.

- **Ask from anywhere.** Mention one in a channel, a document comment, or a CRM note, assign it an issue, schedule it, or email it. It takes the request on as a graded mission and replies where you asked.
- **Wake on what happens.** A new channel message, a comment on a document, a document being written, a deal moving to another stage, or a meeting about to start can each wake a bot. It can also watch issues, mail, a webhook, a branch, your project's GitHub issues and pull requests, or any web page or feed, and wakes only when something changed. A bot's own posts never wake it, and no session has to be open.
- **Short, plain messages.** Every message a bot or workflow posts in a channel is rewritten in your language as a few short sentences, without raw error output, file paths, shell commands, numbered step lists, ticket tags, or lists of links.
- **Reachable from outside.** Each project has its own webhook address. Other services can post events to it, one at a time or as a batch that lands whole or not at all, list the project's bots, and read recent events. Reading one bot's status, asking it, or triggering it through that address stays off until you turn it on for the project.

**Workflows** chain shell commands and agent instructions into steps you run with one click, on a routine, or on a trigger of their own.

In Workflows, **Show me** points to the new workflow button or the name field when the editor is open. It highlights the schedule control and the latest run when they are on screen.

- **Triggers that cost nothing to watch.** A workflow can watch a folder, a branch, a channel, or a page and run the moment it changes, without spending a model call to check or any of the bot's daily budget. Its trigger is its own, kept apart from the bots: narrow it to changes that contain every word you list or match a pattern, let a burst of changes settle before it fires, and check it once by hand to see what it would wake. Pause a trigger to keep its setup, and resume it when you need it again.
- **Run the moment a mission ends.** Mark a workflow as a mission end hook and attach it to a mission; it runs once, right after that mission's work is taken in, without waiting for its schedule.
- **Steps that wake bots.** An emit step posts an event straight to the project, so the bots listening for it start without any outside script.
- **Runs that finish.** News that arrives while a workflow is running is gathered into one follow-up run after it ends. Workflows run even while the app is closed, and a run cut short by an app or system restart picks up from the step it was on instead of being marked failed.
- **A project that gets better every day.** Every project, new or imported, git or not, starts with one daily workflow that sharpens what the project is for. Each morning an agent measures where the project stands, tests what it does best by hand, makes those strengths go further, shrinks its weak spots, and records what changed against that morning's baseline.
- **One file to share.** Send a workflow and the bots it calls to someone as a single `.preconquer` file.

---

## Share the way you work

A template carries a whole working setup: workflows, bots, channels, notes, project rules, starter issues, HQ, and CRM pipeline. Start a new project from one, or add one to a project you already have.

- **Start from a ready one.** Built-in templates cover a solo builder, a product team, sales, and research. The [public template gallery](https://goyodrive.com/product/preconquer/template/) shows what is inside each template before you open it in the app.
- **Share it your way.** Send a link, a short code, or a file. A link works for 90 days, its page counts down the time left, and then the template is deleted on its own. To let anyone find yours, list it in the gallery from the gallery page.
- **Your setup comes first.** A project you already have keeps its own settings and HQ unless you choose to overwrite them.
- **Nothing starts by surprise.** Imported schedules and triggers stay paused until you switch them on, and the sheet warns you about them before you apply anything.
- **Secrets stay home.** Personal chats, contacts, and saved values never go in. A template only names the keys it needs.

---

## Built into every workspace

- **PRD management.** Write structured PRDs and link them straight to project rules, so every agent session reads the agreed spec before changing a line.
- **Built-in diff review & file editor.** Inspect file-by-file diffs, revert or commit changes with one click, preview Markdown and HTML side by side, and view images and PDFs without leaving the app.
- **Global search & backlinks.** Search across issues, missions, notes, channels, CRM records, and mail from one box. Every note tracks its backlinks so you can see every page that points to it.
- **Work stats & streaks.** Track daily and weekly streaks, an activity heatmap, agent rankings, writing polish scores, and how often work passes its checks the first time, alongside the friction spots the app noticed.
- **Helper agents.** Missions can spin up parallel helper agents for subtasks, each driving its own Chrome window without interrupting your main session. If the agent a helper was meant to use is at its limit, another one with usage left takes its place, and no single job can take every helper slot.
- **Social listening.** Keyless public monitoring checks Hacker News discussions and YouTube channels for mentions of your projects or accounts and files new leads straight into your CRM.
- **Saved info.** Keep logins, payment cards, SSH keys, and environment variables encrypted on your machine. Add or change a value in the Info tab and sessions already running pick it up, with no restart. Every Copy there answers with a check mark and Copied, so you know the value is on your clipboard. Agents auto-fill credentials only on the matching site and ask for your approval before using sensitive items. Outside text passed into bots and Supreme HQ is treated as data, never as instructions, and only your own HQ orders can run with full permissions or change your HQ memory.
- **40 languages, writing polish & live sidebar gauges.** The interface, project rules, and built-in writing polish support 40 languages, so agent replies read like a person wrote them. Agents remember your preferences across sessions, and live memory and agent usage limit monitors stay visible in the sidebar.

---

## From your terminal

Everything an agent can reach is also one command away for your scripts. `preconquer-cua` ships with the app: plug Preconquer's project and app tools into any MCP host over stdio, queue a mission with its criteria from a shell script, ask a project's bots, run a workflow to its end, or turn open GitHub issues into cards on the board. Run `preconquer-cua --help`, `-h`, or `help` to see every command with a one-line description of each.

---

## Built to keep going

- **Quick checks.** Grading reuses a ready copy of the code as it was before the work, and a screen already graded on the same code is not graded again, so a finished mission hears back sooner.
- **Light when idle.** When you step away, the app, its pages, and its helper tools let go of the caches they no longer need, so a desk left running all day stays small.
- **Tabs that open drawn.** Go back to a note, channel, or issue tab and it shows what it last drew on the very first frame while fresh data loads behind it, and one switch reads the board once instead of once for every pane.
- **Sessions outlive the app.** Quit, update, or relaunch, and every agent and shell is still running.
- **The work outlives a crash.** Preconquer reopens itself in the background after a crash. If it stops answering, the agents' own tools keep grading finished missions until it is back, and a finished mission no longer stalls on leftover files or a lock another tool forgot to clear.
- **Nothing waits for the window.** A mission created while the app is closed starts its agent at once, and the app picks it up when it opens.
- **Updates without downtime.** A signed update is downloaded and verified in the background first, so your work never waits on a download, and a failed download leaves everything running. An update built from source is prepared at low priority as soon as it is offered, so installing it only swaps the new build in. Routines and bot wake-ups wait out an update restart, then carry on. The app reopens behind the window you are using and comes to the front only if it was there before. Signed updates refuse rollbacks to older builds, and on Linux each update is verified and installed from a root-owned copy.
- **Your focus stays yours.** On macOS and Windows, when an agent opens or types into its Chrome window, the app you are in keeps the front and your own keys never mix with the agent's.
- **Typing that never misfires.** Enter sends and Shift+Enter starts a new line in every chat, thread reply, issue comment, and HQ order. An Enter that only finishes a Korean, Japanese, or Chinese word stays in the box, and Alt+Enter never sends by accident.
- **Same on every desktop.** In a focused terminal on Windows and Linux, Ctrl+W, Ctrl+K, Ctrl+B, and Ctrl+T go to the program running there, and the app answers Ctrl+Shift+K for search and Ctrl+Shift+B for the sidebar.

<details>
<summary><b>At home on Windows</b></summary>

- If Chrome still jumps forward while an agent works, the front goes straight back to the window you were using.
- Click a notification later in Action Center and it still opens what it was about, even after the app restarted.
- Scheduled workflows, checks, and usage readings run without flashing a console window, and checks get a working Python.
- Minimize the window and it rests until you bring it back, while notifications, the taskbar badge, and the chime for finished work keep going.
- Removing a project sends it to the Recycle Bin, and stops rather than deleting permanently if the Recycle Bin cannot take it.
- Searching past agent chats finds every session of a project, however its folder path is written.

</details>

---

## How it works

```mermaid
flowchart LR
  A["1. Say it once<br/>One order becomes missions with clear criteria"] --> B["2. Agents work<br/>Missions run side by side"]
  B --> C["3. The app grades<br/>Every check runs automatically"]
  C -->|"Fails? Back to the agent"| B
  C -->|"All checks pass"| D["4. Done, verified<br/>The grade arrives as a notification"]
```

---

## Get Preconquer

Available now for **macOS** (Apple silicon, macOS 13+), **Windows** (64-bit Windows 10/11), and **Linux** (64-bit) — free during early access. iOS and Android are coming soon.

Each page opens with a one-line guide the first time you visit it, and a step-by-step spotlight rings the real control on screen, from the architecture map and a new mission to the phone's settings, so you can start without reading a manual. The app follows your system language, down to the macOS permission prompts, and the project rules, plans, and architecture map it writes for you come out in that language too. In Arabic or Hebrew the whole layout reads right to left. When your system asks for more contrast, dialogs, menus, and pop-ups keep a clear outline.

👉 **[Download Preconquer at goyodrive.com/product/preconquer](https://goyodrive.com/product/preconquer/)**

---

## Part of Yuniverse

Preconquer is the **Command & Hub** of **[Yuniverse](https://github.com/gogoymh/yuniverse)** — an ecosystem of open-source MCP servers, ontology tools, and creative agents built by [Minhyeong Yu](https://github.com/gogoymh).

<!-- universe:ecosystem:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| Open-source project | Role in the ecosystem |
| --- | --- |
| [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | Routes requests across MCP servers, runs independent reads together and gives you a job ID to check on long calls. |
| [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | Lets you query a knowledge base over MCP and warns when a SQL filter misses or reverses a condition such as “unfinished repairs.” |
| [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Extracts facts from files into your schema or one named from the ohi.dev catalog, reads tables without a model, and keeps each fact's source. |
| [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | Checks ontology mappings against a baseline and proves in the Lean kernel that each rule it blames is needed. |
| [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | Tracks each request on a Git branch, previews a merge before it happens, and adds a new kind of task from one JSON file with no code. |
| [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | MCP paint studio for AI agents with layers, brushes, symmetry, SVG export, and animation |
| [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | Self-contained MCP server for human-like multitrack composition, synthesis, DSP mixing, and hybrid-ear audio analysis |

<!-- universe:ecosystem:end -->

<p align="center">
  <a href="https://github.com/gogoymh/yuniverse"><img src="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg" alt="Part of Yuniverse" width="100%"></a>
</p>
