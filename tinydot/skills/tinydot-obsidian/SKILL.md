---
name: tinydot-obsidian
description: "An Obsidian vault published with tinydot: the tinydot folder opened as the vault, every saved note a page, wikilinks, backlinks, properties and embeds carried over, drafts kept private, and .obsidian and .trash never published. Use when the person asks how to publish Obsidian notes as a website, an Obsidian Publish alternative, or a digital garden from a markdown vault."
---

# Publish an Obsidian vault with tinydot

Obsidian keeps notes as plain markdown in a folder, and so does tinydot. The vault is the site: there is no copy to sync.

## Setup

1. Install the tinydot app on a Mac or iPhone and sign in. The site appears as a folder, `~/Library/CloudStorage/tinydot/your-site/`.
2. In Obsidian, Open folder as vault and choose that folder.

Write a note, save it, and it is on the web. A vault that lives elsewhere moves in by moving its contents into the tinydot folder; nothing about the files changes.

## What carries over

- `[[wikilinks]]`, resolved the same way, with backlinks on the published page.
- Properties: `title`, `date` and `tags` are used directly.
- Attachments, published beside the notes.
- Folders become paths; a folder's `index.md` is its page.
- `![[note]]` embeds publish as an inline block.

## Private notes

`draft: true` in a note's properties hides it from the site, RSS, search and the sitemap. `.obsidian/`, `.trash/` and anything starting with a dot is never published (tinydot-not-published).

An agent can read and write the vault folder directly; the changes show in Obsidian and on the site.
