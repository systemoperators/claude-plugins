# OnlyFonts

OnlyFonts finds free fonts for whatever you are making and gives you the code to use them, from a catalog of thousands of free fonts.

Ask for a style, a mood or a use, like a warm serif for a bakery menu or a monospace for a code blog, and it searches the catalog by how the fonts look. Ask about one font to see its weights, its license, the languages it covers and the fonts that pair with it. Then ask for the CSS: one stylesheet link loads every family you picked from cdn.onlyfonts.ai, in the same css2 format as Google Fonts. It comes with the lines for Next.js and Tailwind CSS too.

Ask for an icon, like a settings gear or a red trash can. It searches six open icon sets: Lucide, Heroicons, Material Symbols, Phosphor, Pierre and Tabler. Each icon comes as SVG in the color and style you want, with its license line.

Every font is under the SIL Open Font License or the Apache License, and every icon under its set's open license, free for any project, commercial too. No account is needed.

Installing a font is the OnlyFonts app's job: it installs fonts on Mac, iPhone and iPad. Here it cannot install fonts, name the font in a picture, or find paid fonts.

## What the plugin holds

- one MCP server, OnlyFonts, at https://mcp.onlyfonts.ai/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - onlyfonts-fonts: Choose, pair and set free fonts and icons for a project the way a good designer would, with sources, and give the code to use them, with the OnlyFonts tools. Use when someone wants a font or an icon for something they make (a site, an app, a document, slides, a menu, a logo), asks what pairs with a font or how to set text, or wants the code that loads fonts.
  - onlyfonts-google-fonts: Moves a website from Google Fonts to the OnlyFonts CDN by changing one hostname (the same css2 URL format), explains why people move (the GDPR ruling on Google Fonts, no cookies, no tracking, storage in the EU), and how to self-host instead. Use when the person asks for a Google Fonts alternative, GDPR-safe or privacy-friendly web fonts, how to replace fonts.googleapis.com, or how to self-host web fonts.
  - onlyfonts-install: Explains installing fonts with the OnlyFonts app: one click on a Mac for every app, one tap on iPhone and iPad, and the person's own TTF, OTF, WOFF or WOFF2 files or a zip from Files, AirDrop or the share sheet, free; and where installed fonts show (Pages, Keynote, Word, Cricut, Canva, Procreate). Use when the person asks how to install a font on iPhone, iPad or Mac, add a font downloaded from DaFont or bought on Etsy, or use a font in Cricut Design Space, Pages, Word, Canva or Procreate.
  - onlyfonts-licenses: Explains what the free fonts and icons in OnlyFonts may be used for: the SIL Open Font License and Apache License in plain words (commercial use, websites, apps, logos, print, changing a font), the two things they forbid, icon licenses, and fonts bought elsewhere. Use when the person asks whether a font is free for commercial use, can be used in a logo or an app, needs attribution, or what the OFL allows.
  - onlyfonts-onboarding: Starts a person on OnlyFonts: what the Mac, iPhone and iPad app does and where to get it, what this connection does with no account (free fonts, their CSS, icons), the first things to try, and what it cannot do. Use when the person first connects OnlyFonts, asks what it can do, or asks for a free font app or a font installer.
  - onlyfonts-pro: Explains what in OnlyFonts is free and what OnlyFonts Pro adds: the whole catalog, installs and the person's own font files free; Pro, one purchase for Mac, iPhone and iPad with no subscription, for font sets, copying any glyph or swash, and keeping bought fonts with their licenses and receipts; and that this connection is free. Use when the person asks whether OnlyFonts is free, what it costs, what Pro gives, or whether one purchase covers Mac, iPhone and iPad.

## Install

In Claude, add OnlyFonts from the directory. In Claude Code:

```
/plugin install onlyfonts --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.onlyfonts.ai/mcp only when you ask for something OnlyFonts does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://onlyfonts.ai/docs/mcp
- Privacy policy: https://onlyfonts.ai/privacy
- Terms: https://onlyfonts.ai/terms
- Support: https://onlyfonts.ai/contact

By system operator (System Operator LLC). MIT license.
