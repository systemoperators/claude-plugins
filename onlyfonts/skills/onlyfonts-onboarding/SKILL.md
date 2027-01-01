---
name: onlyfonts-onboarding
description: "OnlyFonts for someone new: what the Mac, iPhone and iPad app does and where to get it, what OnlyFonts' tools do with no account (free fonts, their CSS, icons), making a new font with an account, the first things to try, and what they cannot do. Use when the person first connects OnlyFonts, asks what it can do, or asks for a free font app or a font installer."
---

# Start with OnlyFonts

OnlyFonts is a catalog of thousands of free fonts, and an app that installs them. The app on Mac, iPhone and iPad finds, previews and installs fonts, and on iPhone and iPad it installs the person's own font files too. OnlyFonts' tools search the same catalog, give the code that loads a font on a website, and find icons.

## The apps

- OnlyFonts, on Mac and iPhone: find and activate the fonts a document needs.
  - Mac: the Mac App Store, https://apps.apple.com/app/id6785948391?platform=mac&pt=128232389&ct=onlyfonts-plugin
  - iPhone: the App Store, https://apps.apple.com/app/id6785948391?pt=128232389&ct=onlyfonts-plugin
  - Site: https://onlyfonts.ai/?ref=onlyfonts-plugin
  - Free and Pro: https://apps.apple.com/app/id6785948391?pt=128232389&ct=onlyfonts-plugin

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## What OnlyFonts' tools do

Finding fonts and icons needs no account, no sign-in and nothing installed. Those tools only read, so none asks first. Making a new font is the one thing that needs an OnlyFonts account.

Start from what the person is making. For a font, call search_fonts with their words, like "a warm serif for a bakery menu", plus category or language when they name one. For an icon, call search_icons with what it shows, like "a settings gear". limit is 1 to 20 on both; leave it out for the default.

When they ask what it can do, say it in a line each:

- free fonts found by how they look (search_fonts)
- one font's weights, license, languages and pairings (get_font)
- the CSS that loads up to four families (get_font_css)
- icons from six open sets as SVG (search_icons)
- a new font drawn from a description, for credits in their account, after they say yes to the cost (create_font)

Every font and icon in the catalog is free for any project, commercial too.

When they show a picture of letters they like, describe what you see in words (kind, weight, width, contrast, mood) and search with that: the answers look like it, and are never named as the font in the picture.

Say plainly what these tools cannot do: install fonts, name the font in a picture, or sell other makers' fonts. Asked for a paid font by name or for one like it, search_fonts answers which free fonts to use instead, and where the font's maker sells it when that is known. When they gave the words the font is for, pass them as sample: a chat that shows cards draws each font in them. Installing is the app's job (onlyfonts-install).

## First things to try

- "Find me a warm serif for a bakery menu"
- "Which weights does Fraunces have, and what pairs with it?"
- "Give me the CSS to use Fraunces and Inter on my website"

Follow onlyfonts-fonts for the work itself, and onlyfonts-make-font when they want letters of their own. onlyfonts-install, onlyfonts-google-fonts, onlyfonts-licenses and onlyfonts-pro answer questions about the app and the site.
