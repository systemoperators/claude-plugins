# OnlyFonts

Ask Claude for free fonts and icons for whatever you are making, and get the code to use them on a website.

Try asking:
• What warm serif would suit a bakery menu?
• Can you give me the CSS to use Fraunces and Inter on my site?
• Can you find me a settings icon as SVG?
• Can you make me a chunky rounded font for my ice cream shop, Scoops?

Every font and icon in the catalog is free for any project, commercial too. Claude can also draw a new font from your description. It tells you what the font costs in credits and waits for your yes. It cannot install a font.

Finding fonts and icons is free, with no account. Making a font costs credits from your OnlyFonts account. OnlyFonts Pro, a single payment in the app, adds font sets and copying any glyph.

You need nothing to start. Claude asks you to sign in when you want to make a font. To install fonts on your Mac, iPhone or iPad, get the free OnlyFonts app.

## What the plugin holds

- one MCP server, OnlyFonts, at https://mcp.onlyfonts.ai/mcp over streamable HTTP. Public tools work without an account. Tools that access your account open OnlyFonts's sign-in page (OAuth 2.1) when needed. The plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - onlyfonts-fonts: Free fonts and icons for a project with the OnlyFonts tools: chosen, paired and set the way a good designer would, with sources, and the code to use them. Use when someone wants a font or an icon for something they make (a site, an app, a document, slides, a menu, a logo), asks what pairs with a font or how to set text, or wants the code that loads fonts.
  - onlyfonts-google-fonts: Moving a website from Google Fonts to the OnlyFonts CDN: one hostname changed (the same css2 URL format), why people move (the GDPR ruling on Google Fonts, no cookies or tracking, storage in the EU), and self-hosting instead. Use when the person asks for a Google Fonts alternative, GDPR-safe or privacy-friendly web fonts, how to replace fonts.googleapis.com, or how to self-host web fonts.
  - onlyfonts-install: Installing fonts with the OnlyFonts app: one click on a Mac for every app, one tap on iPhone and iPad, the person's own TTF, OTF, WOFF or WOFF2 files or a zip, free, and where installed fonts show. Use when the person asks how to install a font on iPhone, iPad or Mac, add a font downloaded from DaFont or bought on Etsy, or use a font in Cricut Design Space, Pages, Word, Canva or Procreate.
  - onlyfonts-licenses: Font and icon licenses in OnlyFonts: what the SIL Open Font License and the Apache License allow in plain words (commercial use, logos, apps, changing a font), the two things they forbid, icon licenses, and fonts bought elsewhere. Use when the person asks whether a font is free for commercial use, can be used in a logo or an app, needs attribution, or what the OFL allows.
  - onlyfonts-make-font: Making a new font with OnlyFonts, for a brand, a logo, a sign or the look of a website: trying a free font first, writing a description that gives good letters, what it costs in credits, and putting the finished font to work. Use when someone wants letters nobody else has, asks to make or generate a font, asks what a made font costs, or asks about the fonts they made.
  - onlyfonts-onboarding: OnlyFonts for someone new: what the Mac, iPhone and iPad app does and where to get it, what OnlyFonts' tools do with no account (free fonts, their CSS, icons), making a new font with an account, the first things to try, and what they cannot do. Use when the person first connects OnlyFonts, asks what it can do, or asks for a free font app or a font installer.
  - onlyfonts-pro: OnlyFonts free and OnlyFonts Pro: the whole catalog, installs, the person's own font files and OnlyFonts' tools free; Pro, one purchase for Mac, iPhone and iPad with no subscription, adds font sets, copying any glyph or swash, and bought fonts kept with their licenses. Use when the person asks whether OnlyFonts is free, what it costs, what Pro gives, or whether one purchase covers Mac, iPhone and iPad.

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
