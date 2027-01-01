# Bookshelf

Claude reads your Kindle books, Apple Books and Goodreads.

Try asking:
- What should I read next from my Goodreads shelves?
- What did I underline in Atomic Habits?
- I am on chapter 20 of Moby-Dick. Who is Queequeg again?
- Help me write a review of the book I just finished and post it to Goodreads.

Claude can update your Goodreads: shelves, stars, reviews and reading progress. It asks you before each change. It cannot change your books or highlights.

Three free classics work without an account: Moby-Dick, Romeo and Juliet, and Pride and Prejudice.

## What you need

Goodreads connects at https://borges.ai/account and needs no Mac. For Kindle and Apple Books, get the Borges app for Mac at https://borges.ai/download and sign in with the same account you use here. Books you bought on Kindle are downloaded in Safari with the app. Claude can open the text of a book once Borges has saved it to your account.

## What the plugin holds

- the Bookshelf connector at https://mcp.borges.ai/mcp. Your own books open after you sign in on Borges's own page. The plugin carries no key or password
- nine skills: connect your books, download Kindle books, ask your books, summaries and study pages, reading without spoilers, comparing books, highlights, what to read next from Goodreads, and writing and posting a review

## Install

In Claude Code:

```
/plugin install bookshelf --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a request to https://mcp.borges.ai/mcp when you ask about a book, with the words it is looking for. Four tools change your Goodreads, and each asks you first. The others only read. You can disconnect Claude at any time at https://id.borges.ai.

Privacy policy: https://borges.ai/privacy
