---
name: exporter-logseq
description: "Explains exporting a Logseq graph to Obsidian-ready Markdown with Exporter for Mac, free: journals as daily notes, namespaces as folders, properties as front matter, tasks as checkboxes, kept in step while the person writes in Logseq. Use when the person asks to export Logseq, move from Logseq to Obsidian, or turn a Logseq graph or its journals into Markdown files."
---

# Logseq to Markdown with Exporter

Exporter for Mac writes a whole Logseq graph as Markdown, free, and keeps it in step while the person writes in Logseq, so a move to Obsidian can happen at their own pace. Logseq shows on Exporter's home when it is installed. Database graphs and classic graphs both work.

## Set it up

1. Press Connect beside Logseq, then Open Logseq Graph Folder, and select the graph's own folder, the one that holds `db.sqlite` or `pages/`.
2. Choose where the files go, like a folder of its own in an Obsidian vault, and press Use This Folder.
3. Press Sync Now. Every page and journal is written.

## What it writes

- `journals/`: one file per day, ready for Obsidian's daily notes.
- `pages/`: one file per page, namespaces as folders, so `[[projects/poster]]` keeps resolving.
- Front matter with the page's title, aliases, tags, dates, its own properties and a `logseq://` link back to the page.
- The outline stays nested bullets. `TODO`, `LATER`, `NOW`, `DOING` and `WAITING` become `- [ ]`; `DONE` and `CANCELED` become `- [x]`.
- `bases/`: three views for Obsidian's Bases.

One graph at a time: to switch, press Disconnect, connect the other graph, then Full Resync so the first graph's files leave. More: https://exporter.dev/docs/logseq.
