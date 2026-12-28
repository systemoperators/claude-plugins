# Exporter.dev

Ask Claude about your Linear issues and Notion pages. With Exporter for Mac, Claude Code can also read your Apple Notes, iMessage, Apple Mail, Apple Calendar, Apple Reminders and more, saved as Markdown files on your Mac.

Exporter for iPhone saves Apple Notes, Apple Health and WhatsApp chats as files too, with no Mac.

Try asking:
• What changed in Linear today?
• What did our roadmap page in Notion say last week?
• What did I write in Apple Notes about the trip?

Claude reads, and the one thing it sends is a note you write to the people who make Exporter. Nothing in your apps, Linear or Notion is changed or deleted.

Each app exports free up to a limit, and unlocking it is a single payment. Linear and Notion are a subscription after a free week.

For your Apple apps, get Exporter for Mac or Exporter for iPhone from the App Store. For Linear and Notion, choose Add a Source at exporter.dev, then connect Exporter in Claude and tick your workspaces.

## What the plugin holds

- one MCP server, Exporter.dev, at https://mcp.exporter.dev/mcp over streamable HTTP. Connecting opens Exporter.dev's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - exporter-apple-books: Apple Books highlights and notes as Markdown from Exporter for Mac, one file per book, read in Claude Code or Codex on that Mac with the exporter command and the files. Use when asked what they highlighted in a book, their notes on a book, which books they finished, or to export or back up Apple Books highlights and notes to Markdown.
  - exporter-apple-health: Apple Health data as Markdown from Exporter for iPhone, one file per day plus one per workout, read from the folder the person picked on the iPhone. Use when asked about their sleep, steps, heart rate, HRV, workouts, runs, weight or medications on a day or over weeks, or how to export or back up Apple Health to Markdown or CSV.
  - exporter-apple-notes: Apple Notes as Markdown from Exporter on the Mac or the iPhone, one file per note, found, read and summarized in Claude Code or Codex on a Mac with the exporter command and the files. Use when asked about something in Apple Notes, a note's earlier text, notes changed lately, or to export or back up Apple Notes from a Mac or an iPhone to Markdown or HTML.
  - exporter-automation: Exporter for Mac's exporter command on a schedule or in a script: Scheduled Exports (exporter schedule add), cron, a launchd agent, a Carbon Copy Cloner pre-flight, and what each exit code means. Mac only, in Claude Code or a terminal on that Mac. Use when asked to back up Apple Notes or other apps every night, export on a schedule, add Exporter to a backup script, or why a scheduled export failed.
  - exporter-bear: Bear notes as Markdown with Exporter for Mac, free with no limit: one folder per tag, attachments copied beside the notes, kept in sync while the person writes in Bear. Use when the person asks to export or back up Bear notes, move Bear to Obsidian, or get Bear notes out as Markdown or HTML.
  - exporter-calendar: Apple Calendar as Markdown from Exporter on the Mac or the iPhone, one file per month, read in Claude Code or Codex on a Mac with the exporter command and the files. Use when asked what is on the calendar, when a meeting was, who was at an event, or to export or back up Apple Calendar to Markdown.
  - exporter-chrome: Google Chrome history, bookmarks and open tabs as Markdown from Exporter for Mac, every profile, read in Claude Code or Codex on that Mac with the exporter command and the files. Use when asked which page they read in Chrome, what they browsed on a day, a lost Chrome bookmark or tab, or to export or back up Chrome history or bookmarks to Markdown.
  - exporter-claude-code: Claude Code sessions kept with Exporter for Mac: every session as a Markdown note per project, the original log beside it, updated while a session runs, before Claude Code deletes its logs after thirty days. Use when the person asks to export, save, back up or search Claude Code sessions or chat history, or keep them in Obsidian.
  - exporter-contacts: Apple Contacts as Markdown from Exporter on the Mac or the iPhone, one file per card, for looking people up in Claude Code or Codex on a Mac with the exporter command and the files. Use when asked for someone's number, email, address, birthday or company, who works where, or to export or back up Contacts to Markdown.
  - exporter-documents: Word, PowerPoint, Excel, EPUB and PDF files as Markdown (and plain HTML) with Exporter for Mac, a folder kept current as the documents change: scanned PDFs read by text recognition on the Mac, the front matter each note gets, what is left out and the fixes. Use when the person asks to convert Word, docx, PowerPoint, Excel, xlsx or PDF to Markdown, turn scanned PDFs into text, or bring documents into Obsidian or an assistant.
  - exporter-kindle: Kindle highlights and notes as Markdown from Exporter for Mac, one file per book from the Kindle app on that Mac, read in Claude Code or Codex there. Use when asked what they highlighted in a Kindle book, their notes on it, or to export or back up Kindle highlights and notes to Markdown.
  - exporter-linear-notion: Linear and Notion through Exporter's tools: the person's issues and pages searched and read, what changed, and what a page said before. Use when asked about Linear issues, projects or documents, Notion pages or databases, what changed today or this week, or an earlier version of a spec.
  - exporter-logseq: A Logseq graph as Obsidian-ready Markdown with Exporter for Mac, free: journals as daily notes, namespaces as folders, properties as front matter, tasks as checkboxes, kept in step while the person writes in Logseq. Use when the person asks to export Logseq, move from Logseq to Obsidian, or turn a Logseq graph or its journals into Markdown files.
  - exporter-mail: Apple Mail as Markdown from Exporter for Mac, one file per email, found and read in Claude Code or Codex on that Mac with the exporter command and the files. Use when asked to find an email, what someone wrote, a receipt or order in Mail, mail from a sender or a month, or to export or back up Apple Mail to Markdown.
  - exporter-messages: Messages (iMessage and text messages, SMS and RCS) as Markdown from Exporter for Mac, one file per conversation, found and read in Claude Code or Codex on that Mac with the exporter command and the files. Use when asked what someone said in iMessage or a text message, to find a text, summarize a conversation, or export or back up iMessages and text messages to Markdown or PDF.
  - exporter-obsidian: Apple Notes, Bear, Logseq, Notion, documents and other apps in an Obsidian vault as Markdown with Exporter, kept in sync while the person keeps writing in the original app: the steps, what lands in the vault, the Bases views, the companion plugin and the mistakes to avoid. Use when the person asks how to move, export or sync Apple Notes, Bear, Logseq or Notion to Obsidian, turn notes into Markdown for an Obsidian vault, or open the export in Wander.
  - exporter-onboarding: Exporter for someone new: what Exporter for Mac and Exporter for iPhone export to Markdown (Apple Notes, Messages, Mail, Bear, Apple Health, WhatsApp and more), where to get them, first things to try, what the connector reads with list_sources, how Claude Code on the Mac reads the files with the exporter command, and the skill for each app. Use when the person first asks about Exporter, what it can export or read, where to get it, how to install the exporter command, or asks about an app and it is not yet known where its files are.
  - exporter-phone-calls: Phone call history and voicemail as Markdown from Exporter for Mac, from the calls the Mac keeps, with Apple's voicemail transcripts, read in Claude Code or Codex on that Mac with the exporter command and the files. Use when asked who called, a missed call, how often or how long they talked to someone, what a voicemail said, or to export or back up call history and voicemail to Markdown.
  - exporter-podcasts: Apple Podcasts shows, episodes and transcripts as Markdown from Exporter for Mac, read in Claude Code or Codex on that Mac. Use when asked which shows they follow, what they listened to, what a podcast episode said, or to export or back up Apple Podcasts to Markdown.
  - exporter-pricing: Exporter free and paid: every Mac app free up to an allowance (Bear and Logseq with no limit), one-time unlocks per app or Everything, the license key from exporter.dev, the iPhone app's free days and unlocks, and Exporter Cloud for Linear and Notion with its free week. Use when the person asks what Exporter costs, whether it is free, what the free limit is, why new notes stopped exporting, how to unlock, restore a purchase or use a license key.
  - exporter-reminders: Apple Reminders as Markdown from Exporter on the Mac or the iPhone, one checklist file per list, read in Claude Code or Codex on a Mac with the exporter command and the files. Use when asked what is due, what is still open or done in a Reminders list, or to export or back up Apple Reminders to Markdown.
  - exporter-safari: Safari history, bookmarks, Reading List and open tabs as Markdown from Exporter for Mac, read in Claude Code or Codex on that Mac with the exporter command and the files. Use when asked which page they read about something, what they browsed on a day, a lost bookmark or tab, their Reading List, or to export or back up Safari history or bookmarks to Markdown.
  - exporter-screen-time: Screen Time as Markdown from Exporter for Mac, time per app and website, notifications and sessions, read in Claude Code or Codex on that Mac with the exporter command and the files. Use when asked how much time went to an app or a site, a day's or a week's screen time, or to export or back up Screen Time to Markdown.
  - exporter-voice-memos: Voice Memos and their transcripts as Markdown from Exporter for Mac, read in Claude Code or Codex on that Mac with the exporter command and the files. Use when asked what a recording said, to find a voice memo by its words, or to export or back up Voice Memos and their transcripts to Markdown.
  - exporter-wallet: Apple Wallet as Markdown from Exporter: card transactions month by month from Exporter for iPhone (with CSV), and passes and orders from Exporter for Mac. Use when asked what they spent in a month or on a category or shop, an Apple Card or Apple Cash transaction, a boarding pass or ticket, an order's tracking, or how to export or back up Wallet to Markdown or CSV.
  - exporter-whatsapp: WhatsApp chats exported with WhatsApp's Export Chat into Exporter for iPhone, each written as Markdown with a PDF and its media. Use when asked what someone said in a WhatsApp chat, to summarize or search a WhatsApp group, or how to export or back up WhatsApp chats to Markdown or PDF.

## Install

In Claude, add Exporter.dev from the directory. In Claude Code:

```
/plugin install exporter-dev --marketplace systemoperators/claude-plugins
```

## What it runs and sends

The plugin installs no command, hook or script. Claude sends a tool call to https://mcp.exporter.dev/mcp only when you ask for something Exporter.dev does, and the call carries only what that tool needs.

In Claude Code on a Mac where Exporter's own command is installed, the skills have Claude run it. Claude Code asks you before each command. `exporter sync` and `exporter export` write Markdown files into folders you granted in the Exporter app. `exporter schedule add` and `exporter schedule remove` change the Scheduled Exports in the app, and Claude runs them only after you say yes. When you ask for a crontab line or a LaunchAgent instead, Claude shows it to you and adds it only after you say yes. In the direct edition from exporter.dev, `exporter install` puts the command in /usr/local/bin and macOS asks for your password; Claude runs it only when you ask to install the command. `exporter`, `sources`, `search`, `read`, `files`, `changes`, `versions`, `schedule list`, `status`, `list`, `log`, `doctor` and `license` only read. Data handling is in the privacy policy below.

## Links

- Documentation: https://exporter.dev/agents
- Privacy policy: https://exporter.dev/privacy
- Terms: https://exporter.dev/terms
- Support: https://exporter.dev/contact

By system operator (System Operator LLC). MIT license.
