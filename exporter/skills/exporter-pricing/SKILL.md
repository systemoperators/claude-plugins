---
name: exporter-pricing
description: "Explains what Exporter gives free and what needs a purchase or a subscription: every Mac app free up to an allowance with Bear and Logseq free with no limit, one-time unlocks per app or Everything, the license key from exporter.dev, the iPhone app's free days and unlocks, and Exporter Cloud for Linear and Notion with its free week; and what this connection answers when Exporter Cloud is missing. Use when the person asks what Exporter costs, whether it is free, what the free limit is, why new notes stopped exporting, how to unlock, restore a purchase or use a license key."
---

# Exporter: free, unlocks and Exporter Cloud

Never quote a price: it differs by App Store country and on exporter.dev. The Free and Pro page, https://exporter.dev/pricing, shows the one for theirs.

## Exporter for Mac

Every app exports free up to an allowance. What was exported keeps syncing free; the allowance only stops new items.

- Apple Notes, Contacts, Reminders, Calendar: the first 100 notes, contacts, reminders or events.
- Messages: the newest 1,000 messages of the conversations picked. Mail: the newest 1,000 emails.
- Safari and Chrome: the newest 10 days of history, with every bookmark (and Safari's Reading List).
- Screen Time: the 10 most recent days. Documents: the 10 most recently changed documents.
- Wallet: the 20 most recent passes; orders come with the unlock. Voice Memos: the 20 newest recordings.
- Claude Code: the 50 most recent sessions. Phone Calls: the 50 most recent calls, with their voicemail. Apple Books: the 20 books opened last.
- Bear and Logseq: free, no limit.

Past the allowance, new items are left out and the app's card says the free limit is reached; `exporter sync` prints how many it skipped.

Unlocking: each app unlocks on its own with a one-time purchase inside Exporter, no subscription. Or Everything: one purchase for every app, and every app added later; apps already bought count toward it, and Settings › Everything shows their price. Restore Purchases brings an unlock back on another Mac. The unlock covers the app, the `exporter` command and what the local MCP server serves.

Bought on exporter.dev instead: one payment unlocks Everything, with a license key pasted in Settings › License of the downloaded app.

## Exporter for iPhone

Free: the last 30 days of Apple Health and of every WhatsApp chat, the last three months of Wallet, and 100 each of contacts, events and reminders. All of an app is one purchase, once, no subscription. Exporter for Mac and Exporter for iPhone write the same files, and each is bought on its own.

## Exporter Cloud: Linear and Notion

Linear and Notion sync through Exporter's server, so they are a subscription, not an unlock. The first 7 days are free from the first connect. Then it is Linear or Notion on its own, or All Cloud for both, monthly or yearly. When it ends, syncing stops and the files stay.

This connection may answer that it can read nothing yet: no app was ticked, or the account has no Exporter Cloud for it. Say so plainly. They connect Linear or Notion at https://exporter.dev/app/add, which starts the free week, then connect Exporter here again and tick the workspaces.
