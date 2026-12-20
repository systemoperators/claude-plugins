---
name: altoindex-claude-desktop
description: "Sets up Claude Desktop with Alto Index: the app's own MCP server on the Mac and its Claude Desktop extension, any MCP client through localhost, or the filesystem server pointed at the alto-index folder, with the fixes when no tools show. Use when the person asks how to connect Claude Desktop, Cursor or another MCP client to their Apple Notes, Mail, Messages, Calendar or Reminders, or asks about the Alto Index MCP server or extension."
---
# Alto Index in Claude Desktop

Alto Index has a built-in MCP server that runs on the Mac and reads only the export folder. Nothing is uploaded.

## The extension (the easy way)

1. In Alto Index, open the Integrations tab and press start on MCP Server. It runs on `http://localhost:8743/mcp`.
2. Download the extension from altoindex.com/extension/altoindex-extension.mcpb.
3. In Claude Desktop, Settings › Extensions, press Install Extension and pick the file.

Its six tools only read: list, search, read, get_metadata, get_recent and get_stats. The tools stop answering when Alto Index quits.

## Another MCP client

Any client that speaks streamable HTTP can use the same address: `{ "mcpServers": { "altoindex": { "url": "http://localhost:8743/mcp" } } }`. The app writes this for them: Integrations tab, copy config.

## Without the app's server

Claude Desktop's filesystem server can read the folder instead: add `@modelcontextprotocol/server-filesystem` with the full path of the alto-index folder to `~/Library/Application Support/Claude/claude_desktop_config.json`, then quit and reopen Claude Desktop.

## When it does not work

- No Alto Index tools: check the dot next to MCP Server is green, reinstall the extension, restart Claude Desktop.
- The server will not start: something else may hold port 8743; restart Alto Index.
- The tools find nothing: sync at least one source first, and check the export folder in settings.
- The filesystem server shows nothing: the path in the config must match the alto-index folder, written in full without `~`, and the JSON must have no trailing commas.
