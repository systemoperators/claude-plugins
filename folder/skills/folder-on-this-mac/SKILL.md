---
name: folder-on-this-mac
description: "Explains Folder for Mac's folders On This Mac: a folder that stays on the Mac with no account, Ignore that keeps node_modules, DerivedData and other build folders out of Dropbox, iCloud Drive and Time Machine, a copy before each agent session, and Back Up This Folder on a schedule. Use when the person asks how to stop node_modules syncing to Dropbox or iCloud Drive, keep build folders out of Time Machine, or back up a project folder from their Mac."
---

# Folders on This Mac

Folder for Mac can add a folder that stays where it is: no account, nothing uploaded. On the first screen, or File › Add a Folder… (⌘N), they choose On This Mac and pick any folder. A folder inside Dropbox or iCloud Drive is fine, and is the usual case. Its window lists the files like Finder's list view, and History lists each agent session and each backup.

It stays on that Mac: it is not in the Files app or on folder.dev, and this connection cannot reach it.

## Ignore build folders

In the Add sheet and in Folder Settings, Ignore lists the folders inside this one that Dropbox, iCloud Drive, Time Machine and the backup skip, each with its own switch.

- Build output, downloaded packages and caches Folder finds (`node_modules`, `DerivedData`, `.next` and the like) are ignored from the start. Ignore a Folder… adds any other.
- Ignore New Build Folders as They Appear marks new ones as they show up. It is on unless they turn it off.
- An ignored folder stays on the Mac; nothing is moved or deleted. Folder only marks it, so Dropbox, Time Machine and iCloud Drive skip it. A `.git` folder is never marked, and turning a switch off removes the marks.

## A copy before each agent session

Keep a Copy Before Each Agent Session: before Claude Code changes files in the folder, Folder keeps a copy, and History shows what each session changed, with any file restorable for 30 days. folder-claude-code says how.

## Back up the folder

Back Up This Folder copies it one way into a folder on Folder or in their own Cloudflare (To). When picks how often: every 15 minutes, every hour, every day at a time they pick, when files change, or after each agent session.

- Only what changed is sent, and ignored folders are not sent.
- A file deleted on the Mac stays in the backup.
- It runs while Folder is open, in a window or the menu bar. A run missed while the Mac slept or Folder was closed happens as soon as it can. Back Up Now in the window's toolbar runs one at once.

A backup in a folder on Folder can be read here like any other folder, once they tick that folder when they connect.
