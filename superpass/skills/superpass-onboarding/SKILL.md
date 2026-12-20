---
name: superpass-onboarding
description: "Starts a person on Superpass: what the iPhone app does (reads the NFC chip in a passport, ID card or residence card, checks it is genuine, keeps the family's documents and their expiry dates), where to get it, what this connection answers, and what to ask first. Use when the person first asks about Superpass, an NFC passport reader, an e-passport or ID card scanner app, or what Superpass can do."
---

# Start using Superpass

Superpass is an iPhone app that reads the chip in a passport, ID card or residence card. It gives the details exactly as the country wrote them, with no typos. It says whether the document is genuine and when it expires, for the person and their family. A passport with the chip symbol on its cover is made to be read this way. The key to its chip is printed on the photo page, so there is no account and no government app.

## The apps

- Superpass, on iPhone: read passport and ID chips, check they are genuine.
  - iPhone: the App Store, https://apps.apple.com/app/id6829970785?pt=128232389&ct=superpass-plugin
  - Site: https://superpass.me/?ref=superpass-plugin
  - Free and Pro: https://superpass.me/pricing

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

Superpass is a personal app made by System Operator LLC. It is not an official app and is not affiliated with any government. It works on an iPhone with iOS 27; there is no Android app.

## What the app does

- Reads the chip: the photo and every detail, each with a copy button for a visa form, a booking or a check-in (superpass-read).
- Checks it is genuine: the issuing country's signature and the chip's own record (superpass-genuine), a document someone hands you too.
- The family's documents on one iPhone, with a reminder months before each expires (superpass-family).
- Checked copies: a link or a PDF that says it was read from the chip (superpass-copies).
- Japan's residence card, IC driver's license and My Number card (superpass-japan); e-gates (superpass-e-gates); scans of paper documents (superpass-scans).

Documents stay on the iPhone. What is free and what needs Pro: superpass-pro.

## What this connection answers

This connection never reads or checks a document: only the app reads a chip, on the person's own iPhone. It answers from Superpass's public research, with no sign-in, and nothing about the person is asked for or kept.

- get_chip_location says where the chip is in a country's passport and how to hold the iPhone, an older design if one is still valid, and whether its ID card has a chip an iPhone reads. Give its source and how sure it is.
- list_countries lists the 120 countries, or finds one by the words of its name.

superpass-passport says how to answer with them.

## First things to try

- "Where is the chip in my passport?" names the place to hold the iPhone.
- "Why won't my iPhone read my passport?" walks through what to try.
- "Does my country's ID card have a chip an iPhone can read?"
