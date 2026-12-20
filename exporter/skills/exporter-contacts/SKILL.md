---
name: exporter-contacts
description: "Look up people in the person's Apple Contacts as the Markdown files Exporter writes on the Mac or the iPhone, one file per card, in Claude Code or Codex on a Mac with the exporter command and the files. Use when asked for someone's number, email, address, birthday or company, who works where, or to export or back up Contacts to Markdown."
---

# Contacts with Exporter

Exporter for Mac and Exporter for iPhone both export Contacts, one Markdown file per card. In iCloud Drive › Exporter one device writes them: when the Mac exports Contacts there, the iPhone leaves them to the Mac.

## In Claude or ChatGPT

Exporter's connector, the Exporter tools in Claude or ChatGPT, reads Linear and Notion only. It cannot read Contacts: Exporter for Mac and Exporter for iPhone write them into a folder on the device. Say so, and read them on a Mac, in Claude Code, Codex or a terminal, with the `exporter` command and the files (below).

## In Claude Code, Codex or a terminal on a Mac

- `exporter status --json` says whether Contacts is connected and whether the app is running; `exporter list dests --json` gives its export folder.
- `exporter search "<name, company or number>" --app contacts --json`, then `exporter read <path>` for the card. grep the front matter (email:, phones:, organization:, birthday:) across the folder for a list.
- When the app is closed: `exporter sync contacts --json --quiet`. A one-off copy: `exporter export contacts --to <granted folder>`.
- An older Exporter's command has no `search`, `read` or `changes` (bare `exporter` does not list them): then `exporter sync --source contacts` works, and grep the folder.
- The iPhone's files in iCloud Drive › Exporter are on the Mac at ~/Library/Mobile Documents/iCloud~dev~exporter~app/Documents/Contacts.
- If `exporter` is not found, see Get Exporter below.

## The files

- The folder is contacts-export, or Contacts in iCloud Drive › Exporter. AGENTS.md at its top says how to search it.
- A file per card, named by the person, or the company for a company card.
- Front matter: title, organization, job_title, birthday (MM-dd in quotes when the year is unknown), email, phone, emails, phones, addresses, urls, social, relationships, groups, me (the person's own card), conversations (links to their Messages files).
- The body: the name, the picture, job and company, then the card's note.

A card is the person's private data about someone else: give only what was asked. Exporter never changes a card; to change one, the person uses Contacts.

## Get Exporter

- Exporter for Mac comes from the Mac App Store, https://apps.apple.com/app/id6741618455, or as a download from https://exporter.dev/download, unlocked with a license key bought there. Both are the same app; a Mac has one of them at a time.
- The `exporter` command: in the App Store app, press Copy Install Command on the Command Line card and paste the line in Terminal (it may ask for the password). The downloaded app installs the command itself: press Install on the Command Line card, and it goes in /usr/local/bin.
- Exporter for iPhone comes from the App Store: https://apps.apple.com/app/id6821963230.
