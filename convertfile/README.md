# Convertfile

Convertfile turns a file into the version you need: a photo into a JPG or a PDF, a video into a smaller MP4, a Word file into a PDF, a WAV into an M4A. Drop a picture or a sound in the chat, or give its web address, and Convertfile converts it on its server and answers a download link; both files are deleted after a day. Up to 50 MB a file, no account needed. Ask what a format is and whether Convertfile opens or makes it. Ask how a conversion goes: what it keeps and what it loses, the settings, and whether it is free. Video and documents convert in the Convertfile app on your Mac, iPhone or iPad, where nothing is uploaded: 10 of each are free, then one purchase.

## What the plugin holds

- one MCP server, Convertfile, at https://mcp.convertfile.io/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - convertfile-conversions: Convert a picture, a sound or a text file with Convertfile, and answer what a file format is and how a conversion goes: what it keeps and loses, the settings and whether it is free. Use when the person wants a file converted, asks what a file format is, whether a file can be opened or converted, or how to turn one format into another.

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
