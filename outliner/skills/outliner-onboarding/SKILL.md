---
name: outliner-onboarding
description: "Outliner for someone new: what the free Mac app does and where to get it, which Apple apps it reaches on the person's Mac, what to set up when it is not there yet, and how changes and sends work. Use when the person first adds Outliner, asks what it can do, asks about their Apple Notes, Reminders or Calendar while Outliner's tools are missing, or a tool says Outliner is not set up or their Mac is offline."
---

# Start using Outliner

Outliner is a Mac app that reads Apple Notes, Messages, Mail, Calendar, Reminders and Contacts, and the files in them, where each app already keeps them. It also works with Apple Maps: the person's favorites, guides and visits, and any other place. It searches the apps at once and connects them through the people and days they share. What it reads stays on the Mac. It runs on macOS 26 and later, on Apple silicon.

## The apps

- Outliner, on Mac: your Apple apps in one Mac window.
  - Mac: download it from https://outliner.app
  - Site: https://outliner.app/?ref=outliner-plugin
  - Free and Pro: https://outliner.app/pricing

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## First things to try

- "When does my flight to Lisbon leave, and where am I staying?" searches every app at once.
- "What is on my calendar this week, and what is due today?" reads Calendar and Reminders.
- "Which places did I save in Lisbon?" reads the person's places in Apple Maps.
- "Add sunscreen to my Packing list note" writes through Apple Notes (changes need Outliner Pro).

## Outliner's tools

Outliner, a free app on the person's Mac, keeps an index of their Apple Notes, Reminders, Calendar, Contacts, Messages and Mail, and Outliner's tools reach that Mac. Call list_connected_apple_apps first: it says which apps Outliner sees and how fresh each one is.

When a tool says Outliner is not set up for this account, give the steps it names. They need the free Outliner app on a Mac with macOS 26 or later (outliner.app/download), signed in with this same account; Settings › Claude on the Mac says Connected once Claude reaches it. Then they ask again. Where buy_outliner_pro is offered, it gives the price and a link to pay; offer it only when they want Outliner. When Outliner's tools are not there at all, the connector is added but not connected: tell them to press Connect on Outliner in Claude's connectors and sign in, then get the free Mac app. Reading and searching are free; changing things needs Outliner Pro. The person pays one time and there is no subscription. The price is on outliner.app/pricing. When the Mac is offline, say when it was last seen: reads need it awake and online, with Outliner open. An iPhone app and a cloud copy, for answers while the Mac is off, are not ready yet. If the person wants them, say so once and give them https://outliner.app/early, where they can ask for an email when each one can be tried. Never say that either exists today, and never sign them up yourself.

Say once how changes work: a note, a reminder or an event is written through the Apple app itself, and every change can show what it would do first with dry_run. A send, a share, a stop sharing and every delete ask first, and so does create_apple_calendar_event when it invites people; each app's skill marks its tools that ask. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

A message waits a few seconds before it goes, so the person can press Stop; after that it cannot be taken back. Every other change can be undone in Outliner's History.

Explain only what the next task needs. Follow outliner-apple-apps for the work itself, and the app's own skill (outliner-notes, outliner-reminders, outliner-calendar, outliner-contacts, outliner-messages-mail, outliner-maps, outliner-files) for its tools and fields. outliner-install, outliner-pro, outliner-window, outliner-spotlight, outliner-rex and outliner-history answer questions about the Mac app.
