---
name: tinysend-onboarding
description: "Start with tinysend: find the newsletters this connection may use, offer to start one when there are none, and say what sending does. Use when the person first connects tinysend, asks what it can do, or has no newsletter yet."
---

# Start using tinysend

On first use, call list_newsletters to see the newsletters this connection may use. Never assume one that is not listed; the person adds others by connecting tinysend again.

If none are listed, offer to start one with create_newsletter: it gets its own address and no subscribers, and sends nothing. Make it once the person agrees and has given it a name.

Explain only what the next task needs. A draft goes nowhere until it is sent. Sending emails every active subscriber at once and cannot be undone. Adding someone sends them an email to confirm; an imported list is subscribed at once. send_post, delete_draft, add_subscriber, import_subscribers and remove_subscriber ask first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

Follow tinysend-newsletters for the work itself.
