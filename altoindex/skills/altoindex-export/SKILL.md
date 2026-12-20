---
name: altoindex-export
description: "Explains what Alto Index writes for each Apple app and the choices it gives: a Markdown file per note or conversation with its attachments, the folders, mailboxes and conversations to include, wikilinks or standard Markdown, notes as HTML, and Messages conversations saved as PDF. Use when the person asks how to export Apple Notes, iMessages or Mail to Markdown or PDF, back up notes and messages from their Mac, or what is in the alto-index folder."
---
# What Alto Index exports

Alto Index reads the data Apple's apps keep on the Mac and writes Markdown into an alto-index folder inside the folder the person picked, a subfolder per app (notes, mail, messages and so on). Changes are written as they happen; Sync Now on a source's card syncs at any time.

## Apple Notes

- One Markdown file per note, in the same folders as in Apple Notes, for example `alto-index/notes/Travel/San Francisco trip.md`.
- Images, PDFs and drawings go into an attachments folder beside the note, embedded where they were. Checklists become tasks; #tags stay in the text.
- Each file starts with its title, created and modified dates and a `notes://` link that opens the note in Apple Notes.
- Organized by folder, tag or smart folder; Markdown or HTML pages.
- Left out: locked notes, Recently Deleted, and notes not yet downloaded from iCloud.

## Messages

- One Markdown file per conversation, named after the person or the group, a heading per day, with reactions, replies and edits.
- Photos, videos and audio go into an attachments folder; with Contacts connected, people are named from Contacts.
- Save as PDF: right-click a conversation in the app, with its photos, names and times. Ticking PDF beside Markdown in Messages' Options writes both on every sync.

## Choosing what syncs

The person ticks what to export: folders and notes in Apple Notes, mailboxes in Mail, lists in Reminders, calendars in Calendar, conversations in Messages, and the same for the other sources. Phone Calls, Safari history and Screenshots choose people, sites and months. Anything new exports by itself unless they untick it. Wikilinks or standard Markdown for images and links: Options on a source, or Settings › Markdown.

Alto Index only reads Apple's apps; it never changes them. What is free and what needs a purchase: altoindex-pricing.
