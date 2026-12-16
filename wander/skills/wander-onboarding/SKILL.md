---
name: wander-onboarding
description: "Starts a person on Wander: lists the vaults this connection can see, offers a new vault when there is none, and says how writes and undo work. Use when the person first asks about Wander or their notes, or when no vault is known yet."
---

# Start using Wander

On first use, call list_folder without a path. It lists only the vaults the person chose when they connected Wander. Do not assume access to any other vault or account.

If none are visible, offer to create a vault. Once the person agrees, use create_vault; do not create one merely because the list is empty. If several vaults are visible and the intended destination is unclear, ask which one to use.

Say that every write is a new version that can be undone in Wander's history. Note edits take effect directly, with the assistant recorded as the author; there is no pending suggestion to accept. For notes, restore_version can bring back an old version, including a deleted note; use the write result's undo details.

When they connected, the person chose whether this connection may only read or may also write, and whether it may publish notes to the web (off unless they turned it on). If a tool says a permission is off, tell them they can connect Wander again and allow it.

Publishing a note, taking it off the web and moving it to the trash ask first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

Explain only what is needed for the person's next task. Follow wander-notes for reading, editing, attachments, sharing and deletion. Preserve the complete paths returned by list_folder.
