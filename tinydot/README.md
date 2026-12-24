# Tinydot

Make a website with Claude: write its pages, add images and files, and change its menus, colors and fonts. Your site lives at name.tinydot.com or at your own domain.

Try asking:
• Make me a website for my bakery.
• What pages are on my site?
• Write a page with our opening hours.

A new site and the files you add are online at once; a new page waits as a draft. Claude asks before it publishes a page, changes or takes down a live page, deletes a page or a site, or moves a site. Menus, colors and fonts change at once.

Sites at name.tinydot.com are free. Your own domain and private sites need tinydot Pro.

You need a free tinydot account from tinydot.com. Connect tinydot in Claude, sign in, then ask for your first site.

## What the plugin holds

- the skill tinydot-content: how tinydot reads markdown, wikilinks, embeds, frontmatter, settings.json and each template's look
- tinydot-onboarding, with the Mac and iPhone apps and their links, and skills on what tinydot does: tinydot-obsidian, tinydot-import, tinydot-not-published, tinydot-domain, tinydot-private, tinydot-compare and tinydot-pro
- commands that work on the files in the tinydot folder on your Mac, with no server and no sign-in
- Claude reads the folder on its own; it asks you before it writes or changes a file, and before /tinydot:import fetches a page
- one MCP server, tinydot, at https://mcp.tinydot.com/mcp, and the skill tinydot-sites that names its tools. Connecting opens tinydot's own sign-in page (OAuth 2.1), and you choose whether it may make changes; the plugin carries no key, token or password. A new page is a draft until you publish it; a new site and an added file are online at once. Publishing, changing a live page, taking a page down, deleting, moving a site, changing who can see it and taking a domain off ask you first
- send_feedback sends the people who make tinydot a short note about what failed or was missing. It sends at once, with only the note's own words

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
