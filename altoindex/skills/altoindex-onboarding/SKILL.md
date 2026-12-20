---
name: altoindex-onboarding
description: "Starts a person on Alto Index, the Mac app that exports Apple Notes, Messages, Mail, Calendar, Reminders, Contacts and more to Markdown files on their Mac: where to get it, how Claude reads the folder, and what to try first. Use when the person asks what Alto Index does, how to get Apple Notes, iMessage, Mail or Calendar into Claude, or why no alto-index folder is found."
---
# Alto Index: getting started

Alto Index is a Mac app that exports Apple Notes, Messages, Mail, Calendar, Contacts, Screen Time and more to Markdown files in a folder the person chooses, and keeps that folder in sync. Everything stays on the Mac; nothing is uploaded. It needs macOS 15 or later.

## The apps

- Alto Index, on Mac: notes, reminders and calendar as markdown for ai.
  - Mac: the Mac App Store, https://apps.apple.com/app/id6746674846?mt=12&pt=128232389&ct=alto-index-plugin
  - Site: https://altoindex.com/?ref=alto-index-plugin
  - Free and Pro: https://altoindex.com/pricing

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## What it does

- What it exports: Apple Notes, Apple Mail, Messages, Contacts, Calendar, Reminders, Safari, Chrome, Phone Calls, Wallet, Voice Memos, Screenshots, Screen Time, Apple Books, Kindle, Podcasts, Bear.
- Every file links back to the original, so a note, an event or a thread opens in its own app.
- Bear, Voice Memos, Podcasts, Screen Time and Contacts are free with no limit; every other source is free to try, then a one-time purchase (altoindex-pricing).

## How Claude reads it

- This plugin: Claude Code and Cowork read the exported folder with the altoindex skills.
- Inside the folder: every sync writes Claude Code skills into the export, so running claude in that folder already knows it.
- Claude Desktop: the app has a built-in server that runs on the Mac, and an extension (altoindex-claude-desktop).

## When no alto-index folder is found

The person needs Alto Index installed, at least one source connected, and one sync done. Then ask where they put the export, or look with `find ~ -maxdepth 5 -type d -name alto-index -not -path "*/Library/*" 2>/dev/null | head -1`. Access problems and a sync that seems stuck: altoindex-troubleshooting.

## Three things to try

- "What did I write about the move in my notes?" (altoindex-notes)
- "What's on today?" (altoindex-today)
- "Everything with Sam this month: messages, calls, meetings" (altoindex-people)

altoindex-export, altoindex-pricing, altoindex-obsidian, altoindex-claude-desktop and altoindex-troubleshooting answer questions about the app; the other altoindex skills read one source each.
