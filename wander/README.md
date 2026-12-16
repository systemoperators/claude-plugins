# Wander.md

Use your Wander notes in Claude. Search and read notes, summarize what you've written, and save conversations as new notes. Edit a section, append text, add images from a URL or an uploaded file, and organize notes into folders.

View your note history, see what changed and who changed it, and restore earlier versions. Changes save directly to Wander as new versions you can undo. Publish notes to the web when you want to share them. Publishing and deletion require your approval.

Connect your Wander account and choose which vaults Claude can access.

## What the plugin holds

- one MCP server, Wander.md, at https://mcp.wander.md/mcp over streamable HTTP. Connecting opens Wander.md's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - wander-notes: Searches, reads, creates, edits and organizes Wander notes, keeps images and files in a vault, shows history, undoes changes, and publishes or deletes a note when asked. Use when the person asks what they wrote, or asks to save, change, move, restore, publish or delete notes in Wander.
  - wander-onboarding: Starts a person on Wander: lists the vaults this connection can see, offers a new vault when there is none, and says how writes and undo work. Use when the person first asks about Wander or their notes, or when no vault is known yet.

## Install

In Claude, add Wander.md from the directory. In Claude Code:

```
/plugin install wander-md --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.wander.md/mcp only when you ask for something Wander.md does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://wander.md
- Privacy policy: https://wander.md/privacy
- Terms: https://wander.md/terms
- Support: https://wander.md/contact

By system operator (System Operator LLC). MIT license.
