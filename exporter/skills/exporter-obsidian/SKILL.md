---
name: exporter-obsidian
description: "Apple Notes, Bear, Logseq, Notion, documents and other apps in an Obsidian vault as Markdown with Exporter, kept in sync while the person keeps writing in the original app: the steps, what lands in the vault, the Bases views, the companion plugin and the mistakes to avoid. Use when the person asks how to move, export or sync Apple Notes, Bear, Logseq or Notion to Obsidian, turn notes into Markdown for an Obsidian vault, or open the export in Wander."
---

# Apps into an Obsidian vault with Exporter

Exporter for Mac writes each app as Markdown into a folder, and keeps it current while it runs, window open or closed (Settings › Open at Login keeps it going after a restart). Put that folder inside an Obsidian vault and the vault follows the app. There is a guide per app at https://exporter.dev/guides.

## Steps, the same for every app

1. In Finder, make a folder of its own inside the vault, like `Vault/Apple Notes` or `Vault/Bear`. No vault yet: make an empty folder and open it with Obsidian's "Open folder as vault".
2. In Exporter, press Connect beside the app, then the button that opens its folder, and Select This Folder in the panel. Logseq asks for the graph's own folder, Documents for the folder the documents are in.
3. On Choose Where the Files Go, pick My Obsidian Vault, press Use This Folder and choose the folder from step 1. Leave the format on Markdown.
4. Press Sync Now. From then on an edit in the app reaches the vault on its own.

Notion connects under Cloud on Exporter's home instead: sign in with Apple, pick the pages on Notion's page, then choose a folder inside the vault the same way.

## What lands in the vault

- Apple Notes: folders stay folders, attachments sit beside the note, links between notes become wikilinks, and `created` and `modified` become Properties that sort and filter. #tags stay in the text, and `source_url` opens the note in Apple Notes again.
- Bear: a folder per note's first tag (`#work/projects` becomes subfolders), Bear's own Markdown with no front matter, attachments in `attachments/`. Notes with no tag go to `_untagged/`; encrypted notes and the trash stay out.
- Logseq: journals as daily notes in `journals/`, namespaces as folders so `[[projects/poster]]` still resolves, properties, tags and aliases as front matter, `TODO` and `DONE` as checkboxes.
- Notion: a note per page in the folders Notion shows it in, and links between pages as links. A database is a folder with a note per row, whose properties a base can filter. Images are copied into `attachments/`.
- Documents: a note per Word, PowerPoint, Excel, EPUB or PDF file, in the same folder shape (exporter-documents).
- Apple Notes and Logseq also get `bases/`, three views for Obsidian's Bases.

## Mistakes to avoid

- Write in the original app. An edit to an exported file is replaced the next time Exporter writes that note, so keep the person's own notes outside the export folder.
- Give each app a folder of its own, never the vault's root. Full Resync removes only the files Exporter wrote: their own notes and `.obsidian` stay.
- The bases are rewritten on every export; to change one, copy it under a new name.

## Good to know

- Install companion plugin, on Exporter's Obsidian card, adds sync status inside Obsidian and opens a note back in Apple Notes.
- Only an iPhone, no Mac: Exporter for iPhone writes Apple Notes into a vault in iCloud Drive or another folder in Files. The steps: https://exporter.dev/guides/notes/export-apple-notes-from-iphone.
- Moving for good, once: Obsidian's free Importer copies Apple Notes, and Bear's own export works for Bear. Exporter is for keeping the vault in step.
- Wander reads the same folder: File › Open Folder… on the export folder itself. Edits in Wander are not sent back to Apple Notes either.

What is free: exporter-pricing.
