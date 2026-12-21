# Wander.md

Claude sees your vaults in Wander Cloud. Vaults on your Mac or in iCloud Drive stay on your devices.

Save what you make with Claude as a markdown note in your own vault: a plan, a summary, a draft. Say "save this to Wander" and it is there on wander.md, where you can read it, edit it and write new notes in the browser. You need no app for this: sign in with Apple or Google, or start as a guest.

Later, in any chat, search and read your notes, edit a section, add text or an image, and organize notes into folders. Every change is kept as a version you can look at and restore.

Publish a note as a page on the web when you want to share it. Publishing and deleting ask you first.

Use the Wander app for Mac, iPhone and iPad? Sign in with the same Apple Account and your Wander Cloud vaults are here too.

## What the plugin holds

- one MCP server, Wander.md, at https://mcp.wander.md/mcp over streamable HTTP. Connecting opens Wander.md's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - wander-history: Wander's version history: every save of a note kept, compared and restored, named versions, history across devices, and vaults that are git repos. Use when the person asks how to see an older version of a note, undo a change, restore a deleted note, or how Wander works with git.
  - wander-import: Apple Notes and Bear into Wander: every note as a markdown file, pictures and files included, and how Apple Notes differs from markdown in a folder. Use when the person asks to export Apple Notes to markdown, move from Apple Notes or Bear, or compares Apple Notes with Obsidian.
  - wander-markdown: Markdown, PDF and Typst in Wander: the markdown it reads and writes (wikilinks, embeds, Mermaid diagrams, math, BibTeX citations and more), markdown to PDF on a Mac, and Typst with a live preview. Use when the person asks what markdown Wander supports, how to export markdown to PDF, cite with BibTeX, draw a diagram, or write Typst.
  - wander-notes: Wander notes: searching, reading, creating, editing and organizing them, images and files in a vault, history and undo, and publishing or deleting a note when asked. Use when the person asks what they wrote, or asks to save, change, move, restore, publish or delete notes in Wander.
  - wander-obsidian: An Obsidian vault in Wander: it opens as it is, edits change only the lines touched, Obsidian markdown is kept as written, the vault on iPhone through iCloud Drive, and Obsidian notes published as a website. Use when the person mentions Obsidian, an Obsidian vault, Obsidian sync on iPhone, or publishing Obsidian notes.
  - wander-onboarding: Wander for someone new: what the Mac, iPhone and iPad app and wander.md do, where to get them, which vaults Wander's tools see, and how writes and undo work. Use when the person first asks about Wander, a markdown notes app, or their notes, or when no vault is known yet.
  - wander-pro: Wander's free plan and Wander Cloud Pro: the app, public vaults and one private vault with a month of history free; Pro adds every vault private, every version, sharing by username and agent tokens. Use when the person asks what Wander costs, whether it is free, what Pro gives, or why a private vault or an old version is refused.
  - wander-sync: Where Wander notes live and how they sync between Mac, iPhone and iPad: iCloud Drive, Dropbox, git, Syncthing or Wander Cloud, and what each gives. Use when the person asks how to sync notes, get the same vault on another device, use iCloud or Dropbox with Wander, or what Wander Cloud is.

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
