---
name: outliner-onboarding
description: "Start with Outliner: see which Apple apps it reaches on the person's Mac, say what to set up when it is not there yet, and how changes and sends work. Use when the person first adds Outliner, asks what it can do, asks about their Apple Notes, Reminders or Calendar while Outliner's tools are missing, or a tool says Outliner is not set up or their Mac is offline."
---

# Start using Outliner

Outliner, a free app on the person's Mac, keeps an index of their Apple Notes, Reminders, Calendar, Contacts, Messages and Mail, and this connection reaches that Mac. Call list_connected_apple_apps first: it says which apps Outliner sees and how fresh each one is.

When a tool says Outliner is not set up for this account, give the steps it names. They need the free Outliner app on a Mac with macOS 27 (outliner.app/download), signed in with this same account, and Claude turned on in Settings › AI. Then they ask again. Where buy_outliner_pro is offered, it gives the price and a link to pay; offer it only when they want Outliner. When Outliner's tools are not there at all, the connector is added but not connected: tell them to press Connect on Outliner in Claude's connectors and sign in, then get the free Mac app. Reading and searching are free; changing things is Outliner Pro, one payment and never a subscription, priced on outliner.app/pricing. When the Mac is offline, say when it was last seen: reads need it awake and online.

Say once how changes work: a note, a reminder or an event is written through the Apple app itself, and every change can show what it would do first with dry_run. A send, a share, a stop sharing and every delete ask first, and so does create_apple_calendar_event when it invites people; each app's skill marks its tools that ask. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

A message waits a few seconds before it goes, so the person can press Stop; after that it cannot be taken back. Every other change can be undone in Outliner's History.

Explain only what the next task needs. Follow outliner-apple-apps for the work itself, and the app's own skill (outliner-notes, outliner-reminders, outliner-calendar, outliner-contacts, outliner-messages-mail, outliner-files) for its tools and fields.
