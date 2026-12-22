# Tinysend

Ask Claude how your newsletter is doing, turn your notes into the next issue, and send it to your readers when you are ready.

Try asking:
• How did my last issue do?
• How many people joined my newsletter this month?
• Is jane@example.com on my list?

Claude can also start a newsletter, edit a draft and add or import subscribers. It asks you before it sends an issue, adds, imports or removes subscribers, or deletes a draft.

Starting is free, with a set number of emails. Paid plans send more each month.

You need a Tinysend account. Connect Tinysend, sign in or choose Create an account, then choose Authorize.

## What the plugin holds

- one MCP server, Tinysend, at https://mcp.tinysend.com/mcp over streamable HTTP. Connecting opens Tinysend's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - tinysend-automations: Tinysend automations: the quality check before a newsletter goes out, triage, one-time codes and data extraction on mailboxes, an engagement digest, and the domain health monitor; where each is turned on and where its results show. Use when the person asks to check a newsletter for broken links and typos before sending, get a newsletter stats digest, sort incoming email with AI, or be told when DKIM breaks.
  - tinysend-domain: A Tinysend newsletter sent from the person's own domain, and deliverability: the DKIM, SPF, DMARC and CNAME records, the 30-day warm-up per mail provider, what happens over a day's limit, spam rules and dedicated IPs. Use when the person asks to use a custom domain, send from their own address, set up DKIM or SPF, why emails land in spam, about email warm-up or deliverability, or a dedicated IP.
  - tinysend-ghost: A self-hosted Ghost site's newsletter sent through Tinysend instead of Mailgun: a Staff access token, the DKIM and bounce records, a test send, the config-file lines for Docker or Ghost-CLI, the errors and going back. Use when the person asks about Ghost newsletters, Ghost email without Mailgun, a Mailgun alternative for Ghost, or Ghost newsletter delivery.
  - tinysend-groups: A newsletter for a club, church, school class or family with Tinysend, and moving off a Gmail BCC list: Gmail's sending limits, approval before anything goes out, each member's own copy with an unsubscribe link, and updates kept out of the public archive. Use when the person asks how to email a group or club newsletter, send a newsletter from Gmail, stop using BCC, replace TinyLetter, or keep members' addresses private.
  - tinysend-iphone: The Tinysend iPhone app: writing and sending from the phone, approving drafts that came by email or from an agent, opens and clicks, subscribers and replies, widgets, Siri and notifications. Use when the person asks about the Tinysend iPhone app, approving a newsletter draft on their phone, or getting a notification when someone subscribes or replies.
  - tinysend-mailboxes: Tinysend mailboxes: email received at the person's own domain or a tinysend.com address, sent on to a webhook, a web dashboard to read and reply, or an agent. Use when the person asks to receive email at their domain, a support inbox, forward incoming email to a webhook, or let an AI agent read and answer email.
  - tinysend-move: Moving a newsletter list to Tinysend from Substack, beehiiv, Mailchimp, MailerLite or Buttondown: where each exports its subscribers, who comes in and who stays out, and writing issues from the person's own mail app afterwards. Use when the person asks how to move or migrate from Substack, beehiiv, Mailchimp, MailerLite or Buttondown, export their subscribers, or wants an alternative to one of them.
  - tinysend-newsletters: Tinysend newsletters from the chat: how newsletters and issues did, starting one, writing and sending an issue, and adding, importing or removing subscribers. Use when the person asks about their newsletters, their issues or their subscribers, or asks to start a newsletter, write, change or send an issue, or bring in a list of subscribers.
  - tinysend-onboarding: Tinysend for someone new: newsletters written in their own mail app and sent from their own address, mailboxes and the iPhone app; where to get it, what to try first, which newsletters Tinysend's tools may use, and what sending does. Use when the person first connects Tinysend, asks what it can do, wants to start an email newsletter, or has no newsletter yet.
  - tinysend-plans: Tinysend's free and paid plans: free to start with a fixed number of emails, paid plans (Mini, Light, Plus, Max) that send more each month, billing by emails sent and never by subscribers stored, and what happens when a send is over the plan. Use when the person asks what Tinysend costs, whether it is free, about plans or billing, or why a send was refused.

## Install

In Claude, add Tinysend from the directory. In Claude Code:

```
/plugin install tinysend --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.tinysend.com/mcp only when you ask for something Tinysend does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://tinysend.com
- Privacy policy: https://tinysend.com/privacy
- Terms: https://tinysend.com/terms
- Support: https://tinysend.com/contact

By system operator (System Operator LLC). MIT license.
