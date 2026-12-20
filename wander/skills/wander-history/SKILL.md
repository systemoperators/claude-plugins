---
name: wander-history
description: "Explains Wander's version history: every save of a note is kept, compared and restored, named versions, history across devices, and vaults that are git repos. Use when the person asks how to see an older version of a note, undo a change, restore a deleted note, or how Wander works with git."
---

# Version history in Wander

Wander keeps a version of a note each time it changes, with no account and no git knowledge. It is part of a vault. A plain folder keeps no history until it is made a vault: the chip at the bottom of the sidebar, or Settings ▸ the folder's name ▸ Sync ▸ Vault. Versions live in the vault's hidden .wander folder, which sync services skip.

## In the app

- The History panel is the clock tab in the right panel: File for the open note, Folder for the whole vault, newest first.
- Click a version to see what was added and removed, right in the editor.
- Each entry says who made it: the person, an edit that came from a sync or another app, or an agent.
- Restore puts a note back. The restore is itself a new version, so nothing is lost. One note can be restored from a whole-vault entry without touching the rest.
- A version can be named with the pencil beside it, like "before the rewrite".

## On other devices

History stays on the device that wrote it. To share it, the person picks a way in Settings ▸ the folder's name ▸ Sync ▸ Sync. Folder: each device writes its history inside the vault and their own sync carries it, with no account. Or Wander Cloud.

## Git

A vault that is already a git repo keeps its branches, refs and index untouched. Their commits join Wander's timeline with their real authors; rolling back branches stays git's job.

## Through this connection

For a Wander Cloud vault, list_versions lists the changes and restore_version puts one back, a deleted note too. A free account shows the last month; older versions are kept on the server and Pro shows them (wander-pro).
