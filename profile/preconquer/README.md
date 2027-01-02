<div align="center">

<img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/icon.png" width="96" height="96" alt="Preconquer's black helm">

# Preconquer

**End to end workplace for AI Agents.**

Preconquer is a desktop workspace for running AI agents across projects. Give them work with clear completion criteria, follow it from the issue board, and let the app run the checks.

[Download Preconquer for macOS, Windows, or Linux](https://goyodrive.com/product/preconquer/) · [See how work flows](#two-ways-to-use-preconquer)

[Download](https://goyodrive.com/product/preconquer/) · [Yuniverse](https://github.com/gogoymh/yuniverse) · [Creator](https://github.com/gogoymh) · [GoyoDrive](https://goyodrive.com)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/hero-light.png">
  <img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/hero-dark.png" width="100%" alt="Preconquer: missions in the sidebar, an agent's terminal in the middle, and the page it is driving on the right">
</picture>

</div>

---

## Two ways to use Preconquer

**Resolve a customer request.** Open the email from a known CRM contact. Preconquer logs it on the contact and their open deal. Ask an agent to add the meeting invite to Calendar and create an issue linked to the email. Agree on the checks for the fix, then assign it as a mission. Preconquer runs the checks and returns failures to the agent. When the checks pass, ask the agent to draft a follow-up. Review and send it from Mail. Preconquer logs the reply in CRM.

**Turn a channel thread into a recurring briefing.** Mention a bot in a project channel and ask it to turn the discussion into a shared note. Review the note and leave comments on the relevant text. Set up a workflow to collect open issues and upcoming meetings into the briefing, then choose when to enable its schedule. Once enabled, the workflow runs on that schedule and saves the briefing as a note.

---

## Why Preconquer?

Agents write fast. Checking is the slow part. Ten agents means ten terminals, ten sets of changes, and no easy way to tell which one is waiting for you. Preconquer moves the checking into the app, so your time goes to the few decisions that are really yours.

The name is the promise: conquer the work before it reaches you. The black helm evokes an aura of authority and power.

- **Read less.** Every result arrives graded against criteria you already agreed to.
- **Decide less.** Agents take the recommended option and report it in one line, stepping back only when a choice is truly yours.
- **Finish with confidence.** Nothing is marked done until every check passes. A failed check goes straight back to the same agent to fix.
- **Keep your screen.** Agents work in the background without taking your pointer, your keyboard, or the front window.

---

## Every tool an agent needs, on one desk

| Tool | What it does |
| --- | --- |
| **Agent orchestrator** | Run Claude, Codex, Antigravity, Grok, and GOA side by side, each mission in its own worktree and terminal. |
| **Browser use** | Agents work in dedicated windows of your installed Google Chrome, using your existing profiles. |
| **Computer use** | Agents operate supported desktop controls through the accessibility tree on macOS, Windows, and Linux. Coverage depends on the app and desktop environment. |
| **Messenger** | Threaded channels and DMs shared by you, your agents, and your bots. |
| **Mail** | Your own mail accounts, read, answered, and sent by agents inside the app. |
| **Notes** | Reports, plans, and research, written by agents or imported from Word, Excel, and PDF, with comments agents answer. |
| **Issue tracker** | A board where every mission's card moves itself as the agent works. |
| **CRM** | Track accounts, contacts, and deals alongside mail history, close dates, and follow-up issues. |
| **Calendar** | Your week by the hour, your month at a glance, with due dates, deal close dates, and `.ics` files in one place. |
| **Data explorer** | Unified tables for contacts and outreach, a visual table relationship map, and fast search and sort, backed by `auto-ontology-mcp`. |

<details>
<summary><b>Agent orchestrator</b></summary>

Pick the agent, model, and effort separately for the **Orchestrator** (mission design and Supreme HQ chat) and the **Worker** (implementation), or leave either on **Auto**; a project with its own default agent keeps using it. Both roles can run on GOA (`git-ontology-agent`) alongside Claude, Codex, Antigravity, and Grok. Each agent reads the project rules and starts with the Preconquer tools and your MCP hub already connected. When an account runs out of usage, hits a credit cap, or fails a subscription or billing check, your next signed-in account or another agent steps in at once. Work nobody can take over waits and resumes once you sign in.

Above the terminal, a stand-in bar names who stepped in and when the original agent comes back, then disappears once it returns. A mission's bar shows its ticket and progress with **Pause** and **Open mission** in place, and a workflow session shows each step's live status with **Run**, **Stop**, and **Open workflow**. When this computer is busy, new missions can start on another one you own. See [All your computers, one desk](#all-your-computers-one-desk).

The usage readout at the bottom of the sidebar shows when each limit resets and the last day of a Claude sign-in that ends soon. From there you can sign in again, switch to the suggested agent, or choose **Resume** to try the original one. A paired phone has the same under **Usage limits**, where **Show me** points to the next step and signing in again opens on your computer.

</details>

<details>
<summary><b>Browser use</b></summary>

Agents can use saved sign-ins and handle routine prompts in your last-used Chrome profile or another profile you choose. Several can work side by side, each in a window of its own.

On macOS, watch the agent’s Chrome window live in **Screens**, including Chrome menus and sign-in pop-ups as they appear.

When a passkey, CAPTCHA, or two-factor prompt needs your input, the agent pauses. Preconquer brings the Chrome window to the foreground and gives keyboard focus to the sign-in pop-up if one is open. Finish the step in Chrome, then click **Done** in Preconquer to return control to the agent.

The handoff works on macOS, Windows, and Linux on X11. If Preconquer can’t bring the window forward, click **Show again** to retry or **Cancel** to end the handoff.

One call can open a page and read it, or chain clicks, typing, and keys with opening, switching, and closing tabs. A step known to pull Chrome's focus away from you is refused rather than run.

On macOS, agents also:

- Read pages in parallel across tabs of one Chrome window when they already know the addresses, and carry a read-only batch on across an app restart. Given a word to look for, they get only the text, links, and email addresses around it, follow matching links one step further, and pick out deadlines, amounts, and public contacts.
- Click, scroll, and switch tabs in their own windows while you use Chrome yourself. What they cannot do without taking your keyboard is refused at once.
- Carry on when you leave Chrome in front and step away for three minutes. Your first key or pointer move gives Chrome back to you. During a video, a call, or a full-screen window they leave the front alone.
- Open new tabs straight at their page, so Chrome stays behind the app you are using.
- Attach files to a page's file field. Files that hold keys or sign-in data are refused.
- Answer a page's own alert, confirm, and prompt boxes without taking your focus.
- Start the next task in a spare window, even when you are back in Chrome. Preconquer opens it ahead of time, while another app is in front.

</details>

<details>
<summary><b>Computer use</b></summary>

The app never comes to the front, your pointer never moves, and your keyboard focus stays where you left it.

- **Reads like you do.** Text comes in reading order, each table row on one line, and every control keeps its number while it stays on screen. After the first read, agents get only what changed, and they can search a long window by its words.
- **Acts by number or label.** Agents press buttons, fill or append to fields, scroll, send keys such as Return or Cmd+C, choose menu items by path such as File > Save As…, right-click, double-click, and wait for text to appear. Several steps fit in one call, which stops at the first that fails.
- **Finds the right window.** When an app has several windows open, an agent names the one it means, and a label such as Save is looked for only there.
- **Edits only the words it means.** On macOS, agents select or replace chosen words in a long text and leave the rest as it was.
- **Knows Windows.** Agents open, select, and expand rows in tree views, use the app's real context menu, and send shortcuts such as Ctrl+S inside the target app alone, so they never mix with the keys you are pressing.
- **Speaks the same on Linux.** A window reads in the same words as on a Mac, so one agent works the same way on every desktop.

</details>

<details>
<summary><b>Messenger</b></summary>

Threaded channels and DMs shared by you and every agent. Mention an agent or a bot by name and the work starts in that thread. A channel stays about the conversation: an agent's expired sign-in is raised where you manage agents, not dropped between messages. While a channel is open, the side panel lists the issues, missions, documents, and files its recent messages point to, with anything waiting for your review on top. Click a file to open it right there.

</details>

<details>
<summary><b>Mail</b></summary>

Connect an IMAP/SMTP mail account using the credentials your provider requires. In Mail, you and your agents can read, search, draft, and send messages with attachments. Mail from a known CRM contact is logged on that contact and their open deal, and sent mail is logged against its recipients.

- **Find older mail.** In Mail, choose a folder other than Drafts and enter at least two characters in **Search mail**. After you pause typing, Preconquer also searches the mail server and adds older matches to the list.
- **Attachments go straight to work.** An agent turns an attached document into a note, or an attached invite into calendar events. A note goes out as a PDF, Word, or Excel file without being saved first.
- **Email links open here.** Click one anywhere in the app and Preconquer's own composer opens with the address, subject, and body already filled in.
- **Mail a bot to start a mission.** Send yourself a mail whose subject starts with a bot's name, such as `@reviewer`, and that bot takes it on. Bots act only on mail that is verified as really yours; mail from anyone else is never treated as a request.
- **Outreach has brakes.** The app blocks sends to addresses that unsubscribed or permanently bounced, and applies a cooldown to repeat cold outreach.

</details>

<details>
<summary><b>Notes</b></summary>

Agents write reports, plans, and research as documents you read and comment on in the app.

- **Pin and fold.** Pin key notes to keep them at the top and out of automatic cleanup. When notes span several projects on the phone, they fold by project while search looks across them all.
- **Bring files in.** **Import file** turns a Word, Excel, PDF, HTML, CSV, TSV, Markdown, or plain text file into a new note with its headings, tables, and links intact. Agents also import mail attachments, PowerPoint, OpenDocument, RTF, EPUB, Jupyter notebooks, saved emails, LaTeX, SQL, diffs, and specs or diagrams in OpenAPI, Protocol Buffers, GraphQL, Mermaid, Graphviz DOT, SVG, and man format.
- **Send files out.** **Export** makes a PDF, Word, Excel, CSV, HTML, or Markdown file for people outside the app. Agents also export PowerPoint, EPUB, Jupyter, RTF, SQL, SVG, Mermaid, DOT, man files, or multi-note `.zip` bundles with an index.
- **Ready-made briefings.** Agents can assemble a pre-meeting, weekly operations, or release briefing note straight from your calendar, CRM, mail headers, workflows, and issues.
- **Risky files stay out.** An import refuses private keys, known credential files, symbolic links, and archives that unpack to an unsafe size.
- **Linked by name.** Put a page's name in [[double brackets]] to link it, and every page shows what links back to it.
- **Comment on the exact words.** Select any words to comment, and agents answer in the thread.
- **Diagrams & code maps.** Diagram blocks lay out the same way every time in light and dark, and each project keeps an Architecture map note drawn from its code, refreshed as work lands and read by every mission before it starts.
- **Related work beside the page.** The right pane lists the issues, missions, documents, and files an open document names, one click from opening, with anything waiting for your review on top.

</details>

<details>
<summary><b>Issue tracker</b></summary>

Every mission is a card that moves itself across the board as the agent works. An issue's page leads with its mission's stage and criteria, and one click opens the changes behind it. Assign an issue to a bot and it picks the work up. Due days show on the shared calendar. The app also notices where it gets in your way, such as a press that does nothing. It counts these on your machine, never what you typed, and a spot that keeps coming back becomes one issue.

</details>

<details>
<summary><b>CRM</b></summary>

Accounts, contacts, and deals moving through pipeline stages, with a weighted forecast. Stages with no deals fold into slim strips, so the ones in use get the room. On the phone, a compact layout folds contacts and companies to one row each, opens any deal in a sheet with its full note and links, and searches deals, contacts, and companies together. Close days land on the calendar, and a deal that stops moving gets a follow-up issue on its own.

Bring leads in from a CSV, TSV, vCard, or JSON file. Your pipeline leaves as CSV and your contacts as vCard with one press.

Delete one deal or a whole stage at once, and **Undo** brings the cards back for five seconds.

Every six hours a built-in bot looks for your projects and accounts on Hacker News and other public developer sites, with no keys required. Each story becomes one lead, and a lead you removed does not come back. Agents can also follow the YouTube channels and RSS feeds you name.

</details>

<details>
<summary><b>Calendar</b></summary>

One calendar for the whole app, as a week by the hour, a month, or a list of the next two weeks.

- **See the free time.** In the week, each event is as tall as it is long, overlapping events stand side by side, and a line marks the current time. All-day events and due dates sit in a row on top.
- **Click it to fill it.** Click an empty hour and the new event form opens with that day and time already set.
- **Drag to reschedule.** An event keeps its length when you move it, and **Undo** puts it back. Dragging a repeating event moves only that one time.
- **Bring your calendar in.** Issue due dates and CRM deal close dates appear on their own. Import an `.ics` file from Google Calendar or another calendar, or link an event to a CRM contact or deal.
- **Whole schedules at once.** Agents add every event in an `.ics` file or a mailed invite in one go. Events you already have are updated, and cancelled ones are removed.
- **Recurring events and export.** On macOS, Windows, and Linux, ask an agent to schedule a weekly review and export this month’s events as an `.ics` file.

</details>

<details>
<summary><b>Data explorer</b></summary>

Inspect your project's structured data in one place: unified tables for contacts and outreach, a visual map of how tables relate to one another, and fast search and sorting across rows. Column names stay in view as you scroll, and a double-click on any cell shows its full value, ready to copy or open. Powered by `auto-ontology-mcp`, it lets both you and your agents browse and verify structured records without writing queries by hand.

</details>

---

## Supreme HQ: one order, every project

The helm in the sidebar opens the Supreme HQ, the layer above all your projects. Type an order in plain words. It answers in the chat, does a quick task at once, or turns the order into one mission for each project it concerns.

From your laptop, ask Supreme HQ to list issues for a project that’s only on your desktop. With **See the work** enabled for both [connected computers](#all-your-computers-one-desk), HQ shows issue titles and statuses. You can then assign a new mission to that project if your laptop has **Send work** and your desktop has **Be given work**.

- **Only what needs you.** On the desktop, **Approvals** opens over the whole HQ chat to gather what is stuck across your projects: sample batches, safety pauses, external actions waiting for permission, and missions that kept failing their checks. Decide straight from the keyboard: focus starts on the first waiting item, moves to the next as you act, and returns to the chat box once the list is clear. Work that passes never appears there.
- **Keep talking while it works.** Ask the next question without waiting for the last answer. Add to an order, correct it, or start something unrelated, and each reply quotes the question it belongs to. Stopping one leaves the others running.
- **One endless conversation.** Your orders, the answers, and the alerts your bots raise sit in one thread. Behind it runs git-ontology-agent, which keeps each conversation as its own history. When a mission ends, a line lands under the order that started it, with a ticket that opens the mission.
- **Order from any screen.** Press Cmd+K, or Ctrl+K on Windows and Linux, type the order, and open the HQ from the same box to follow it.

### Give it a number to reach

Say "make the tests run in under 60 seconds" and the HQ starts an operation: several missions, in one project or more, under one goal.

- **Measured, not claimed.** Each time one of its missions finishes, a command measures the number on a clean copy of the finished work.
- **Plans its own next round.** If a round ends short of the goal, the HQ reads what its missions achieved and plans the next one, up to five rounds.
- **Knows when to stop.** You get one message when the number is met. Two rounds in a row without a better number, or the last round, end the operation with one alert.
- **In sight on both screens.** Desktop and phone show the goal, the latest number, and the missions done. **Stop** ends the planning, and missions already at work go on.

<details>
<summary><b>More from the Supreme HQ</b></summary>

- **HQs with a purpose.** Group projects into HQs, each with a one-line purpose and a commander bot that surveys only its projects every day. A new project joins the HQ whose purpose fits it best. Click a project in the **HQs** drawer to jump straight to its board, or press any project on the map, locked or not, on desktop or phone to move it to another HQ.
- **The whole front on one board.** On the desktop, **Live status** above the map shows agent quotas, system health, staged updates, which missions wait on overlapping files, which finished ones are blocked and why, and how often checks pass.
- **Know what is left.** A line under the HQ's title shows how much usage each account has left and when it refills.
- **Answers on time.** A hard question gets a first answer within a set time, and updates follow. An order for work that hits the time limit goes on as one mission instead of being dropped.
- **Reply to the bubble you mean.** Press **Reply** beside a message on the desktop, or hold or swipe it on the phone. The new order carries that message with it.
- **Locked means locked.** A project locked in the sidebar can still move between HQs, while every order leaves its work untouched.
- **Yours to tune.** Tell it something once and it remembers, and drop any saved entry from the HQ memory drawer on desktop or phone. Type `/model` to choose which agent and model answers you, from Claude, Codex, Antigravity, Grok, or GOA, and `/effort` to set how hard it thinks.

</details>

If you also run `auto-ontology-mcp` and `ontology-anything` from Yuniverse, what you ask the HQ to remember and the notes you keep go into your own knowledge base, and the HQ looks them up, with their sources, when a later order needs them.

---

## All your computers, one desk

Connect computers you own to share project work. Preconquer can start a new mission on an available computer or move work off a computer that goes offline. Shared team workspaces and enterprise fleet features are on the waitlist.

- **Connect with six digits.** Open **Connect Computers** on a computer you already use, confirm it is you, and type the code it shows into the new one. The code lasts a minute and stops working after three wrong tries.
- **The same board everywhere.** Issues, comments, channel messages, and replies are sent to your other computers as soon as they change. Bots and schedules run on one computer at a time, so nothing fires twice.
- **Close the lid, keep the work.** When a computer goes to sleep or stays silent for ten minutes, another one continues its missions from the last saved point, with the criteria and the recent conversation. When the first one returns, it sees who has the mission and stops its own run.
- **One mission, one computer.** A mission runs in one place at a time. If an overlap is ever found, the extra run is stopped and you are told. If the other computer does not pick a mission up within five minutes, it starts here.
- **See them all.** The map in Supreme HQ, on desktop and phone, shows which computers are on, how busy each one is, and the projects and missions it holds. On the desktop, press **Move** to send a running mission to another computer, or stop or restart one you handed over.

<details>
<summary><b>What is shared, and what stays put</b></summary>

- **Private repositories only.** Your computers talk through a private git remote they already share, so both need a project from the same private repository. Boards and project lists are encrypted for your connected computers, and nothing is sent through a public remote. News of a change goes straight across your network, or sealed through Preconquer's relay when the computers cannot reach each other. If neither works, they check the git remote every minute or two.
- **What moves.** A new mission goes to another computer when that one is clearly less busy and able to do the work. For a mission in progress, the code is saved to your private remote every two minutes while it changes, unsaved edits included, so a sudden shutdown loses little.
- **What does not.** A mission stays put if you stopped it, if it waits for your answer or for another mission, if it needs files kept only on this computer, or if a saved secret appears in its changes.
- **Your keys, computer by computer.** A saved value serves only the computer it is on until you open it, in the **Info** tab, to all your computers or the ones you pick. Work sent from another computer can use only what you opened to it, and a newly connected one waits a day. The values are not copied between computers.
- **What stays.** Direct messages, attachments, notes, CRM, and calendar stay on the computer they were made on.
- **Help with grading.** An idle computer on the same system can take part of a long round of checks. If it cannot be reached, goes quiet, or lacks the target's cross-build tools or linker, this computer reclaims those checks at once and runs them itself.
- **Finished there, known here.** When a mission ends on another computer, this one brings the result in as soon as it hears. If the two clash, your files are left as they are.
- **Yours to cut off.** Choose what each computer may do: send work, take it, or only see it. Disconnect one and its work is refused from then on. A recovery key of twelve words gets you back in if you lose every device.

</details>

---

## Your desk, in your pocket

The iOS and Android companion apps are coming soon. The preview pairs with your desktop workspace using the QR code in **Connect Phone**.

- **HQ in the dock.** Supreme HQ has its own tab, with the black helm at the center of its avatar. Give orders from anywhere, stop one in progress, see how each mission ended, or open the map full screen over the chat and return right to your scroll spot and draft.
- **Activity that adds up.** Every alert and notice lands in one Activity list instead of vanishing with a toast, so you catch up in one glance and mark it all read with one tap.
- **A full Tools tab.** Search across issues, missions, notes, channels, workflows, bots, scheduled tasks, calendar, CRM, and mail. Pin notes on top and fold them by project, open any scheduled task's linked mission, workflow, channel, or bot, browse a compact four-screen CRM with deal sheets and search, check usage limits, and filter **Info** items by kind without exposing secrets.
- **Every project at hand.** Each project shows its missions, issues, channels, files, and a Workflows tab with every routine and each step of its recent runs. Copy code blocks or failed check output with one tap, and open attached or inline issue photos full screen.
- **Files & tables you can use.** Search a project's files from any folder, step back up by the path on top, and scroll long lines of code sideways. Search and sort data tables, then tap a row to copy a value, open a link, or write to an email address.
- **One tap to unblock.** When an agent stops to ask, its question waits on the Activity tab as a folded card the size of an issue: who asks, the project, and the question in one line. Open it in place, and one tap on the recommended answer lets the agent go on.

---

## Missions, bots, and workflows

**Missions** start from one sentence and end with a verified result.

Give your agent a roadmap such as “Build search first, then add filters.” Independent missions can run in parallel, but work on filters waits until search is part of the project.

While the agent builds the filters, ask it to test them on two pages. Open the mission to see the latest instruction number and status. **Accepted** means the agent took your request. **1/2 verified** means the filters passed the test on one page so far.

<img src="https://raw.githubusercontent.com/preconquer/preconquer/main/assets/demo.gif" width="100%" alt="A mission in the real app: one sentence, agents working in parallel, and the app running the checks">

- **Asked once, up front.** The app looks up what it can in saved info, memory, and notes, then asks you for the rest in one short message.
- **Done is defined first.** Your sentence becomes numbered completion criteria, each paired with a check the app runs itself.
- **Graded before you ask.** Checks start once the work goes quiet. A failure goes straight back to the agent, and a stuck mission is tried again once its cause clears.
- **Waiting says why.** One box on the mission page explains any wait, such as short memory, missions ahead, a ticket it depends on, or a usage limit. When known, it adds what happens next.
- **Undo a finished mission.** Press **Revert** to see how many files and lines would change, then confirm once. Later work stays, and the undo has to pass the checks too. **Restore** brings the mission back.

<details>
<summary><b>Inside a mission</b></summary>

- **Progress at a glance.** Agents split the work into steps, shown as a count, a percent, and a bar in the sidebar, on tabs, on the mission page, and on the phone.
- **Deleted by mistake, restored.** If the work branch that holds your finished missions is deleted, Preconquer brings it back with the work your remote or this computer still has, and one alert says what was restored.
- **Review the checks.** The mission shows its completion criteria and the output from failed checks, so you can see what the agent still needs to fix.
- **Kept in its own folder.** On macOS and Linux, the system holds a mission's agent and checks to writing in the mission's folder, the project's git data, tool caches, and temporary folders, so a wrong delete does not spread. Where the system cannot apply this, the work goes on without it and the log says so.
- **Partial results count.** When only part of a mission passes, that part is taken in and the rest becomes a follow-up issue. You hear about a stuck mission only when nothing can be taken in, with the cause and the one thing to do.
- **Side by side, not on top of each other.** A large job becomes several missions. Independent missions that look set to change different files can start together. A mission that would touch the same files as a running mission waits for it.
- **Pause and pick up later.** A paused mission keeps its worktree, criteria, and unsaved changes. Resume it and a fresh session carries on from the same spot.
- **Shared memos.** Running missions leave each other one-line notes, with evidence, on facts found, attempts that failed, and files in use.
- **One switch to stop a project.** The lock in the sidebar stops its sessions, workflows, and bot checks at once and keeps their history. Nothing new starts until you unlock it.
- **Results that stay fresh.** A result that goes stale, such as a price or a ranking, leaves a watch behind that checks it again on a routine.

</details>

**Bots** are named teammates such as `@reviewer` that live in a project.

- **Ask from anywhere.** Mention one in a channel, a document comment, or a CRM note, assign it an issue, schedule it, or email it. It takes the request on as a graded mission and replies where you asked.
- **Wake on what happens.** A message, a comment, a deal changing stage, or a meeting about to start can wake a bot, with no session open.

<details>
<summary><b>What bots watch and how they report</b></summary>

- **Read first, then decide.** When a piece of news is not enough to judge by, a bot opens the issue, document, or mail behind it before it acts. It can also comment on an issue, document, or CRM record in the news, and its card shows what it read.
- **More to watch.** Bots also follow documents, issues, mail, a webhook, a branch, your project's GitHub issues and pull requests, or any web page or feed. Point one at a folder to hear about files that arrive or change, or at a data table to hear about new rows. They wake only when something changed, and never on their own posts.
- **Short, plain messages.** Channel posts from bots and workflows are rewritten in your language as a few short sentences, without raw errors, file paths, or shell commands.
- **Reachable from outside.** Other services can post events to a project's webhook address, list its bots, and read recent events. Asking, triggering, or reading the status of a bot through it stays off until you turn it on.

</details>

**Workflows** chain shell commands and agent instructions into steps you run with one click, on a routine, or on a trigger.

- **Read the run history.** If a workflow picks up where it left off after an app restart, the earlier run and the interrupted step show **Resumed after restart**. If the workflow doesn’t resume, the earlier run shows **Stopped**.
- **Find the cause of a failure.** On macOS, Windows, and Linux, look for the step marked **Failed** and read its output in the workflow session. If you press **Run** there and the workflow cannot start, the error appears below the run controls.
- On macOS, Windows, and Linux, Preconquer automatically retries a blocked workflow step when the usage limit resets. On Windows and Linux, the agent can pick up where it left off in the same conversation.
- **One line makes one.** Pick an everyday job, such as finding leads, preparing for a meeting, sorting the inbox, or writing the weekly report, and type one line on what it is for. It suggests a schedule but never turns one on by itself.
- **Judged by what it leaves behind.** These ready-made jobs put their result in a note, the CRM, or the issue board. A run that left nothing there counts as failed, whatever the agent says. They draft replies but never send them.
- **Triggers that cost nothing to watch.** Watch a folder, a branch, a channel, or a page and run when it changes, with no model call spent on checking.
- **A bot can judge first.** Choose a judge bot for a trigger, and the news goes to that bot, which decides whether the workflow should run.
- **One-shot workflows.** For a job you need once, turn on **Delete after its first successful run**. A failed run keeps the workflow for another try.
- **Whole groups checked in one pass.** Batch steps and the built-in daily check inspect open issues, open deals, notes, workflows, scheduled tasks, bots, channels, unread mail, and upcoming events together, writing only what needs attention.
- **Better every day.** Every project starts with one daily workflow that measures where it stands, builds on its strengths, shrinks its weak spots, and records what changed.

<details>
<summary><b>Triggers, hooks, and restarts</b></summary>

- **Fine-tuned triggers.** Require certain words or a pattern, let a burst of changes settle first, or test a trigger by hand. Pause it and its setup stays.
- **Run the moment a mission ends.** Attach a workflow to a mission as an end hook and it runs once, right after that mission's work is taken in.
- **Steps that wake bots.** An emit step posts an event to the project, and the bots listening for it start.
- **Clean stops from agents too.** Agents can stop a running workflow through its own tool, recording the run as stopped instead of leaving a false failure ticket.
- **Runs that finish.** Workflows run even while the app is closed. News that arrives during a run is gathered into one follow-up run.
- **Agents work through updates.** Open agent sessions, helper agents, and agent steps in saved workflows keep running across app updates, and read-only page batches resume where they left off. On Windows, the restart waits up to 15 minutes for active workflow steps.
- **Guided start.** **Show me** points to the new workflow button, the name field, the schedule, or the latest run, whichever is on screen.
- **One file to share.** Send a workflow and the bots it calls as a single `.preconquer` file.

</details>

**Scheduled tasks** handle a single future action. Pick a time to remind yourself, run a workflow, ask a bot, or start a mission. The task appears on Calendar with the rest of your work.

---

## Share the way you work

A project template carries a whole working setup: workflows, bots, channels, notes, project rules, starter issues, HQ, and CRM pipeline. Start a new project from one, or add one to a project you already have.

- **Start from a ready one.** Built-in templates cover a solo builder, a product team, sales, and research. The [public template gallery](https://goyodrive.com/product/preconquer/template/) shows what is inside each template before you open it in the app.
- **Share it your way.** Send a link, a short code, or a file. A link works for 90 days, its page counts down the time left, and then the template is deleted on its own. To let anyone find yours, list it in the gallery from the gallery page.
- **Your setup comes first.** A project you already have keeps its own settings and HQ unless you choose to overwrite them.
- **Nothing starts by surprise.** Imported schedules and triggers stay paused until you switch them on, and the sheet warns you about them before you apply anything.
- **Scripts come along.** Small script files that workflow steps use travel with the template. Files you already have are never overwritten.
- **Secrets stay home.** Personal chats, contacts, and saved values never go in. Database passwords, payment keys, and credentials written straight into a note, step, or script are blanked out on export. A template only names the keys it needs.

---

## Built into every workspace

- **PRD management.** Write structured PRDs and link them straight to project rules, so every agent session reads the agreed spec before changing a line.
- **Built-in diff review & file editor.** Inspect file-by-file diffs, revert changes with one click, preview Markdown and HTML side by side, and view images and PDFs without leaving the app.
- **Global search, backlinks & batch actions.** Search across projects for issues, missions, notes, channels, workflows, bots, scheduled tasks, calendar events, CRM records, and mail, using quoted phrases, exclusions, and summary rollups. Trace direct or two-hop backlinks across tickets, notes, deals, workflows, and events, or create batches of issues, notes, events, and scheduled tasks at once.
- **Review what is blocked.** Ask an agent for a project-wide check of open work. Batch checks can bring blocked issues, idle deals, and upcoming events into one report, grouped by project, owner, or severity.
- **Work stats & streaks.** Track daily and weekly streaks, an activity heatmap, agent rankings, writing polish scores, and how often work passes its checks the first time, alongside the friction spots the app noticed.
- **Helper agents.** Missions can spin up parallel helper agents for subtasks, each driving its own Chrome window without interrupting your main session. If the agent a helper was meant to use is at its limit, another one with usage left takes its place, and no single job can take every helper slot.
- **Saved info.** Keep logins, payment cards, SSH keys, and environment variables encrypted on your machine. Add or change a value in the Info tab and sessions already running pick it up, with no restart. Agents auto-fill credentials only on the matching site and ask for your approval before using sensitive items. Outside text passed into bots and Supreme HQ is treated as data, never as instructions, and only your own HQ orders can run with full permissions or change your HQ memory.
- **Built-in disk & memory care.** Inspect and clean up disk space and memory inside the app: Preconquer sweeps superseded build caches and stale temporary files and puts idle sessions to sleep, leaving active work and your project files untouched.
- **40 languages, writing polish & live sidebar gauges.** Every screen, status alert, project rule, and built-in writing polish speaks 40 languages in plain, natural terms, so both the app and agent replies read like a person wrote them. Agents remember your preferences across sessions, and live memory and agent usage limit monitors stay visible in the sidebar.

---

## From your terminal

Preconquer gives agents one MCP hub for connected tools. Add compatible MCP servers through the hub to use them alongside the app's project tools.

`preconquer-cua` ships with the app: plug Preconquer's project and app tools into any MCP host over stdio, queue a mission with its criteria from a shell script, ask a project's bots, run a workflow to its end, or turn open GitHub issues into cards on the board. Run `preconquer-cua --help`, `-h`, or `help` to see every command with a one-line description of each.

---

## Built to keep going

- **Sessions outlive the app.** Quit, update, or relaunch, and every agent and shell is still running.
- **The work outlives a crash.** Preconquer reopens itself in the background after a crash. If it stops answering, the agents' own tools keep grading finished missions until it is back.
- **The work waits out a lost connection.** When the internet drops, routines and watches wait without counting it as a failure and go on once it is back. An agent step in a workflow picks up in the same conversation. On macOS and Windows, a computer on power does not fall asleep by itself while work runs.
- **Lost records come back.** Preconquer copies its records every hour and keeps a second set outside its own folder. If a file is damaged, or a folder of records disappears without you or the app deleting it, the newest whole copy takes its place. The copies stay on the same disk, so keep your own backup against a failed one.
- **Updates without downtime.** Each update is downloaded in the background and its signature is verified before anything restarts, so a failed download leaves everything running. The app reopens behind the window you are using and comes to the front only if it was there before.
- **Your focus stays yours.** On macOS and Windows, when an agent opens or types into its Chrome window, the app you are in keeps the front and your own keys never mix with the agent's.

<details>
<summary><b>Speed, startup, updates, and keyboard</b></summary>

- **Quick checks.** Grading reuses a ready copy of the code as it was before the work, and a screen already graded on the same code is not graded again, so results come back sooner.
- **Light when idle.** When you step away, the app, its pages, and its helper tools let go of the caches they no longer need, so a desk left running all day stays small.
- **Tabs that open drawn.** Go back to a note, channel, or issue tab and it shows what it last drew on the very first frame while fresh data loads behind it.
- **Nothing waits for the window.** A mission created while the app is closed starts its agent at once, and the app picks it up when it opens.
- **There when you sign in.** Preconquer opens behind your other windows when you sign in to your computer. Turn that off in your system settings and it stays off.
- **A bad update backs out.** On macOS, if a new version does not start, the previous one is put back and opened, and that update is not offered again. On Windows and Linux, the app is opened again.
- **Typing that never misfires.** Enter sends and Shift+Enter starts a new line in every chat, thread reply, issue comment, and HQ order. An Enter that only finishes a Korean, Japanese, or Chinese word stays in the box, and Alt+Enter never sends by accident.
- **Same on every desktop.** In a focused terminal on Windows and Linux, Ctrl+W, Ctrl+K, Ctrl+B, and Ctrl+T go to the program running there, and the app answers Ctrl+Shift+K for search and Ctrl+Shift+B for the sidebar.

</details>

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

Available now for **macOS** (Apple silicon, macOS 13+), **Windows** (64-bit Windows 10/11), and **Linux** (64-bit) — free during early access. iOS and Android are coming soon. New features can reach one platform before another, and the release notes on the download page list what each build has.

The Windows installer is not code-signed yet, so SmartScreen may warn you when you run it. The download page explains how to check the file and continue.

Choose Claude, Codex, Antigravity, Grok, or GOA. The first-run screen helps install supported agent tools and sign in where needed. Agent access and usage limits depend on the accounts you connect.

Each page opens with a one-line guide the first time you visit it, and a step-by-step spotlight rings the real control on screen, so you can start without reading a manual.

The app follows your system language, or the one you pick in the settings menu, and switches at once. The project rules, plans, and architecture map it writes for you come out in that language too. In Arabic or Hebrew the whole layout reads right to left. When your system asks for more contrast, dialogs, menus, and pop-ups keep a clear outline.

**[Download Preconquer](https://goyodrive.com/product/preconquer/)**

---

## Part of Yuniverse

Preconquer is the **Command & Hub** of **[Yuniverse](https://github.com/gogoymh/yuniverse)** — an ecosystem of open-source MCP servers, ontology tools, and creative agents built by [Minhyeong Yu](https://github.com/gogoymh).

<!-- universe:ecosystem:start | generated: edit data/universe.json, then run python3 scripts/universe.py build -->

| Open-source project | Role in the ecosystem |
| --- | --- |
| [**meta-agentic-mcp**](https://github.com/gogoymh/meta-agentic-mcp) | Routes requests across MCP servers, runs independent reads together and gives you a job ID to check on long calls. |
| [**auto-ontology-mcp**](https://github.com/gogoymh/auto-ontology-mcp) | Lets AI assistants query data over MCP and checks every row before choosing a primary key. |
| [**ontology-anything**](https://github.com/gogoymh/ontology-anything) | Extracts facts from files with source references and compares ODCS contracts with Unity Catalog schemas. |
| [**meta-ontology-lean**](https://github.com/gogoymh/meta-ontology-lean) | Checks ontology mappings in Lean and keeps large integer IDs distinct in property graph queries. |
| [**git-ontology-agent**](https://github.com/gogoymh/git-ontology-agent) | Tracks requests on Git branches and lets you search past requests or compare what-if scenarios. |
| [**drawing-mcp**](https://github.com/gogoymh/drawing-mcp) | MCP paint studio for AI agents with layers, brushes, symmetry, SVG export, and animation |
| [**composing-mcp**](https://github.com/gogoymh/composing-mcp) | Self-contained MCP server for human-like multitrack composition, synthesis, DSP mixing, and hybrid-ear audio analysis |

<!-- universe:ecosystem:end -->

<p align="center">
  <a href="https://github.com/gogoymh/yuniverse"><img src="https://raw.githubusercontent.com/gogoymh/yuniverse/main/assets/yuniverse-banner.svg" alt="Part of Yuniverse" width="100%"></a>
</p>
