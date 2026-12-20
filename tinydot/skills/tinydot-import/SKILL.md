---
name: tinydot-import
description: "Explains importing an existing blog or docs site into tinydot from its address: pages become markdown files in the site's folder with images and paths kept; and making a docs site from a folder of markdown. Use when the person asks to move or migrate a blog to tinydot, import a website, leave WordPress, Substack or another platform, or make a documentation site from markdown files."
---

# Import a blog, or make a docs site

## Import from an address

1. Create a site at tinydot.com.
2. Open import and paste the blog's address.
3. The pages arrive as markdown files in the site's folder.

tinydot finds the pages through the sitemap and brings in:

- posts and pages as readable markdown
- images, saved next to the page that uses them
- publish dates and metadata where the old site shows them
- the address structure, as folders

Any public site can move this way; the old platform does not have to help. Afterwards, point their domain at the new site (tinydot-domain); old addresses keep working when the paths stay the same.

## A docs site from markdown

Put the markdown files in a site's folder: folders become sections, files become pages, and every save publishes, with no build step. A docs site gets navigation from the folders, wikilinks, syntax highlighting, search, tags, RSS, a sitemap and llms.txt for assistants, drafts, and version history for every file. A private docs site for a company's Google domain is tinydot-private.
