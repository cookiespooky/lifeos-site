---
type: flow
---

## What comes in

Connect only the sources you choose and configure. This lists the distribution, not every application you use.

- Email: Read a configured mailbox without marking messages as read.
  - Gmail: gmail.svg
  - Outlook: outlook.svg
- Telegram: Forward important messages to a bot; personal-account reading is separately authorized. Requires tg-tool.
  - Telegram: telegram.svg
- Banks: One Russian business bank has a configurable reader. The second bank adapter is unfinished: offline diagnostics only, network reads disabled. Other banks, Stripe, PayPal and automatic bank-to-deal matching are not included.
- Team tasks: A configured task board; other CRM connectors require custom integration.
- Documents: Read files; template-based HTML/PDF generation requires separate docgen and a browser for PDF.
  - Invoices
  - Contracts

## Life OS

The core works with local files. The selected agent sends the context it reads to its provider; local CLI counting does not call AI.

- Finds: Source records, open tasks and dated decisions within the selected scope.
- Records: The agent saves agreed facts with sources and labels its own text separately.
- Counts: Tasks and dates by explicit rules. A semantic payment-to-deal match still needs review.
- Asks: Unknown data stays unknown until there is a source or an answer.
- Keeps: Ordinary files on your machine. Configure independent backups separately.

## What you get

Files remain readable without a panel. Additional interfaces and external actions are separate choices.

- Tasks: Open items and explicit due dates from your files.
  - Personal
  - Work
- Documents: HTML or PDF through docgen, reviewed before sending.
  - Contracts
  - Invoices
- Summary: An agent reviews selected incoming items on request.
- Panel: Browser workspace, chat, phone sync and Obsidian plugin require separate lifeos-panel; company dashboards require a custom schema.
- Content: Drafts and separate Autoposter for Threads. Publishing requires your approval and explicitly enabled sending.
