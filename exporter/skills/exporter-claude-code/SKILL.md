---
name: exporter-claude-code
description: "Explains keeping Claude Code sessions with Exporter for Mac: every session as a Markdown note per project, the original log beside it, updated while a session runs, before Claude Code deletes its logs after thirty days. Use when the person asks to export, save, back up or search Claude Code sessions or chat history, or keep them in Obsidian."
---

# Claude Code sessions as Markdown with Exporter

Claude Code writes a log per session under `~/.claude/projects` and deletes it thirty days after its last line, with no export of its own. Exporter for Mac turns every session into a Markdown note and can keep the original log too.

## Set it up

1. Press Connect beside Claude Code on Exporter's home, then Open Claude Code Folder, and Select This Folder (the `.claude` folder the panel opens in). Exporter reads its `projects` folder and nothing else.
2. Choose where the files go and press Use This Folder. Saves To picks the format: Markdown, the original, or both.
3. Tick the sessions and press Sync Now. A running session rewrites its note as the log grows.

## What it writes

- One note per session in a folder per project, named by its start time and title (the `/rename` name, else Claude Code's title, else the first prompt).
- Front matter: project, working folder, branch, model, start and end, turns, prompts, tools, tokens, and the files the session edited.
- A paragraph per turn with its time; tool calls as fences, edits as diffs, pasted images as embeds. Thinking and tool results stay out.
- The original log in `originals/`.

A session Claude Code deleted keeps its files. Full Resync removes the files Exporter wrote and cannot bring those sessions back, so back up the export folder before ever pressing it. The 50 most recent sessions are free (exporter-pricing). More: https://exporter.dev/docs/claude-code.
