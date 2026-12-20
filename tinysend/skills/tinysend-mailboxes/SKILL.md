---
name: tinysend-mailboxes
description: "Explains Tinysend mailboxes: receive email at the person's own domain or a tinysend.com address, and route it to a webhook, a web dashboard to read and reply, or an agent. Use when the person asks to receive email at their domain, a support inbox, forward incoming email to a webhook, or let an AI agent read and answer email."
---

# Tinysend mailboxes

A mailbox receives email and sends it where the person wants it.

1. Create a mailbox at their own domain (support@yourapp.com, hello@yourname.com) or a tinysend.com address.
2. Choose where mail goes: a webhook, the dashboard, an agent, or all three.
3. Mail arrives and goes to the right place at once.

- Webhook: a POST for every message, with the sender, the subject and its id. The full message is one API call away, and it waits in the mailbox if the endpoint is down.
- Dashboard: read, search and reply in the browser.
- Agent: an agent reads and answers incoming email.
- Automations sort and read incoming mail: triage, one-time codes, extracted details (tinysend-automations).

The mailboxes page gives the free tier as 1 mailbox and 100 incoming emails a month, with no card. This connection does not read mailboxes; they are at tinysend.com.
