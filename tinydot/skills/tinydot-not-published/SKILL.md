---
name: tinydot-not-published
description: "Explains what in a tinydot folder is never put on the web: dotfiles and dotfolders (.obsidian, .trash, .git), drafts with draft: true, and system files like settings.json and _redirects; and that hiding a file is not encryption. Use when the person asks whether a file in their tinydot folder is public, how to keep a page private while writing it, or whether their .obsidian or .git folder is published."
---

# What tinydot does not publish

Everything in the folder is on the web, except these. They are not listed and cannot be fetched by address.

- Dotfiles and dotfolders, at any depth: `.obsidian/`, `.trash/`, `.git/`, `.claude/`, `.vscode/`, `.DS_Store`. The exception is `.well-known/`, public by design.
- Drafts: a file with `draft: true` in its front matter is hidden from the site, RSS, search and the sitemap until that line goes. Through this connection a new page is a draft until it is published.
- System files that build the site rather than show it: `logo.png`, `favicon.ico`, `settings.json`, `theme.json`, `style.css` and `_redirects`. An `index.md` is its folder's page, not an entry in it.

Hiding is not encryption. Any other file in a published folder is served to anyone with its address unless the whole site is private (tinydot-private). Something that must not leave their computer stays out of the folder.
