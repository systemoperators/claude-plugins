---
name: outliner-install
description: "Explains how to install Outliner on a Mac and connect it to an assistant: the free download or one line in Terminal, letting it read Apple Notes first, Sync in the Background, then Settings › AI on the Mac, or the local connection for AI apps on the same Mac. Use when the person asks how to install or set up Outliner, which Macs it runs on, how to connect Apple Notes, Reminders or Calendar to an AI assistant, or how to add Outliner as an MCP server."
---

# Install Outliner and connect it

Outliner runs on macOS 27 and later, on Apple silicon. The app and the `outliner` command come in one download, free.

1. Install it: download it from https://outliner.app/download, or run one line in Terminal: `curl -fsSL https://outliner.app/install | sh`
2. Let it read the notes: open Outliner from Applications. It asks for Apple Notes first: press Choose Folder…, then Grant Access in the window macOS opens. macOS gives an app one folder at a time, so Outliner asks for the folder. Nothing else is asked until the notes are in.
3. Keep it up to date: on the last page, or later in Settings › General › This App, turn on Sync in the Background. Everything then stays current while Outliner is closed and after a restart.

## Connect an assistant

- In an assistant's app, its website or on iPhone: add Outliner from the assistant's connectors and sign in. Then in Outliner on the Mac, open Settings › AI, sign in with the same account and turn the assistant on. The Mac answers every call, and the notes and mail stay on it.
- An AI app on the same Mac that runs local tools (a coding assistant, Cursor): in Outliner, Settings › AI › Only on This Mac connects it, with no account. As an MCP server the command is `outliner mcp --stdio`; the app starts it when it needs it, and nothing listens on a port.

Any app can be turned off whenever they like, and Outliner forgets it. Every tool, by app, is listed on Outliner's site under MCP (outliner.app, the MCP page).

What is free and what needs Pro: outliner-pro.
