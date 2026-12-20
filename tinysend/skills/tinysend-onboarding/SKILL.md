---
name: tinysend-onboarding
description: "Starts a person on Tinysend: what it is (newsletters written in their own mail app and sent from their own address, mailboxes, an iPhone app), where to get it, what to try first, then the newsletters this connection may use and what sending does. Use when the person first connects Tinysend, asks what it can do, wants to start an email newsletter, or has no newsletter yet."
---

# Start using Tinysend

Tinysend sends a newsletter to people who already read it, from the person's own address, without a platform around it. Each newsletter gets an address like yourlist@tinysend.com and a site at yourlist.tinysend.com. They write an issue in Gmail, Apple Mail or Outlook and send it to that address; it becomes a draft, and nothing goes out until they approve it. Every reader gets their own copy, with an unsubscribe link, and each issue also becomes a page on the site. Tinysend also receives email in mailboxes, and the iPhone app approves and sends from the phone.

## The apps

- Tinysend, on iPhone and the web: newsletters, written and sent by you.
  - iPhone: the App Store, https://apps.apple.com/app/id6809110640?pt=128232389&ct=tinysend-plugin
  - Site: https://tinysend.com/?ref=tinysend-plugin
  - Free and Pro: https://tinysend.com/pricing

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## What it does

- Bring a list from Substack, beehiiv, Mailchimp, MailerLite or Buttondown (tinysend-move).
- A club, family or group newsletter, or a Gmail BCC list moved (tinysend-groups).
- Send from their own domain, and how the first 30 days warm up (tinysend-domain).
- Keep Ghost and send its newsletter through Tinysend (tinysend-ghost).
- Mailboxes that receive email at their domain (tinysend-mailboxes), and automations (tinysend-automations).
- The iPhone app, its approvals and widgets (tinysend-iphone).
- Free and paid plans: tinysend-plans.

## This connection

On first use, call list_newsletters to see the newsletters this connection may use. Never assume one that is not listed; the person adds others by connecting Tinysend again.

If none are listed, offer to start one with create_newsletter: it gets its own address and no subscribers, and sends nothing. Make it once the person agrees and has given it a name.

Explain only what the next task needs. A draft goes nowhere until it is sent. Sending emails every active subscriber at once and cannot be undone. Adding someone sends them an email to confirm; an imported list is subscribed at once. send_post, delete_draft, add_subscriber, import_subscribers and remove_subscriber ask first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

## First things to try

- "How did my last issue do?" reads opens and clicks.
- "Turn these notes into a draft for my newsletter" writes one to review.
- "Import this list of subscribers" brings in an export or a spreadsheet.

Follow tinysend-newsletters for the work itself.
