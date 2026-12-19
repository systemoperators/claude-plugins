# Exporter.dev

Exporter writes your apps as Markdown files. Exporter for Mac writes to a folder on that Mac and has a command, exporter. It comes from the Mac App Store or directly from exporter.dev; both export the same apps, and the direct one installs the command itself. It exports Apple Notes, Messages, Mail, Calendar, Reminders, Contacts, phone calls and voicemail, Voice Memos, Safari, Chrome, Screen Time, Wallet passes, Apple Books, Kindle, Podcasts and more. Exporter for iPhone exports Apple Health (a file per day), Wallet transactions, Contacts, Calendar, Reminders and WhatsApp chats to a folder you pick in Files.

The connector, Exporter's MCP server, reads what is in Exporter Cloud. That is your Linear issues, projects and documents and your Notion pages and databases, kept in sync within a minute of each edit with every earlier version. With All cloud, it also reads the apps a Mac backs up with Cloud Backup. Claude can search them, read any file, list what changed since a day you name, and show what a file said before. It sees only the sources you tick when you connect. It reads, and two tools do more. send_feedback sends a short note to the people who make Exporter when you ask or when a tool could not do what you asked. buy_exporter, when you ask to buy Exporter for Mac, gives today's price and a checkout link; nothing is charged until you pay on that page. Remove its access on exporter.dev at any time.

The iPhone's files and a Mac's files without Cloud Backup are not in Exporter Cloud, and the connector cannot read them. For those, the skills show Claude Code on the same Mac what to do. It runs the exporter command you installed from the Mac app and reads the Markdown files in the export folder, or in iCloud Drive › Exporter for the iPhone's files. The plugin itself installs no command.

## What the plugin holds

- one MCP server, Exporter.dev, at https://mcp.exporter.dev/mcp over streamable HTTP. Connecting opens Exporter.dev's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - exporter-apple-health: Read the person's Apple Health data as the Markdown files Exporter for iPhone writes, one file per day plus one per workout, from the folder they picked on the iPhone. Use when asked about their sleep, steps, heart rate, HRV, workouts, runs, weight or medications on a day or over weeks, or how to export Apple Health to Markdown or CSV.
  - exporter-apple-notes: Find, read and summarize the person's Apple Notes as the Markdown files Exporter for Mac writes, through Exporter's tools or, in Claude Code on that Mac, the exporter command and the files. Use when asked about something in Apple Notes, a note's earlier text, notes changed lately, or to export Apple Notes to Markdown or HTML.
  - exporter-automation: Run Exporter for Mac's exporter command on a schedule or from a script: Scheduled Exports (exporter schedule add), cron, a launchd agent, a Carbon Copy Cloner pre-flight, and what each exit code means. Mac only, in Claude Code or a terminal on that Mac. Use when asked to back up Apple Notes or other apps every night, export on a schedule, add Exporter to a backup script, or why a scheduled export failed.
  - exporter-browsing-screen-time: Read the person's Safari and Chrome history, bookmarks, Reading List and open tabs, and their Screen Time days, as the Markdown files Exporter for Mac writes, through Exporter's tools or, in Claude Code on that Mac, the exporter command and the files. Use when asked which page they read about something, what they browsed on a day, a lost bookmark or tab, how much time went to an app or a site, or to export browser history or Screen Time.
  - exporter-calendar-reminders: Read the person's Apple Calendar (one Markdown file per month) and Reminders (one file per list) as Exporter writes them on the Mac or the iPhone, through Exporter's tools or, in Claude Code on a Mac, the exporter command and the files. Use when asked what is on the calendar, when a meeting was, what is due or open in Reminders, or to export Calendar or Reminders to Markdown.
  - exporter-calls-voice-memos: Read the person's phone call history, voicemail and Voice Memos as the Markdown files Exporter for Mac writes, with Apple's transcripts, through Exporter's tools or, in Claude Code on that Mac, the exporter command and the files. Use when asked who called, how often or how long they talked to someone, what a voicemail or a voice memo said, or to export calls or Voice Memos to Markdown.
  - exporter-contacts: Look up people in the person's Apple Contacts as the Markdown files Exporter writes on the Mac or the iPhone, one file per card, through Exporter's tools or, in Claude Code on a Mac, the exporter command and the files. Use when asked for someone's number, email, address, birthday or company, who works where, or to export Contacts to Markdown.
  - exporter-linear-notion: Search and read the person's Linear and Notion through Exporter's tools, see what changed and what a page said before. Use when asked about Linear issues, projects or documents, Notion pages or databases, what changed today or this week, or an earlier version of a spec.
  - exporter-mail: Find and read the person's Apple Mail as the Markdown files Exporter for Mac writes, one file per email, through Exporter's tools or, in Claude Code on that Mac, the exporter command and the files. Use when asked to find an email, what someone wrote, a receipt or order in Mail, mail from a sender or a month, or to export Mail to Markdown.
  - exporter-messages: Find and read the person's Messages (iMessage, SMS and RCS) as the Markdown files Exporter for Mac writes, one file per conversation, through Exporter's tools or, in Claude Code on that Mac, the exporter command and the files. Use when asked what someone said in Messages, to find a text, summarize a conversation, or export Messages to Markdown.
  - exporter-onboarding: Starts a person on Exporter: says which device exports which app (Exporter for Mac, from the Mac App Store or direct from exporter.dev, and its exporter command; Exporter for iPhone; Exporter Cloud), checks what this connection can read with list_sources, and sends each question to the skill for that app. Use when the person first asks about Exporter, asks what Exporter can read, asks how to install the exporter command, or asks about an app and it is not yet known where its files are.
  - exporter-reading: Read the person's Apple Books and Kindle highlights and notes and their Apple Podcasts shows, episodes and transcripts as the Markdown files Exporter for Mac writes, through Exporter's tools or, in Claude Code on that Mac, the exporter command and the files. Use when asked what they highlighted in a book, their notes on a book, which books they finished, what a podcast episode said, or to export Books, Kindle or Podcasts highlights to Markdown.
  - exporter-wallet: Read the person's Apple Wallet as Markdown files from Exporter: card transactions month by month from Exporter for iPhone (with CSV), and passes and orders from Exporter for Mac. Use when asked what they spent in a month or on a category or shop, an Apple Card or Apple Cash transaction, a boarding pass or ticket, an order's tracking, or how to export Wallet to Markdown or CSV.
  - exporter-whatsapp: Read WhatsApp chats the person exported with WhatsApp's Export Chat into Exporter for iPhone, which writes each chat as Markdown with a PDF and its media. Use when asked what someone said in a WhatsApp chat, to summarize or search a WhatsApp group, or how to export WhatsApp chats to Markdown or PDF.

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
