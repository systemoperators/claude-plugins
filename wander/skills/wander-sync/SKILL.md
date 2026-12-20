---
name: wander-sync
description: "Explains where Wander notes can live and how they sync between Mac, iPhone and iPad: iCloud Drive, Dropbox, git, Syncthing, or Wander Cloud, and what each choice gives. Use when the person asks how to sync notes, get the same vault on another device, use iCloud or Dropbox with Wander, or what Wander Cloud is."
---

# Where Wander notes live and how they sync

A vault is a folder of .md files, so any folder that syncs is a synced vault. Wander edits the files; the person's sync moves them. Wander Cloud is optional and off until they turn it on for a vault, and their files stay in their folder either way.

## The choices

- iCloud Drive › Wander: what Start Writing makes. The same notes on Mac, iPhone and iPad, nothing to set up.
- A folder of their own in iCloud Drive, Dropbox, Syncthing or a git repo: open it once on each device (Open a Folder…). Their sync moves the notes; a git repo is committed and pushed by them.
- On My iPhone: this device only, and gone if Wander is deleted.
- Wander Cloud: an account (Sign in with Apple). The vault is then also on wander.md in the browser, in assistants through this connection, and shareable with people. Two offline edits to one note are merged by paragraph.

Every choice is plain .md files, and Wander Cloud works on top of any of them: a vault can sync through iCloud Drive and Wander Cloud at once.

## Steps they take in the app

- Same folder on two devices: make a folder in iCloud Drive in Finder, open it in Wander (File ▸ Open Folder…), and open the same folder on the other device from the vault picker.
- Versions and search: make the folder a vault, Settings ▸ the folder's name ▸ Sync ▸ Vault. It adds a hidden .wander folder.
- One history on every device without an account: Settings ▸ the folder's name ▸ Sync ▸ Sync to Folder.
- Wander Cloud: sign in (Settings ▸ Cloud on a Mac, Settings ▸ Sync ▸ Cloud on an iPhone or iPad), pick a username (their address, wander.md/name), then set the vault's Sync to Wander Cloud. On a new device, Open from Wander Cloud… brings a vault back.
- Turning Wander Cloud off: set the vault's Sync back to This device only. The server copy goes about 30 days later; the folder is untouched.

## Good to know

- Wander Cloud has no end-to-end encryption: the server reads synced notes to show them in a browser, search them and serve published pages. A vault that must stay unreadable by anyone else should stay off the cloud.
- In a Dropbox vault on iPhone and iPad, Wander keeps its .wander folder on the device, so versions and comments stay on that device.
- Settings ▸ Cloud ▸ Export Everything saves every synced vault as one zip.

What is free and what needs Pro: wander-pro.
