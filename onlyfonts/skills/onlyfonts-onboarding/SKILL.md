---
name: onlyfonts-onboarding
description: "Starts a person on OnlyFonts: what the Mac, iPhone and iPad app does and where to get it, what this connection does with no account (free fonts, their CSS, icons), the first things to try, and what it cannot do. Use when the person first connects OnlyFonts, asks what it can do, or asks for a free font app or a font installer."
---

# Start with OnlyFonts

OnlyFonts is a catalog of thousands of free fonts, and an app that installs them. The app on Mac, iPhone and iPad finds, previews and installs fonts, and on iPhone and iPad it installs the person's own font files too. This connection searches the same catalog, gives the code that loads a font on a website, and finds icons.

## The apps

- OnlyFonts, on Mac and iPhone: find and activate the fonts a document needs.
  - Mac: the Mac App Store, https://apps.apple.com/app/id6785948391?platform=mac&pt=128232389&ct=onlyfonts-plugin
  - iPhone: the App Store, https://apps.apple.com/app/id6785948391?pt=128232389&ct=onlyfonts-plugin
  - Site: https://onlyfonts.ai/?ref=onlyfonts-plugin
  - Free and Pro: https://apps.apple.com/app/id6785948391?pt=128232389&ct=onlyfonts-plugin

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## What this connection does

It needs no account, no sign-in and nothing installed. Every tool only reads, so none asks first.

Start from what the person is making. For a font, call search_fonts with their words, like "a warm serif for a bakery menu", plus category or language when they name one. For an icon, call search_icons with what it shows, like "a settings gear". limit is 1 to 20 on both; leave it out for the default.

When they ask what it can do, say it in a line each:

- free fonts found by how they look (search_fonts)
- one font's weights, license, languages and pairings (get_font)
- the CSS that loads up to four families (get_font_css)
- icons from six open sets as SVG (search_icons)

Every font and icon is free for any project, commercial too.

Say plainly what these tools cannot do: install fonts, name the font in a picture, or find paid fonts. Asked for a paid font by name, search_fonts answers which free fonts to use instead. Installing is the app's job (onlyfonts-install).

## First things to try

- "Find me a warm serif for a bakery menu"
- "Which weights does Lora have, and what pairs with it?"
- "Give me the CSS to use Lora and Inter on my website"

Follow onlyfonts-fonts for the work itself. onlyfonts-install, onlyfonts-google-fonts, onlyfonts-licenses and onlyfonts-pro answer questions about the app and the site.
