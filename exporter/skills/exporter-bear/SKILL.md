---
name: exporter-bear
description: "Explains exporting Bear notes to Markdown with Exporter for Mac, free with no limit: one folder per tag, attachments copied beside the notes, kept in sync while the person writes in Bear. Use when the person asks to export or back up Bear notes, move Bear to Obsidian, or get Bear notes out as Markdown or HTML."
---

# Bear to Markdown with Exporter

Exporter for Mac reads Bear's database and keeps every Bear note as a Markdown file, free with no limit. Bear shows on Exporter's home when it is installed.

## Set it up

1. Press Connect beside Bear, then Open Bear Folder, and Select This Folder in the panel that opens (Bear's own data folder).
2. Choose where the files go, a folder in Documents or a folder of its own in an Obsidian vault, and press Use This Folder.
3. Tick the tags to export, or every tag, and press Sync Now. After that, edits in Bear are written to the files while Exporter runs.

## What it writes

- A folder per note's first tag in alphabetical order; a nested tag like `#work/projects` becomes subfolders. Notes with no tag go to `_untagged/`.
- The note exactly as Bear stores it, #tags included, with no front matter.
- Images and files copied into `attachments/` beside the note, with the links pointing at the copies.
- A note deleted, renamed or retagged in Bear loses its old file on the next sync.

Left out: encrypted notes and the trash. Keep the format on Markdown: Bear's HTML is the note's plain text with attachments not linked.

A missing note: give it a tag in Bear, and check it is not encrypted or in the trash. More: https://exporter.dev/docs/bear.
