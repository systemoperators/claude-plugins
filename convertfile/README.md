# Convertfile

Convertfile turns a file into the version you need. Drop a picture or a sound in the chat, or give its web address, and Convertfile converts it on its server and answers a download link; both files are deleted after a day. Up to 50 MB a file, no account needed. Ask what a format is and whether Convertfile opens or makes it. Ask how a conversion goes: what it keeps and what it loses, and the settings. Video and documents convert in the Convertfile app on your Mac, iPhone or iPad, where nothing is uploaded.

## What the plugin holds

- one MCP server, Convertfile, at https://mcp.convertfile.io/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - convertfile-conversions: Convert a picture, a sound or a text file with Convertfile, and answer what a file format is and how a conversion goes: what it keeps and loses, the settings and whether it is free. Use when the person wants a file converted, asks what a file format is, whether a file can be opened or converted, or how to turn one format into another.
  - convertfile-ebook: Explains making an EPUB ebook from a PDF, a scanned book, a Word file or a web page with Convertfile on iPhone, iPad or Mac, and reading it in Apple Books, on a Kindle or a Kobo. Use when the person asks how to convert a PDF to EPUB, make an ebook, read a PDF on a Kindle or Kobo, or turn Word into EPUB.
  - convertfile-keynote-pages: Explains converting Apple Keynote presentations and Pages documents: Keynote and Pages export to PDF, PowerPoint, Word, EPUB or HTML themselves, and Convertfile then turns the export into Markdown, text or images. Use when the person asks how to convert a Keynote or Pages file to PDF, PowerPoint, Word or HTML, or whether Convertfile opens .key or .pages files.
  - convertfile-onboarding: Starts a person on Convertfile: what the Mac, iPhone and iPad app converts (images, video, audio, PDF, Word, Excel, fonts) on the device with nothing uploaded, where to get it, what this connection converts on the server, and the first things to try. Use when the person first asks about Convertfile, a file converter for Mac or iPhone, or what it can do.
  - convertfile-pdf: Explains compressing a PDF and combining (merging) PDFs and pictures into one PDF with Convertfile on a Mac, iPhone or iPad, with nothing uploaded, plus PDF to Word and PDF pages to images. Use when the person asks how to make a PDF smaller, reduce PDF size for email, merge or combine PDFs, join pictures into one PDF, or convert a PDF to Word.
  - convertfile-pro: Explains what in Convertfile is free and what Convertfile Pro adds: images, audio, fonts, recipes and scans free, 10 videos and 10 documents free for life, then Pro, one purchase for Mac, iPhone and iPad; and the limits of this connection's server conversions. Use when the person asks what Convertfile costs, whether it is free, what Pro gives, or why a video, a document or a big file was refused.
  - convertfile-recipes: Explains Convertfile's recipes (a saved conversion with its options and a name, like "a photo under 2 MB"), Finder's Quick Action on the Mac, the share sheet and Files on iPhone and iPad, and Recent. Use when the person asks how to convert files from Finder with a right-click, batch convert the same way every time, convert from the share sheet, or save conversion settings.
  - convertfile-scan-to-pdf: Explains scanning paper into a searchable PDF with Convertfile: the document camera on iPhone and iPad, or the iPhone from a Mac, with the words read on the device (OCR) so they can be searched, selected and copied, and nothing uploaded. Use when the person asks how to scan a document to PDF, make a scan searchable, OCR a page, or scan with an iPhone to a Mac.
  - convertfile-transcribe: Explains turning a video or a voice memo into SRT subtitles or plain text with Convertfile, heard on the device in the person's language, with nothing uploaded. Use when the person asks how to transcribe a video or an audio recording, make subtitles or an SRT file, or get the text of a voice memo on a Mac or iPhone.

## Install

In Claude, add Convertfile from the directory. In Claude Code:

```
/plugin install convertfile --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.convertfile.io/mcp only when you ask for something Convertfile does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://convertfile.io
- Privacy policy: https://convertfile.io/privacy
- Terms: https://convertfile.io/terms
- Support: https://convertfile.io/contact

By system operator (System Operator LLC). MIT license.
