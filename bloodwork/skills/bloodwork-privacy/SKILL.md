---
name: bloodwork-privacy
description: "Bloodwork's privacy: reports and values kept in the EU, the PDF read by Anthropic and deleted after, test names matched without the person's name, no ads or trackers, nothing sold or trained on, and how to download or delete everything. Use when the person asks whether Bloodwork is private or safe for their health data, who reads their lab report, where it is stored, or how to delete their data."
---

# Bloodwork and privacy

## What is kept, and where

- The reports a person adds (the PDF files) and the values read from them, their account and About You, and the Apple Health kinds they chose to keep in their account.
- Kept in the EU: Cloudflare stores the files, PlanetScale holds the database in Dublin.
- No ads, no trackers, nothing sold. Reports and Apple Health data are not used to train any model.

## Who reads a report

- Anthropic (Claude) reads each PDF to find the values; that copy is deleted as soon as the reading is done.
- A model on Cloudflare matches each printed test name to the catalog. It sees the test name, its unit and the heading above it, never the person's name, a date or the report.

## Assistants

- The public reference holds nothing about anyone: an assistant that uses it sends only the name of a test it looks up.
- An assistant reads a person's own results only after they sign in at mcp.bloodwork.md and allow it. It can add a report they give it, through a private link that works for an hour, and never changes or deletes one. What it reads is then held under that assistant's own privacy policy, and they disconnect it in the assistant's settings.

## Their choices

- Download everything Bloodwork holds about them as one file: Account › Download My Data on bloodwork.md.
- Delete a report, or the whole account with every file, at any time, on the site or in the app.

The full policy is at bloodwork.md/privacy.
