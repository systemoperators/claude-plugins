---
name: convertfile-conversions
description: "Convert a picture, a sound or a text file with Convertfile, and answer what a file format is and how a conversion goes: what it keeps and loses, the settings and whether it is free. Use when the person wants a file converted, asks what a file format is, whether a file can be opened or converted, or how to turn one format into another."
---

# File formats and conversions with Convertfile

Use Convertfile when the person wants a file converted, asks what a file format is, or whether a file can be opened or converted. Use it too for how to convert one format into another, what a conversion keeps or loses, and whether it is free in Convertfile. General questions and writing do not need Convertfile.

start_conversion converts one file on Convertfile's server with no account. It takes pictures such as HEIC, PNG and WebP, sound such as MP3, WAV and FLAC, and web pages or Markdown into text. Give the file as `url` when it is on the web. A file the person attached in the chat goes as `file` where the chat can pass it. Where it cannot, give `file_name` alone. The answer is then a link where the person drops the file, and the curl line a terminal sends it with. get_conversion then says when it is ready and gives its download link. Up to 50 MB a file; both files are deleted after a day. Give the person the download link and say the file is deleted after a day.

search_file_formats says what a format is, whether Convertfile opens and makes it on the Mac and on the iPhone and iPad, and what it converts into. Given only a kind (image, video, audio, document, text, sheet, font), it lists that kind.

get_conversion_guide says how one conversion goes: the devices, what changes in the file, the settings, the steps in the app, the cost and the page on convertfile.io. When Convertfile cannot do a conversion, it says what the format can become instead.

Video, documents, spreadsheets and fonts convert in the Convertfile app, on the person's own device, where nothing is uploaded: say so, with the guide's steps, and never say such a file was converted. In the app, images, audio and fonts are free forever; 10 videos and 10 documents are free for life, then Convertfile Pro, one purchase, never a subscription.

send_feedback tells the person who makes Convertfile what was wrong or missing, such as a format it should open or a conversion that went wrong. Use it only when the person asks, or when a tool could not do what they asked. Never send the conversation.

## Available tools

| Read tool | Returns |
|---|---|
| search_file_formats | file formats whose name or extension match the words in any order, case or a typo (webp, .heic, Word, Keynote): each with its id, name, extensions, kind, whether Convertfile opens and makes it on the Mac and on the iPhone and iPad, what it keeps (transparency, animation, lossless), the formats it converts to, and its page on convertfile.io; every format of a kind when only kind is given; the closest names when nothing matches; at most 50 |
| get_conversion_guide | how Convertfile turns one format into another: whether it can, on the Mac and on the iPhone and iPad, what changes in the file (what is kept and what is lost), whether it is free or counts toward the 10 free videos or 10 free documents, the settings it offers, the steps in the app, and the pair's page on convertfile.io; when it cannot, what the first format can become instead |
| get_conversion | one conversion on Convertfile's server by the id start_conversion gave: waiting for its file, converting, done with its download link and file name, failed with the reason, or deleted after its day; and when its files are deleted |

| Write tool | What it does | Asks first |
|---|---|---|
| start_conversion | Start a conversion | No |
| send_feedback | Send feedback | No |
