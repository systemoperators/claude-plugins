---
name: altoindex-troubleshooting
description: "Fixes common Alto Index problems: how it gets access without Full Disk Access, a source that says the folder is wrong, a source that stopped syncing, sync that seems stuck, missing Apple Notes, Screenshots that cannot be read, and a purchase that still shows a price. Use when the person says Alto Index is not syncing, notes or messages are missing from the export, or it asks for a folder or Photos access."
---
# Alto Index troubleshooting

## How it gets access

Alto Index never asks for Full Disk Access. Connecting a source asks the person to pick the one folder that app keeps its data in; the folder panel opens right at it. It reads that folder and never changes anything in it. Screenshots asks for Photos access instead, because most originals live in iCloud. It needs macOS 15 or later.

## Fixes

- A source says the folder is wrong: the folder picked does not hold that source's data. Pick the folder the panel opens at, or press Cmd+Shift+G and paste the path.
- A source stopped syncing after an update or a move: open its card, disconnect it and connect it again, picking the folder it suggests. Files already exported stay.
- Sync seems stuck: Sync Now on the source's card, and look in the alto-index folder for new files. If a source's files look wrong, Full Resync removes only the files Alto Index wrote and exports that source again.
- Notes missing: open Apple Notes and wait for every note to download from iCloud, check the notes are ticked in the source's card, then Sync Now. Locked notes are never exported.
- Screenshots cannot be read: System Settings › Privacy & Security › Photos, turn on Alto Index.
- A source still shows a price after buying: Settings, restore purchases.

## Still stuck

Report it from the app (the heart in the bottom bar, then report an issue), which attaches the version and connected sources. Or email altoindex@tinysend.com with the macOS version, the Alto Index version and what happened.
