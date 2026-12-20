---
name: exporter-documents
description: "Explains converting a folder of Word, PowerPoint, Excel, EPUB and PDF files to Markdown (and plain HTML) with Exporter for Mac, kept current as the documents change: scanned PDFs read by text recognition on the Mac, the front matter each note gets, what is left out and the fixes. Use when the person asks to convert Word, docx, PowerPoint, Excel, xlsx or PDF to Markdown, turn scanned PDFs into text, or bring documents into Obsidian or an assistant."
---

# Documents to Markdown with Exporter

Exporter for Mac reads a folder of documents, subfolders included, and writes a Markdown file per document in the same folder shape. While it runs, a document saved again is converted a few seconds later. The guide: https://exporter.dev/docs/documents.

## Set it up

1. Press Connect beside Documents on Exporter's home, then Choose Documents Folder, and pick the folder the documents are in.
2. Choose where the Markdown goes and press Use This Folder. It must be a different folder, not inside the documents folder, like `~/Documents/converted` or a folder in an Obsidian vault.
3. Tick Markdown, HTML or both on the `format` row. Documents is the only app that writes both in one sync; the HTML is plain, with no styling.
4. Press Sync Now. The convert button at the end of a row converts that one document now.

## What it reads

- Word and text: `.doc`, `.docx`, `.docm`, `.odt`, `.rtf`.
- Slides: `.ppt`, `.pptx`, `.pps`, `.ppsx`, `.odp` and the like.
- Spreadsheets: `.xls`, `.xlsx`, `.xlsm`, `.xlsb`, `.ods`, `.csv`.
- PDF and books: `.pdf`, `.epub`. A PDF page with no text is read by Apple's text recognition on the Mac; nothing is uploaded.
- Left out: Pages, Numbers and Keynote files (export them to Word, PowerPoint, Excel or PDF first), hidden files and symlinks.

Each note starts with `title`, `source` (the path inside the documents folder), `format`, `modified`, and for a PDF `pages` and `scanned`.

## Fixes

- A red triangle on a row gives the reason, like a password-protected or damaged document. Fix it in the app that made it, then press the row's convert button.
- A lock on a row: the document is past the free ten (exporter-pricing).
- "that folder could not be opened": the folder moved or its drive is not mounted. Press Connect again.

The local MCP server reads the Markdown, not the HTML.
