# Wander.md

Claude and Claude see your vaults in Wander Cloud. Vaults on your Mac or in iCloud Drive stay on your devices.

Save what you make with Claude as a markdown note in your own vault: a plan, a summary, a draft. Say "save this to Wander" and it is there on wander.md, where you can read it, edit it and write new notes in the browser. There is no app to install. Sign in with Apple or Google, or try it for a day without an account.

Later, in any chat, search and read your notes, edit a section, add text or an image, and organize notes into folders. Every change is kept as a version you can look at and restore.

Publish a note as a page on the web when you want to share it. Publishing and deleting ask you first.

Free with one private vault and 5 GB. Use the Wander app for Mac, iPhone and iPad? Sign in with the same Apple Account and your Wander Cloud vaults are here too.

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
