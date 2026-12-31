# Bookshelf

Ask Claude about your own books: Kindle, Apple Books, your highlights and your Goodreads shelves.

Try asking:
- What do my books say about why cities stop building?
- What did I highlight in Middlemarch?
- I am on chapter 9. Who is Dorothea again?

Claude only reads your books here. It cannot change or delete anything.

You can start with three free classics and no account. For your own books, get the Borges app for Mac and sign in with the same account in Claude.

## What you need

You can start with three free classics and no account. For your own books, get the Borges app for Mac at https://borges.ai/download and sign in with the same account you use here. Books you bought on Kindle are downloaded in Safari with the app. Claude can open the text of a book once Borges has saved it to your account.

## What the plugin holds

- the Bookshelf connector at https://mcp.borges.ai/mcp. Your own books open after you sign in on Borges's own page. The plugin carries no key or password
- eight skills: first use, ask your books, summaries, explain a passage, read along without spoilers, compare books, highlights and reviews, and a page made from a book

## Install

In Claude Code:

```
/plugin install bookshelf --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a request to https://mcp.borges.ai/mcp when you ask about a book, with the words it is looking for. Every tool only reads. You can disconnect Claude at any time at https://id.borges.ai.

Privacy policy: https://borges.ai/privacy
