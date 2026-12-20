---
name: wander-obsidian
description: "Explains using an Obsidian vault in Wander: it opens as it is, edits change only the lines touched, Obsidian markdown (wikilinks, embeds, callouts, tags, math) is kept as written, the vault on iPhone through iCloud Drive, and publishing Obsidian notes as a website. Use when the person mentions Obsidian, an Obsidian vault, Obsidian sync on iPhone, or publishing Obsidian notes."
---

# Wander with an Obsidian vault

An Obsidian vault is a folder of markdown, and Wander opens it as it is (File ▸ Open Folder…, ⌘O). A folder with an .obsidian folder opens as a vault. The person can edit in Wander, go back to Obsidian, and a diff shows only what they changed.

## What stays as written

- Opening writes nothing: a note's bytes stay the same until it is edited, and a save changes only the lines edited.
- Kept: `[[links]]` with aliases and headings, `![[embeds|300]]`, tags and nested tags, frontmatter, callouts (folded and nested too), `==highlights==`, `%%comments%%`, `$math$` and `$$` blocks, `^block` ids, tasks, `*` and `-` bullets, lists indented with tabs.
- Two differences: Return starts a new paragraph after a blank line, where Obsidian writes a single newline; and the vault gets a hidden .wander folder (people with git add `.wander/` to `.gitignore`).

## The vault on iPhone

Keep the vault folder in iCloud Drive (or Dropbox) and open it in Wander on the Mac and on the iPhone, from the vault picker. The folder sync they have moves the notes, and Obsidian keeps reading the same files.

## Publish Obsidian notes as a website

Open the vault in Wander, turn on Wander Cloud for it, and make the vault or a note public: each note gets its own page at wander.md/username, with no separate publish step. Making it private again takes it down. Public vaults are free.

## In this connection

Once the vault is on Wander Cloud, this connection reads and edits its notes like any other (wander-notes). Keep Obsidian's syntax as written: edit the smallest section, never rewrite a note to change one line.
