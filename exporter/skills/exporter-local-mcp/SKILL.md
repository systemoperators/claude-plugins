---
name: exporter-local-mcp
description: "Explains the MCP server inside Exporter for Mac: it serves the exported Apple Notes, Messages, Contacts, Mail, Bear, Documents and the other export folders to Claude Code, Claude Desktop, Cursor and VS Code on that Mac, read-only, on localhost port 8744, with six tools. Use when the person asks how to connect Claude Desktop, Claude Code, Cursor or VS Code to their Apple Notes or other exports, or why a source is missing from it."
---

# Exporter's local MCP server

Exporter for Mac runs an MCP server inside the app. It serves the export folders to MCP clients on that Mac only, read-only. It is separate from this connection, which reads Linear and Notion through Exporter Cloud.

## Start it

1. Export at least one app as Markdown; the server reads Markdown only.
2. On the MCP Server card in Exporter, press Start. The card shows `localhost:8744` and a Connect row.
3. Press the card's button for the client. Claude Code copies the `claude mcp add` command. Claude Desktop copies an entry to paste under Settings › Developer › Edit Config. Cursor or VS Code open with the server ready to install.

It answers while Exporter runs, window open or closed, and stops when Exporter quits. Every export folder is served under its own folder's name, like `notes` or `messages`. With Allow Access… under On Your iPhone, the Markdown files of Exporter for iPhone are served too.

## The six tools

`list_sources` first, for the source names; then `search_files`, `read_file`, `list_files`, `list_changes` and `get_metadata`. Apple Notes, Contacts and Messages are ranked over the app's index, so a name finds the conversation.

## When something is missing

- A source is missing: it sits outside the export folders, was exported as HTML only, appeared after the server started (press Stop and Start), or is past the free allowance.
- "No exported notes found": press Sync Now on a card, then Start.
- An error on Start: another program uses port 8744. Quit it and start again.

What a tool returns becomes part of the conversation and goes to the model, like anything pasted. The setup in full: https://exporter.dev/docs/mcp#start-it
