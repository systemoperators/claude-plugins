# Convertfile

Convert a picture or a sound file with Claude, and learn how any conversion goes in the Convertfile app on your Mac, iPhone or iPad.

Try asking:
• Convert this photo to a JPG.
• What do I lose converting HEIC to JPG?
• Can Convertfile open an MKV video?

Claude converts pictures, sound and text on Convertfile's server and gives you a download link. Both files are deleted after a day.

Conversions here are free. In the app, images, audio and fonts are free, and after 10 videos and 10 documents you need Convertfile Pro, a single payment.

You need no account. Ask Claude to convert a file, then drop it on the page it gives you or share its web address. Video and documents convert in the free Convertfile app.

## What the plugin holds

- one MCP server, Convertfile, at https://mcp.convertfile.io/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - convertfile-conversions: File converter: image converter (HEIC to JPG, WebP to PNG) and audio converter (MP3 to WAV, M4A, FLAC) on Convertfile's server, text files too. Also what a file format is and how a conversion goes (what it keeps and loses, the settings, whether it is free). Use when the person wants a file converted, asks what a file format is, whether a file can be opened or converted, or how to turn one format into another.
  - convertfile-ebook: EPUB ebooks made with Convertfile on iPhone, iPad or Mac from a PDF, a scanned book, a Word file or a web page, and read in Apple Books, on a Kindle or a Kobo. Use when the person asks how to convert a PDF to EPUB, make an ebook, read a PDF on a Kindle or Kobo, or turn Word into EPUB.
  - convertfile-keynote-pages: Apple Keynote presentations and Pages documents converted: Keynote and Pages export to PDF, PowerPoint, Word, EPUB or HTML themselves, and Convertfile then turns the export into Markdown, text or images. Use when the person asks how to convert a Keynote or Pages file to PDF, PowerPoint, Word or HTML, or whether Convertfile opens .key or .pages files.
  - convertfile-onboarding: Video converter, PDF converter and image converter for Mac, iPhone and iPad. Convertfile for someone new: what the app converts on the device with nothing uploaded (images, video, audio, PDF, Word, Excel, fonts) and where to get it. Also what Convertfile's tools convert on its server, and the first things to try. Use when the person first asks about Convertfile, a file converter for Mac or iPhone, or what it can do.
  - convertfile-pdf: PDF converter and compressor in the Convertfile app: PDF to Word, PDF to JPG, compress and merge PDFs, nothing uploaded. On a Mac, iPhone or iPad: a smaller PDF, PDFs and pictures combined into one, and PDF pages to images. Use when the person asks how to make a PDF smaller, reduce PDF size for email, merge or combine PDFs, join pictures into one PDF, or convert a PDF to Word.
  - convertfile-pro: Convertfile free and Convertfile Pro: images, audio, fonts, recipes and scans free, 10 videos and 10 documents free for life, then Pro, one purchase for Mac, iPhone and iPad; and the limits of conversions on Convertfile's server. Use when the person asks what Convertfile costs, whether it is free, what Pro gives, or why a video, a document or a big file was refused.
  - convertfile-recipes: Convertfile's recipes (a saved conversion with its options and a name, like "a photo under 2 MB"), Finder's Quick Action on the Mac, the share sheet and Files on iPhone and iPad, and Recent. Use when the person asks how to convert files from Finder with a right-click, batch convert the same way every time, convert from the share sheet, or save conversion settings.
  - convertfile-scan-to-pdf: Document scanner in the Convertfile app: paper to a searchable PDF with the iPhone or iPad camera, or the iPhone from a Mac. The words are read on the device (OCR) so they can be searched and copied, and nothing is uploaded. Use when the person asks how to scan a document to PDF, make a scan searchable, OCR a page, or scan with an iPhone to a Mac.
  - convertfile-transcribe: A video or a voice memo turned into SRT subtitles or plain text with Convertfile, heard on the device in the person's language, with nothing uploaded. Use when the person asks how to transcribe a video or an audio recording, make subtitles or an SRT file, or get the text of a voice memo on a Mac or iPhone.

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
