---
name: exporter-contacts
description: "Look up people in the person's Apple Contacts as the Markdown files Exporter writes on the Mac or the iPhone, one file per card, through Exporter's tools or, in Claude Code on a Mac, the exporter command and the files. Use when asked for someone's number, email, address, birthday or company, who works where, or to export Contacts to Markdown."
---

# Contacts with Exporter

Exporter for Mac and Exporter for iPhone both export Contacts, one Markdown file per card. In iCloud Drive › Exporter the list has one writer: when the Mac exports Contacts there, the iPhone leaves it to it.

## Through Exporter's tools

Call list_sources. If it names contacts from a Mac, that Mac backs Contacts up to Exporter Cloud (Cloud Backup, All cloud):
- search_files with source contacts and a name, a company or a number; read_file by id for the card
- list_changes with since for cards changed lately

If list_sources does not name contacts, this connection cannot read them. Say so: they reach here only from a Mac with Cloud Backup on and All cloud. The iPhone's files are not in the cloud.

## In Claude Code on a Mac

- `exporter status --json` says whether Contacts is connected and whether the app is running; `exporter list dests --json` gives the export folder.
- `exporter search "<name, company or number>" --app contacts --json`, then `exporter read <path>` for the card. grep the front matter (email:, phones:, organization:, birthday:) across the folder for a list.
- When the app is closed: `exporter sync contacts --json --quiet`. A one-off copy: `exporter export contacts --to <granted folder>`.
- An older Exporter's command has no `search`, `read` or `changes` (bare `exporter` does not list them): then `exporter sync --source contacts` and `export --dest` work, and grep the folder.
- iPhone files in iCloud Drive › Exporter are on the Mac at ~/Library/Mobile Documents/iCloud~dev~exporter~app/Documents/Contacts.
- If `exporter` is not found, follow exporter-onboarding.

## The files

- The folder is contacts-export, or Contacts in iCloud Drive › Exporter. AGENTS.md at its top says how to search it.
- A file per card, named by the person, or the company for a company card.
- Front matter: title, organization, job_title, birthday (MM-dd in quotes when the year is unknown), email, phone, emails, phones, addresses, urls, social, relationships, groups, me (the person's own card), conversations (links to their Messages files).
- The body: the name, the picture, job and company, then the card's note.

A card is the person's private data about someone else: give only what was asked. Exporter only reads; to change a card, the person uses Contacts.
