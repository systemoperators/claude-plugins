---
name: altoindex-onboarding
description: "What Alto Index is, what it exports, what is free and how Claude reads it. Use when the person asks what Alto Index does, how to get their Apple Notes, Messages, Mail or Calendar into Claude, why no alto-index folder is found, or what the app costs."
---
# Alto Index: getting started

Alto Index is a Mac app that exports Apple Notes, Messages, Mail, Calendar, Contacts, Screen Time and more to Markdown files in a folder the person chooses. It keeps that folder in sync. Everything stays on the Mac; nothing is uploaded.

- the app: Mac only, [Mac App Store](https://apps.apple.com/app/id6746674846?mt=12), site [altoindex.com](https://altoindex.com)
- what it exports: Apple Notes, Apple Mail, Messages, Contacts, Calendar, Reminders, Safari, Chrome, Phone Calls, Wallet, Voice Memos, Screenshots, Screen Time, Apple Books, Kindle, Podcasts, Bear
- every file links back to the original, so a note, an event or a thread opens in its own app

## free and paid

- Bear, Voice Memos with their transcripts, Podcasts, Screen Time and Contacts export in full, for free
- every other source is free to try for its first items, then one purchase unlocks it: a single source, any three, or all of them (all includes the sources added later)
- one-time purchases, never a subscription; prices in the person's own currency are on [altoindex.com/pricing](https://altoindex.com/pricing)
- the items exported free keep syncing free

## how Claude reads it

- this plugin: Claude Code and Cowork read the exported folder with the altoindex skills
- inside the folder: every sync writes Claude Code skills into the export, so running claude in that folder already knows it
- Claude Desktop: the app has a built-in server that runs on the Mac (Integrations tab, start MCP Server) and an extension, both explained on [altoindex.com/claude-extension](https://altoindex.com/claude-extension)

## when no alto-index folder is found

The person needs Alto Index installed, at least one source connected, and one sync done. Then ask where they put the export, or look with `find ~ -maxdepth 5 -type d -name alto-index -not -path "*/Library/*" 2>/dev/null | head -1`. Access problems and a sync that seems stuck: [altoindex.com/troubleshooting](https://altoindex.com/troubleshooting).

## three things to try

- "What did I write about the move in my notes?" (altoindex-notes)
- "What's on today?" (altoindex-today)
- "Everything with Sam this month: messages, calls, meetings" (altoindex-people)
