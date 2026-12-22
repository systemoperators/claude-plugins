# Superpass

Ask Claude where the chip is in your passport or ID card, and how to hold your iPhone to read it, for 120 countries.

Try asking:
• Where is the chip in a German passport?
• Why won't my iPhone read my Japanese passport?
• Does the Dutch ID card have a chip my iPhone can read?

Claude answers from Superpass's research, with its source and how sure it is. It never reads your passport. Nothing about you is asked for or kept, apart from a note you ask it to send to the people who make Superpass.

Everything here is free, with no account.

You need nothing to start: ask about your country. To read the chip itself, get the free Superpass app on an iPhone with iOS 27.

## What the plugin holds

- one MCP server, Superpass, at https://mcp.superpass.me/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - superpass-copies: Superpass's checked copies of a person's own passport: a link or a PDF that says it was read from the chip, with who it is for written across it, the date of birth or number hidden, and a link that opens once. Use when the person asks how to send a copy of their passport to a landlord, hotel or bank safely, share a passport copy, watermark a passport scan, or hide their passport number on a copy.
  - superpass-e-gates: Airport e-gates and a passport: what a gate needs (a chip that reads and a passport that has not expired), and checking it at home with Superpass, which says Ready for e-gates. Use when the person asks whether their passport will work at e-gates or automated border control, or how to check their passport chip before a trip.
  - superpass-family: The family's passports and ID cards in Superpass on one iPhone: a reminder months before each expires, a Home Screen widget, and how long a passport must be valid to travel (six months for many countries, three months after leaving for Schengen). Use when the person asks for a passport expiry reminder, how to track the family's passports and when they expire, when to renew a passport, or how long a passport must be valid to travel.
  - superpass-genuine: Whether a passport or ID card is genuine, from its chip in Superpass: the issuing country's signature, the chip's record of its data and a challenge only the original chip answers, and checking a document someone hands you. Use when the person asks whether a passport is real or fake, how to verify an ID or passport, check a guest's or tenant's document, or what a chip proves that a photo or scan cannot.
  - superpass-japan: Japan's cards in Superpass on an iPhone: the residence card (zairyu card) with the Immigration Services Agency's signature checked, the IC driver's license with its two PINs, and how many tries each My Number card PIN has left. Use when the person asks how to read or verify a Japanese residence card, an IC driver's license, or check My Number card PIN tries on an iPhone.
  - superpass-onboarding: Superpass for someone new: the iPhone app that reads the NFC chip in a passport, ID card or residence card, checks it is genuine and keeps the family's documents; where to get it and what to ask first. Use when the person first asks about Superpass, an NFC passport reader, an e-passport or ID card scanner app, or what Superpass can do.
  - superpass-passport: Where the chip is in a passport or ID card and how to hold an iPhone to read it, from Superpass's research. Use when the person asks where the chip is in their passport or ID card, why their iPhone will not read it, or which countries Superpass covers.
  - superpass-pro: Superpass's free plan and Superpass Pro: reading and checking your own passports, ID cards and residence cards free; Pro, one purchase with no subscription, adds the family, checked copies and checking a document someone hands you. Use when the person asks what Superpass costs, whether it is free, whether there is a subscription, or what Pro gives.
  - superpass-read: Reading a passport or ID card chip with an iPhone in Superpass: the camera reads the two code lines, then the top of the iPhone goes on the chip; what the chip holds, and what to try when it will not read. Use when the person asks how to read a passport chip with an iPhone, scan an NFC e-passport or biometric passport, where NFC is on an iPhone, or why their passport chip is not reading.
  - superpass-scans: Paper documents in Superpass next to the family's passports: scans from the camera, pictures or a PDF, their text to copy, and the barcode on a US or Canadian driver's license. Use when the person asks how to scan and keep a birth certificate, diploma or licence on their iPhone, copy text from a scanned document, or read a driver's license barcode.

## Install

In Claude, add Superpass from the directory. In Claude Code:

```
/plugin install superpass --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.superpass.me/mcp only when you ask for something Superpass does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://superpass.me
- Privacy policy: https://superpass.me/privacy
- Terms: https://superpass.me/terms
- Support: https://superpass.me/contact

By system operator (System Operator LLC). MIT license.
