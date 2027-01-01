# Folder

Keep files from your chats in Folder, then find, read and edit them in any later chat. They show in Finder, the Files app and at folder.dev. Folder starts empty and does not read your computer.

Try asking:
• What does my plan.md say about the launch?
• Can you save a summary of this chat in my notes folder?
• Where is the invoice from September?

Claude can also put back an old version, publish a page, make a share link, publish a website or sell a file. A page is online once published. It asks before it shares, publishes a website, sells or takes anything down, and never deletes a file.

Folder is free to start. Folder Pro, a subscription, adds more space and your own domain.

Connect Folder in Claude and sign in with Apple or Google, or choose Try Without an Account for a folder that lasts 24 hours. Then tick the folders Claude may use.

## What the plugin holds

- one MCP server, Folder, at https://mcp.folder.dev/mcp over streamable HTTP. Connecting opens Folder's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - folder-artifacts: Pages on Folder (artifacts): publishing one you wrote, sharing it, reading the notes people leave on it, and changing it with a new version. Use when the person asks to publish, keep or share a page you made, or asks what people said about one.
  - folder-claude-code: Undoing what Claude Code did to a project, with Folder for Mac: a copy of the folder before each session, every file the session changed, added or deleted ready to put back, what Claude Code's own checkpoints and /rewind miss, and the two hook lines Folder adds to .claude/settings.json. Use when the person asks how to undo an agent's changes, restore files Claude Code deleted, how /rewind or checkpoints work, or what Folder's hooks do.
  - folder-cloudflare: Folders in the person's own Cloudflare R2: what R2 is, buckets that show as folders in Finder, the Files app and folder.dev, the small folder-* workers Folder adds, who bills the storage, and removing Folder from the account. Use when the person asks about Cloudflare R2, using their own R2 or S3-compatible bucket as a folder on a Mac, where their files are stored, or what their own storage costs.
  - folder-continue: Continuing work in another assistant or a later chat: saving where the work stands (the goal, what is done, the decisions, what is next) as one file in Folder, and picking it up from there. Use when the person asks to save where we are, hand off, wrap up for later, continue in Claude Code, Codex, ChatGPT or another chat, or pick up what they were doing.
  - folder-files: Files in Folder: finding, reading, saving and editing them, bringing one in from a link or the computer, a file's history and putting a version back. Use when the person asks about one of their files, or asks to save, change or undo a change to one.
  - folder-memory: One place for the person's instructions, notes and skills that every assistant reads: how they like things done, what to remember about them and their work, and their own skills, kept as files in Folder. Use when the person asks to remember something for later or everywhere, to share memory or skills between assistants, or says they keep explaining the same thing.
  - folder-on-this-mac: Folders On This Mac in Folder for Mac: a folder that stays on the Mac with no account, Ignore to keep node_modules and other build folders out of Dropbox, iCloud Drive and Time Machine, a copy before each agent session, and backups on a schedule. Use when the person asks how to stop node_modules syncing to Dropbox or iCloud Drive, keep build folders out of Time Machine, or back up a project folder from their Mac.
  - folder-onboarding: Folder for someone new: what the Mac, iPhone and iPad apps and folder.dev do and where to get them, which folders Folder's tools reach, reading or changing, connecting again, guest folders, and undo. Use when the person first uses Folder here, asks what Folder is, a cloud storage folder for Finder, or what it can reach or do, or no folder is listed.
  - folder-pro: Folder's free plan and Folder Pro: the apps and 5 GB free; Pro adds 200 GB, their own domains and sharing with anyone at their company; folders in their own Cloudflare need no Pro and are billed by Cloudflare. Use when the person asks what Folder costs, whether it is free, what Pro gives, how much space they have, or why their own domain was refused.
  - folder-selling: Selling or giving away files and folders on Folder: connecting Stripe, what can be sold, prices, free downloads and emails, previews, changes, and how a product did. Use when the person asks to sell or give away something they made, to set up payments, or how a product sold.
  - folder-sharing: Share links in Folder: a link to a file or a folder for anyone with it, with a password or for everyone, an end date, stopping a link, and where company sharing and invites are set. Use when the person asks for a link someone else can open, or asks to stop one.
  - folder-switching: Moving files to Folder from Dropbox or iCloud Drive: how Folder compares on a Mac with Dropbox, Google Drive, iCloud Drive and the others, what fills iCloud storage and Apple's ways to free it, and the steps to move folders across. Use when the person asks for a Dropbox alternative, says their iCloud storage is full, or wants to move files out of Dropbox or iCloud Drive.
  - folder-websites: Websites from Folder: a folder online at a free name on folder.dev or at a domain the person owns, and taking one down. Use when the person asks to put a site, a portfolio or a folder of pages on the web, or to take one down.

## Install

In Claude, add Folder from the directory. In Claude Code:

```
/plugin install folder --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.folder.dev/mcp only when you ask for something Folder does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://folder.dev
- Privacy policy: https://folder.dev/privacy
- Terms: https://folder.dev/terms
- Support: https://folder.dev/about

By system operator (System Operator LLC). MIT license.
