---
type: home
slug: life-os
title: "Life OS"
description: "Life OS is open source. Ask your AI agent to find tasks, decisions and documents in your files."
kicker: "Open source · MIT"
hero_title: "All your work in one place"
hero_sub: "Ask a question and see the source"
---

Life OS helps your AI agent track tasks, people and decisions in a folder on your computer. Ask “What did we promise the client?” and get an answer with links to the original records.

- [Get started](#start)
- [View on GitHub](https://github.com/cookiespooky/lifeos)

## Why Life OS {#why}

### Pick up where you left off

{{benefits}}
- History: Each conversation can start from the decisions and open tasks saved in your folder.
- Your files: Read and edit your records in any text editor, even without an agent.
- Sources: Follow a link from an answer to the document or message it came from.
- Costs: The code is free. Your agent, paid services and hosting may cost extra.
- Your workflow: Choose the sources, templates and rules that fit your work.

## Where to use Life OS

### Work from your computer or phone

{{ways | rows}}
- Dashboard and chat: Use the panel in your browser or install it as a phone app (PWA). Choose the tasks and metrics you want to see. | dashboard.svg | —
- Obsidian: Read and edit your files, ask questions from a page and sync your records with your phone. | obsidian.svg | —
- Telegram: Forward messages to your bot to save them or turn them into tasks. | telegram.svg | —
- Editor or terminal: Keep using your AI agent in VS Code or the terminal. It can find past decisions and open tasks in your files. | vscode.svg | —

Life OS runs on your computer or a server. The extra tools are open source too. Your agent can suggest what you need and set it up with your permission.

## How it works {#how}

### From a client message to a task

Follow two orders through a furniture workshop. This example uses the workshop’s own deal stages, payment rules and dashboard.

#### Message

<div class="lm lm--flow" data-lm="flow"></div>

The system reads a message or an email and matches it with what is already recorded: the history of the person it came
from, open tasks, past correspondence. Then it records what follows from it. The result shows in the summary and on
the dashboard.

1. Message or email — Forward a message to your bot or connect your mailbox.
2. Matching — The person's history, open tasks, past correspondence.
3. Record — A line in the person's history, a new task.
4. Summary and dashboard — Who is waiting for an answer, what changed, what follows from it.

#### Deal

<div class="lm lm--flow" data-lm="deal"></div>

You forward the correspondence and documents of a deal. Each payment, invoice and delivery is recorded separately,
with a link to its source, and the deal page is recalculated from them. What the system does not know, it does not
fill in, but says plainly.

1. Correspondence and documents — Everything that belongs to the deal.
2. Payment, invoice, delivery — Each one as a separate record with a link to its source.
3. Deal page — Revenue, payments, deliveries and the history by date.
4. Dashboard — Forgotten deals, overdue payments, missing documents.

#### Document

<div class="lm lm--flow" data-lm="doc"></div>

You say which document is needed and with whom. The system takes the template and the company details, checks that
every field is filled and assembles the finished file; what is missing, it names instead of making it up.

1. Request — Which document and with whom.
2. Template and details — The template is yours, the details come from the records about organisations.
3. Field check — What is missing is named, not made up.
4. Finished file — A contract, an invoice or an annex, ready to send.

#### Idea

<div class="lm lm--flow" data-lm="idea"></div>

You write down a thought. As it is discussed, arguments for and against are added to it — with the date and whose
they are. When the idea is ready to be tested, it becomes a hypothesis with a deadline and a condition under which it
counts as wrong.

1. Thought — Written as it is, from the computer or the phone.
2. Arguments — For and against, with the date and whose they are.
3. Hypothesis — A deadline and a condition under which it counts as wrong.

#### Question

<div class="lm lm--flow" data-lm="ask"></div>

You can ask about your people, work and records in plain words — and get an answer with links to what it is based on.

1. Question — In plain words, from the computer or the phone.
2. Search — Across everything you have recorded.
3. Answer — With links to the records it comes from.
