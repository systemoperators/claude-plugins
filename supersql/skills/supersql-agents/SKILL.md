---
name: supersql-agents
description: "Explains how agents reach the person's own databases through the Supersql app on a Mac: Claude Code, Claude Desktop and Cursor through the app's local MCP server with read-only sessions and every change waiting for Touch ID, and Claude on the web running saved queries through the Mac. Use when the person asks how to let Claude Code or Cursor query their Postgres or database, about an MCP server for Postgres or PlanetScale, or why this connection cannot see their database."
---

# Agents on the person's own databases

This connection's tools read SQL, the Sample Shop and files added in the chat, and never take a database password. The person's own databases are reached through the Supersql app on their Mac, where the passwords stay in the Keychain.

## Agents on the Mac

Claude Code, Claude Desktop and Cursor query the person's databases through Supersql on that Mac.

- In the app: Settings › Agents, turn on Let Agents on This Mac Use Your Connections. The same pane has the command to paste into Claude Code, and the address for Claude Desktop and Cursor.
- What Agents Can Reach: each connection can be switched off for agents. The files open in the app are theirs to read too.
- Agents read through read-only sessions. A change they want waits for the person's Touch ID, after a dry run that counts and copies the rows it touches.

## Claude on the web and on the iPhone

In the app on a Mac, the person signs in with Apple, syncs a project, and turns on Reachable from Claude for the connections Claude may use. Claude, signed in to Supersql with the same account, then runs that project's saved queries through the Mac while it is awake. A change it wants waits for Touch ID on the Mac, and the passwords stay there.

Without an account, the app and the agents on the Mac work as before.
