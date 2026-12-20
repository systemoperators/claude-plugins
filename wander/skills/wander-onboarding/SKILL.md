---
name: wander-onboarding
description: "Starts a person on Wander: what the Mac, iPhone and iPad app and wander.md do, where to get them, then the vaults this connection can see and how writes and undo work. Use when the person first asks about Wander, a markdown notes app, or their notes, or when no vault is known yet."
---

# Start using Wander

Wander is a markdown editor for folders of notes. The notes are plain .md files in a folder the person owns: an iCloud Drive folder, a Dropbox folder, a git repo or an Obsidian vault. The app runs with no account. Wander Cloud, an optional account, puts a vault on wander.md, on the web and in assistants like this one.

## The apps

- Wander, on Mac and iPhone: markdown editor for folders of notes.
  - Mac: the Mac App Store, https://apps.apple.com/app/id6791206855?platform=mac&pt=128232389&ct=wander-plugin
  - iPhone: the App Store, https://apps.apple.com/app/id6791206855?pt=128232389&ct=wander-plugin
  - Site: https://wander.md/?ref=wander-plugin
  - Free and Pro: https://wander.md/pricing

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## What this connection sees

This connection reads and writes only Wander Cloud vaults, the ones the person picked when they connected. A vault that lives only on their Mac or in iCloud Drive is not here until they turn Wander Cloud on for it in the app (wander-sync says how).

On first use, call list_folder without a path. If none are visible, say why (the vault is not on Wander Cloud yet) and offer to create one. Once the person agrees, use create_vault; do not create one merely because the list is empty. If several vaults are visible and the destination is unclear, ask which one.

Every write is a new version that can be undone in Wander's history, with the assistant recorded as the author. restore_version brings back an old version, a deleted note too.

When they connected, the person chose whether this connection may only read or also write, and whether it may publish notes to the web. If a tool says a permission is off, tell them they can connect Wander again and allow it.

Publishing a note, taking it off the web and moving it to the trash ask first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

## First things to try

- "What did I write about …?" finds and reads notes.
- "Save a summary of this chat as a note" writes one into a vault.
- "What changed in my notes this week?" reads the history.

Explain only what the person needs next. wander-notes covers reading and editing; wander-sync, wander-history, wander-obsidian, wander-import, wander-markdown and wander-pro answer questions about the app.
