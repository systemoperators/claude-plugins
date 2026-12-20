---
name: wander-markdown
description: Explains the markdown Wander reads and writes (formatting, wikilinks, embeds, images, video, code, Mermaid diagrams, math, tables, citations from a BibTeX file), turning markdown into a PDF on a Mac, and writing Typst with a live preview. Use when the person asks what markdown Wander supports, how to export markdown to PDF, cite with BibTeX, draw a diagram, or write Typst.
---

# Markdown, PDF and Typst in Wander

Wander reads and writes standard markdown with the common Obsidian extensions. It is WYSIWYG: bold shows as bold, but the file stays clean markdown.

## Supported

- Text: **bold**, *italic*, ~~strikethrough~~, `==highlight==`, inline code; headings, lists, tasks, quotes, rules, tables.
- Links: `[[wikilinks]]` and `![[embeds]]`, images with a size, video and audio files.
- Code blocks, Mermaid diagrams, `$math$` and `$$` blocks, and Typst blocks.
- Citations: a refs.bib at the top of the vault, then `[@key]` in the text, shown as (Knuth, 1984). Opening refs.bib lists the references; pasting a DOI, an arXiv link or an ISBN fills one in. Entries managed by Zotero or Overleaf keep their exact text.

When writing a note through this connection, use this syntax and keep what the note already has as it is.

## Markdown to PDF on a Mac

Open the .md file in Wander (⇧⌘O for one file) and choose Export as PDF or Print from the ⋯ menu. The PDF is laid out for paper: headings are kept with their text, tables and code blocks are not split. Print size is in Settings ▸ Appearance. The markdown file stays as it was.

## Typst

Open a .typ file in Wander on a Mac and choose Split: the source on the left, the typeset pages on the right, a click on either side jumps to the other. It compiles offline. Multi-file projects work (`#include` and `#bibliography`), on iPhone and iPad too, and a shared PDF holds the whole document. Wander's Typst page lists templates from Typst Universe (thesis, report, paper, slides, cv).
