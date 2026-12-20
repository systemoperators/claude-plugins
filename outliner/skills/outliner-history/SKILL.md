---
name: outliner-history
description: "Explains how Outliner keeps every change to Apple Notes, Reminders, Calendar and Contacts: History in the app shows what changed and who changed it, a note's versions line by line, undo, trying a change first, what asks first, and what can never be taken back. Use when the person asks to see an older version of a note, undo a change Outliner or an assistant made, restore a deleted note, or whether Outliner can break their notes."
---

# Every change in Outliner, and undo

## In the app

- History, in the window's toolbar, shows what changed in the panel in front and who changed it.
- Outliner keeps every version of a note from the day it is installed, and History shows them line by line and takes a change back. A note's versions line by line are part of Outliner Pro.
- A deleted note goes to Notes' Recently Deleted, where it stays for about 30 days. A sent message cannot be taken back.

## What Outliner leaves alone

- It never opens or writes a locked note.
- Pictures, tables and drawings stay as Apple Notes keeps them. A change that would drop one is refused, and nothing is written.
- It changes things only when asked, or when an assistant asks in the ways allowed in Settings › AI.

## Through this connection

- Every change can show what it would do first with dry_run.
- list_outliner_history lists what Outliner changed, newest first, with who changed it and which can be undone; undo_outliner_change takes one back.
- list_apple_note_versions lists a note's earlier versions and restore_apple_note_version puts one back whole. Reminders, events and contacts have their own versions tools (outliner-reminders, outliner-calendar, outliner-contacts).
- A delete, a send or a share asks first (outliner-onboarding says how).
