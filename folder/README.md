# Folder

Folder is a new place for your files, on the web at folder.dev and in Finder and the Files app. Save a summary of a chat, a plan or a file you upload, then find, read and edit it in any later chat. It starts empty: it does not read your computer, Google Drive or Dropbox.

Every change is a new version in the file's history, so any of it can be put back. Make a share link for any file; Claude asks you before a link reaches anyone. Nothing is deleted or moved.

Sign in with Apple or Google and choose which folders Claude can use, and whether it may change them. New to Folder? Start without an account: a folder for 24 hours, kept any time with Apple or Google.

## What the plugin holds

- one MCP server, Folder, at https://mcp.folder.dev/mcp over streamable HTTP. Connecting opens Folder's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - folder-artifacts: Publish a page you wrote to Folder as an artifact, share it, read the notes people leave on it, and change it with a new version. Use when the person asks to publish, keep or share a page you made, or asks what people said about one.
  - folder-claude-code: Explains undoing what Claude Code did to a project: Folder for Mac copies a folder before each Claude Code session and lists every file the session changed, added or deleted, to put back; what Claude Code's own checkpoints and /rewind bring back and what they miss; and the two hook lines Folder adds to .claude/settings.json. Use when the person asks how to undo an agent's changes, restore files Claude Code deleted, how /rewind or checkpoints work, or what Folder's hooks do.
  - folder-cloudflare: Explains keeping Folder folders in the person's own Cloudflare R2 buckets: what R2 is, connecting buckets so each shows as a folder in Finder, the Files app and folder.dev, the small folder-* workers Folder adds, who bills the storage, and removing Folder from the account. Use when the person asks about Cloudflare R2, using their own R2 or S3-compatible bucket as a folder on a Mac, where their files are stored, or what their own storage costs.
  - folder-files: Find, read, save and edit files in Folder, bring in a file from a link or the computer, see a file's history and put a version back. Use when the person asks about one of their files, or asks to save, change or undo a change to one.
  - folder-on-this-mac: Explains Folder for Mac's folders On This Mac: a folder that stays on the Mac with no account, Ignore that keeps node_modules, DerivedData and other build folders out of Dropbox, iCloud Drive and Time Machine, a copy before each agent session, and Back Up This Folder on a schedule. Use when the person asks how to stop node_modules syncing to Dropbox or iCloud Drive, keep build folders out of Time Machine, or back up a project folder from their Mac.
  - folder-onboarding: Start with Folder: what the Mac, iPhone and iPad apps and folder.dev do and where to get them, then the folders this connection reaches, reading or changing, connecting again, guest folders, and undo. Use when the person first uses Folder here, asks what Folder is, a cloud storage folder for Finder, or what it can reach or do, or no folder is listed.
  - folder-pro: Explains what in Folder is free and what Folder Pro adds: the apps and 5 GB on Folder free, Pro with 200 GB, their own domains and sharing with anyone at their company, folders in their own Cloudflare billed by Cloudflare, and what this connection answers when Pro is needed. Use when the person asks what Folder costs, whether it is free, what Pro gives, how much space they have, or why their own domain was refused.
  - folder-selling: Sell or give away files and folders from Folder: connect Stripe, what can be sold, prices, free downloads and emails, previews, changes, and how a product did. Use when the person asks to sell or give away something they made, to set up payments, or how a product sold.
  - folder-sharing: Share a file or a folder from Folder with a link: anyone with the link, a password, anyone, an end date; stop a link; and where company sharing and invites are set. Use when the person asks for a link someone else can open, or asks to stop one.
  - folder-switching: Helps someone move files to Folder from Dropbox or iCloud Drive: how Folder compares on a Mac with Dropbox, Google Drive, iCloud Drive, Proton Drive and OneDrive, what fills iCloud storage and Apple's own ways to free it, and the steps to move folders across. Use when the person asks for a Dropbox alternative, says their iCloud storage is full, or wants to move files out of Dropbox or iCloud Drive.
  - folder-websites: Put a folder from Folder online as a website, at a free name on folder.dev or at a domain the person owns, and take it down. Use when the person asks to put a site, a portfolio or a folder of pages on the web, or to take one down.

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
