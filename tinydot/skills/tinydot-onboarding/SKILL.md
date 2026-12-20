---
name: tinydot-onboarding
description: "Starts a person on tinydot: what it is (a folder that is a website, on Mac, iPhone, iPad and the web), where to get the apps, what to try first, then the sites this connection sees and what goes live when. Use when the person first connects tinydot, asks what it can do, wants to publish a website or blog from a folder of markdown files, or has no site yet."
---

# Start using tinydot

tinydot turns a folder into a website: a blog, a wiki, docs for a project, a portfolio. Signing up publishes a site at username.tinydot.com, with nothing to configure first. With the Mac or iPhone app the site is a real folder in Finder and Files; put a file in it and it is on the web, and every save publishes. The same files can be edited on the web at tinydot.com.

## The apps

- Tinydot, on Mac and iPhone: publish a folder as a website.
  - Mac: the Mac App Store, https://apps.apple.com/app/id6756752551?platform=mac&pt=128232389&ct=tinydot-plugin
  - iPhone: the App Store, https://apps.apple.com/app/id6756752551?pt=128232389&ct=tinydot-plugin
  - Site: https://tinydot.com/?ref=tinydot-plugin
  - Free and Pro: https://tinydot.com/pricing

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## How files become pages

- `about.md` is /about, `notes/today.md` is /notes/today, and an `index.md` is its folder's page.
- Markdown is shown in the site's theme, with `[[wikilinks]]`, backlinks and #hashtags. An `.html` file is served exactly as written.
- Images, video and audio play inline, PDFs get a viewer, CSVs become tables, and RSS, a sitemap and search come with every site.
- Leaving takes nothing: the site is the folder.

## What it does

- Publish an Obsidian vault as it is (tinydot-obsidian).
- Import a blog from its address, or make a docs site (tinydot-import); how it compares with Blot, GitBook and Pika (tinydot-compare).
- What in the folder is never published, and drafts (tinydot-not-published).
- Their own domain (tinydot-domain) and private sites (tinydot-private), both tinydot Pro (tinydot-pro).

## This connection

On first use, call list_sites to see the person's sites. Never assume a site that is not listed; name a site by its address name (blog for blog.tinydot.com) or its id.

If there are none, offer to make one with create_site once the person agrees, with its home page from what the person asks to put on it.

Explain only what the next task needs. A new page is a draft until publish_pages. Settings and the look change the live site at once. These ask the person first: publishing, changing a live page, taking a page down, deleting a page or a site, a new address, who can see a site, and taking a domain off. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

## First things to try

- "Make me a site about my book club" makes one with a home page.
- "Write a blog post from these notes" saves a draft to read before it goes live.
- "Put my own domain on my site" says which records to add.

Follow tinydot-sites for the work itself.
