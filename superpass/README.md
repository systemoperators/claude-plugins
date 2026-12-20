# Superpass

Superpass tells you where the chip is in your passport or ID card and how to hold your iPhone to read it, for 120 countries. Ask why your iPhone will not read your passport, or whether your country's ID card has a chip an iPhone can read. Every answer gives its source and how sure it is, and links the country's page on superpass.me. Nothing about you is asked for or kept, and there is no account. Reading the chip itself happens in the Superpass app on your iPhone.

## What the plugin holds

- one MCP server, Superpass, at https://mcp.superpass.me/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - superpass-copies: Explains Superpass's checked copies: a link or a PDF of a person's own passport that says it was read from the chip, with who it is for written across it, the date of birth or number hidden, and a link that opens once. Use when the person asks how to send a copy of their passport to a landlord, hotel or bank safely, share a passport copy, watermark a passport scan, or hide their passport number on a copy.
  - superpass-e-gates: Explains what an airport e-gate needs from a passport (a chip that reads and a passport that has not expired) and checking it at home with Superpass, which says Ready for e-gates. Use when the person asks whether their passport will work at e-gates or automated border control, or how to check their passport chip before a trip.
  - superpass-family: Explains keeping the family's passports and ID cards in Superpass on one iPhone, with a reminder months before each expires and a Home Screen widget, and how long a passport must be valid to travel (six months for many countries, three months after leaving for Schengen). Use when the person asks for a passport expiry reminder, how to track the family's passports and when they expire, when to renew a passport, or how long a passport must be valid to travel.
  - superpass-genuine: Explains how Superpass tells whether a passport or ID card is genuine from its chip: the issuing country's signature, the chip's record of its data and a challenge only the original chip answers; and checking a document someone hands you on an iPhone. Use when the person asks whether a passport is real or fake, how to verify an ID or passport, check a guest's or tenant's document, or what a chip proves that a photo or scan cannot.
  - superpass-japan: Explains reading Japan's cards with Superpass on an iPhone: the residence card (zairyu card) with the Immigration Services Agency's signature checked, the IC driver's license with its two PINs including the registered domicile, and how many tries each My Number card PIN has left. Use when the person asks how to read or verify a Japanese residence card, an IC driver's license, or check My Number card PIN tries on an iPhone.
  - superpass-onboarding: Starts a person on Superpass: what the iPhone app does (reads the NFC chip in a passport, ID card or residence card, checks it is genuine, keeps the family's documents and their expiry dates), where to get it, what this connection answers, and what to ask first. Use when the person first asks about Superpass, an NFC passport reader, an e-passport or ID card scanner app, or what Superpass can do.
  - superpass-passport: Answer where the chip is in a passport or ID card, and how to hold an iPhone to read it, from Superpass's research. Use when the person asks where the chip is in their passport or ID card, why their iPhone will not read it, or which countries Superpass covers.
  - superpass-pro: Explains what in Superpass is free and what Superpass Pro adds: reading and checking your own passports, ID cards and residence cards free; Pro, one purchase with no subscription, for the family, checked copies and checking a document someone hands you. Use when the person asks what Superpass costs, whether it is free, whether there is a subscription, or what Pro gives.
  - superpass-read: Explains reading the chip in a passport or ID card with an iPhone in the Superpass app: the camera reads the two code lines, then the top of the iPhone held on the chip; what the chip holds; where NFC is on an iPhone; whether a passport has a chip; and what to try when the chip will not read. Use when the person asks how to read a passport chip with an iPhone, scan an NFC e-passport or biometric passport, where NFC is on an iPhone, or why their passport chip is not reading.
  - superpass-scans: Explains keeping paper documents in Superpass next to the family's passports: scan with the camera or add pictures or a PDF, copy their text, and read the barcode on a US or Canadian driver's license. Use when the person asks how to scan and keep a birth certificate, diploma or licence on their iPhone, copy text from a scanned document, or read a driver's license barcode.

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
