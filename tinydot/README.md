# Tinydot

Make a website with Claude: write its pages, add images and files, and change its menus, colors and fonts. Your site lives at name.tinydot.com or at your own domain.

Try asking:
• Make me a website for my bakery.
• What pages are on my site?
• Write a page with our opening hours.

A new page stays a draft until you say so. Claude asks you before it publishes, changes a live page, takes a page down or deletes anything.

Sites at name.tinydot.com are free. Your own domain and private sites need tinydot Pro.

You need a free tinydot account from tinydot.com. Connect tinydot in Claude, sign in, then ask for your first site.

## What the plugin holds

- the skill tinydot-content: how tinydot reads markdown, wikilinks, embeds, frontmatter, settings.json and each template's look
- tinydot-onboarding, with the Mac and iPhone apps and their links, and skills on what tinydot does: tinydot-obsidian, tinydot-import, tinydot-not-published, tinydot-domain, tinydot-private, tinydot-compare and tinydot-pro
- commands that work on the files in the tinydot folder, with no server and no sign-in: nothing leaves your Mac except what Claude itself is sent and the pages tinydot publishes
- Claude reads the folder on its own; it asks you before it writes or changes a file, and before /tinydot:import fetches a page
- one MCP server, tinydot, at https://mcp.tinydot.com/mcp, and the skill tinydot-sites that names its tools. Connecting opens tinydot's own sign-in page (OAuth 2.1), and you choose whether it may make changes; the plugin carries no key, token or password. A new page is a draft until you publish it, and publishing, taking a page down and deleting ask you first
- send_feedback sends the people who make tinydot a short note about what failed or was missing, only when you ask and after you see the note. It never carries the conversation, names or contact details

## Install

In Claude Code:

```
/plugin install tinydot --marketplace systemoperators/claude-plugins
```

## Commands

- `/tinydot:sites`: your sites with their addresses and page counts
- `/tinydot:draft [topic]`: a new page in a site
- `/tinydot:edit [page]`: change an existing page
- `/tinydot:review [site]`: broken links, missing frontmatter, tag issues
- `/tinydot:customize [site]`: menus, lists and pages in settings.json, the template's colors in the root index.md
- `/tinydot:import [url]`: bring an existing website into a tinydot site

## Documentation

- https://docs.tinydot.com/getting-started
- https://docs.tinydot.com/markdown
- https://docs.tinydot.com/customization

Privacy: https://tinydot.com/privacy

<!-- generated from tinydot/claude-plugin by tinydot/scripts/gen-claude-plugin.mts; never edited by hand -->
